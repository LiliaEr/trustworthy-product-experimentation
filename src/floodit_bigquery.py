"""Small, opt-in BigQuery runner. No network or filesystem work at import time."""

from __future__ import annotations

import csv
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

import google.auth
from google.cloud import bigquery

PROJECT_ID = os.environ.get("FLOODIT_PROJECT_ID")
LOCATION = "US"
DEFAULT_MAX_BYTES = 1024**3
DEFAULT_LOG = Path.home() / ".local/state/trustworthy-product-experimentation/floodit_queries.jsonl"


def create_client(project_id: str = PROJECT_ID) -> bigquery.Client:
    """Use local ADC; never read, print, or persist credential contents ourselves."""
    if not isinstance(project_id, str) or not project_id.strip():
        raise ValueError("Set FLOODIT_PROJECT_ID before import or pass project_id explicitly")
    credentials, _ = google.auth.default(
        scopes=["https://www.googleapis.com/auth/cloud-platform"]
    )
    return bigquery.Client(project=project_id, credentials=credentials, location=LOCATION)


def _limit(value: int) -> None:
    if type(value) is not int or value <= 0 or value > DEFAULT_MAX_BYTES:
        raise ValueError("maximum_bytes_billed must be a positive integer at most 1 GiB")


def _record(log_path, sql_file, status, *, request_id, estimated=None, job=None):
    path = Path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "request_id": request_id,
        "sql_file": Path(sql_file).name,
        "estimated_bytes": estimated,
        "actual_bytes_processed": getattr(job, "total_bytes_processed", None),
        "actual_bytes_billed": getattr(job, "total_bytes_billed", None),
        "job_id": getattr(job, "job_id", None),
        "status": status,
    }
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def _dry_run(client, sql, sql_file, maximum_bytes_billed, log_path, request_id):
    try:
        job = client.query(
            sql,
            location=LOCATION,
            job_config=bigquery.QueryJobConfig(
                dry_run=True,
                use_query_cache=False,
                maximum_bytes_billed=maximum_bytes_billed,
            ),
        )
    except Exception:
        _record(log_path, sql_file, "dry_run_failed", request_id=request_id)
        raise
    estimate = job.total_bytes_processed
    _record(log_path, sql_file, "dry_run_succeeded", request_id=request_id,
            estimated=estimate)
    return job


def dry_run(client, sql_file, *, maximum_bytes_billed=DEFAULT_MAX_BYTES,
            log_path=DEFAULT_LOG) -> int:
    """Read a UTF-8 SQL file and return estimated bytes; never execute SQL."""
    _limit(maximum_bytes_billed)
    sql = Path(sql_file).read_text(encoding="utf-8")
    job = _dry_run(client, sql, sql_file, maximum_bytes_billed, log_path, uuid4().hex)
    if job.total_bytes_processed is None:
        raise ValueError("Dry Run returned no byte estimate")
    return job.total_bytes_processed


def execute_query(client, sql_file, *, allow_execution=False,
                  maximum_bytes_billed=DEFAULT_MAX_BYTES, log_path=DEFAULT_LOG):
    """Return RowIterator only after explicit opt-in and successful preflight.

    This is an application guard, not a replacement for read-only IAM permissions.
    SQL is loaded once so preflight and execution use exactly the same text.
    """
    _limit(maximum_bytes_billed)
    request_id = uuid4().hex
    if allow_execution is not True:
        _record(log_path, sql_file, "execution_denied", request_id=request_id)
        raise PermissionError("Pass allow_execution=True to authorize execution")
    sql = Path(sql_file).read_text(encoding="utf-8")
    preview = _dry_run(client, sql, sql_file, maximum_bytes_billed, log_path, request_id)
    estimate = preview.total_bytes_processed
    if (type(estimate) is not int or estimate < 0
            or estimate > maximum_bytes_billed or preview.statement_type != "SELECT"):
        _record(log_path, sql_file, "preflight_rejected", request_id=request_id,
                estimated=estimate)
        raise ValueError("Require a single SELECT and a known estimate within the byte limit")
    # Fail closed if we cannot persist the intent before submitting a real job.
    _record(log_path, sql_file, "execution_submitting", request_id=request_id,
            estimated=estimate)
    job = None
    try:
        job = client.query(
            sql,
            location=LOCATION,
            job_config=bigquery.QueryJobConfig(
                dry_run=False,
                use_query_cache=False,
                maximum_bytes_billed=maximum_bytes_billed,
            ),
        )
        rows = job.result()
    except Exception:
        _record(log_path, sql_file, "execution_failed", request_id=request_id,
                estimated=estimate, job=job)
        raise
    _record(log_path, sql_file, "execution_succeeded", request_id=request_id,
            estimated=estimate, job=job)
    return rows


def export_results(rows, csv_file) -> Path:
    """Stream RowIterator to a new UTF-8 CSV without pandas or Storage API.

    Use a local destination outside the repository. Existing files are not replaced.
    Nested values are JSON; NULL becomes an empty CSV field. CSV is raw data:
    spreadsheet users should import text columns explicitly to avoid formulas.
    """
    path = Path(csv_file)
    names = [field.name for field in rows.schema]
    with path.open("x", encoding="utf-8", newline="") as handle:
        try:
            writer = csv.writer(handle)
            writer.writerow(names)
            for row in rows:
                writer.writerow([
                    json.dumps(row[name], ensure_ascii=False)
                    if isinstance(row[name], (dict, list, tuple)) else row[name]
                    for name in names
                ])
        except BaseException:
            # Do not leave an incomplete export that could be mistaken for success.
            handle.close()
            path.unlink()
            raise
    return path
