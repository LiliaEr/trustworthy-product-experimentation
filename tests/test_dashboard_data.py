import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from scripts import prepare_dashboard_data as dashboard_data


@pytest.fixture(scope='module')
def snapshot():
    return dashboard_data.make_snapshot()


def test_dashboard_preserves_effect_units_and_population(snapshot):
    queries = snapshot['queries']
    effects = pd.DataFrame(queries['cc_effects']['rows']).set_index('metric')
    groups = pd.DataFrame(queries['cc_groups']['rows']).set_index('version')
    meta = queries['cc_audit_meta']['rows'][0]
    assert groups.players.sum() == meta['n'] == 90_189
    assert effects.loc['retention_7', 'control'] == pytest.approx(groups.loc['gate_30','retention_d7'])
    d7_difference = effects['difference'].to_numpy(dtype=float)[effects.index.get_loc('retention_7')]
    assert d7_difference * 100 == pytest.approx(-.8201298315)
    sensitivity = pd.DataFrame(queries['cc_sensitivity']['rows']).set_index('scenario')
    assert sensitivity.loc['all_players','ci_low'] == effects.loc['sum_gamerounds','ci_low']


def test_dashboard_cdf_uses_full_group_denominators(snapshot):
    queries = snapshot['queries']
    players = pd.read_csv(dashboard_data.ROOT/'cookie_cats.csv')
    cdf = pd.DataFrame(queries['cc_distribution']['rows'])
    bins = pd.DataFrame(queries['cc_round_bins']['rows'])
    for version, group in players.groupby('version'):
        ordered = cdf.loc[cdf.version == version].sort_values('rounds')
        assert ordered.cdf.iloc[-1] == 1
        assert (np.diff(ordered.cdf) >= 0).all()
        assert ordered.loc[ordered.rounds <= 100,'cdf'].iloc[-1] == pytest.approx(group.sum_gamerounds.le(100).mean())
        visible_bins = bins.loc[bins.version == version]
        expected = group.sum_gamerounds.between(15,59).sum()
        assert visible_bins.players.sum() == expected
        assert visible_bins.share_pct.sum() == pytest.approx(100*expected/len(group))


def test_dashboard_catalog_keeps_planned_studies_explicit(snapshot):
    catalog = snapshot['queries']['catalog']['rows']
    assert len({study['id'] for study in catalog}) == len(catalog)
    assert 'cookie-cats' in {study['id'] for study in catalog if study['status'] == 'ready'}
    assert all(study['status'] in {'ready','planned'} for study in catalog)
    assert not any('userid' in row for query in snapshot['queries'].values() for row in query['rows'])


def test_dashboard_rejects_changed_input(tmp_path, monkeypatch):
    (tmp_path/'reports').mkdir()
    summary = json.loads((dashboard_data.ROOT/'reports/phase1_results.json').read_text(encoding='utf-8'))
    (tmp_path/'reports/phase1_results.json').write_text(json.dumps(summary),encoding='utf-8')
    (tmp_path/'cookie_cats.csv').write_text('changed input',encoding='utf-8')
    monkeypatch.setattr(dashboard_data,'ROOT',tmp_path)
    with pytest.raises(ValueError,match='Исходные данные изменились'):
        dashboard_data.make_snapshot()
