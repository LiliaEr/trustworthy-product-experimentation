"""Обновить данные, собрать приложение и экспортировать автономный dashboard.html."""

import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path

from prepare_dashboard_data import make_snapshot

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / 'dashboards'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--node', type=Path, help='Путь к Node.js, если он отсутствует в PATH')
    parser.add_argument('--data-plugin-root', type=Path, help='Корень установленного плагина Data')
    args = parser.parse_args()
    bundled_node = Path('/Applications/ChatGPT.app/Contents/Resources/cua_node/bin/node')
    node = args.node or shutil.which('node') or (bundled_node if bundled_node.is_file() else None)
    if node is None:
        parser.error('Node.js не найден. Укажите --node или добавьте его в PATH.')
    plugin_root = args.data_plugin_root or os.environ.get('DATA_PLUGIN_ROOT')
    if plugin_root is None:
        candidates = list((Path.home()/'.codex/plugins/cache/openai-curated-remote/data-analytics').glob('*/output_formats/html/scripts/data-app.mjs'))
        if not candidates:
            parser.error('Не найден плагин Data. Укажите --data-plugin-root.')
        plugin_root = max(candidates, key=lambda path:path.stat().st_mtime).parents[3]
    cli = Path(plugin_root) / 'output_formats/html/scripts/data-app.mjs'
    if not cli.is_file():
        parser.error(f'Не найден сборщик: {cli}')
    previous = json.loads((APP/'src/data.json').read_text(encoding='utf-8'))
    snapshot = make_snapshot()
    for field in ('id', 'legacyPresentationTitle'):
        if field in previous:
            snapshot[field] = previous[field]
    snapshot['buildStatus'] = 'complete'
    (APP/'src/data.json').write_text(json.dumps(snapshot,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
    subprocess.run([str(node),str(cli),'build','--project-dir',str(APP),'--separate-data'],check=True)
    exported = APP/'.data-app-offline/exports/dashboard.html'
    subprocess.run([str(node),str(cli),'export-html','--project-dir',str(APP),'--output',str(exported)],check=True)
    shutil.copyfile(exported,ROOT/'dashboard.html')
    print(f'Готово: {ROOT / "dashboard.html"}')


if __name__ == '__main__':
    main()
