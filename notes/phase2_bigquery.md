# Phase 2: безопасный доступ к BigQuery

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


Модуль `src/floodit_bigquery.py` использует существующие `src/`, `tests/` и `sql/`.
В нём нет CLI, автоматического выполнения SQL или действий при импорте.
Все примеры Python запускаются из корня репозитория в существующем `.venv`.

## Подключение

Проверенное окружение: Python 3.14.0, macOS ARM64, google-cloud-bigquery 3.47.1,
google-auth 2.63.3; Google Cloud CLI 594.0.1 установлен в `~/google-cloud-sdk`.
Configure your own ADC and execution/quota project. Set `FLOODIT_PROJECT_ID` before importing the runner, or pass `create_client(project_id="YOUR_EXECUTION_PROJECT_ID")`. No personal execution project is supplied. Dataset region: `US`.
Источник: `firebase-public-project.analytics_153293282.events_*`.

`create_client()` получает ADC через `google.auth.default()` и явно задаёт проект
и регион. Возвращаемый ADC project может быть `None`: проект клиента указан явно.
Quota project берётся из существующих ADC; модуль его не меняет.
Настройка ADC при переносе на другую машину — отдельный ручной шаг
`gcloud auth application-default login`, только с разрешения владельца.
Никогда не копировать ADC, JSON-ключи, токены или `.env` в репозиторий.
Для работы нужны право создавать query jobs в своём проекте и доступ на чтение
источника. Применять минимальные IAM-права; модуль не является границей IAM.

`requirements-phase2.txt` фиксирует установленный клиент и полное дерево его
обязательных зависимостей с учётом extras и текущей платформы. Это отдельный
список Phase 2, а не замена `requirements.txt` или lock-файла Phase 1.
Установка сейчас не выполнялась. При восстановлении окружения сначала проверить
план `pip install --dry-run -r requirements-phase2.txt`; согласовать любые замены.
Use your own isolated environment; the original local environment is not distributed.

## Dry Run и выполнение

```python
from src.floodit_bigquery import create_client, dry_run

client = create_client(project_id="YOUR_EXECUTION_PROJECT_ID")
# Это сетевой Dry Run; пример не запускается автоматически.
size = dry_run(client, "sql/phase2/count_events_20180612.sql")
print({"bytes": size, "MiB": size / 1024**2, "GiB": size / 1024**3})
```

`dry_run()` возвращает целое число байт и записывает отдельное событие журнала.
Нулевая оценка допустима: она не означает нулевое число строк или событий.
Dry Run не возвращает результат SELECT и не списывает объём реального выполнения.

`execute_query(client, sql_file)` по умолчанию отказывает без сетевого обращения.
Реальный запуск требует отдельного разрешения пользователя и явного аргумента
`allow_execution=True` (именно bool). Эта опция не означает сохранённого согласия
пользователя на все будущие запросы.

Последовательность внутри функции:

1. Загрузить SQL один раз, выполнить Dry Run того же текста в `US`.
2. Разрешить только `statement_type == SELECT` и известную неотрицательную оценку
   не выше `maximum_bytes_billed`, по умолчанию **1 GiB = 1 073 741 824 байта**.
   Скрипты и DDL/DML отклоняются. Не использовать SELECT с внешними функциями,
   экспортирующими функциями или другими побочными эффектами.
3. Записать намерение выполнения; при недоступном журнале запрос не отправлять.
4. Передать тот же лимит в реальное задание и дождаться `job.result()`.

Dry Run — предварительная оценка; `maximum_bytes_billed` на реальном задании
остаётся обязательным. Лимит относится к одному запросу, а не к дневному бюджету
и не заменяет ограничения BigQuery Sandbox. Не подключать биллинг и не включать
Cloud Billing API. Ограничивать `events_*` постоянными условиями `_TABLE_SUFFIX`,
выбирать необходимые поля; `LIMIT` не считать ограничением сканируемых байт.

Модуль не повторяет запросы сам после исключений. Если отправка задания оборвалась,
его состояние может быть неизвестно: не повторять реальный запуск вслепую.
При ошибке доступа прекратить работу и выяснить причину, не менять IAM/API/биллинг.

## Журнал и CSV

По умолчанию JSONL-журнал находится вне репозитория:
`~/.local/state/trustworthy-product-experimentation/floodit_queries.jsonl`.
Можно явно передать `log_path`. Поля: UTC-дата, request_id, имя SQL-файла,
оценка, фактически обработанные и тарифицируемые байты, job_id, статус.
Dry Run имеет `actual_bytes_processed = null`; ноль и отсутствие значения различаются.
Успех выполнения означает завершение query job, а не завершение выгрузки CSV.
Фазы одного вызова связаны request_id. Статусы: `execution_denied`,
`dry_run_succeeded`, `dry_run_failed`, `preflight_rejected`,
`execution_submitting`, `execution_succeeded`, `execution_failed`.
Ошибка чтения файла или неверный лимит возникает до запроса и не журналируется.
SQL, строки результатов, секреты и сообщения исключений в журнал не записываются.
Исключение возвращается вызывающему коду: не публиковать его без проверки содержимого.
Если журнал перестал работать после отправки задания, завершённый запрос нельзя
отменить задним числом; ошибка журналирования распространяется вызывающему коду.
Журнал — локальный последовательный файл, без гарантии конкурентной записи.

`export_results(rows, csv_file)` принимает RowIterator из `execute_query()` и
потоково сохраняет UTF-8 CSV стандартной библиотекой, без pandas/Storage API.
Передавать путь вне репозитория; родительский каталог должен существовать.
Существующие файлы не перезаписываются. При ошибке выгрузки неполный файл удаляется.
Пустой результат сохраняется с заголовком. NULL — пустое поле; вложенные структуры —
JSON. CSV не является точным типизированным архивом: пустая строка и NULL неразличимы.
При открытии в табличном редакторе импортировать текстовые поля как текст:
сырой CSV не экранирует потенциальные формулы. Экспорт может обращаться к API
для чтения оставшихся страниц результата, но не отправляет новый query job.

## Локальная проверка

```sh
.venv/bin/python -B -m pytest -q -p no:cacheprovider tests/test_floodit_bigquery.py
```

Тесты используют mock ADC и mock BigQuery clients, временные файлы pytest.
Они не проверяют действительность ADC, IAM, ограничения Sandbox и работу сервера.
