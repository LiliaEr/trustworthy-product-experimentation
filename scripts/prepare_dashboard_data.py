"""Собрать проверенные результаты исследования для HTML-витрины, без пересчёта тестов."""

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
def make_snapshot():
    summary = json.loads((ROOT / 'reports/phase1_results.json').read_text(encoding='utf-8'))
    digest = hashlib.sha256((ROOT / 'cookie_cats.csv').read_bytes()).hexdigest()
    if digest != summary['input_sha256']:
        raise ValueError('Исходные данные изменились. Сначала выполните исследовательский ноутбук.')
    queries = {}
    def add(query_id, rows, label, files, caveats=None, method=None):
        query_id = query_id if query_id == 'catalog' else 'cc_' + query_id
        queries[query_id] = {
            'rows': rows,
            'source': {
                'label': label,
                'files': files,
                'filters': ['Исследования из плана развития проекта.'] if query_id == 'catalog' else ['Все игроки доступной выгрузки; даты наблюдения неизвестны.'],
                'caveats': caveats or [],
                'evidenceFlow': [{'title': 'Воспроизведение', 'detail': 'Выполнить notebooks/01_cookie_cats_design_and_audit.ipynb сверху вниз, затем scripts/prepare_dashboard_data.py.'}],
            },
        }
        if method:
            queries[query_id]['methods'] = [{'language': 'python', 'code': method}]
    for key, name, label in [
        ('effects', 'phase1_effects.csv', 'Разности метрик Cookie Cats'),
        ('groups', 'phase1_groups.csv', 'Размеры и метрики групп'),
        ('sensitivity', 'phase1_rounds_sensitivity.csv', 'Чувствительность среднего раундов'),
        ('quality', 'phase1_quality.csv', 'SQL-аудит выгрузки'),
        ('thresholds', 'phase1_rounds_thresholds.csv', 'Кумулятивные доли по раундам'),
    ]:
        frame = pd.read_csv(ROOT / 'reports' / name)
        add(key, frame.to_dict('records'), label, ['reports/' + name], ['Готовые оценки относятся к полной выборке.'])
    for query_id in ('cc_quality', 'cc_groups'):
        queries[query_id]['source']['sql'] = (ROOT / 'sql/cookie_cats_quality_checks.sql').read_text(encoding='utf-8')
    effects = queries['cc_effects']['rows']
    groups = queries['cc_groups']['rows']
    assert sum(row['players'] for row in groups) == summary['n']
    assert len(effects) == 3 and all(np.isfinite(row['ci_low']) and row['ci_low'] <= row['difference'] <= row['ci_high'] for row in effects)
    raw_ci = next(row for row in queries['cc_sensitivity']['rows'] if row['scenario'] == 'all_players')
    round_effect = next(row for row in effects if row['metric'] == 'sum_gamerounds')
    assert all(raw_ci[key] == round_effect[key] for key in ['difference', 'ci_low', 'ci_high'])
    meta = {key: value for key, value in summary.items() if not isinstance(value, (list, dict))}
    meta.update(summary['design'])
    meta.update(bca_low=summary['rounds_bca_ci'][0], bca_high=summary['rounds_bca_ci'][1])
    add('audit_meta', [meta], 'Параметры исследования', ['reports/phase1_results.json'], ['Ожидаемый сплит 50/50 не подтверждён логами.', 'Зрелость D7 неизвестна.', 'SRM не устанавливает причину дисбаланса.'])
    provenance = json.loads((ROOT / 'data/source_metadata.json').read_text(encoding='utf-8'))
    for query_id, query in queries.items():
        query['source']['links'] = [{'label': 'Cookie Cats — Kaggle, arpitdw, version 1', 'url': provenance['dataset_url']}]
        query['source']['caveats'].append('Kaggle license: Unknown; источник подтверждён автором проекта, побайтовое сравнение с новой загрузкой не выполнено.')
    players = pd.read_csv(ROOT / 'cookie_cats.csv')
    for row in groups:
        group = players.loc[players.version == row['version']]
        if len(group) != row['players']:
            raise ValueError('Размеры групп не соответствуют исходному CSV.')
        for source_column, export_column in [('retention_1','retention_d1'), ('retention_7','retention_d7'), ('sum_gamerounds','mean_rounds')]:
            if not np.isclose(group[source_column].mean(), row[export_column], rtol=0, atol=1e-12):
                raise ValueError('Таблицы групп устарели. Перезапустите ноутбук.')
    group_lookup = {row['version']: row for row in groups}
    for row in effects:
        column = {'retention_1':'retention_d1','retention_7':'retention_d7','sum_gamerounds':'mean_rounds'}[row['metric']]
        if not (np.isclose(row['control'],group_lookup['gate_30'][column],rtol=0,atol=1e-12)
                and np.isclose(row['treatment'],group_lookup['gate_40'][column],rtol=0,atol=1e-12)
                and np.isclose(row['difference'],row['treatment']-row['control'],rtol=0,atol=1e-12)):
            raise ValueError('Таблицы эффектов и групп не согласованы.')
    distribution, bins = [], []
    for version, group in players.groupby('version'):
        counts = group.sum_gamerounds.value_counts().sort_index()
        cumulative = counts.cumsum() / len(group)
        distribution.extend({'version': version, 'rounds': int(value), 'cdf': float(cumulative.loc[value])} for value in counts.index)
        edges = np.arange(15, 61, 5)
        local, _ = np.histogram(group.loc[group.sum_gamerounds < 60, 'sum_gamerounds'], bins=edges)
        bins.extend({'version': version, 'bin': f'{int(lo)}–{int(hi)-1}', 'players': int(count), 'share_pct': 100*int(count)/len(group)} for lo,hi,count in zip(edges[:-1], edges[1:], local))
    add('distribution', distribution, 'Эмпирическое распределение раундов', ['cookie_cats.csv'], ['Суммарные раунды не равны достигнутому уровню.'], 'groupby(version).sum_gamerounds.value_counts().sort_index().cumsum() / players_in_group')
    add('round_bins', bins, 'Доли игроков в интервалах по 5 раундов', ['cookie_cats.csv'], ['Знаменатель — все игроки группы; показаны только интервалы 15–59 раундов.'])
    registry_path = ROOT / 'dashboards/src/content/shared/studies.json'
    studies = json.loads(registry_path.read_text(encoding='utf-8'))
    add('catalog', studies, 'План исследований', ['reports/roadmap.md'], ['Запланированные исследования не содержат результатов.'])
    return {'surface': 'dashboard', 'title': 'Продуктовые эксперименты', 'buildStatus': 'creating', 'status': 'reviewed', 'generatedAt': datetime.now(timezone.utc).isoformat(), 'filters': [], 'queries': queries}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=ROOT/'dashboards/src/data.json')
    args = parser.parse_args()
    snapshot = make_snapshot()
    if args.output.exists():
        previous = json.loads(args.output.read_text(encoding='utf-8'))
        for field in ['id', 'legacyPresentationTitle']:
            if field in previous:
                snapshot[field] = previous[field]
        snapshot['buildStatus'] = 'updating'
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')
    print(f'Подготовлено {len(snapshot["queries"])} наборов данных: {args.output}')


if __name__ == '__main__':
    main()
