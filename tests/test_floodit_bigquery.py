"""Offline tests: all BigQuery clients and ADC lookups are mocked."""
import json
from types import SimpleNamespace
from unittest.mock import Mock, patch

import pytest

from src import floodit_bigquery as bq


@pytest.fixture
def context(tmp_path):
    sql = tmp_path / "count_events.sql"
    sql.write_text("SELECT COUNT(*) FROM `example.dataset.events`", encoding="utf-8")
    return sql, tmp_path / "queries.jsonl"


def preview(estimate=12, statement="SELECT"):
    return SimpleNamespace(total_bytes_processed=estimate, statement_type=statement)


def records(log):
    return [json.loads(line) for line in log.read_text().splitlines()]


def test_create_client_uses_adc():
    with patch.object(bq.google.auth, "default", return_value=(Mock(), None)) as adc:
        with patch.object(bq.bigquery, "Client") as constructor:
            assert bq.create_client() is constructor.return_value
            adc.assert_called_once()
            assert constructor.call_args.kwargs["project"] == bq.PROJECT_ID
            assert constructor.call_args.kwargs["location"] == "US"
            assert constructor.call_args.kwargs["credentials"] is adc.return_value[0]


def test_dry_run_only(context):
    sql, log = context
    client = Mock()
    client.query.return_value = preview(0)
    assert bq.dry_run(client, sql, log_path=log) == 0
    client.query.assert_called_once()
    config = client.query.call_args.kwargs["job_config"]
    assert config.dry_run is True
    assert config.maximum_bytes_billed == 1024**3
    assert config.use_query_cache is False
    assert records(log)[0]["actual_bytes_processed"] is None


@pytest.mark.parametrize("permission", [False, None, 1, "yes"])
def test_denied_without_literal_true(context, permission):
    sql, log = context
    client = Mock()
    with pytest.raises(PermissionError):
        bq.execute_query(client, sql, allow_execution=permission, log_path=log)
    client.query.assert_not_called()
    assert records(log)[0]["status"] == "execution_denied"


@pytest.mark.parametrize("estimate,statement", [(1024**3 + 1, "SELECT"),
                         (None, "SELECT"), (-1, "SELECT"), (0, "SCRIPT"), (0, "DELETE")])
def test_preflight_rejects(context, estimate, statement):
    sql, log = context
    client = Mock()
    client.query.return_value = preview(estimate, statement)
    with pytest.raises(ValueError):
        bq.execute_query(client, sql, allow_execution=True, log_path=log)
    client.query.assert_called_once()
    assert records(log)[-1]["status"] == "preflight_rejected"


def test_execution_preflight_limit_and_audit(context):
    sql, log = context
    client = Mock()
    job = Mock(total_bytes_processed=20, total_bytes_billed=100, job_id="job-1")
    client.query.side_effect = [preview(10), job]
    assert bq.execute_query(client, sql, allow_execution=True,
                            maximum_bytes_billed=100, log_path=log) is job.result.return_value
    first, second = client.query.call_args_list
    assert first.args == second.args
    assert first.kwargs["job_config"].dry_run is True
    assert second.kwargs["job_config"].dry_run is False
    assert second.kwargs["job_config"].maximum_bytes_billed == 100
    audit = records(log)
    assert len({r["request_id"] for r in audit}) == 1
    assert audit[-1]["status"] == "execution_succeeded"
    assert audit[-1]["estimated_bytes"] == 10
    assert audit[-1]["actual_bytes_processed"] == 20
    assert audit[-1]["sql_file"] == sql.name
    assert audit[-1]["timestamp_utc"]


@pytest.mark.parametrize("fail_at", ["dry_run", "execution"])
def test_api_failure_stops_and_logs(context, fail_at):
    sql, log = context
    client = Mock()
    error = RuntimeError("sensitive error must not be logged")
    client.query.side_effect = [error] if fail_at == "dry_run" else [preview(), error]
    with pytest.raises(RuntimeError):
        bq.execute_query(client, sql, allow_execution=True, log_path=log)
    assert client.query.call_count == (1 if fail_at == "dry_run" else 2)
    assert records(log)[-1]["status"] == fail_at + "_failed"
    assert "sensitive" not in log.read_text()


def test_unwritable_audit_blocks_execution(context):
    sql, log = context
    log.mkdir()
    client = Mock()
    client.query.return_value = preview()
    with pytest.raises(IsADirectoryError):
        bq.execute_query(client, sql, allow_execution=True, log_path=log)
    client.query.assert_called_once()  # only the dry run


@pytest.mark.parametrize("limit", [0, -1, True, 1.5])
def test_invalid_limit_no_network(context, limit):
    sql, log = context
    client = Mock()
    with pytest.raises(ValueError):
        bq.execute_query(client, sql, allow_execution=True,
                         maximum_bytes_billed=limit, log_path=log)
    client.query.assert_not_called()


def test_export_csv(tmp_path):
    import csv
    class Rows(list):
        schema = [SimpleNamespace(name="name"), SimpleNamespace(name="value")]
    rows = Rows([{"name": "a,b", "value": None}, {"name": "тест", "value": [1, 2]}])
    output = tmp_path / "results.csv"
    assert bq.export_results(rows, output) == output
    with output.open(newline="", encoding="utf-8") as handle:
        assert list(csv.reader(handle)) == [["name", "value"], ["a,b", ""], ["тест", "[1, 2]"]]
    with pytest.raises(FileExistsError):
        bq.export_results(rows, output)


def test_empty_and_failed_export(tmp_path):
    class Rows:
        schema = [SimpleNamespace(name="x")]
        def __iter__(self):
            yield {"x": 1}
            raise RuntimeError("download failed")
    path = tmp_path / "failed.csv"
    with pytest.raises(RuntimeError):
        bq.export_results(Rows(), path)
    assert not path.exists()
    class Empty(list):
        schema = [SimpleNamespace(name="x")]
    bq.export_results(Empty(), path)
    assert path.read_text() == "x\n"


def test_job_result_failure_is_logged(context):
    sql, log = context
    client = Mock()
    job = Mock(total_bytes_processed=12, total_bytes_billed=100, job_id="job-2")
    job.result.side_effect = RuntimeError("job failed")
    client.query.side_effect = [preview(), job]
    with pytest.raises(RuntimeError):
        bq.execute_query(client, sql, allow_execution=True, log_path=log)
    audit = records(log)[-1]
    assert audit["status"] == "execution_failed"
    assert audit["actual_bytes_processed"] == 12
    assert audit["job_id"] == "job-2"
