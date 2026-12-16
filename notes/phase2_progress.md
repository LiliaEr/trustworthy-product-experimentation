# Phase 2 — Flood-It: контекст для следующей сессии

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


Обновлено: 2026-12-08. Phase 2.4 завершена; **Phase 2.5 Completed**. **Phase 2.6 Completed; Steps1–6 Completed; Final Validation & Documentation выполнен локально**. Retention interpretation Requires Validation. Session metrics, Recorded Engagement Time и Retention: Requires Validation. Ветка: `phase-2-floodit`.
**Phase2.7 In Progress;Steps1/2A Completed;Step2B cost redesign reviewed:unified/B/C/D over1GiB,A under cap but partial. Full pipeline BLOCKED;no SELECT/staging;Step2C not started.** [Cost/coverage review](phase2_board_screen_identity_preparation.md#cost-optimization--redesign--measured-review).
Phase 1 завершена: commit `d7aa048`, tag `phase-1-complete`.
Материалы Phase 1 не менять, её Notebook не анализировать.

- Источник: `firebase-public-project.analytics_153293282.events_*`.
- Официальное описание источника проверено 2026-12-06:
  https://developers.google.com/analytics/bigquery/app-gaming-demo-dataset
  Google описывает демонстрационную выборку обфусцированных событий за 114 дней,
  placeholder-значения и потенциально ограниченную внутреннюю согласованность.
  Наша проверка выявила ровно 50000 событий в каждой дневной таблице.
  Механизм отбора неизвестен; случайность, репрезентативность и полнота не доказаны.
- Подтверждены 114 ежедневных таблиц, 2018-06-12 — 2018-10-03, без пропусков.
- Python 3.14.0, существующее `.venv` с system-site-packages; не пересоздавать.
- Установлены google-cloud-bigquery 3.47.1 и google-auth 2.63.3.
- CLI 594.0.1: `~/google-cloud-sdk`; PATH/CLOUDSDK_PYTHON в `~/.zshrc`.
- ADC настроены пользователем; quota project и project:
  `YOUR_EXECUTION_PROJECT_ID`. Регион `US`.
- Метаданные датасета и `events_20180612` доступны.
- По сообщению пользователя, платёжный аккаунт не подключён: BigQuery Sandbox.
- Cloud Billing API вернул SERVICE_DISABLED; не включать его и не подключать биллинг.
- Ранее успешно выполнен только Dry Run COUNT(*) для `events_20180612`:
  оценка 0 байт. Это не результат подсчёта событий.
- Добавлены модуль `src/floodit_bigquery.py`, SQL-пример, offline-тесты,
  отдельные зависимости `requirements-phase2.txt` и инструкция `notes/phase2_bigquery.md`.
- До Phase 2.1 реальные запросы и выгрузки не выполнялись. Модуль по умолчанию
  запрещает выполнение; требует отдельного разрешения, затем `allow_execution=True`,
  обязательного Dry Run и лимита 1 GiB. Журнал по умолчанию вне репозитория.

Проверка модуля до Phase 2.1: 22 offline-теста прошли без сетевых обращений.

Следующий аналитический запрос отдельно согласовать: проверить его Dry Run
и получить явное разрешение перед реальным выполнением.
Без согласования не выполнять commit/push, установку/обновление библиотек,
авторизацию, изменение облачных настроек или создание ресурсов.


## Phase 2.1 — Data Discovery: выполнено 2026-12-06

Пользователь явно разрешил только три SELECT к метаданным после успешного
Dry Run и с лимитом 1 GiB. Выполнены через существующий `src/floodit_bigquery.py`
без его изменения: `create_client()`, `dry_run()`, `execute_query(...,
allow_execution=True)`, `export_results()`. Каждый запрос прошёл отдельный
Dry Run, затем повторный обязательный Dry Run внутри execute_query.
Повторного реального выполнения не было. Проект `YOUR_EXECUTION_PROJECT_ID`, US.

| SQL в sql/phase2/ | CSV в data/processed/phase2/ | Строк результата | Оценка, байт | Фактически обработано, байт | total_bytes_billed |
|---|---|---:|---:|---:|---:|
| 01_table_inventory.sql | 01_table_inventory.csv | 114 | 10485760 | 10485760 | 10485760 |
| 02_observation_period.sql | 02_observation_period.csv | 1 | 10485760 | 10485760 | 10485760 |
| 03_dataset_schema.sql | 03_dataset_schema.csv | 16 | 10485760 | 10485760 | 10485760 |

На запрос: 10 MiB = 0.009765625 GiB. Всего фактически обработано:
31 457 280 байт = 30 MiB = 0.029296875 GiB. Поле total_bytes_billed — объём,
сообщённый BigQuery, не подтверждение денежного списания в Sandbox.

Результаты и сверка:
- Инвентарь: 114 уникальных ежедневных таблиц; все `BASE TABLE`.
- Первая дата 2018-06-12, последняя 2018-10-03, 114 календарных дней включительно.
- Некорректных суффиксов дат: 0; пропущенных дней внутри периода: 0.
- Сводка SQL сверена с CSV-инвентарём локально: парсинг дат, уникальность,
  полный календарный набор и сравнение с ранее подтверждёнными значениями.
- Схема events_20180612: 16 верхнеуровневых столбцов; 14 nullable YES,
  event_params и user_properties — ARRAY<STRUCT<...>>, nullable NO.
- nullable описывает ограничение схемы, а не фактическую заполненность.
- Даты относятся к именам таблиц: полнота событий внутри них, диапазон event_date,
  объёмы событий и одинаковость схем всех 114 таблиц пока не проверялись.
- Выгрузка CSV в репозиторий явно разрешена пользователем для этого этапа;
  это метаданные, без пользовательских событий и credentials.

Успешные query job IDs (в порядке 01, 02, 03):
- REDACTED_EXECUTION_ID
- REDACTED_EXECUTION_ID
- REDACTED_EXECUTION_ID

Журнал: ~/.local/state/trustworthy-product-experimentation/floodit_queries.jsonl;
статус всех трёх execution_succeeded. Другие запросы не выполнялись.
Phase 1, инфраструктура, зависимости, IAM, API и биллинг не менялись.
Commit/push не выполнялись. Дальнейшие запросы требуют нового согласования.


## Phase 2.1 — Event Discovery: выполнено 2026-12-06

Пользователь разрешил ровно два запроса по событиям после Dry Run и при лимите
1 GiB на каждый. Созданы SQL и выгрузки:
- sql/phase2/04_dataset_overview.sql → data/processed/phase2/04_dataset_overview.csv
- sql/phase2/05_event_inventory.sql → unavailable:05_event_inventory.csv

Оба запроса используют events_* и постоянное условие _TABLE_SUFFIX BETWEEN
'20180612' AND '20181003'. Выполнены через существующий модуль без его изменения.
Отдельный Dry Run обоих запросов до выполнения, затем повторный обязательный
Dry Run каждого внутри execute_query; ровно два реальных задания, без повторов.

На каждый запрос:
- estimated_bytes = actual_bytes_processed = 343889198
- 327.958295822 MiB = 0.320271773 GiB, ниже 1 GiB
- actual_bytes_billed = 343932928 (328 MiB), не денежная сумма
Всего фактически обработано 687778396 байт (655.916591644 MiB).
Job IDs: REDACTED_EXECUTION_ID (04),
REDACTED_EXECUTION_ID (05); execution_succeeded.
Журнал остаётся вне репозитория по стандартному пути модуля.

Полная строка overview:
- total_events: 5700000
- unique_users: 15175 (уникальные ненулевые user_pseudo_id, не доказанное число людей)
- missing_user_ids: 0 (проверен NULL, но не пустые строки)
- unique_event_types: 37
- observed_days: 114
- first_event_date: 20180612; last_event_date: 20181003

Полный инвентарь 37 событий с event_count, unique_users, active_days находится
в 05_event_inventory.csv. Локально проверено: сумма event_count = 5700000,
37 уникальных event_name соответствуют overview, active_days <= 114,
unique_users по событию <= 15175. Суммировать unique_users между событиями нельзя.
screen_view + user_engagement дают 63.27% всех записей; это не мера времени игры.

Предварительная классификация только по именам, параметры не проверялись:
- Acquisition: firebase_campaign, first_open, dynamic_link_app_open,
  dynamic_link_first_open (ссылки/кампании могут включать повторные открытия).
- Sessions: session_start.
- Engagement: screen_view, user_engagement, select_content, challenge_a_friend,
  challenge_accepted.
- Gameplay: level_start_quickplay, level_end_quickplay, post_score,
  level_fail_quickplay, level_reset_quickplay, level_start, level_end,
  level_retry, level_retry_quickplay, level_fail, use_extra_steps,
  level_reset, no_more_extra_steps.
- Progression: level_complete_quickplay, level_up, level_complete,
  completed_5_levels (предполагаемые результаты/вехи, не подтверждённая воронка).
- Monetization: spend_virtual_currency, ad_reward, in_app_purchase.
  Расход виртуальной валюты и награда за рекламу не доказывают денежный доход.
- Technical/System: app_exception, os_update, app_remove, app_update, error,
  app_clear_data, notification_foreground.
- Unknown: отдельные имена на данном проходе не выделены; точная семантика
  всех пользовательских событий остаётся неподтверждённой до изучения параметров.

Предварительные ограничения и выводы:
- Есть события gameplay/результатов, но start/end/complete/fail нельзя считать
  взаимно однозначными или складывать в воронку без параметров и порядка событий.
- 27 in_app_purchase у 27 user_pseudo_id за 23 дня: мало наблюдений для
  устойчивых монетизационных выводов; суммы, валюта и валидность покупок не изучены.
- first_open: 4322 события и 4319 user_pseudo_id; это не весь пользовательский
  охват периода и не автоматически валидированная когорта новых людей.
- Отсутствие NULL user_pseudo_id не подтверждает стабильность идентичности.
- Полнота календаря не подтверждает полноту сбора событий; нет профиля по дням.

Никаких дополнительных SQL, установок, изменений инфраструктуры/Phase 1,
биллинга, commit или push не выполнялось. Дальнейшие запросы отдельно согласовать.


## Phase 2.1 — Event Parameter Discovery: выполнено 2026-12-06

Разрешены и выполнены только два запроса через существующий модуль,
без его изменения. Все preflight Dry Run успешны; максимальный объём 1 GiB
передан также в реальные задания. Только таблица events_20180612:
никакого сканирования других дат. Перед выполнением каждого запроса модуль
повторно выполнил обязательный Dry Run. Реальные задания не повторялись.

Новые файлы:
- sql/phase2/06_nested_schema.sql
- sql/phase2/07_event_parameter_inventory_sample.sql
- data/processed/phase2/06_nested_schema.csv
- unavailable:07_event_parameter_inventory_sample.csv

| Запрос | Оценка, байт | Фактически обработано, байт | total_bytes_billed | Строк результата |
|---|---:|---:|---:|---:|
| 06_nested_schema | 10485760 | 10485760 | 10485760 | 55 |
| 07_event_parameter_inventory_sample | 7956554 | 7956554 | 10485760 | 162 |

06: 10 MiB = 0.009765625 GiB.
07: 7.587961197 MiB = 0.007410118 GiB.
Обработано всего 18442314 байт. total_bytes_billed — объём, не денежная сумма.
Job IDs: REDACTED_EXECUTION_ID (06),
REDACTED_EXECUTION_ID (07). execution_succeeded;
журнал по существующему пути вне репозитория.

Фактическая структура: event_params — ARRAY<STRUCT<key STRING,
value STRUCT<string_value STRING, int_value INT64, float_value FLOAT64,
double_value FLOAT64>>>. user_properties имеет похожую структуру плюс
value.set_timestamp_micros INT64. user_ltv содержит revenue FLOAT64,
currency STRING — это только наличие полей схемы, заполненность не проверялась.
COLUMN_FIELD_PATHS вернул также корневые пути, поэтому 55 — число строк результата,
а не количество только вложенных листовых полей.

UNNEST(event_params) разворачивает элементы массива в строки, CROSS JOIN
повторяет event_name для каждого параметра. Уровень результата — event_name × key;
COUNT(*) считает записи параметра, не уникальные события. Пустые массивы не
попадают в такой CROSS JOIN. Дубликаты ключей внутри события не проверялись.
Выгружены только имена/типы и агрегированные счётчики: никаких пользовательских
идентификаторов или необработанных значений. Имена полей идентификаторов в схеме
и названия ключей параметров — метаданные, не значения идентификаторов.

Результат 07: 162 уникальные пары, 36 различных ключей, 31 тип событий
с непустыми параметрами. Это не проверка полного набора событий дня.
Локально проверены уникальность пар и границы счётчиков типов.
Все float_value-счётчики равны 0. Агрегаты не доказывают, что у каждой отдельной
записи заполнен ровно один типовой слот.

Основа Data Dictionary (кандидаты, семантика не подтверждена значениями):
- Сессии: явные session_id, ga_session_id, session_number, ga_session_number
  отсутствуют среди ключей за этот день. session_start наблюдается, но его
  параметры не дают явного ID сессии. firebase_screen_id — кандидат для анализа
  экранов, не готовая замена session_id. Другие даты отдельно согласовать.
- Engagement: user_engagement.engagement_time_msec — 10980 записей, все INT64.
  Название указывает на миллисекунды; прежде чем определять метрику, проверить
  смысл и правила накопления. post_score.time — 677 записей (5 INT64, 672 DOUBLE),
  единицы и смысл времени неизвестны, не подменять им engagement_time_msec.
- Уровни: level_start.level — 511 записей (180 INT64, 331 DOUBLE);
  level_start.level_name — 331 STRING. level есть также у level_end/fail/reset/
  retry/up, level_complete, completed_5_levels, post_score. Quickplay использует
  board STRING: level_start_quickplay 4554, level_end_quickplay 2953,
  level_complete_quickplay 1801, level_fail_quickplay 1152,
  level_reset_quickplay 1107, level_retry_quickplay 240; challenge_a_friend 1.
  Не доказано, что board — уникальный ID уровня. Явный level_id не обнаружен.
- Результаты: post_score.score — 2119 (951 INT64, 1168 DOUBLE), time как выше;
  level_complete.value — 203 DOUBLE, level_complete_quickplay.value — 1801 INT64.
  Смысл value зависит от события, не объединять ключи без определения.
  success/result/outcome как явные ключи не обнаружены; названия complete/fail
  пока кандидаты для разделения исходов, воронка и соответствие попыток не проверены.
- Монетизация/экономика: spend_virtual_currency имеет item_name и
  virtual_currency_name STRING, value INT64 — по 64 записи. use_extra_steps
  имеет те же строковые ключи и value DOUBLE — по 21 записи. ad_reward имеет
  ad_unit_code и type STRING, value INT64 — по 5 записей; ad_event_id INT64 — 1.
  Значения ad_event_id не выгружались. Денежная выручка по этим ключам не доказана.
  in_app_purchase не представлен в полученном инвентаре; из одного UNNEST-запроса
  нельзя установить, отсутствовали ли сами события или только их параметры.
  event_params-ключи currency, price, quantity, transaction_id не обнаружены.
  Проверка покупок, этих ключей и их типов на других датах требует согласования.

Типовая неоднородность: level, score и некоторые value/firebase_screen_id
встречаются в INT64 и DOUBLE; перед извлечением нужен согласованный общий тип
и проверка точности/диапазонов. Нельзя считать, что одинаковый key имеет
одинаковый смысл на разных событиях. Однодневные результаты не доказывают
отсутствие ключей за весь период. Новые запросы и Data Dictionary отдельно согласовать.

Phase 1, инфраструктура, библиотеки, облачные настройки и биллинг не менялись.
Commit/push не выполнялись.


## Phase 2.2 — Data Quality, часть 1: выполнено 2026-12-06

Разрешены только 08_schema_consistency.sql и 09_daily_data_quality.sql.
Созданы в sql/phase2/, CSV с теми же именами в data/processed/phase2/.
Выполнены через существующий модуль без изменения: отдельный Dry Run обоих,
затем обязательный повторный Dry Run каждого в execute_query. Лимит 1 GiB
передан в реальные задания; выполнено ровно два реальных запроса.

| Запрос | Оценка, байт | Фактически обработано, байт | total_bytes_billed | Строк результата |
|---|---:|---:|---:|---:|
| 08_schema_consistency | 10485760 | 10485760 | 10485760 | 23 |
| 09_daily_data_quality | 389489198 | 389489198 | 390070272 | 114 |

08: 10 MiB = 0.009765625 GiB.
09: 371.445844650 MiB = 0.362740083 GiB.
Поле total_bytes_billed — объём, не денежная сумма.
Job IDs: REDACTED_EXECUTION_ID (08),
REDACTED_EXECUTION_ID (09); execution_succeeded.
Журнал — по прежнему пути вне репозитория.

Стабильность схемы:
- 23 комбинации column_name/data_type/is_nullable, 20 разных имён столбцов.
- 14 столбцов имеют одну и ту же комбинацию во всех 114 таблицах.
- device: 77 таблиц с исходным STRUCT; 25 с browser/browser_version;
  12 с browser/browser_version и web_info STRUCT<browser, browser_version, hostname>.
- geo: 77 с continent/country/region/city, 37 дополнительно с sub_continent/metro.
- event_bundle_sequence_id INT64 и event_server_timestamp_offset INT64 — по 94
  таблицы (отсутствуют в 20); event_value_in_usd FLOAT64 — 99 (нет в 15);
  event_dimensions STRUCT<hostname STRING> — 37 (нет в 77). Все nullable YES.
- Nullable-различий в полученных комбинациях нет: event_params и user_properties
  NO во всех 114, остальные присутствующие столбцы YES.
- Это доказывает различия наличия/типов, но агрегированный запрос не определяет
  даты переходов и направление изменений. Нельзя называть их добавлением по дате
  без отдельной проверки. Порядок столбцов не проверялся.
- Верхнеуровневый data_type включает структуру вложенных полей; отдельные ключи
  event_params здесь не перечисляются и их стабильность не проверялась.

Ежедневное качество и сверка:
- 114 уникальных суффиксов без пропусков, 20180612—20181003.
- Ровно 50000 событий в КАЖДОЙ таблице; сумма 5700000.
- Суммы null_user_id_count, blank_user_id_count,
  null_or_blank_event_name_count, null_event_timestamp_count,
  invalid_event_date_count, event_date_suffix_mismatch_count — все 0.
- COUNT(DISTINCT user_pseudo_id) исключает NULL, но включает непустые и пустые
  строки; отдельная проверка blank_user_id_count здесь показала 0.
- invalid_event_date_count учитывает NULL, невозможную дату и нарушение ровно
  восьмизначного YYYYMMDD через SAFE.PARSE_DATE плюс регулярное выражение.
- IS DISTINCT FROM сравнивает дату с суффиксом с учётом NULL; проверки даты и
  несовпадения могут пересекаться, их нельзя автоматически складывать.
- Локально CSV сопоставлены с 01_table_inventory.csv и 04_dataset_overview.csv:
  набор суффиксов, число дней, границы, сумма событий и NULL ID совпали.
- Сумма дневных unique_non_null_users = 59037 — это user-days, не уникальные
  пользователи за период; 15175 за весь период нельзя восстановить из этих сумм.

Важная аномалия объёма: ряд абсолютно плоский — min=max=mean=median=50000,
все дневные изменения 0, MAD=0. Стандартизированную MAD-оценку при MAD=0
не применяли. Обычных всплесков/провалов нет, но неизменный круглый объём
на всех датах — существенный сигнал возможного ограничения/семплирования
публикуемого набора. Это гипотеза, механизм не проверялся. Ничего не удалять.
Нельзя считать 5.7 млн полным потоком приложения или интерпретировать плоский
ряд как стабильную активность. Возможны смещения DAU, удержания, воронок и долей
событий при неизвестном отборе. Происхождение и полноту требуется выяснить
в отдельно согласованном этапе; внешние источники сейчас не исследовались.

Нулевые счётчики не доказывают отсутствие дублей, корректность timestamp,
стабильность идентичности, полноту сессий или корректность вложенных значений:
эти проверки не выполнялись. Индивидуальные идентификаторы не выгружались.
Phase 1, инфраструктура, зависимости, облачные настройки и биллинг не менялись.
Дополнительных SQL, commit и push не было.


## Phase 2.2 — Data Quality, часть 2: выполнено 2026-12-06

Официальное описание Google прочитано: это демонстрационная обфусцированная
выборка, а не подтверждённо полный поток. Google предупреждает об ограниченной
внутренней согласованности и placeholder-значениях. Это не объясняет механизм
ровно 50000 событий в день. Не утверждать случайность или репрезентативность.

Созданы три SQL в sql/phase2/ и три одноимённых CSV в data/processed/phase2/:
10_timestamp_quality, 11_duplicate_candidates, 12_cohort_eligibility.
Разрешены только эти запросы. Сначала выполнены все три Dry Run, затем ровно три
реальных задания через неизменённый модуль с allow_execution=True и 1 GiB.
Модуль повторно выполнил Dry Run каждого непосредственно перед выполнением.
Выгружены только агрегаты, без user_pseudo_id и других индивидуальных записей.

| Запрос | Оценка, байт | Фактически обработано, байт | total_bytes_billed |
|---|---:|---:|---:|
| 10_timestamp_quality | 148200000 | 148200000 | 148897792 |
| 11_duplicate_candidates | 389489198 | 389489198 | 390070272 |
| 12_cohort_eligibility | 435089198 | 435089198 | 435159040 |

Оценки GiB: 0.138022006, 0.362740083, 0.405208392. Все ниже 1 GiB.
Job IDs в порядке 10/11/12:
REDACTED_EXECUTION_ID;
REDACTED_EXECUTION_ID;
REDACTED_EXECUTION_ID.
Статусы execution_succeeded; журнал вне репозитория по прежнему пути.
Каждый CSV содержит одну агрегированную строку, распределения — JSON в полях.

Определения:
- SAFE.TIMESTAMP_MICROS преобразует микросекунды и возвращает NULL при выходе
  за диапазон TIMESTAMP. Неположительные значения считаются непригодными для
  текущей проверки, хотя некоторые представимы как даты до/на Unix epoch.
- В 10 event_timestamp NULL, неположительные и вне диапазона считаются отдельно.
  invalid_first_touch_count: ненулевое значение <=0 либо вне диапазона;
  NULL first-touch считается отдельно. Сравнения времени — только валидных пар.
- В 12 валидное время положительно и безопасно преобразуемо. Исключаются NULL
  и пустые/пробельные user_pseudo_id (по предыдущему этапу таких записей 0).
- Первый first_open выбирается по минимальному валидному event_timestamp;
  сохраняется его event_date. Первое наблюдаемое событие — MIN(event_ts).
- Период first-touch классифицируется по UTC-дате относительно 2018-06-12 и
  2018-10-03 включительно. Это диагностические UTC-границы, не локальные когорты.
- Две разницы: UTC-дата first_open минус UTC-дата earliest first-touch;
  event_date выбранного first_open минус UTC-дата earliest first-touch.
  Второе сравнение смешивает потенциально локальную и UTC-даты и не является
  само по себе проверкой ошибки. Точный timezone не установлен.

Результаты 10 (5700000 событий):
- min raw event_timestamp 1528786810908005;
  max raw 1538636483482000 микросекунд.
- UTC: 2018-06-12 07:00:10.908005 — 2018-10-04 07:01:23.482000.
- NULL, неположительных и вне диапазона event_timestamp: по 0.
- NULL и некорректных first-touch: по 0.
- First-touch позже event_timestamp: 34128 событий (0.598737%).
  Это нарушение порядка абсолютных времён, не объясняемое переводом UTC-даты,
  но причина (обфускация/инструментирование/иная) не доказана.
- UTC-дата event_timestamp минус event_date: 0 дней — 3764482;
  +1 день — 1935518. Это совместимо с различием timezone, но не определяет его.
  Наличие UTC-даты 2018-10-04 не доказывает выход за локальное окно наблюдения.

Результаты 11:
- 207 повторяющихся групп комбинации event_date/user_pseudo_id/event_timestamp/event_name;
- 414 строк в них, 207 избыточных относительно одной строки на группу;
- максимальный размер группы 2; всего 5700000 строк.
Потенциальные дубликаты: другие поля/параметры могут различаться. Не удалять.

Результаты 12:
- Всего 15175 идентификаторов; с first_open 4319, с несколькими first_open 3;
  без first_open 10856.
- Без валидного first-touch 0; с несколькими различными валидными first-touch 0.
- Самый ранний first-touch по UTC-дате: до окна 9086, внутри 6078, после 11.
- Активность раньше первого наблюдаемого first_open у 3598; у 3585 обе даты
  в одном UTC-дне, у 13 в разных. Сравнение timestamp не устраняется timezone;
  отсутствие полного потока и обфускация ограничивают интерпретацию.
- Разница UTC-дат first_open и first-touch: 0 дней 4306; -1 день 1;
  положительные разницы 84,139,204,232,326,348,357,381,487,488,641,796 — по 1.
- Разница event_date first_open и UTC first-touch: 0 дней 2974; -1 день 1333;
  положительные 83,139,203,231,326,348,357,380,487,488,641,796 — по 1.
- В обоих распределениях отдельная категория no_first_open: 10856.
  Многомесячные расхождения не объясняются обычным сдвигом timezone.

Локально сверены суммы распределений с 5.7 млн и 15175, разбиение first_open,
арифметика повторяющихся групп. Retention не рассчитывался, окончательные когорты
не выбраны. first_open и first-touch не использовать как взаимозаменяемые
когортные якоря без дальнейшей проверки и явного определения временной зоны.
Phase 1, инфраструктура, зависимости, настройки и биллинг не менялись.
Дополнительных SQL, commit и push не выполнялось.


## Phase 2.2 — Data Quality, часть 3: Event Parameter Quality (2026-12-06)

Созданы sql/phase2/13_event_parameter_coverage.sql,
sql/phase2/14_numeric_parameter_quality.sql и одноимённые CSV в data/processed/phase2/.
Восстановление контекста: прочитан только этот файл. Сначала Dry Run обоих,
потом ровно два разрешённых реальных задания через неизменённый модуль;
обязательный повторный Dry Run перед каждым заданием, лимит 1 GiB не менялся.
Выгружены только агрегаты, без идентификаторов и необработанных значений.

| Запрос | Оценка, байт | Фактически обработано, байт | total_bytes_billed |
|---|---:|---:|---:|
| 13_event_parameter_coverage | 891401168 | 891401168 | 892338176 |
| 14_numeric_parameter_quality | 711004378 | 711004378 | 711983104 |

13: 850.106399536 MiB = 0.830182031 GiB.
14: 678.066614151 MiB = 0.662174428 GiB.
Job IDs: REDACTED_EXECUTION_ID (13),
REDACTED_EXECUTION_ID (14); execution_succeeded.
Журнал по прежнему пути вне репозитория. total_bytes_billed — объём, не деньги.

Методика 13:
- Коррелированный ARRAY-подзапрос группирует ключи отдельно внутри каждой
  исходной строки. Никакого предположения об уникальности user/timestamp/name.
- COUNT(*) OVER (PARTITION BY event_name) считает знаменатель ДО UNNEST.
  После разворачивания берётся MAX этого неизменного знаменателя.
- В одном исходном событии каждый ключ представлен одной сводной STRUCT;
  её parameter_records > 1 фиксирует повтор ключа в массиве этой строки.
- LEFT JOIN сохраняет пустые массивы; GROUPING SETS добавляет event_summary
  по каждому типу события. GROUPING отличает сводную строку от NULL-ключа.
  Строки parameter содержат требуемые метрики; event_summary — отдельную
  проверку пустых массивов. event_coverage — доля 0..1, не процент.

Результат 13: 242 строки = 37 event_summary + 205 пар event_name/key,
52 разных ключа, 26089449 записей параметров. Знаменатели суммируются до 5700000
только по event_summary, НЕ по всем строкам параметров.
- Пустых event_params: 0 у каждого из 37 event_name.
- Полностью NULL value: 0; одновременно заполненных нескольких типов: 0.
- Исходных событий с повторным ключом: 0 для каждой пары; ненулевых FLOAT: 0.
- Эти проверки не доказывают смысловую корректность или отсутствие placeholder.

Ключевые покрытия и типы:
- session_id, ga_session_id, session_number, ga_session_number отсутствуют;
  среди 52 имён ключей нет session. firebase_screen_id не считать session ID.
  Никакой другой проверенный идентификатор сессии из инвентаря не установлен.
- user_engagement.engagement_time_msec: 1358951 / 1358958 = 99.999485%, INT64;
  отсутствует у 7 событий. На других событиях ключ не обнаружен.
- level_start.level: 74417/74417, 8750 INT64 + 65667 DOUBLE;
  level_name: 65667/74417 = 88.241934% STRING.
- level_complete.level: 32714/33986 = 96.257282%; level_name:
  32709/33986 = 96.242570%. level_complete.value: 32714/33986, DOUBLE.
- board: STRING, покрытие 100% на всех шести quickplay-событиях
  start/end/complete/fail/reset/retry, а также challenge_a_friend/challenge_accepted.
  Не доказано, что board — уникальный ID уровня; level_id отсутствует.
- post_score.level и score: 242051/242051, каждый 23944 INT64 + 218107 DOUBLE;
  time: 144753/242051 = 59.802686%, 2207 INT64 + 142546 DOUBLE.
- in_app_purchase: 27 событий. currency/product_id/product_name STRING,
  price/quantity/value INT64 — у всех 27 (100%). firebase_conversion/validated:
  по 16/27 (59.259259%). firebase_screen_class/firebase_screen_id: 1/27.
  transaction_id не обнаружен. Значения валют, единицы price/value и смысл
  validated не проверены, подтверждение реальных транзакций отсутствует.
- Типы INT64 и DOUBLE смешиваются между записями для firebase_screen_id,
  level, score, time, value. Конфликтов внутри одной записи параметра нет.
- value разделён по event_name: например ad_reward/spend_virtual_currency/
  in_app_purchase — INT64, completed_5_levels/level_complete/use_extra_steps —
  DOUBLE, level_up — смесь. Единую метрику value не определять.

Методика 14: каждый заполненный INT64/FLOAT/DOUBLE становится отдельным
числовым наблюдением с storage_type; COALESCE не выбирает произвольно один слот.
При конфликте типовых слотов каждый попал бы в свою группу. Вывод детализирован
по event_name/key/storage_type, не объединяет value разных событий.
INT64 явно приведён к FLOAT64 для общей числовой структуры; это потенциально
теряет точность за пределами 2^53, но наблюдаемые диапазоны исследованных
INT64 здесь существенно ниже этой границы. Тип хранения сохранён в CSV.
NaN/Infinity считаются отдельно; min/max, знаки, дробность и квантили относятся
к конечным числам. APPROX_QUANTILES — приближённые оценки, не точные перцентили.

Результат 14: 31 строка типов хранения, 21 пара event_name/key.
Отрицательных, дробных, NaN и Infinity во всех группах 0. Все DOUBLE-значения
исследованных ключей целочисленны по значению в этой выборке.
Основные диагностические находки:
- post_score.time: ВСЕ 144753 значения равны 0, независимо от типа хранения.
  Не использовать как длительность; 40.197314% событий вообще без этого ключа.
- user_engagement.engagement_time_msec: 7 нулей; min 0, max 5243585;
  approx median 3609, p95 110509, p99 211061. Единицы/правила метрики не валидированы;
  это диагностика распределения параметра, не session metric.
- post_score.level: 206387 нулей из 242051; допустимость 0 не установлена.
  level_end.level и level_fail.level: по 143 нуля; level_retry.level max 31,
  тогда как level_start.level max 30. Не удалять и не переименовывать автоматически.
- post_score.score: 61757 нулей из 242051, диапазон 0..21.
- in_app_purchase.value: диапазон 990000..120000000, approx median 990000,
  p95 32000000, p99 120000000. Не переводить в деньги без проверки масштаба/валют.

Полная числовая сводка (приближённые перцентили):

| event_name | key | storage | n | zero | min | max | median | p95 | p99 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| ad_reward | value | INT64 | 1912 | 0 | 1.0 | 5.0 | 5.0 | 5.0 | 5.0 |
| completed_5_levels | level | DOUBLE | 1867 | 0 | 5.0 | 5.0 | 5.0 | 5.0 | 5.0 |
| completed_5_levels | value | DOUBLE | 1867 | 0 | 17.0 | 33.0 | 21.0 | 24.0 | 26.0 |
| in_app_purchase | value | INT64 | 27 | 0 | 990000.0 | 120000000.0 | 990000.0 | 32000000.0 | 120000000.0 |
| level_complete | level | DOUBLE | 32714 | 0 | 1.0 | 30.0 | 8.0 | 25.0 | 29.0 |
| level_complete | value | DOUBLE | 32714 | 0 | 1.0 | 48.0 | 21.0 | 34.0 | 38.0 |
| level_complete_quickplay | value | INT64 | 191088 | 0 | 13.0 | 49.0 | 21.0 | 32.0 | 36.0 |
| level_end | level | DOUBLE | 48071 | 142 | 0.0 | 30.0 | 9.0 | 28.0 | 30.0 |
| level_end | level | INT64 | 6511 | 1 | 0.0 | 30.0 | 8.0 | 29.0 | 30.0 |
| level_fail | level | DOUBLE | 15364 | 142 | 0.0 | 30.0 | 18.0 | 29.0 | 30.0 |
| level_fail | level | INT64 | 1989 | 1 | 0.0 | 30.0 | 17.0 | 29.0 | 30.0 |
| level_reset | level | DOUBLE | 7476 | 0 | 1.0 | 30.0 | 7.0 | 29.0 | 30.0 |
| level_reset | level | INT64 | 1059 | 0 | 1.0 | 30.0 | 6.0 | 27.0 | 30.0 |
| level_retry | level | DOUBLE | 40339 | 0 | 1.0 | 31.0 | 10.0 | 29.0 | 30.0 |
| level_retry | level | INT64 | 3006 | 0 | 1.0 | 31.0 | 9.0 | 29.0 | 30.0 |
| level_start | level | DOUBLE | 65667 | 0 | 1.0 | 30.0 | 9.0 | 29.0 | 30.0 |
| level_start | level | INT64 | 8750 | 0 | 1.0 | 30.0 | 7.0 | 29.0 | 30.0 |
| level_up | level | DOUBLE | 32709 | 0 | 1.0 | 30.0 | 8.0 | 25.0 | 29.0 |
| level_up | level | INT64 | 2957 | 0 | 1.0 | 30.0 | 5.0 | 24.0 | 29.0 |
| level_up | value | DOUBLE | 32709 | 0 | 1.0 | 48.0 | 21.0 | 34.0 | 38.0 |
| level_up | value | INT64 | 2957 | 0 | 1.0 | 44.0 | 20.0 | 33.0 | 36.0 |
| no_more_extra_steps | value | INT64 | 2792 | 1995 | 0.0 | 30.0 | 0.0 | 27.0 | 30.0 |
| post_score | level | DOUBLE | 218107 | 185400 | 0.0 | 30.0 | 0.0 | 13.0 | 25.0 |
| post_score | level | INT64 | 23944 | 20987 | 0.0 | 30.0 | 0.0 | 7.0 | 22.0 |
| post_score | score | DOUBLE | 218107 | 55585 | 0.0 | 21.0 | 2.0 | 8.0 | 21.0 |
| post_score | score | INT64 | 23944 | 6172 | 0.0 | 21.0 | 2.0 | 7.0 | 21.0 |
| post_score | time | DOUBLE | 142546 | 142546 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| post_score | time | INT64 | 2207 | 2207 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| spend_virtual_currency | value | INT64 | 9363 | 0 | 1.0 | 20.0 | 1.0 | 5.0 | 10.0 |
| use_extra_steps | value | DOUBLE | 8945 | 0 | 1.0 | 20.0 | 1.0 | 5.0 | 10.0 |
| user_engagement | engagement_time_msec | INT64 | 1358951 | 7 | 0.0 | 5243585.0 | 3609.0 | 110509.0 | 211061.0 |

Локальные проверки: уникальные пары, знаменатели, доли покрытия, согласованность
числовых счётчиков с типовыми счётчиками 13, сумма конечных/NaN/Infinity,
границы и порядок квантилей — прошли. Новых SQL при этих проверках не было.
Интерпретация ограничена демонстрационной обфусцированной выборкой с неизвестным
механизмом отбора, ровно 50000 событиями в день. Качество структуры не доказывает
репрезентативность и полноту. Data Dictionary должен различать факт наличия,
тип, покрытие, диапазон и неподтверждённое смысловое назначение.
Retention, session metrics и revenue metrics не рассчитывались. Аномалии
не удалялись. Phase 1, инфраструктура, зависимости, настройки и биллинг не
менялись; дополнительных SQL, commit и push не выполнялось.


## Phase 2.3 — Data Dictionary and Metric Definitions (2026-12-06)

Documentation-only checkpoint. Read this progress file and retained aggregate CSV
results 01–14. No BigQuery connection, SQL, external requests or new product
metric calculations. Existing SQL/CSV, Phase 1, infrastructure and dependencies
are unchanged; no commit/push.

Created English GitHub documentation:
- notes/phase2_data_dictionary.md: grain, all 20 top-level columns (23 observed
  type/nullability variants), all 52 parameter keys and every one of 205 event/key
  coverage rows; candidate semantics, normalization rules and fitness limitations.
- notes/phase2_event_taxonomy.md: all 37 event types with recorded counts, IDs,
  active days, observed main parameters and provisional categories/use cases.
- notes/phase2_metric_definitions.md: explicit measurement contracts, numerator/
  denominator, grain, inclusion/exclusion, NULL/zero, limits and readiness gates.
- notes/phase2_data_quality_report.md: all 14 audit checks with method/result/risk/
  impact/action and relative links to their SQL and aggregate CSV evidence.

Proposed decisions, not implemented metrics:
- O=any recorded event; E/G are explicit candidate allowlists. Technical-only,
  acquisition/session-start-only and monetization-only records do not qualify for
  baseline Engagement DAU. Screen-view and positive recorded engagement are
  separate sensitivity candidates. E/G semantic approval remains open.
- Reported event_date is the baseline observed calendar label, not claimed UTC;
  timezone and first-touch calendar alignment remain unresolved. WAU/MAU are
  trailing 7/30 complete calendar days. Zero denominators produce NULL.
- Sessions: >30-minute inactivity baseline with >15/>60 sensitivity, same input;
  no midnight reset; tie/boundary/singleton policies explicit. No verified session ID.
- Retention: first_open, first-touch and first-observed-active anchor alternatives;
  exact-day return, mature cohorts only, left/right truncation, cohort-size-aware
  aggregation and common-ID/common-follow-up method comparison. No anchor finalized.
- Complete/start counts are emissions, not proven attempt conversion. Funnel
  conversion remains Blocked pending attempt linkage.
- Monetary ARPU/ARPPU remain Blocked; price/value/currency/quantity, validation and
  transaction identity must be verified. Recorded time is not session duration.
- Status Ready applies only to explicit observed-sample descriptions, never to
  full-app completeness, representativeness or random-sampling assumptions.

Next step requires agreement on calendar, activity allowlists, identity/row lineage,
anchor sensitivity and implementation scope. Additional queries require separate
permission; the 50,000-row daily sample and obfuscation caveats remain mandatory.


## Phase 2.4 — Product Metrics, part 1: Observed Activity (2026-12-06)

Created sql/phase2/15_daily_product_metrics.sql and aggregate export
 data/processed/phase2/15_daily_product_metrics.csv (114 rows, 12 columns).
Read only this progress file and phase2_metric_definitions.md for context.
One authorized real query through the unchanged BigQuery module, after explicit
Dry Run and the module's mandatory repeated preflight; maximum_bytes_billed=1 GiB.
No individual identifiers were exported. No other BigQuery queries were executed.

Scope is the user's explicit Observed Activity contract: ANY recorded event.
This specifically overrides the earlier provisional E-based New Observed Users
proposal for this mart: new_observed_users here means first ANY recorded event
within the entire sample, not install/acquisition or first engagement. The earlier
metric definitions document was not edited; this mart's scope is explicit in SQL
and this checkpoint. Returning means activity observed on an earlier sample date,
not a retention classification. Technical-only records are included in O by design.

SQL design:
- Aggregate raw rows to exact user_pseudo_id × parsed event_date, with event count.
- MIN(activity_date) per ID across the entire sample tags first observed dates.
- GENERATE_DATE_ARRAY provides all 114 calendar dates.
- Calendar-to-user-day range join (current plus previous 29 days), exact
  COUNT(DISTINCT user_pseudo_id), and conditional 7-day DISTINCT; no sums of DAU.
- Flags require 7/30 distinct observed activity dates in the corresponding window;
  earlier audit confirmed every source day exists and contains events. Completeness
  is calendar/record coverage, not proof of complete app activity.
- Incomplete rolling windows and their ratios are NULL; SAFE_DIVIDE handles
  zero denominators. First complete WAU 2018-06-18; MAU 2018-07-11.
- event_count preserves source rows. NULL/blank IDs are excluded from ID counts
  without trimming/merging valid IDs; prior audit found none. Missing daily counts
  are zero-filled against the calendar; a future missing source day must be
  diagnosed separately rather than accepted as genuine zero app activity.

Processing:
- Dry Run estimated_bytes = actual_bytes_processed = 250800000
  (239.181518555 MiB = 0.233575702 GiB).
- total_bytes_billed = 251658240 (volume field, not a monetary amount).
- Query job ID REDACTED_EXECUTION_ID; execution_succeeded.
- Existing query log remains outside the repository.

Local validation: 20 checks passed, no additional BigQuery calls:
- 114 rows.
- Unique dates.
- Complete ordered calendar.
- Sum event_count.
- Sum observed_dau.
- Sum new_observed_users.
- New + returning = DAU.
- First valid wau.
- Leading NULL count wau.
- Window flags and NULLs wau.
- DAU <= wau.
- Ratio bounds and formula wau.
- First valid mau.
- Leading NULL count mau.
- Window flags and NULLs mau.
- DAU <= mau.
- Ratio bounds and formula mau.
- WAU <= MAU.
- DAU and events agree with 09 on every day.
- Events per user formula.

Key reconciliations: 114 unique consecutive dates; event_count sum 5700000;
observed_dau sum 59037; new_observed_users sum 15175. For every day new+returning
= DAU. Every daily DAU and event count equals 09_daily_data_quality.csv.
DAU<=WAU<=MAU wherever defined; ratios within [0,1] and formulas verified.
Exactly 6 leading WAU/ratio NULLs and 29 MAU/ratio NULLs; flags match boundaries.

Observed descriptive results (not population estimates):

| Metric | Complete days | Min | Max | Arithmetic mean |
|---|---:|---:|---:|---:|
| observed_dau | 114 | 346 | 1283 | 517.868421053 |
| observed_wau | 108 | 1490 | 3830 | 2075.407407407 |
| observed_mau | 85 | 4268 | 7041 | 5360.694117647 |

Extrema dates:
- observed_dau: min 2018-07-19; max 2018-06-18.
- observed_wau: min 2018-07-20; max 2018-07-01.
- observed_mau: min 2018-07-31; max 2018-07-11.

Stickiness means (only days with corresponding complete windows):
- DAU/WAU: mean daily ratio 0.254565837807; ratio of means on SAME 108 dates 0.250811978014.
- DAU/MAU: mean daily ratio 0.091666563727; ratio of means on SAME 85 dates 0.089378241185.

Mean daily stickiness = arithmetic mean of DAU_d / MAU_d (equal weight per day).
Ratio of means on identical dates = sum DAU_d / sum MAU_d, equivalent to weighting
those daily ratios by MAU_d. They answer different questions; do not compare
mean DAU over all 114 days to MAU over only 85 days. The same applies to WAU.
Neither denominator sum is the number of period-distinct users.

Last observed date:
- activity_date: 2018-10-03
- event_count: 50000
- observed_dau: 484
- observed_wau: 2200
- observed_mau: 6038
- dau_wau_ratio: 0.22
- dau_mau_ratio: 0.08015899304405433
- new_observed_users: 96
- returning_observed_users: 388
- events_per_observed_user: 103.30578512396694
- is_complete_wau_window: True
- is_complete_mau_window: True

Dynamics: DAU peaks at 1283 on June 18 and reaches 346 on July 19. WAU peaks at
3830 on July 1, reaches 1490 on July 20, and ends at 2200. MAU starts at its
observed maximum 7041 on its first complete date July 11, reaches 4268 on July 31,
then ends at 6038. These are sample audience changes and rolling-window effects,
not established acquisition, retention or causal explanations. New IDs on the first
sample date are left-truncated first observations, not known installs. Every day
has exactly 50000 event rows; do not interpret this as real app-volume stability.
Events-per-observed-user is consequently heavily shaped by the fixed row total.

Power BI input contract: activity_date is Date; event/user counts are Whole Number;
ratios and events_per_observed_user are Decimal Number; completeness flags Boolean.
CSV blank rolling cells mean NULL, not zero. DAU/WAU/MAU and ratios are nonadditive;
do not sum them over dates. event_count and new_observed_users are additive across
this fixed disjoint daily mart; summed DAU is user-days. No Power BI file created.

Limitations remain: obfuscated demonstration sample, unknown selection, no proven
randomness/representativeness/full event capture, user_pseudo_id not a person,
reported calendar timezone unknown, candidate duplicate rows retained.
No Engagement/Gameplay DAU, retention, session or revenue calculations. No charts,
notebooks, changes to prior SQL/CSV, Phase 1, module, dependencies, cloud settings
or billing; no commit/push. Further metric implementation requires new scope.

## Phase 2.4 — Activity Definition Sensitivity (2026-12-07)

Завершено. Созданы:
- notes/phase2_activity_definitions.md — английские определения baseline-v1, обоснование каждого включения/исключения, проверка согласованности, полные таблицы сравнений и русское объяснение SQL.
- sql/phase2/16_activity_definition_comparison.sql — единственный новый SELECT.
- data/processed/phase2/16_activity_definition_comparison.csv — 114 строк × 17 столбцов, только агрегаты.

Контекст: только четыре указанных файла; CSV 15 дополнительно использован для требуемой локальной валидации. Существующий модуль BigQuery использован без изменений, через его публичные функции. G=16 baseline-событий taxonomy; E=G плюс select_content, challenge_a_friend, challenge_accepted. O=любое событие. screen_view/user_engagement и технические/фоновые события исключены из E/G. Семантический статус E/G и их stickiness остаётся Requires Validation; численная реализация не подтверждает event contracts.

Календарь — reported event_date, timezone неизвестен. Сначала user_pseudo_id × activity_date с LOGICAL_OR, затем точные COUNT(DISTINCT) для окон. Полнота отдельно по ранее аудированному непрерывному календарному покрытию источника; не по наличию E/G. Этот статический контракт покрытия требует повторной проверки при изменении источника. Первое полное WAU 2018-06-18; MAU 2018-07-11.

Выполнено ровно одно реальное задание SQL 16 через execute_query(..., allow_execution=True), maximum_bytes_billed=1073741824. Успешный отдельный Dry Run и обязательный повторный preflight внутри модуля:
- estimated_bytes = actual_bytes_processed = 343889198 = 327.958295822 MiB = 0.320271773 GiB.
- actual_bytes_billed = 343932928 = 328 MiB (объём, не денежное списание).
- job ID: REDACTED_EXECUTION_ID; execution_succeeded.
- Первая sandbox-попытка dry run не получила сетевой ответ (DNS); прервана. Успешные обращения выполнены с разрешённым сетевым доступом. Повторного реального выполнения не было.
- Журнал этой сессии PUBLIC_LOCAL_ARTIFACTS/phase24_bigquery_log.jsonl; receipts сохранены в activity definitions. Export через существующую функцию во временный файл, затем копирование агрегатов в разрешённый пользователем путь репозитория.

Локальная валидация: 31 проверка пройдена. 114 уникальных непрерывных упорядоченных дат; Observed DAU совпал с CSV 15 на каждой дате. G≤E≤O для DAU/WAU/MAU (O WAU/MAU взяты из CSV 15). DAU≤WAU≤MAU на полных окнах для всех определений. Формулы, NULL-паттерны, флаги и границы [0,1] верны; отрицательных значений нет; счётчики целые. По 6 ведущих NULL для WAU/его коэффициента, по 29 для MAU/его коэффициента в E/G. Нулевых знаменателей в результате нет; соответствующая ветка обеспечена SAFE_DIVIDE и не эмпирически испытана на нулевых данных.

Все следующие средние рассчитаны на ОДИНАКОВЫХ 85 датах 2018-07-11–2018-10-03:

| Definition | Mean DAU | Mean WAU | Mean MAU | Mean daily DAU/WAU | Mean daily DAU/MAU |
|---|---:|---:|---:|---:|---:|
| Observed | 479.129412 | 1874.847059 | 5360.694118 | 0.258062698 | 0.091666564 |
| Engagement | 425.470588 | 1610.917647 | 4366.094118 | 0.267405820 | 0.099127932 |
| Gameplay | 422.482353 | 1595.294118 | 4320.235294 | 0.268152961 | 0.099541650 |

Разницы средних E−O: DAU −53.658824 (−11.199234%), WAU −263.929412 (−14.077384%), MAU −994.6 (−18.553567%); stickiness DAU/WAU +0.934312 п.п. (+3.620485% относительно O), DAU/MAU +0.746137 п.п. (+8.139684%). G−E: DAU −2.988235 (−0.702337%), WAU −15.623529 (−0.969853%), MAU −45.858824 (−1.050340%). Все три попарных сравнения для пяти показателей, включая абсолютные и относительные разницы, сохранены в activity definitions. Stickiness — среднее дневных отношений, не отношение средних.

Последняя дата 2018-10-03 (оба флага TRUE):

| Definition | DAU | WAU | MAU | DAU/WAU | DAU/MAU |
|---|---:|---:|---:|---:|---:|
| Observed | 484 | 2200 | 6038 | 0.22 | 0.080158993 |
| Engagement | 407 | 1848 | 5172 | 0.220238095 | 0.078692962 |
| Gameplay | 402 | 1831 | 5116 | 0.219552157 | 0.078577013 |

Доли последнего дня: E/O 84.090909%, G/O 83.057851%, G/E 98.771499%. Более узкая аудитория не гарантирует более низкий stickiness: числитель и знаменатель сокращаются неодинаково. По средним E/G stickiness выше O, на последнюю дату DAU/MAU ниже O. Это чувствительность определения и даты, не причинное улучшение продукта.

Согласованность: allowlists точно соответствуют исходным кандидатам. Новые E/G варианты stickiness явно названы и сохраняют Requires Validation. На этапе анализа обнаружен конфликт New Observed Users: прежний metric_definitions использовал первое E, SQL/CSV 15 — первое ANY O (ранее явно разрешено). При закрытии Phase 2.4 ниже конфликт устранён в документации в пользу первого ANY O; первое E выделено в потенциальную отдельную метрику New Engaged Users. Новые пользователи не пересчитывались. Также зафиксировано потенциальное расхождение Events per Active User: документ требует valid-ID numerator, SQL 15 считает все события; ранее invalid IDs=0, известной численной ошибки здесь нет. Предыдущий документ и SQL/CSV не менялись.

Ограничения: обфусцированная демонстрационная выборка, ровно 50000 строк/день, неизвестный отбор; нет доказанной репрезентативности/полноты. ID не равен человеку. Покрытый календарь не означает полноту событий. O\E означает отсутствие сохранённого qualifying-события, а не доказанное отсутствие реального взаимодействия.

Дополнительных SQL, выгрузок ID, retention, session metrics и revenue нет. Графики, notebooks, Power BI не создавались. Phase 1, инфраструктура, зависимости, биллинг и облачные настройки не менялись; commit/push не выполнялись. Работа остановлена после выполнения этого этапа.


## Phase 2.4 — закрытие документации (2026-12-07)

**Статус: Phase 2.4 завершена.** Прочитаны metric_definitions, activity_definitions, progress и SQL 15. Противоречие New Observed Users устранено явно:
- **New Observed Users** — eligible ID, впервые наблюдаемые по любому зарегистрированному событию O во всей доступной выборке. Определение согласовано с неизменёнными SQL/CSV 15; технические/фоновые события включены.
- **New Engaged Users** — потенциальная отдельная метрика по первому Engagement-событию E во всей доступной выборке; не рассчитана, Requires Validation.
- **New Gameplay Users** — потенциальная отдельная метрика по первому Gameplay-событию G во всей доступной выборке; не рассчитана, Requires Validation.
- Ни одна из трёх метрик не эквивалентна новым установкам. Первые даты O/E/G могут различаться; отсутствие qualifying E/G означает отсутствие соответствующего наблюдаемого anchor. Левая граница выборки и неизвестный отбор ограничивают интерпретацию.

Существующие определения, allowlists и статусы Engagement/Gameplay **Requires Validation** сохранены. Строгий Engagement allowlist не охватывает все потенциальные взаимодействия с приложением, в том числе взаимодействия, представленные только исключёнными событиями; отсутствие E не доказывает отсутствие взаимодействия.

Обновлены только notes/phase2_metric_definitions.md, notes/phase2_activity_definitions.md и этот progress. Исторические записи о первоначальном расхождении сохранены как история, текущий контракт согласован. SQL и CSV не изменялись, новые метрики не рассчитывались, обращений к BigQuery не было. Phase 1, инфраструктура и зависимости не менялись. Commit/push не выполнялись. Работа остановлена.


## Phase 2.5 — Engagement & Sessionization, шаг 1: Event Gap Analysis (2026-12-07)

**Шаг 1 завершён. Окончательный порог сессии не выбран; сессии не рассчитывались.**

Для контекста прочитаны только progress, activity_definitions, metric_definitions и SQL 16. Созданы sql/phase2/17_event_gap_analysis.sql и data/processed/phase2/17_event_gap_analysis.csv (3 агрегированные строки × 19 столбцов). Использован существующий src/floodit_bigquery.py без изменения: create_client, dry_run, execute_query(allow_execution=True), export_results. Экспорт агрегатов во временный CSV существующей функцией, затем копирование в разрешённый путь репозитория; ID не экспортировались.

### Контракт и SQL

Период исходных таблиц 2018-06-12–2018-10-03 включительно. Observed включает любое событие; Gameplay=16 и Engagement=19 событий скопированы из SQL 16 без изменения состава и порядка. Существующий семантический статус E/G Requires Validation сохранён; строгий E allowlist не охватывает все потенциальные взаимодействия.

Общая eligibility: непустой ненулевой user_pseudo_id; положительный event_timestamp, безопасно представимый как TIMESTAMP. Предыдущий аудит установил отсутствие invalid ID/timestamp; равенство Observed 5700000 событий и 15175 ID подтверждено здесь. Никакого дополнительного отсечения по UTC-дате: окно выбрано по таблицам, поскольку reported calendar не установлен как UTC. Все события остаются на исходном уровне, duplicate candidates и timestamp ties не удаляются.

Для каждого определения события отфильтрованы ДО LAG. Последовательность одного user_pseudo_id проходит через весь период и не делится по датам. Gap = event_timestamp − предыдущий event_timestamp в целых микросекундах. Первое событие каждого ID в каждом определении имеет NULL gap. valid_gaps = число неотрицательных ненулевых по NULL-признаку интервалов, включая нулевые значения. Первые события не входят в распределения и знаменатели долей. Отрицательные интервалы считаются отдельно.

При равных timestamp произвольный порядок peers не влияет на распределение gap: один переход от предшествующего времени, остальные нули. Нулевой gap не доказывает duplicate. negative_gaps=0 ожидается по конструкции сортировки и не доказывает корректность исходного порядка сбора/доставки событий.

Пороги строго `>` 900000000, 1800000000 и 3600000000 микросекунд; ровно 15/30/60 минут не считаются превышением. Перевод в секунды только для отчётных числовых значений, без округления порогов. Квантили **приближённые**, `APPROX_QUANTILES(..., 100)` по valid gaps с сохранением повторов и нулей; индексы 50/90/95/99. Среднее и максимум вычислены по всем valid gaps, не приближёнными квантилями. Распределения взвешены по интервалам, не равным весом по ID.

### Выполнение и объёмы

Первый dry run выявил синтаксическую ошибку переноса allowlist; исправлена до реального выполнения. Затем успешный отдельный dry run и обязательный повторный preflight существующего модуля. Выполнено ровно одно реальное задание только SQL 17 с maximum_bytes_billed=1073741824 (1 GiB).

- estimated_bytes = actual_bytes_processed = **332489198** байт = 317.086408615 MiB = **0.309654696 GiB**.
- actual_bytes_billed = **333447168** байт = 318 MiB; это объём, не подтверждение денежного списания.
- job ID: **REDACTED_EXECUTION_ID**; execution_succeeded.
- Журнал: PUBLIC_LOCAL_ARTIFACTS/phase25_gap_bigquery_log.jsonl. Никаких дополнительных BigQuery SQL или повторных реальных выполнений.

### Полный агрегированный результат

Квантили ниже приближённые; все длительности в секундах. Доли — в диапазоне 0..1, знаменатель во всех трёх случаях = valid_gaps соответствующего определения.

| Поле | Observed | Engagement | Gameplay |
|---|---:|---:|---:|
| total_events | 5700000 | 1979914 | 1874246 |
| unique_users | 15175 | 12318 | 12184 |
| first_events | 15175 | 12318 | 12184 |
| valid_gaps | 5684825 | 1967596 | 1862062 |
| zero_gaps | 290 | 154 | 152 |
| negative_gaps | 0 | 0 | 0 |
| mean_gap_seconds | 4422.181877014446 | 10009.035849635207 | 10519.039947988678 |
| median_gap_seconds | 3.987981 | 11.001002 | 11.191994 |
| p90_gap_seconds | 18.515004 | 57.659019 | 60.635998 |
| p95_gap_seconds | 30.15199 | 129.936002 | 151.600012 |
| p99_gap_seconds | 11466.075 | 117255.516969 | 139465.393965 |
| max_gap_seconds | 9241132.164995 | 9374394.887994 | 9374398.890995 |
| gaps_over_15_min | 80705 | 67502 | 67307 |
| gaps_over_30_min | 74956 | 63285 | 63082 |
| gaps_over_60_min | 68366 | 58629 | 58436 |
| share_gaps_over_15_min | 0.014196567176650117 | 0.034306839412155746 | 0.03614648706648865 |
| share_gaps_over_30_min | 0.013185278350696812 | 0.03216361488842222 | 0.033877497097303956 |
| share_gaps_over_60_min | 0.012026051813380359 | 0.029797275456953563 | 0.031382413689769725 |

### Локальная валидация

**36 проверок пройдены**, без дополнительных BigQuery-запросов:

- PASS: Exactly three rows, one per definition
- PASS: Observed total_events = 5700000
- PASS: Observed unique_users = 15175
- PASS: Observed: first_events = unique_users
- PASS: Observed: valid_gaps = total_events - first_events
- PASS: Observed: negative_gaps = 0
- PASS: Observed: zero_gaps <= valid_gaps
- PASS: Observed: ordered quantiles <= max
- PASS: Observed: 60 <= 30 <= 15 minute exceedances <= valid_gaps
- PASS: Observed: share >15 min uses valid_gaps
- PASS: Observed: share >30 min uses valid_gaps
- PASS: Observed: share >60 min uses valid_gaps
- PASS: Observed: mean in [0,max]
- PASS: Engagement: first_events = unique_users
- PASS: Engagement: valid_gaps = total_events - first_events
- PASS: Engagement: negative_gaps = 0
- PASS: Engagement: zero_gaps <= valid_gaps
- PASS: Engagement: ordered quantiles <= max
- PASS: Engagement: 60 <= 30 <= 15 minute exceedances <= valid_gaps
- PASS: Engagement: share >15 min uses valid_gaps
- PASS: Engagement: share >30 min uses valid_gaps
- PASS: Engagement: share >60 min uses valid_gaps
- PASS: Engagement: mean in [0,max]
- PASS: Gameplay: first_events = unique_users
- PASS: Gameplay: valid_gaps = total_events - first_events
- PASS: Gameplay: negative_gaps = 0
- PASS: Gameplay: zero_gaps <= valid_gaps
- PASS: Gameplay: ordered quantiles <= max
- PASS: Gameplay: 60 <= 30 <= 15 minute exceedances <= valid_gaps
- PASS: Gameplay: share >15 min uses valid_gaps
- PASS: Gameplay: share >30 min uses valid_gaps
- PASS: Gameplay: share >60 min uses valid_gaps
- PASS: Gameplay: mean in [0,max]
- PASS: Gameplay <= Engagement <= Observed: total_events
- PASS: Gameplay <= Engagement <= Observed: unique_users
- PASS: E/G allowlists exactly match SQL16 order and membership

Проверка монотонности длинных интервалов между разными определениями не выполнялась и не предполагается. Проверена только вложенность пороговых превышений внутри каждого определения. Счётчики и знаменатели сверены арифметически по агрегатам; перцентили не пересчитывались точно, их порядок и границы проверены локально. NULL первого события обеспечен LAG без default и сверкой first_events=unique_users.

### Выводы и применимость 15/30/60 минут

Observed: медиана 3.987981 с, P95 30.151990 с; Engagement: 11.001002 и 129.936002 с; Gameplay: 11.191994 и 151.600012 с. Средние 4422.18 / 10009.04 / 10519.04 с значительно выше медиан из-за длинного правого хвоста; максимум примерно 107–108 дней показывает, что распределение объединяет короткие интервалы и длительное отсутствие наблюдений. P99 составляет 11466.075 / 117255.516969 / 139465.393965 с; высокая точность напечатанных цифр не означает точности приближённого перцентиля.

Доли >15 минут: 1.419657% / 3.430684% / 3.614649%; >30 минут: 1.318528% / 3.216361% / 3.387750%; >60 минут: 1.202605% / 2.979728% / 3.138241% (порядок O/E/G). Все три порога выше P95 и ниже P99 для каждого определения. Это совместимо с использованием их как кандидатов анализа чувствительности, но не устанавливает естественную границу сессии: четыре перцентиля не доказывают провал плотности около выбранного порога.

Фильтрация E/G удаляет промежуточные наблюдения до построения последовательности: новый интервал между оставшимися событиями может объединять несколько прежних, в том числе пересекать календарные дни. Одновременно исчезают крайние события, ID без qualifying events и меняется число интервалов/их вес. Поэтому распределение и число превышений не обязаны быть монотонными между определениями. Здесь E/G имеют более длинные медианы и более высокие доли длинных интервалов, хотя абсолютное число превышений ниже O. Нельзя перенести этот эмпирический порядок на любые allowlists или будущую выборку.

15 минут — более чувствительный кандидат границы, может разделять паузы внутри реального взаимодействия; 60 минут — менее чувствительный, может объединять разные визиты; 30 минут — промежуточный кандидат. Технические/автоматические O-события могут заполнять паузы без реального взаимодействия; строгий E/G может разрывать реально непрерывное взаимодействие, если qualifying events отсутствуют. Все три порога следует рассматривать как будущие варианты чувствительности при отдельно разрешённой реконструкции, без утверждения окончательного порога сейчас. Никаких session counts, durations или иных session metrics здесь нет.

Ограничения: обфусцированная демонстрационная выборка, ровно 50000 строк/день, неизвестный механизм отбора. Отсутствующие события способны искусственно удлинять интервалы; фоновые события способны сокращать их. Отбор и обфускация ограничивают интерпретацию порядка и длительности; нет доказанной полноты/случайности/репрезентативности. user_pseudo_id не равен человеку. Первый gap неизвестен, а после последнего события gap не наблюдается: границы выборки цензурируют последовательности. Изменение состава ID между O/E/G не является сравнением фиксированной популяции. Эти результаты описывают сохранённые события, а не истинные паузы приложения.

### Объяснение SQL-конструкций

- `WITH` задаёт этапы одного SELECT. Постоянный `_TABLE_SUFFIX BETWEEN` ограничивает таблицы периода и стоимость чтения; читаются только ID, имя события и timestamp.
- `event_name IN (...)` создаёт признаки принадлежности неизменённым allowlists. `WHERE is_engagement`/`WHERE is_gameplay` логически применяется до оконной функции в соответствующем SELECT.
- `SAFE.TIMESTAMP_MICROS` проверяет представимость timestamp, не меняя единицы вычисления gap. `TRIM` служит только проверкой пустого ID, а не преобразованием идентичности.
- `LAG(event_timestamp) OVER (PARTITION BY user_pseudo_id ORDER BY event_timestamp)` возвращает предыдущее время в уже отфильтрованном наборе. Нет PARTITION BY по дню; для первого события без default возвращается NULL.
- `UNION ALL` объединяет три набора gap без удаления повторов. `COUNT(*)` считает события, `COUNT(DISTINCT user_pseudo_id)` — точное число ID, `COUNTIF` — интервалы с указанным условием.
- `AVG(IF(...))`, `MAX(IF(...))` и `APPROX_QUANTILES(IF(...),100)` игнорируют NULL первых событий и исключают отрицательные gap, сохраняя нули. `SAFE_OFFSET` извлекает нужные элементы массива квантилей; деление на 1000000.0 переводит микросекунды в секунды.
- `SAFE_DIVIDE(count, valid_gaps)` использует число валидных интервалов, а не число событий или ID; при нулевом знаменателе вернул бы NULL.
- Финальный SELECT содержит только три строки агрегатов, без индивидуальных ID. Отрицательные интервалы и превышения порогов вычисляются до перевода единиц и округления.

Предыдущие SQL/CSV, Phase 1, инфраструктура, зависимости, биллинг и облачные настройки не изменялись. Сессии, retention, revenue и другие новые метрики не рассчитывались. Графики, notebooks и Power BI не создавались. Commit/push не выполнялись. Работа остановлена после шага 1; Phase 2.5 в целом не объявлена завершённой.


## Phase 2 — накопительный аналитический отчёт (2026-12-07)

Создан reports/phase2_product_analytics_report.md на профессиональном английском для Hiring Manager, Lead Data Analyst и Product Analytics Manager. Самостоятельный отчёт объединяет подтверждённые результаты SQL/CSV 01–17 и методологию notes/phase2_*.md, без перечитывания Phase 1. Срез доказательств: завершённая Phase 2.4 и Phase 2.5, шаг 1 Event Gap Analysis; Phase 2.5 в целом остаётся In Progress.

В отчёте 14 запрошенных разделов и 21 существенный аналитический вывод F01–F21. Каждый вывод имеет Finding, Quantitative Evidence, Interpretation, Analytical or Business Implication, Limitations и Source с относительными ссылками. Охвачены календарь/инвентарь, постоянные 50000 строк/день и неизвестный отбор, schema drift, timestamp anomalies, duplicate candidates, аудит event parameters, определения O/E/G и New Observed Users, DAU/WAU/MAU и stickiness, чувствительность к allowlists, recorded engagement-time diagnostics, event gaps и пороги 15/30/60 минут, ограничения когорт/retention, attempt funnel и монетизации. Рекомендации направлены на измерительные контракты и проверку источника; бизнес-эффекты и причинные объяснения не выдумывались.

Сессии и retention — In Progress, без рассчитанных результатов; воронка и денежный анализ — Planned с блокирующими условиями; Power BI — Planned, файл не создавался. Существующие статусы Engagement/Gameplay Requires Validation сохранены. Report отделяет завершённость аудита от семантической готовности метрик, а подтверждённые наблюдения — от интерпретаций и предложенных методологических решений.

**Правило сопровождения:** после каждого завершённого аналитического этапа Phase 2 обновлять этот же накопительный отчёт: Executive Summary, затронутые выводы, количественные доказательства, период/срез, статусы и ссылки на SQL/CSV/методологию. Сохранять ранее подтверждённые результаты, явно отмечать их замену и изменения определений; Planned/In Progress разделы заполнять только после появления подтверждённых результатов. Синхронно фиксировать обновление в progress. Это правило не даёт разрешения на новые запросы или расчёты вне отдельно согласованного объёма.

Проверка подготовки: локально воспроизведены существующие средние/экстремумы CSV 15, сравнение O/E/G на одинаковых 85 датах CSV 15–16, формулы долей gap CSV 17, итоги покрытия параметров и постоянство дневных строк. Проверены структура, шесть полей выводов и относительные ссылки. Новых BigQuery запросов и новых содержательных метрик не было; SQL/CSV не изменялись. Phase 1, инфраструктура, зависимости, биллинг и облачные настройки не менялись. Commit/push не выполнялись. Работа остановлена после создания отчёта.


## Phase 2.5 — Step 2 Session Reconstruction: выполнено 2026-12-07

Пользователь разрешил один SQL 18 после Dry Run при лимите 1 GiB. Созданы [SQL 18](../sql/phase2/18_session_reconstruction.sql), [CSV 18](../data/processed/phase2/18_session_reconstruction.csv) и [методология sessionization](phase2_sessionization.md). baseline-v1 O/E/G сохранены; gap строго >1800000000 микросекунд, без midnight reset. Timestamp ties предварительно сгруппированы с event_count; SUM(event_count) сохраняет все события и duplicate candidates. Индивидуальные ID/сессии не экспортировались (3 строки, 20 столбцов).

Singleton и потенциально boundary-censored сессии включены во все baseline metrics. Это явное решение текущего шага заменяет прежнее предложение исключать крайние сессии из primary span summaries; старый файл определений не изменён. First/last — потенциальная цензура границами наблюдения, не доказанная неполнота; OR исключает двойной счёт единственной сессии ID.

| Metric | Observed | Engagement | Gameplay |
|---|---:|---:|---:|
| timeout_minutes | 30 | 30 | 30 |
| unique_users | 15175 | 12318 | 12184 |
| total_events | 5700000 | 1979914 | 1874246 |
| total_sessions | 90131 | 75603 | 75266 |
| sessions_per_user_over_period | 5.939439868204284 | 6.137603507062835 | 6.177445830597505 |
| events_per_session | 63.24128213378305 | 26.18829940610822 | 24.901628889538436 |
| single_event_sessions | 7806 | 1873 | 7589 |
| single_event_session_share | 0.0866072716379492 | 0.024774149173974577 | 0.1008290596019451 |
| zero_span_sessions | 7806 | 1873 | 7589 |
| total_session_span_seconds | 56387650.17923297 | 46381847.77478598 | 45308351.27595901 |
| mean_session_span_seconds | 625.6188234817431 | 613.4921600305015 | 601.9763409236441 |
| median_session_span_seconds | 248.893007 | 242.427998 | 231.964379 |
| p90_session_span_seconds | 1628.714388 | 1590.122149 | 1576.912061 |
| p95_session_span_seconds | 2441.952016 | 2415.074012 | 2397.666009 |
| p99_session_span_seconds | 5051.408197 | 5025.298048 | 4976.783221 |
| max_session_span_seconds | 21183.124252 | 21076.13225 | 21076.13225 |
| first_observed_sessions | 15175 | 12318 | 12184 |
| last_observed_sessions | 15175 | 12318 | 12184 |
| potentially_boundary_censored_sessions | 23273 | 18666 | 18464 |

**70 локальных проверок пройдены**, включая пять синтетических случаев (ровно/>30 минут, ties, полночь, один event), сохранение totals/IDs SQL17, session counts 90131/75603/75266=first_events+gaps_over_30_min, знаменатели, доли, span bounds/квантили и boundary union. Подробные проверки, их границы и объяснение SUM OVER на русском сохранены в методологии. Индивидуальные source sessions не выгружались; квантили не перепроверялись точно; overlap boundary выведен из агрегатов, а OR проверен также синтетически. Универсальная монотонность сессий между O/E/G не предполагается.

Выполнен ровно один рабочий SELECT через существующий модуль без его изменения. Три успешных Dry Run дали 332489198 байт; первый вызов без сетевого доступа был остановлен без рабочего задания. estimated=actual processed=332489198 байт (317.086408615 MiB; 0.309654696 GiB), billed=333447168 байт (318 MiB; не подтверждение списания). Лимит 1073741824 байт установлен в задании. Job ID REDACTED_EXECUTION_ID, execution_succeeded; журнал PUBLIC_LOCAL_ARTIFACTS/phase25_session_bigquery_log.jsonl. Дополнительных SQL и повторных реальных выполнений нет.

Накопительный [аналитический отчёт](../reports/phase2_product_analytics_report.md) обновлён: Executive Summary, Engagement & Sessionization, Business Recommendations, Limitations, Evidence Register; добавлены F22–F25, F01–F21 сохранены. 30 минут — рабочее предположение; session metrics — Requires Validation. Reconstructed sessions отличаются от recorded session_start events; spans не равны фактическому engagement time. Phase 2.5 в целом остаётся In Progress.

Предыдущие SQL/CSV, Phase 1, инфраструктура, зависимости, биллинг/облако не изменялись. Нового анализа 15/60 минут, retention, funnel, revenue, engagement_time_msec, Power BI, commit/push нет. Работа остановлена после шага 2; новые BigQuery запросы требуют отдельного разрешения.


## Phase 2.5 — Step 3 Session Timeout Sensitivity: выполнено 2026-12-07

[SQL 19](../sql/phase2/19_session_timeout_sensitivity.sql) / [CSV 19](../data/processed/phase2/19_session_timeout_sensitivity.csv); [методология и полные результаты](phase2_sessionization.md); [накопительный отчёт](../reports/phase2_product_analytics_report.md).

Один разрешённый SELECT после успешного Dry Run, лимит 1 GiB. Девять строк × 20 полей без ID и отдельных сессий. Неизменные baseline-v1 O/E/G, фильтры и weighted timestamp ties SQL 18. CROSS JOIN UNNEST([15,30,60]) после единственного LAG; строгий gap > timeout_minutes×60×1000000, без midnight reset; timeout в SUM/last flag partitions и session/summary GROUP BY. Все singleton и потенциально boundary-censored сессии включены.

| Definition | 15 min sessions | 30 min sessions | 60 min sessions | 15 vs 30 | 60 vs 30 |
|---|---:|---:|---:|---:|---:|
| Observed | 95880 | 90131 | 83541 | +5749 (+6.3785%) | −6590 (−7.3116%) |
| Engagement | 79820 | 75603 | 70947 | +4217 (+5.5778%) | −4656 (−6.1585%) |
| Gameplay | 79491 | 75266 | 70620 | +4225 (+5.6134%) | −4646 (−6.1728%) |

**268 локальных проверок пройдены**: девять уникальных сценариев, исходные totals/IDs, first_events+threshold gaps SQL17, все точные 30-minute metrics CSV18 (rel_tol=1e-12, abs_tol=1e-6 для FLOAT64; целые точно), отдельная сверка приближённых квантилей без требования совпадения, знаменатели/доли, singleton/zero-span/boundary bounds и OR, неотрицательные spans по конструкции/агрегатам и синтетике, порядок квантилей, монотонность sessions, sessions/user, events/session, total/mean span. Не предполагалась монотонность медианы, квантилей, singleton/boundary shares. Исходные индивидуальные spans не экспортированы и независимо локально не пересчитаны. Максимальное наблюдаемое отклонение приблизительного квантиля 30 минут от CSV18 — Gameplay P99 +39.477814 с (+0.793240%); это не оценка ошибки относительно точного перцентиля. В методологии сохранены все 12 сравнений.

Все 60 абсолютных и относительных изменений десяти показателей (15/60 против 30 внутри O/E/G) рассчитаны локально из CSV19 и сохранены в методологии и отчёте; изменения долей в п.п. отделены от относительных %. Baseline approximate percentiles взяты из того же CSV19, исторические CSV18/F22–F25 сохранены.

Добавлены **F26–F29**: counts/частота меняются меньше в относительной величине, чем mean/upper-tail span; тоталы событий/ID инвариантны по дизайну; медианы меняются меньше средних и хвостов в данном диапазоне; E singleton share остаётся ниже O/G; boundary share увеличилась, несмотря на снижение boundary counts. Средний span при 60 минутах выше на 34.58–41.58%, P95 на 51.64–57.73%. Нет произвольного критерия устойчивости или статистической значимости. 74353 recorded session_start emissions сопоставлены только описательно, не ground truth и не критерий выбора. 30 минут сохранены как воспроизводимая рабочая конвенция, не истинный/оптимальный timeout. **Session metrics: Requires Validation**.

Выполнен один Dry Run и **ровно один реальный SELECT SQL 19**, через неизменённый `src/floodit_bigquery.py` (`execute_query` делает обязательный Dry Run перед отправкой). Проект `YOUR_EXECUTION_PROJECT_ID`, регион US, cache отключён, maximum_bytes_billed=1073741824 (1 GiB). В инфраструктуре, зависимостях, биллинге и облачных настройках изменений нет.

- Dry Run estimate = actual processed = **332489198 bytes = 317.086408615 MiB = 0.309654696 GiB**.
- Billed volume = **333447168 bytes = 318 MiB**; сообщённый объём не доказывает денежное списание.
- Job ID: **REDACTED_EXECUTION_ID**, `execution_succeeded`.
- Dry Run: 2026-12-07 13:57:34 UTC; выполнение завершено к 13:57:42 UTC. Журнал: `PUBLIC_LOCAL_ARTIFACTS/phase25_step3_bigquery_log.jsonl`.
- Дополнительных BigQuery SQL или повторных реальных выполнений нет. Расширение строк сценариев увеличивает промежуточную работу, но не означает три отдельных сканирования; объём чтения подтверждён самим BigQuery.

Executive Summary, Engagement & Sessionization, Business Recommendations, Limitations и Evidence Register обновлены; F01–F25 сохранены. Исторические ограничения предыдущих шагов «15/60 не рассчитаны» заменены текущим checkpoint, а не ретроспективным изменением CSV. Phase 2.5 в целом остаётся In Progress. Предыдущие SQL/CSV, Phase 1, инфраструктура, зависимости, биллинг и облачные настройки не менялись. Дополнительных BigQuery запросов, retention, funnel, revenue, engagement_time_msec, Power BI, commit/push нет. Работа остановлена после шага 3.


## Phase 2.5 — Step 4 Detailed Daily Session Metrics: выполнено 2026-12-07

[SQL 20](../sql/phase2/20_daily_session_metrics.sql) / [CSV 20 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [sessionization](phase2_sessionization.md#step-4--detailed-daily-session-metrics-2026-12-07); [metric definitions](phase2_metric_definitions.md#daily-session-metrics--implemented-contract-sql-20); [report](../reports/phase2_product_analytics_report.md).

342 уникальные строки, 114 полных календарных дней × O/E/G; 22 столбца. SQL18 baseline-v1, >30-minute boundaries, no midnight reset, weighted ties и duplicate candidates сохранены. Добавлены reported event_date, independent daily DAU, целые сессии по reported date первого timestamp. При конфликте дат первого timestamp выбирается минимальная reported date, а ambiguity сохраняется; ARRAY_AGG(STRUCT ... ORDER BY event_timestamp LIMIT 1)[SAFE_OFFSET(0)] возвращает дату и флаг вместе. Cross-date учитывает все reported dates, не UTC-midnight. Полная схема, знаменатели, NULL/zero, агрегация и Power BI ограничения документированы.

| Statistic | Observed | Engagement | Gameplay |
|---|---:|---:|---:|
| Total sessions | 90,131 | 75,603 | 75,266 |
| Mean daily sessions | 790.622807 | 663.184211 | 660.228070 |
| Median daily sessions | 725.0 | 632.0 | 626.5 |
| Minimum daily sessions | 546 | 475 | 471 |
| Maximum daily sessions | 1,938 | 1,296 | 1,296 |
| Mean daily sessions_started_per_dau | 1.526397354 | 1.505406617 | 1.507494075 |
| Sum sessions / sum DAU | 1.526686654 | 1.506846312 | 1.508941460 |
| Session-weighted mean span, s | 625.618823482 | 613.492160031 | 601.976340924 |
| Unweighted mean daily mean span, s | 641.488258975 | 616.823918324 | 604.733548580 |
| Sum DAU (user-days) | 59,037 | 50,173 | 49,880 |
| Sum start users (user-days) | 58,936 | 50,097 | 49,807 |
| Cross-reported-date sessions | 311 | 231 | 226 |
| Cross-reported-date share | 0.345053311% | 0.305543431% | 0.300268381% |
| Ambiguous start dates | 0 | 0 | 0 |
| Days without session starts | 0 | 0 | 0 |
| All minimum dates | 2018-07-19 | 2018-08-10 | 2018-08-10 |
| All maximum dates | 2018-06-18 | 2018-06-25 | 2018-06-25 |

**5185 локальных проверок пройдены**: полный calendar/grain; DAU=CSV16; period totals sessions/events/span/singleton/zero-span/boundary=CSV18; start-user bounds; формулы/NULL, доли, квантили, weighted recovery; синтетически полночь, ties с неоднозначными датами и весом, несколько sessions одного ID/day, активность без start и empty day. FLOAT64 rel_tol=1e-12, abs_tol=1e-6. Реальных дней без sessions нет; empty branches проверены по структуре и синтетике. starts≥DAU не предполагалось; суммы дневных users не трактуются как period distinct IDs. Individual sessions и точные квантили не выгружались/не пересчитывались независимо.

Добавлены **F30–F33**: дневные extrema/count variation; mean daily ratios vs ratio of sums и разные users denominators; session-weighted vs unweighted mean span; reported-date crossings и start attribution. Причинных поведенческих выводов нет. Executive Summary, Engagement & Sessionization, Business Recommendations, Limitations и Evidence Register обновлены; F01–F29 сохранены. **Session metrics: Requires Validation**; 30 минут — рабочая конвенция; Phase 2.5 в целом In Progress.

One successful Dry Run and exactly **one SQL 20 SELECT**, via unchanged `src/floodit_bigquery.py` and existing ADC/project `YOUR_EXECUTION_PROJECT_ID`, region US. `maximum_bytes_billed=1073741824`, query cache disabled. No additional BigQuery queries or repeat execution.

- Estimated = processed: **389489198 bytes = 371.445844650 MiB = 0.362740083 GiB**, below 1 GiB.
- Billed volume: **390070272 bytes = 372 MiB**; reported bytes do not establish a monetary charge.
- Job ID: **REDACTED_EXECUTION_ID**, execution_succeeded.
- Dry Run completed at 2026-12-07 14:23:32 UTC; execution completed by 14:23:49 UTC.
- Execution log: `PUBLIC_LOCAL_ARTIFACTS/phase25_step4_bigquery_log.jsonl`.

Предыдущие SQL/CSV, Phase 1, инфраструктура, зависимости, биллинг и облачные настройки не изменены. Дополнительных BigQuery запросов, engagement_time_msec, retention, funnel, revenue, Power BI, commit/push нет. Работа остановлена после шага 4.


## Phase 2.5 — Step 5 Recorded Engagement Time Analysis: выполнено 2026-12-07

[SQL 21](../sql/phase2/21_daily_engagement_time.sql) / [CSV 21 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [methodology](phase2_sessionization.md#step-5--recorded-engagement-time-analysis-2026-12-07); [metric contract](phase2_metric_definitions.md#daily-recorded-engagement-time--implemented-contract-sql-21); [report](../reports/phase2_product_analytics_report.md).

Baseline: только user_engagement и один matching engagement_time_msec key с неотрицательным INT64; CSV13/14 подтверждают отсутствие других event_name/types/conflicts и прежние controls. Scalar subquery без размножения событий, затем ID×reported date, затем date; independent Observed DAU. Нули, большие значения и duplicate candidates сохранены, missing/invalid time=NULL. Новый SQL читает key/int_value и опирается на прежний аудит других typed slots, не повторяя его. Экспорт: 114 дней × 27 полей, без IDs/user-day строк; дополнительные поля — 6 event-level threshold counts/time sums и negative diagnostic.

| Metric | Result |
|---|---:|
| user_engagement events | 1,358,958 |
| Valid / missing / invalid values | 1,358,951 / 7 / 0 |
| Zero / positive / negative events | 7 / 1,358,944 / 0 |
| Recorded subtotal, milliseconds | 39,058,795,809 |
| Recorded subtotal, seconds | 39,058,795.809 |
| Recorded subtotal, hours | 10,849.6655025 |
| Mean daily recorded subtotal, seconds | 342,621.015868421 |
| Mean daily recorded subtotal, hours | 95.172504408 |
| Observed DAU sum (user-days) | 59,037 |
| Reporting users sum (reporting user-days) | 53,741 |
| Positive users sum (positive user-days) | 53,741 |
| Dates with no valid values | 0 |

| Daily ratio | Equal-date mean | Denominator-weighted mean = ratio of sums | Weight denominator sum |
|---|---:|---:|---:|
| reporting_user_coverage | 0.939832939 | 0.910293545 | 59,037 |
| recorded_engagement_seconds_per_dau | 686.805237308 | 661.598587479 | 59,037 |
| recorded_engagement_seconds_per_reporting_user | 733.062966059 | 726.796967101 | 53,741 |
| recorded_engagement_seconds_per_valid_event | 28.647057875 | 28.741872083 | 1,358,951 |

| Event-level threshold (strict >) | Valid events | Share of valid events | Recorded milliseconds | Recorded hours | Share of recorded subtotal |
|---|---:|---:|---:|---:|---:|
| 60 s | 212,744 | 15.655016% | 26,323,401,827 | 7,312.056063056 | 67.394299% |
| 300 s | 6,337 | 0.466316% | 5,168,537,586 | 1,435.704885000 | 13.232711% |
| 1800 s | 738 | 0.054307% | 2,525,203,666 | 701.445462778 | 6.465134% |

**1974 проверки пройдены**: calendar, DAU=CSV16, controls=CSV13/14, counts partitions, direct negative count=0, user bounds/coverage, units/ratios/NULL, quantile order, nested thresholds, weighted ratios, 15 synthetic assertions (missing/NULL/zero/invalid/repeated/negative, multiple events/ID, nonreporting Observed ID, empty/all-missing day, event threshold before user-day sum, strict equality and retained large/duplicate rows). Все 114 фактических дней имеют valid values; empty/null paths структурные и синтетические. Individual user-days и точные квантили не выгружались/не пересчитывались независимо. Полные extrema всех полей, даты, формулы и ограничения сохранены в методологии.

Добавлены **F34–F37**: known subtotal vs event/user-day coverage, weighting/denominators, concentration of large event values, daily extrema и semantic review. Max reporting user-day=86400.396 seconds on 2018-07-05, без clipping; это не доказательство continuous active time или причины overlap. Daily total min/max=263876.837 s (2018-06-17) / 702514.089 s (2018-06-30). Среднее daily coverage=93.983294%, pooled=91.029354%; reporting user-days не period unique IDs. Daily medians не усреднялись; отношение к Gameplay Session Span не рассчитывалось.

One successful Dry Run and exactly **one SQL 21 SELECT**, using the unchanged `src/floodit_bigquery.py`, existing ADC, project `YOUR_EXECUTION_PROJECT_ID`, region US. Cache disabled; maximum_bytes_billed=1073741824 (1 GiB). No additional BigQuery queries or repeat execution.

- Estimated = processed: **951545586 bytes = 907.464586258 MiB = 0.886195885 GiB**, below the cap.
- Billed volume: **952107008 bytes = 908 MiB**; reported bytes do not establish a monetary charge.
- Job ID: **REDACTED_EXECUTION_ID**, execution_succeeded.
- Dry Run completed at 2026-12-07 14:48:29 UTC; execution completed by 14:48:35 UTC.
- Log: `PUBLIC_LOCAL_ARTIFACTS/phase25_step5_bigquery_log.jsonl`.

Executive Summary, Engagement & Sessionization, Business Recommendations, Limitations и Evidence Register обновлены; F01–F33 сохранены, историческое F15 явно дополнено новым subtotal. Metric definitions согласованы с INT64 baseline и правилами Power BI. **Recorded Engagement Time и session metrics — Requires Validation**; Phase 2.5 в целом In Progress. Историческое «engagement_time_msec не рассчитан» заменено текущим checkpoint; session-level engagement time не вычисляется.

Предыдущие SQL/CSV, Phase 1, инфраструктура, зависимости, биллинг и облачные настройки не изменены. Дополнительных BigQuery запросов, retention, funnel, revenue, session-level engagement time, Power BI, commit/push нет. Работа остановлена после шага 5.


## Phase 2.5 — Step 6 Validation & Documentation: Completed (2026-12-07)

Создан [Final validation and Power BI contract](phase2_engagement_sessionization_validation.md), на английском: scope/methodology, reconciliation expected/actual/difference/PASS, synthetic tests, metric readiness, limitations, Power BI readiness, final assessment. **Phase 2.5 Completed**; session metrics и Recorded Engagement Time сохраняют **Requires Validation**. Исторические checkpoints In Progress ниже/выше описывают своё время; текущий статус заменён явно без изменения подтверждённых чисел.

**15220 локальных assertions: PASS; FAIL=0**. Из них 56 SQL logic и 55 synthetic. Проверены: CSV17 events=gaps+first; все9 CSV19 session counts=first+strict threshold gaps; все45 точных числовых CSV18/19 comparisons при30 (FLOAT64 tolerance), отдельно12 approximate quantiles;18 дневных sum reconciliations CSV20→18;342 DAU CSV20→16;114 DAU CSV21→15 и114→16; parameter counts CSV21→13/14; weighted ratios/means, grain/keys/dates/types/units/NULL/denominators. Большое число включает повторные per-cell assertions, не blanket certification. Существенных ошибок нет. Максимальная observed approximate-quantile relative difference 0.793240% не является ошибкой относительно exact quantile.

SQL17–20 сохранили baseline-v1/strict timeout/timestamp eligibility; SQL21 event-date baseline намеренно без timestamp filter и с prior typed-slot audit dependency. Ties/duplicate candidates, reported-start attribution, full-period boundary OR, user-day before daily engagement, event-value diagnostics согласованы. Неподтверждённые семантика времени, true timeout, population representativeness и прочие ограничения сохранены. session_start emissions не ground truth, Session Span не active gameplay time, Recorded Engagement Time не exact actual interaction time.

Power BI contract CSV18–21 включает grain/keys/full type mapping/units/filters/additivity/NULL/DAX templates и arbitrary-date-range limits. CSV19 только full-period sensitivity; CSV20 только daily30; CSV21 не Gameplay-specific. Period-distinct users и pooled quantiles не выводятся из daily aggregates. Power BI/DAX execution не выполнялись.

F01–F37 и подтверждённые результаты сохранены; нового F38 нет. Executive Summary, Engagement & Sessionization, Business Recommendations, Limitations и Evidence Register синхронизированы; relative links проверены. Cohort Analysis & Retention не начата. **BigQuery queries=0, Dry Runs=0, Step6 processed bytes=0.** Предыдущие SQL/CSV, Phase1, инфраструктура, зависимости, billing/cloud settings не изменены; commit/push не выполнялись. Работа остановлена после закрытия Phase2.5.


## Phase 2.6 — Step 1 Cohort Anchor Validation: Completed (2026-12-08)

**Phase 2.6 In Progress; Step 1 Completed; Step 2 не начат. Retention rates не рассчитаны.**

Созданы [SQL22](../sql/phase2/22_cohort_anchor_validation.sql), [CSV22](../data/processed/phase2/22_cohort_anchor_validation.csv) и [Cohort methodology](phase2_cohort_methodology.md). Изучены только SQL/CSV09,10,12,15,16, релевантная документация Phase2 и существующий BigQuery runner; Phase1 не перечитывалась.

A — reported date первого first_open по валидному timestamp; deterministic minimum valid reported date при ties, NULL last. B — UTC date валидного first-touch (minimum при конфликте, с отдельной диагностикой). C — minimum reported event_date всех событий, согласованный с O-based New Observed Users SQL15. Ни один anchor не является подтверждённой датой установки.

Из 15,175 IDs eligible A/B/C = 4,319 / 15,175 / 15,175; missing = 10,856 / 0 / 0. Before/within/after: A 0/4,319/0; B 9,086/6,078/11; C 0/15,175/0. Distinct dates = 109/861/114. D1 mature IDs A/B/C = 4,251/6,003/15,079 (dates 108/113/113); D7 = 3,998/5,715/14,494 (102/107/107); D30 = 2,963/4,426/11,782 (79/84/84). B maturity — только предварительная календарная оценка UTC-anchor относительно reported-date окна.

A–B: mixed common/equal/earlier/later = 4,319/2,974/1,333/12; UTC sensitivity = 4,319/4,306/1/12. A–C reported = 4,319/4,307/0/12. B–C mixed = 15,175/3,458/10,160/1,557; UTC = 15,175/4,989/10,183/3. Signed difference = left minus right. Exact median absolute difference 0 для A–B/A–C, 88 days для B–C на обеих базах. Mixed-calendar differences не считаются доказательством timestamp errors.

34,128 absolute first-touch inversions затрагивают 3,975 IDs; отдельно 14 events с более поздней first-touch UTC date, 140,684 — с first-touch UTC date позже reported date (mixed basis). First-touch согласован внутри каждого ID, но включает дату 1970-02-08. 3 repeated first_open IDs, 0 earliest-timestamp ties, 0 ambiguous tie-date IDs. Все source rows сохранены. Предварительная рекомендация: C для будущих observed-activity cohorts, A/B — явно обозначенные sensitivity; left truncation, unknown selection, reported timezone и Requires Validation сохраняются.

**409 локальных assertions PASS, FAIL=0, включая 47 synthetic; отдельно 22 existing mock safety tests PASS.** Eligible/missing, categories, per-date sums, maturity nesting, five pair distributions, exact medians, approximate bounds и unique keys проверены. CSV12: 13 compatible assertions; CSV15: C совпадает на всех114 датах и по total15,175. CSV09/10 и O population CSV15/16 согласованы. NULL/tie/boundary/sign/mixed-calendar cases проверены локально; индивидуальные истории не экспортировались и повторно не обрабатывались.

Execution: успешный обязательный Dry Run и **один реальный аналитический SELECT** через existing runner; estimate = actual processed **435,089,198 bytes (0.405208392 GiB)**; actual billed volume **435,159,040 bytes**. Cap1 GiB, cache disabled, SELECT gate и fail-closed intent log сохранены. Job `REDACTED_EXECUTION_ID`; log `PUBLIC_LOCAL_ARTIFACTS/phase26_step1_bigquery_log.jsonl`, копия receipt в methodology. Начальная sandbox DNS/OAuth попытка прервана до отправки задания. Exporter не сериализовал nested DATE: incomplete CSV удалён, агрегаты прочитаны из того же completed job через get_job/job.result и ISO dates сохранены без нового SELECT. CSV22 — одна строка с семью JSON aggregate fields, 1,084 anchor-date groups и 1,748 pair signed-difference groups; user_pseudo_id/individual assignments отсутствуют.

Cumulative report обновлён: Executive Summary, Cohort section, Recommendations, Limitations, Evidence Register; добавлены только подтверждённые F38–F42, F01–F37 сохранены. Предыдущие SQL/CSV, Phase1, dependencies, infrastructure, billing/cloud settings не изменены; PowerBI, commit/push не выполнялись. Работа остановлена после Step1.


## Phase 2.6 — Step 2 Cohort Construction: Completed (2026-12-08)

**Steps1–2 Completed; Phase2.6 In Progress. Step3 не начат; Retention Requires Validation; D1/D7/D30 rates и retention matrix не рассчитаны.** Созданы [SQL23](../sql/phase2/23_cohort_construction.sql) / [CSV23](../data/processed/phase2/23_cohort_construction.csv); обновлены [methodology](phase2_cohort_methodology.md#step-2--cohort-construction-2026-12-08), [metric definitions](phase2_metric_definitions.md) и cumulative report. Использованы SQL/CSV15,16,20,22 и существующая документация Phase2; Phase1 не перечитывалась.

Общий C anchor = minimum valid reported event_date всех типов событий. Сначала user-day grain с LOGICAL_OR O/E/G, затем один anchor/membership row на ID, затем cohort_date aggregate. O/E/G allowlists совпадают с SQL16/20 без изменений; E/G acquisition cohorts не создавались. D0 техническое/неqualifying событие может установить членство; более поздний gameplay anchor не переносит.

CSV23:114 последовательных уникальных cohort dates ×17 columns, NULL keys=0; total cohort_size15,175, min50 (2018-08-15), max949 (2018-06-18), mean133.114035, exact median101. Все114 размеров совпали с CSV15 New Observed Users и CSV22 C. D0 O/E/G =15,175/11,374/11,220; во всех114 когортах D0 E/G ниже cohort_size, 0 <= G <= E <= O, O=cohort_size. Новое подтверждённое F43 описывает эти D0 counts; F01–F42 сохранены.

Full-period cohort-grouped O/E/G user-days =59,037/50,173/49,880; совпали с CSV16 и CSV20 independent event-date DAU, а O также CSV15. Не использованы session-start users/events/spans. Source events5,700,000; negative_age_user_days, multiple_anchor_ids, invalid_d0_membership_ids, duplicate_user_day_count =0. Общий membership исключает double counting; user-days не являются distinct IDs и не описывают только cohort_date.

Maturity IDs D1/D7/D30 =15,079/14,494/11,782; dates113/107/84; совпали с CSV22. available_followup_days0..113; cutoff dates October2/September26/September3 inclusive, September4 не D30-mature, October3 flags FALSE. Calendar maturity не гарантирует полноту возвратов.

**3,765 local assertions PASS, FAIL=0, включая27 synthetic и45 fingerprint checks предыдущих SQL/CSV.** Проверены all114 dates, типы/ключи, D0 nesting, anchors, отрицательные ages, user-day/event conservation, maturity DATE_ADD vs DATE_DIFF, allowlists SQL16/20/23, aggregate privacy. Synthetic: multiple events per ID-day, multiple dates, technical D0, G после D0, duplicates, last date, exact D30, NULL/blank/unknown event/empty input. Expected/actual и воспроизводимый local script сохранены в methodology.

Execution через unchanged existing runner: сначала failed syntax Dry Run (реального SELECT не было), после исправления allowlist expression — successful Dry Run **343,889,198 bytes (0.320271773 GiB)** и **один реальный SELECT**, actual processed **343,889,198 bytes**, billed volume **343,932,928 bytes**. Job `REDACTED_EXECUTION_ID`; log `PUBLIC_LOCAL_ARTIFACTS/phase26_step2_bigquery_log.jsonl` с копией в methodology. Cap1 GiB, cache disabled, SELECT gate, fail-closed intent log. Экспорт только aggregates через /tmp; user_pseudo_id/individual assignments отсутствуют.

PowerBI contract: cohort_date key, DATE/INT64/BOOL types, disjoint-cohort count additivity, nonadditive follow-up/flags, overlapping O/E/G, entry-cohort filters, невозможность activity-date slicing full-period diagnostics и запрет повторного суммирования знаменателей будущей matrix. PowerBI файлы/DAX execution не создавались. Unknown selection, obfuscation, left truncation, identity/reporting-timezone ограничения и Requires Validation сохранены.

Предыдущие SQL/CSV, infrastructure/dependencies, billing/cloud settings и Phase1 не изменены; commit/push не выполнялись. Работа остановлена после Step2.


## Phase 2.6 — Step 3 D1/D7/D30 Retention Analysis: Completed (2026-12-08)

**Steps1–3 Completed; Phase2.6 In Progress; Step4 Retention Matrix не начат.** Созданы [SQL24](../sql/phase2/24_cohort_retention.sql), [cohort CSV24 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence), [local summary CSV24](../data/processed/phase2/24_cohort_retention_summary.csv). Обновлены methodology, metric definitions и cumulative report; substantive retention interpretation остаётся Requires Validation.

SQL23 events/filters/user-day LOGICAL_OR/cohort assignment сохранены verbatim. Common First Observed Activity membership и O/E/G allowlists без изменений; E/G на D0 не требуется. Classic exact-day на cohort_date+N, не rolling/cumulative/survival. Полный grid114×3×3=1,026; unique key(cohort_date,day_n,activity_definition). Mature без возвратов=0, immature numerator/rate=NULL:912 mature cells,70 zero-return cells,114 immature cells. Экспорт только aggregates без IDs.

Summary локально из проверенного CSV24, без дополнительных SELECT:18 rows, key(scenario,definition,N). Horizon-specific mature counts113/107/84, denominators15,079/14,494/11,782. O numerators2,382/1,072/340, weighted rates15.796804%/7.396164%/2.885758%; E1,850/868/303,12.268718%/5.988685%/2.571720%; G1,835/866/303,12.169242%/5.974886%/2.571720%. Common D30:84 cohorts/11,782 IDs для всех N; O2,024/955/340 и17.178747%/8.105585%/2.885758%; E1,546/760/303 и13.121711%/6.450518%/2.571720%; G1,536/758/303 и13.036836%/6.433543%/2.571720%. D30 совпадает по конструкции. Weighted и mean cohort retention различаются на0.523614–2.724320 pp; полные18 values, O/E/G pp gaps и counts в methodology/report.

**9,623 local assertions PASS;0 FAIL, включая14 synthetic и47 immutable prior SQL/CSV fingerprint checks.** Все cohort sizes совпали с CSV23; maturity с CSV22/23. Проверены grid/keys/types, target dates, maturity, NULL/zero, bounds, G<=E<=O, ratio-of-sums, unweighted means, same common population, roundtrip summary и double-counting logic. Synthetic: repeated events, skipD1-returnD7, D6/D8 вместоD7, mature0, immatureNULL, точныйD30 и следующий день, E/G без D0, unequal cohort sizes. Не требовалось монотонного снижения по горизонтам. Exact local validation/summary code сохранён в methodology.

Execution: один successful mandatory Dry Run и **один реальный SELECT**, estimate=actual processed **343,889,198 bytes (0.320271773 GiB)**, billed volume **343,932,928 bytes**. Job `REDACTED_EXECUTION_ID`; log `PUBLIC_LOCAL_ARTIFACTS/phase26_step3_bigquery_log.jsonl` с копией в methodology. Existing runner, cache disabled, SELECT gate, fail-closed intent log и cap1 GiB сохранены. Summary/validation — локальные, без дополнительных warehouse queries.

Добавлены только подтверждённые F44–F46: activity-definition differences, common-maturity composition sensitivity, weighted vs mean-cohort estimands. F01–F43 сохранены. PowerBI grain/key/types/NULL/filter context/nonadditivity documented; cohort_size повторён по horizon/definition, summary scenarios перекрываются, BLANK не заменяется0, target/cohort dates — разные роли. Rates не installation retention, churn или причинный эффект; unknown selection/obfuscation/identity/timezone/left truncation/right censoring сохраняются.

Предыдущие SQL/CSV, infrastructure/dependencies, billing/cloud settings и Phase1 не изменены; Phase1 не перечитывалась. PowerBI, commit/push и Step4 не выполнялись. Работа остановлена после Step3.


## Phase 2.6 — Step 4 Daily Retention Matrix D0–D30: Completed (2026-12-08)

**Steps1–4 Completed; Phase2.6 In Progress; Step5 Retention Sensitivity Analysis не начат. Requires Validation сохранён.** Созданы [SQL25](../sql/phase2/25_retention_matrix.sql), [matrix CSV25 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence), [local curve summary](../data/processed/phase2/25_retention_curve_summary.csv). Обновлены methodology, metric definitions, cumulative report. Использованы SQL/CSV23,24 и релевантная документация; Phase1 не перечитывалась.

SQL24 executable body изменён только в двух horizon expressions: BETWEEN0 AND30 и GENERATE_ARRAY(0,30). First Observed Activity, common O-based membership, reported calendar/window, user-day LOGICAL_OR, O/E/G allowlists, exact-day, maturity/NULL/zero сохранены. D0 — Day-zero Activity Coverage, E/G не нормализованы до100%.

Matrix10,602×8, key(cohort_date,day_n,activity_definition),114dates/31ages/3definitions. Mature9,207; immature1,395 сNULL numerator/rate. Maturezero896 (O246/E324/G326), все сохранены. Summary186×8 локально, horizon-specific114−N cohorts, common84cohorts/11,782IDs для всех ages. D0 O/E/G total15,175/11,374/11,220. Common D0 coverage100/72.704125/71.804447%; D14 O/E/G5.347140/4.447462/4.430487%; D21 3.547785/3.182821/3.157359%. D1/D7/D30 прежние результаты полностью сохранены.

Common curves: D0→D1 differences−82.821253/−59.582414/−58.767612pp O/E/G (coverage-to-return, не permanent departure). Largest later drop D1→D2−6.594806/−3.972161/−3.938211pp. Largest rise D11→D12+1.527754/+0.695977/+0.679002pp;10 positive O steps и9 E/G междуD1–D30. Local peaks не causal effects; exact-day не обязан быть монотонным.

Early2018-06-12–07-23:42cohorts/8,125IDs, sizes64–949; late2018-07-24–09-03:42/3,657, sizes50–164. Полностью D30-mature fixed memberships. O early vs late D1=18.596923% vs14.027892%; D7=9.858462 vs4.211102%; D30=3.458462 vs1.613344%. Все O/E/G counts/rates/means в methodology/report. Descriptive split, не matched users/causal comparison; first-cohort left truncation сохранена. Size-rate Pearson наD7 O/E/G0.550880/0.451483/0.451699, Spearman−0.036610/−0.029156/−0.035243 — общий monotone claim не поддержан. No Step5.

**101,721 local assertions PASS;0 FAIL,14 synthetic,50 immutable prior SQL/CSV checks.** Exact keys/counts/flags; rates tolerance rel1e-12/abs1e-14. All1,026 CSV24 rows,18 summaries и342 D0 CSV23 counts совпали. Проверены grid, sizes, target/maturity,114−N counts, bounds, G<=E<=O, maturezero/immatureNULL, summary reconciliation, weighted/mean, common population. Synthetic: technicalD0, repeats, gaps/localrise, mature0/immatureNULL, D0/D30 boundaries, D31 excluded, unequal sizes. Reproducible validation/summary/analysis code и expected/actual в methodology.

Execution: один successful mandatory Dry Run и **один реальный SELECT**, estimate=actual processed **343,889,198 bytes (0.320271773 GiB)**, billed volume **343,932,928 bytes**. Job `REDACTED_EXECUTION_ID`; log `PUBLIC_LOCAL_ARTIFACTS/phase26_step4_bigquery_log.jsonl` с копией в methodology. Existing safety controls/cache disabled/SELECT gate/intent log/cap1GiB сохранены. Summary и описательные расчёты локальны; export только aggregates без IDs.

Добавлены подтверждённые F47–F51: daily nonmonotone curves, D0/definition/population/weighting scope, maturezero distribution, matched-horizon early/late descriptive groups, cohort-size correlations. F01–F46 сохранены. PowerBI contract: long/compositekey/date roles/numeric sorting/NULLvs0/D0coverage/nonadditivity/repeated denominator/guarded DAX/matrix/conditional formatting/curve, без PowerBI файлов. Unknown selection/obfuscation/capture/identity/timezone/left truncation/censoring сохраняются. Предыдущие SQL/CSV, infrastructure/dependencies/billing/cloud settings/Phase1 не изменены; commit/push нет. Работа остановлена после Step4.

Final Step4 verification: existing22 mock safety tests PASS; reproducible documented validation/analysis PASS; curve summary byte-identical; relative links/fingerprints/git diff --check PASS; prior F01–F46 verbatim. Seven requested files only.


## Phase 2.6 — Step 5 Retention Sensitivity: Cohort Anchors — Completed (2026-12-08)

**Steps1–5 Completed; Phase2.6 In Progress; Step6 Validation & Documentation не начат. Requires Validation сохранён; C reported остаётся baseline.** Созданы [SQL26](../sql/phase2/26_retention_sensitivity.sql), [aggregate CSV26](../data/processed/phase2/26_retention_sensitivity.csv), [local comparisonCSV](../data/processed/phase2/26_retention_sensitivity_comparison.csv). Изучены SQL/CSV22–25, methodology, metric definitions, cumulative report; Phase1 не перечитывалась.

Воспроизведены SQL22 A/B/C (earliest valid first_open+minimum valid tied reported date; earliest valid UTC first-touch; earliest reported/UTC activity). O/E/G allowlists, unique user-days и exact-dayD1/D7/D30 сохранены; E/G D0 не требуется. Anchors из полной source history, не re-anchor после UTC window filter. Reported A/C windowJune12–October3; B reported не вычисляется без timezone. PrimaryUTC windowJune13–October2 conservative, не full-day assurance; отдельный UTC_boundary_diagnosticJune12–October3 явно неполнота не проверена. First/lastUTC timestampsJune12 07:00:10.908005/October4 07:01:23.482;115 observedUTCdays и offsets0/+1 не доказывают completeness.

До запуска объявлены32slots×3definitions×3horizons=288 output rows; composite key(basis,scenario,group,anchor,definition,N). Native, pairwiseAC/AB/BC, three-wayABC, matched-date, same-ID calendar controls, explicitB no-inversion и UTC boundary diagnostics разделены.12 fields:10 requested metrics+eligible inversion IDs+single aggregate diagnosticsJSON. ComparisonCSV117 local rows, key(type,basis,group,definition,N), native/common/absolute/relative gaps/exclusions и decomposition NL−NR=(NL−CL)+(CL−CR)+(CR−NR), не причинные эффекты. Zero-denominator rateNULL; все фактические populations непусты.

Native reported A O ratesD1/D7/D30=21.524347/5.577789/2.092474%, IDs4,251/3,998/2,963; C15.796804/7.396164/2.885758%, IDs15,079/14,494/11,782 (exactCSV24). ReportedAC common gapsO+0.047048/−0.025013/−0.067499pp против native+5.727544/−1.818375/−0.793284. UTCnative A IDs4,159/3,921/2,890, O23.395047/5.942362/2.110727%; B5,888/5,608/4,312, O21.484375/6.562054/2.203154%; C14,615/14,040/11,324, O16.544646/6.680912/2.984811%. Все O/E/G counts/rates в methodology/CSV.

UTCthree-way IDs4,147/3,909/2,882; O D1 countsA/B/C968/967/969; D7 all229, D30all61. O/E/G D7/D30 counts/rates совпали для всех anchors. All72 matched rows дают equal paired returns. ReportedAC matched IDs4,239/3,986/2,955; UTCAC4,146/3,908/2,881; UTCAB4,146/3,908/2,882; UTCBC4,819/4,560/3,500. Pairwise и three-way не смешивались. CalendarC same-ID reported-minusUTC gapsO−1.361615/+0.064103/−0.211939pp; это calendar-rule contrast, не mixed-calendar error или causal timezone effect.

NativeB anomalies сохраняются. Explicit inversion exclusion удаляет3,847/3,650/2,762 eligible IDs, оставляет2,041/1,958/1,550 и O17.442430/7.456588/2.516129%. Не correctedgroundtruth. Source34,128 inversions/3,975IDs совпали сCSV22. Before/after/immature first-touch anchors исключены только объявленными eligibility rules, не исправлены/удалены из source.

**4,735 local assertions PASS;0FAIL;24synthetic;53prior SQL/CSV fingerprint checks.** ReportedA/C maturityCSV22, reportedC nativeCSV24/25, anchor diagnosticsCSV22, bounds/G<=E<=O/commondenominators/subset bounds/matched invariants/NULLzero/decomposition/relativepolicy/keys/exportroundtrip проверены. Synthetic: different anchors/native sets, matched dates, repeats, UTC/report return contrast, beforewindow/1970/inversion/consistency, missing/immature, emptycommonNULL, maturezero, exactday, ties, noD0 gate. Reproducible local validation/comparison code и expected/actual сохранены в methodology.

Execution: один mandatory successful Dry Run и **один реальный SELECT**, estimate=actual processed **435,089,198 bytes (0.405208392 GiB)**, billed volume **435,159,040 bytes**. Job `REDACTED_EXECUTION_ID`; log `PUBLIC_LOCAL_ARTIFACTS/phase26_step5_bigquery_log.jsonl` с копией в methodology. Existing safety controls/cache disabled/SELECTgate/intentlog/cap1GiB сохранены. Summary/comparison/декомпозиция локальны. Export только aggregates, без IDs/assignments.

Добавлены F52–F55; F01–F51 сохранены. Prior SQL/CSV, infrastructure/dependencies/cloudsettings/billing/Phase1 не изменены. PowerBI файлы/commit/push/Step6 не выполнялись. Работа остановлена после Step5.

Final Step5 verification:22 existing mock safety tests PASS; reproducible documented validation/comparison PASS; comparisonCSV byte-identical; relative links/fingerprints/git diff --check PASS; F01–F51 verbatim. Seven requested files only.


## Phase 2.6 — Step 6 Final Validation & Documentation — Completed (2026-12-08)

**Phase2.6 Completed for local technical validation and documentation. Retention interpretation Requires Validation.** Created [final validation report](phase2_cohort_retention_validation.md); updated methodology, metric definitions, this progress record and product report. Earlier Step1–5 entries remain historical execution checkpoints.

Scope: all eight CSV22–26 and corresponding SQL; compatible CSV09/10/12/15/16/20; structural/type/key/domain/NULL/bounds/calendar/maturity checks, cross-query reconciliation, invariants, local summary/statistics/sensitivity reproduction, synthetic boundaries and F44–F55 review. No unexplained material discrepancies. C reported remains baseline.

**New register:322 PASS,0 FAIL,7 NOT VERIFIED,3 NOT APPLICABLE** (13 additional synthetic assertions;151 displayed finding-table row checks). Prior validations rerun:409/3,765/9,623/101,721/4,735 assertions PASS, plus22 offline mock safety tests. These are repeated assertions with overlapping coverage, not independent properties. All18/186/117 local summary/comparison rows reproduced byte-for-byte; independent alternate Pearson/Spearman calculations agree. All1,026 overlapping matrix cells,18 summaries,342 D0 counts,32 sensitivity slots and288 keys reconcile. SQL22 B vs strictUTC differences explained by eligibility windows.

NOT VERIFIED independently: per-ID anchor assignment, user-day uniqueness, cross-query identity membership, common/matched ID membership, complete source capture/representativeness and PowerBI runtime. NOT APPLICABLE: mandatory monotonicity of exact-day retention, reconstruction of unweighted cohort means from SQL26 summaries, empirical empty SQL26 populations. Mature cohorts do not guarantee full observation; C is not installation and recorded absence is not proven churn.

PowerBI contract includes every cohort-analysis table/column, grains/keys/types/units/NULLs, additive/semi-additive/non-additive fields, date roles, maturity/definition/scenario/calendar filtering, denominator protection and relationship risks. Preliminary weighted/mean DAX templates documented; **not tested in PowerBI**, no files created.

Execution receipt Step6: **0 BigQuery SELECT;0 Dry Runs;0 bytes processed**. Only local standard-library calculations and existing .venv tests. Previous SQL/CSV, infrastructure/dependencies/cloud settings/billing/Phase1 unchanged. F01–F55 preserved; no F56. No commit/push or Funnel Analysis. Stop after final report.


## Phase 2.7 — Step 1 Funnel Definition & Feasibility — Completed (2026-12-08)

Исходное состояние: ветка `phase-2-floodit`, HEAD `513ac7c`, чистое рабочее дерево. **Phase2.6 остаётся Completed. Phase2.7 In Progress; Step1 methodological preparation Completed; Step2 not started.**

Создана [funnel methodology](phase2_funnel_methodology.md); обновлены metric definitions, этот progress и cumulative product report. Изучены существующие SQL/CSV05–14 (SQL06/07 first-day scope отдельно от whole-period SQL08/13/14), timestamp/duplicate diagnostics, SQL12/22 anchors, SQL17/18 activity/session logic, sessionization/cohort methodology, activity definitions, taxonomy, dictionary, quality report, metric definitions и F19 cumulative report. Phase1 не перечитывалась.

Семь кандидатов имеют полные preliminary contracts: business question, grain/population/entry, ordered stages, numerator/denominator, window hypotheses, repeats, clocks/maturity/censoring, required parameters, supporting evidence и unresolved assumptions. Recorded-open activation, O→G, recorded Normal level progression, Normal same-level и Quickplay same-board-label user paths — Requires Validation. Attempt Outcome и Retry/Recovery at attempt level — Blocked. True acquisition/install conversion и matched-attempt mode conversion также Blocked. Feasible только явно ограниченные descriptive diagnostics, не ordered business funnels.

Confirmed versus assumed event semantics разделены для first_open, всех6 Normal и6 Quickplay start/end/complete/fail/retry/reset labels, level_up, post_score, use_extra_steps и completed_5_levels. level_end не success; retry не автоматически новая попытка; reset не автоматически terminal; board не attempt ID; firebase_screen_id не session ID. Exact event/key coverage и I/D/S types из CSV13 документированы; level0/retry31, incomplete level_complete labels, post_score level/time anomalies и отсутствие joint-row/mapping evidence сохранены. Equal marginal level/value coverage не доказывает одинаковые missing rows.

Предложены closed/ordered/indirect first-entry ID paths с фиксированным elapsed window; open/unordered/direct/recurrent и cross-mode/level трактовки отделены. Same-timestamp bundles не получают выдуманного порядка; repeats/missing starts/unmatched/conflicting outcomes и boundary censoring сохраняются. SQL18 timestamp compression не является sequence input или attempt identifier. Window hypotheses и правила не объявлены эмпирически подтверждёнными.

Локально рассчитаны только12 illustrative emission ratios из CSV05 и unordered recorded G/O presence share из CSV17. Их нельзя называть user/attempt conversion. В methodology сохранён воспроизводимый локальный код. Новые findings не добавлены; F01–F55 сохранены дословно.

Step2 plan only:13 work packages по typed/joint parameters, level/name mapping, board/screen reuse, timestamp ties/payload repeats, direct/indirect transitions, outcome co-emission, retry/reset, activation chronology, maturity и conservation; expected aggregate output contracts и decision gates. Большинство последовательностных проверок потребуют отдельного BigQuery доступа; semantics/true attempt identity могут потребовать instrumentation/domain evidence. SQL27 не создан, Step2 не выполнялся.

Execution receipt: **0 BigQuery SELECT;0 Dry Runs;0 bytes processed**. Только локальные файлы и standard-library arithmetic. Existing SQL/CSV, infrastructure/dependencies/cloud/billing/Phase1 не изменены; no PowerBI files, commit/push. Остановка после итогового отчёта.


## Phase 2.7 — Step 2A preparation: Joint Parameter Coverage & Level Identity (2026-12-08)

historical checkpoint, ветка `phase-2-floodit`, исходное рабочее дерево clean. **Подготовительная часть Completed; эмпирическое выполнение не проводилось. Step2B not started.** Созданы [SQL27](../sql/phase2/27_level_identity.sql), [synthetic tests](../tests/test_phase2_level_identity.py), [preparation note](phase2_level_identity_preparation.md); обновлена funnel methodology и эта запись.

SQL27 сохраняет один source event до per-row validation, без дедупликации, ID/timestamp-фильтров или cross-UNNEST multiplication. Шесть core Normal labels и три generic context labels отдельно. Key presence/non-null/duplicates/conflicts/types/blankness/numeric integrality/0/31 и joint validity; raw typed и normalized numeric mapping с неизменёнными именами; обе FD directions, event-specific/core pool/context pool и месячная reported-calendar consistency. Aggregate-only11-column output; no raw identifiers/event records.

**28 local synthetic tests PASS,11 subtests PASS;22 existing safety tests PASS** (pytest50 passed). SQL13/14 reconciliation и expected schemas/conservation в preparation note. Known source baseline511,802 events; joint coverage/mappings/ambiguities неизвестны до SELECT, не объявлены findings.

**Один успешный Dry Run через unchanged infrastructure:948,401,168 bytes =0.883267417550087GiB; cap1,073,741,824 bytes; cache disabled; US.** Receipt сохранён в preparation note, временный журнал `PUBLIC_LOCAL_ARTIFACTS/phase27_step2a_dry_run.jsonl`. Реальных SELECT0; processed execution bytes0; dry-run actual_bytes_processed/billed=NULL. Нет результата SELECT/CSV. SQL27 SHA и полный текст сохранены в note; дальнейшее выполнение требует отдельного разрешения.

Previous SQL/CSV, infrastructure/dependencies/cloud/billing/Phase1 unchanged. No fake CSV, PowerBI files, unconfirmed finding, Step2B, git add/commit/push. Git commits выполняет пользователь самостоятельно в VSCode Terminal. Stop awaiting actual-execution authorization.


## Phase2.7 Step2A — Execution and offline recovery completed (2026-12-08)

Разрешённый ранее SQL27 выполнен ровно один раз после mandatory DryRun: estimate=processed948,401,168 bytes (0.883267417550087GiB); billed948,961,280 bytes; cap1GiB,US,cache disabled. Job1321a749-265a-4e29-b1a9-e48b06a19e2a. [CSV27 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence):17,109 aggregate rows. Исторический execution receipt сохранён в [results note](phase2_level_identity_preparation.md#executed-step2a-results-and-completed-offline-validation).

Локальная сериализация после SELECT ранее остановилась на tuple dictionary keys. Исправлен [offline validator](../scripts/validate_phase2_level_identity.py): структурированные typed key/value entries, lossless tuples/floats/dates, collision-safe tags, complete round-trip; no skipkeys/string joins/evidence loss/assertion weakening. Добавлены [12 regression tests](../tests/test_phase2_level_identity_registry.py); вместе28 synthetic и22 safety tests:62 PASS,11 subtests PASS. CSV27 checksum before/after75e926f93aa2d58eaf89a20bc53a0d1aeba9a82431db365b9e6c09dbdcf9ba05.

**191,866 PASS;0 FAIL;9 NOT VERIFIED;4 NOT APPLICABLE** в [полном registry — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence),191,879 expected/actual/status/source records. Exact CSV05/13/14 reconciliation, baseline511,802/core232,218, individual/joint coverage, pair/pool/month/representation/dependency mass, temporal flags и schema/keys проверены. Repeated per-row assertions не являются независимыми source proofs.

Joint key/non-null/valid462,309:90.329659% selected /209,626=90.271211% core. Both462,309,level-only48,221,name-only0,neither1,272. Technical anomalies0, levels0/31 retained. All joint-valid mappings are DOUBLE;48,216 INT64-level records have no name; only five DOUBLE-level missing-name cases are completion rows. Storage-related selection is observed association, not cause/MAR. Missing-level/name distribution and exact five unnamed completion levels not reconstructed.

Raw/normalized event-specific/core/context mappings are one-to-one only on joint-valid observed subsets; pools32/32/32 levels/names/pairs, zero ambiguous determinants/affected shares. INT64 joint-valid population is empty: no empirical FD claim. Temporal6,020 rows,1,232 first,4,788 comparisons,0 changed sets; eight gap flags (level_fail11/22,August previous-observed June) do not populate July or prove no renaming. Context pool is not pure Normal mode.

F56/F57 added for confirmed conditional coverage/identity evidence; F01–F55 preserved verbatim. Five planned documents updated. Preliminary level usefulness: candidate content attribute only, Requires Validation; not attempt/global identifier; no linkage reconstruction or Step2B.

**This offline recovery: BigQuery SELECT0;DryRun0;additional processed bytes0;exports0.** SQL27 and existing SQL/CSV/infrastructure/dependencies/Phase1 unchanged. No PowerBI files/git add/commit/push. Git commit выполняет пользователь самостоятельно. Step2A complete; stop awaiting review.


## Phase2.7 Step2B — SQL28 preparation and cost stop (2026-12-08)

Starting branchphase-2-floodit,historical checkpoint (user committed2A). Created [SQL28](../sql/phase2/28_board_screen_identity.sql),[preparation note](phase2_board_screen_identity_preparation.md),[synthetic tests](../tests/test_phase2_board_screen_identity.py);updated funnel methodology/this progress only. Reviewed existing Phase2 sources/dictionary/taxonomy/SQL05/13/14/27 andaggregates;Phase1 not reread.

Board:6 Quickplay labels,expected1,353,499 events. Screen ID/class:34 inventory-supported labels,expected5,697,343 events;disjoint Normal6=232,218,Quickplay6=1,353,499,mode_unknown22=4,111,626;event-specific andfamily pools,no all-family identity pool. Coverage/raw slot/technical validity,joint board-ID-class,mixed numeric normalization,global vsuser-scoped cardinality/reuse/FD,monthly support/exact set changes specified. Aggregate-only13-column output;private user histories never exported. No empirical cardinality/identity finding before execution.

**25 new synthetic tests +22 existing safety tests PASS;9 subtests PASS.** One mandatory Dry Run inUS,cache disabled,cap1GiB:estimate1,142,201,168 bytes=1.0637577325105667GiB,excess68,459,344 bytes. Dry Run validatedSQL;local guard rejectedbudget andstopped. **Real SELECT0;result CSV0;execution processed/billed bytes not incurred (NULL dry-run fields);additional query/Dry Run after cap stop0.** Durable receipt/fingerprint andcompleteSQL in preparation note.

Cost-preserving redesign proposal only:full-history quality/global relations without user column;separate narrow board/user andnumeric-screen/user diagnostics with verified quality/snapshot gates;widest exact user-scoped joint metrics may require separately approved private temporary state if no read-only under-cap design is verified. No highercap,sampling,approximation,date-summed distincts,hashed-user export ormetric omission. No redesign Dry Runs/materialization were performed. SQL28 isnot execution-ready at1GiB;await review.

F01–F57 preserved;no new findings,existingSQL/CSV/infrastructure/dependencies/Phase1 unchanged. No attempt/session reconstruction,Step2C,PowerBI,git add/commit/push. Stop;git commit remainsuser-operated.


## Step2B — Cost Optimization & Read-only Decomposition review (2026-12-08)

Prepared equivalent unified SQL28 optimized variant andSQL28A/B/C/D without changing originalSQL28/previous SQL/CSV. Correlated target-field extraction moved tosource;all technical slots preserved. Unified estimate remains1,142,201,168 bytes (1.0637577325105667GiB). Eight aggregate-only projection Dry Runs account exactly for estimate;user column193,800,000,key534,570,756;dropping checks/suffix substitution/hash shortcuts not accepted.

A quality/global mapping948,401,168 bytes (0.883267417550087GiB) passes cap;B board/user,C screen/user,D exact joint/user each1,142,201,168 blocked. SumA–D4,375,004,672 bytes=4.074540615GiB;not a cost saving. Exact original13 row types mapped;B/C disjoint entities;A/D split five JSON payloads withD supplying user counters. MissingD is unavailable,never zero-filled;full pipeline remainsblocked. [Coverage/reconciliation/schema/snapshot plan](phase2_board_screen_identity_preparation.md#cost-optimization--redesign--measured-review),[offline fragment assembler](../scripts/merge_phase2_board_screen_modules.py).

17 new redesign tests +25 prior board/screen +22 safety tests PASS;11 subtests PASS.13 successful Dry Runs (1 unified,8probes,4modules),US,cache disabled,cap1GiB;over-cap estimates areblocked. **Real SELECT0;result CSV0;temporary staging0;additional execution bytes0.** No source identity/FD empirical findings;F01–F57 unchanged. No infrastructure/dependencies/Phase1/Step2C/PowerBI/git add/commit/push. Stop awaiting redesign review andseparate execution authorization;A onlywould be partial,not completion.

## Step2B — Exact Pipeline Feasibility Review (2026-12-08)

Architecture review only; [decision matrix and prerequisites](phase2_board_screen_identity_preparation.md#exact-pipeline-feasibility-review--no-new-jobs-2026-12-08). Reused existing SQL/CSV, eight projection probes and receipts. No new SQL variant or empirical finding. Historical CSV13 supports STRING-only board and numeric-only screen hypotheses; it does not certify future source invariants. CSV09 covers all5,700,000 historical records with zero invalid dates/suffix mismatches, but no current immutable/common snapshot has been proved.

| Candidate | Bytes / GiB | Evidence and decision |
| --- | --- | --- |
| Original / unified |1,142,201,168 /1.063757733 |previously measured; BLOCKED |
| Existing A–D total |4,375,004,672 /4.074540615 |previously measured; only A passes |
| Gated STRING-only B |1,058,856,744 /0.986137189 |projection arithmetic; requires current quality/snapshot gate and future Dry Run |
| Gated numeric-only C |961,804,378 /0.895750130 |projection arithmetic; retain all numeric validity rules; NOT VERIFIED |
| D with suffix replacing reported date |1,085,201,168 /1.010672346 |conditional arithmetic; still11,459,344 bytes over cap; date equivalence not currently proved |
| Conditional lookup-factorized D |961,804,378 /0.895750130 source projection |requires complete joint-valid set equalities, exact raw/normalized ID→board/class mappings and pinned aggregate lookup; no empirical proof or query preflight |
| Private expiring destination shards |unknown extraction/final-read estimates and total |conditional Sandbox design only; IAM, quota, storage size, source consistency and every cost gate NOT VERIFIED |

Narrow B/C plus existing D still blocked: A+B+C+D projected4,111,263,458 bytes/3.828912469GiB. Conditional factorized route projects3,930,866,668 bytes/3.660904866GiB for A+B+C+D, but no cost acceptance or equivalence claim before gates and actual preflight. All13 row types, exact full-history distincts, user/global FD and temporal counterpart sets remain required. No summed monthly NDV, approximation, omitted validation or zero-filled missing D.

Official Sandbox documentation currently states10GiB **lifetime** storage, not refunded by deletion,1TiB/month processed-query allowance and60-day automatic expiration; DML/streaming unsupported. Named destination writes via SELECT job configuration are distinct from SQL DML; applicability to this account remains conditional. General temporary-table support does not certify this runner: CREATE TEMP TABLE Dry Run unsupported, script preview incomplete, current infrastructure accepts only preflighted single SELECT without destination/session settings. US private expiring shards are more inspectable than script state, but need separately authorized write safety controls, IAM/quota checks, cleanup and per-query estimates; no infrastructure/cloud change made. Detailed official links, storage scenarios and reference cost formulas are in preparation note.

**Decision: full exact pipeline remains BLOCKED / NOT VERIFIED at1GiB.** Recommended next authorization: common-source/version strategy plus A-only gate-validation plan, testing whether a lossless numeric-only D is possible before private storage. A alone is partial. If gates fail, review private destination staging capabilities/IAM/quota and infrastructure design separately. No execution authorization inferred.

**This review: BigQuery jobs0 (SELECT0,DryRun0,metadata SQL0);additional processed bytes0;writes/staging0;result CSV0.** Only preparation note/this progress changed; original SQL/CSV,infrastructure,dependencies,other documents andF01–F57 preserved. No Step2C,PowerBI,git add/commit/push. Stop awaiting review.

## Step2B — SQL28A Gate Validation Preparation (2026-12-08)

[Execution-readiness and exact gate registry design](phase2_board_screen_identity_preparation.md#sql28a-gate-validation-preparation-2026-12-08). Reviewed unchanged A: all-record storage/duplicate/conflicting-slot counters, individual/joint technically-valid populations and weighted raw/normalized pair maps support conservative gate evaluation on A's observed source. G00–G15 specify exact fields, denominators, PASS/FAIL/NOT VERIFIED/N/A rules. Global FD does not prove event-population equality: require independent joint-subset count equalities, both representations, full-period family/event mappings, complete unique lookup and future JOIN conservation.

Source strategy separates table manifest/ETag/lastModifiedTime/schema/count drift indicators from a proved common data version. Planned REST tables.list/get metadata reads create no query jobs, but none were made here. Equal metadata never means snapshot proof. Unchanged wildcard A is not pinned; explicit physical-table AS OF reads at one UTC timestamp are a separate future redesign, conditional on native types, retention/permissions and preflight.2018 suffix age is no guarantee of immutability. Source transfer to later B/C/D remains NOT VERIFIED.

Existing A contract retained in full; no SQL addition necessary for conservative snapshot-local predicates. Source provenance requires an external receipt; future D still requires implementation/unique lookup/user-field/JOIN checks. Optional additive lookup_eligibility output proposed only if stronger population equalities fail; not implemented. Decision matrix distinguishes conditional B/C, conservative lossless D, extra evidence, rejected lookup and conditionally required private staging. No empirical branch marked PASS before A execution.

Created offline gate primitives and20 synthetic test functions covering required mapping/missingness/raw-normalized/population/JOIN/source-version cases. Combined with existing board/screen/redesign/safety suites: **84 PASS,20 subtests PASS**. Helpers are not yet a complete CSV28A validator; full validation/reconciliation and registry plan documented. Confirmed ETag equality remains NOT VERIFIED; raw FD PASS can coexist with normalized FD FAIL; identical duplicate lookup rows cause rejected row multiplication.

SQL28A SHA256 unchanged:77c8fcb1bc444b53777e1a4675cf991ad42090850b1608642f9fcfbdd1c94767; matches existing receipt948,401,168 bytes=0.883267417550087GiB (headroom125,340,656). Receipt durably copied into note. No new Dry Run required because SQL unchanged; any future authorized execution still requires fresh runner preflight,US,cache disabled,cap1GiB.

**A-only observational execution prepared, awaiting separate authorization. Full pipeline BLOCKED / NOT VERIFIED.** This preparation: SELECT0,DryRun0,metadata API0,result CSV0,staging0,additional processed bytes0. Changed preparation note/progress and added offline gate script/tests only. Existing SQL/CSV,infrastructure,dependencies,Phase1,F01–F57 preserved. No Step2C/PowerBI/git add/commit/push. Stop awaiting review and SQL28A execution authorization.

## Step2B — SQL28A observational execution and full offline validation (2026-12-08)

**A-only completed;full exact pipeline BLOCKED / NOT VERIFIED.** One explicit SELECT after fresh mandatory matching preflight948,401,168 bytes (0.883267417550087GiB),US,cache disabled,cap1GiB. Processed948,401,168;billed948,961,280;cache_hit=false;job562167c9-03e1-4a07-bd3c-fcc59af2a522. [Receipt — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence),[full tables/results](phase2_board_screen_identity_preparation.md#sql28a--observational-execution-and-full-offline-validation-2026-12-08).

CSV28A exported57,272,473 aggregate rows,15,077,356,851 bytes (14.041882801GiB);source events5,697,343. SHA256 before/after offline processing36dfff6dde1d0dffa9c8fe529e06f98e5ef1ec6f3bfb7716abccf658888b9250. Initial local wrapper schema assertion expected STRING rather than DATE for reported_month;corrected/regression-tested. Export recovered from SAME completed job with exact disjoint getQueryResults ranges after slow sequential download interruption/partial cleanup. No repeated SELECT or recovery Dry Run.

Complete offline reference and bounded-memory validator added,using already installed DuckDB solely for local aggregate work state (no infrastructure/dependency/cloud-staging change). Final111 tests PASS,24 subtests PASS. [Full registry — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence):20,620 expected/actual/status/source records;technical17,617 PASS/0 FAIL;empirical2,462 PASS,256 FAIL,283 N/A,2 NOT VERIFIED. All57m rows covered by exact schema/type/privacy/NULL-aware-key predicates;CSV05/13 exact baselines/slot/record mass,scope/month/pair/dependency/raw-normalized/temporal checks PASS. No sampling or summed monthly ID cardinalities. Missing user payloads remain absent.

board/class STRING quality clean;screenID STRING/FLOAT0,INT64 5,186,729,DOUBLE383,147.382,325 DOUBLE values fail safe integer bound;822 remain valid;negative signed IDs retained. Key/joint-key5,569,876 vsjoint-valid5,187,551. Normalvalid70,355/232,218;Quick1,268,932/1,353,499;unknown3,848,264/4,111,626. Quickboardvalid1,353,499;84,567 lackID/class. ID→class functional on observed event/family joint-valid subsets;raw/normalized cardinality differences benign with exact pair mass. Quickjoint board S/M/L;ID→board ambiguous529 IDs/13,307 events;conflicts persist event/month. Full missing-ID board distribution,user-scoped diagnostics and common snapshot NOT VERIFIED.

Strict G06/G07 FAILs preserved. Added one-sided joint-only eligibility G06-rel/G07-rel PASS on nonempty contexts;counterpart-only records do not alone disprove a joint-only factorization. G08 still rejects evaluated full-D lookup designs. Conditional B/C storage gates pass only on this read;class-only D partial component remains conditional;alternative exact board/user architecture and source consistency need separate review. Temporal ID→class0 changed among20/192/521 Normal/Quick/unknown comparisons;ID→board3/192;previous-observed gaps retained,no renaming inference.

Preparation,funnel methodology,metric definitions,progress,cumulative report updated;F58/F59 added on validated evidence,F01–F57 preserved verbatim. Original SQL/CSV,Phase1,infrastructure/dependencies unchanged. This task: real SELECT1;fresh DryRun1;B/C/D0;staging0;PowerBI0;git add/commit/push0. No Step2C orattempt reconstruction. Stop awaiting review;no further execution authorized.

## Step2B — Output Cardinality & Artifact Scalability Audit (2026-12-08)

**Offline audit completed;full exact pipeline remains BLOCKED / NOT VERIFIED.** [Exact marginals,all316 combinations,storage probes,contract/architecture matrices and manifest proposal](phase2_board_screen_identity_preparation.md#sql28a--output-cardinality--artifact-scalability-audit-2026-12-08). Only preparation note/this progress changed;no new finding,F01–F59 and G00–G15 evidence preserved.

Exact total57,272,473 output rows;seven marginal totals and316 full dimension combinations independently reconcile. relation_pair22,907,844,global_dependency22,905,084,global_temporal11,456,658 account for99.994959%;other metadata/summary2,887. mode_unknown42,424,324 rows;Quickplay14,419,812;Normal428,337. Event/family scopes34,273,830/22,998,643;month/all_period34,372,556/22,899,917;raw/normalized/not_applicable28,635,258/28,634,838/2,377. Largest six combinations total15,330,720 (26.768043%);top10 44.606043%. Full entity_kind/direction marginals and all316 combinations are in preparation note.

Zero duplicate full NULL-aware keys is the accepted validation result reused on identical SHA256,not inferred from marginals or rerun unnecessarily. Expansion across scopes/representations/periods/relations and materialized derivable FD/temporal rows is intentional;DISTINCT is not a valid compaction.57m output rows do not represent57m source events/users/attempts.

Local free-space snapshots omitted from this public edition. Bounded-memory DuckDB profiling (configured768MB,actual peak RSS/spill not instrumented),no full work database or full conversion.6,008 bottom-hash stratified sample rows:CSV1,949,024 bytes in memory;gzip level6 117,635;Parquet ZSTD119,020;SNAPPY208,358. Exact gzip and both typed Parquet round trips PASS. Existing DuckDB2.0.1 provided native Parquet;pyarrow/fastparquet absent,no dependency installed. Probe Parquet files retained under/tmp,no existing file deleted. Full compressed sizes/peak conversion resources NOT VERIFIED;sample ratios/nonrepresentative naive extrapolations are not production forecasts.

CSV remains15,077,356,851 bytes,SHA25636dfff6dde1d0dffa9c8fe529e06f98e5ef1ec6f3bfb7716abccf658888b9250 before/after. Git status:untracked,not staged,not ignored;current .gitignore does not protect it. Recommend separately approved precise ignore/artifact ownership policy and private immutable evidence storage with manifest;no Git-index/ignore/move/upload/deletion performed. Ordinary GitHub100MiB and plan-specific LFS2/4/5GB limits do not accommodate this original;full compressed size/plan unverified.

| Layer / issue | Audit decision |
| --- | --- |
| Full evidence |Keep originalCSV/receipt/registry immutable;manifest proposal includes path,SHA,size,rows,SQLSHA,job/provenance/source-version status. No actual migration. |
| Canonical exact evidence |Propose22,907,844 pair facts+2,377 metadata=22,910,221 records;derive34,362,252 dependency/summary/temporal rows exactly.59.997849% fewer stored logical rows is not a measured byte reduction. |
| Preserve nonadditive evidence |Keep all event/family,allperiod/month,raw/normalized pair records and reported_dates;date/ID unions cannot generally be recovered by adding marginal counts. |
| Reporting |Propose3,063 heterogeneous metadata/summary/existing temporal-summary records;per-ID metrics retained in reconstructable full evidence. No new reportingCSV. |
| Privacy |High-cardinality screen IDs/monthly singleton aggregates are linkable;no raw user IDs does not guarantee anonymity. Compression is not anonymization;no public upload. |
| B/C/D implications |B output unknown;under identical A source/eligibility C entity_value would have20,019,212 rows,D shared fragments57,270,318 plus user histograms. Conditional contract calculations,not executed B/C/D results. |
| Operational gates |1GiB scan cap unchanged;result materialization/download/local exact joins/repository storage are additional independent gates. Existing in-memory merger not proven scalable to57m keys. No B/C/D redesign. |

Next review:artifact location/ownership and precise repository exclusion policy,then bounded canonical-Parquet/reconstruction prototype with exact keys/types/NULLs/all-metric checks;measure before any full conversion. Common-source/user-metric/board-lookup blockers remain. This audit:BigQuery jobs0,DryRuns0,BigQuery SELECT0,additional processed bytes0,staging0,full conversion0,reportingCSV0,dependency installation0,file deletion0,git add/commit/push0. No Step2C/PowerBI. Stop for review.

## Step2B — Bounded Canonical-Format Prototype completed (2026-12-09)

[Canonical schema/selection/reconstruction results](phase2_board_screen_identity_preparation.md#bounded-canonical-format-prototype--completed-checkpoint-2026-12-09),[code](../scripts/prototype_phase2_board_screen_canonical.py),[tests](../tests/test_phase2_board_screen_canonical.py),[saved receipt — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence). Transport recovery verified the already successful checkpoint;no active prototype/pytest process,manifests agree,canonical hashes and current original CSV hash pass. Successful execution/format benchmarks/tests were not repeated;remaining documentation and safety checks completed.

Added exact anchored ignore `/unavailable:28a_board_screen_identity.csv`;git check-ignore PASS,CSV now ignored/untracked/not staged. CSV05/13 unaffected;no Git-index change. Existing source remains in place and unchanged.

Deterministic closed sample:all2,377 metadata rows plus complete event contexts level_end,level_reset_quickplay,in_app_purchase and Normal-family context __NORMAL__,all existing months/all_period,raw/normalized. **491,368 rows under500,000 cap**,all8 row types/all3 families/both scopes/periods/representations;not representative. Memory512MB DuckDB/two threads,CSV budget256MiB;disk237,568,000,000 bytes free before writes. Canonical Parquet reloaded for reconstruction:222 contexts,2,377 metadata,195,576 pair facts. Preserve exact strings,types,NULLs and independently stored reported_dates;no summed distinct-date unions.

**491,368 reconstructed records;0 schema/key/type/value/cardinality mismatches.13 tests PASS,3 subtests PASS.** Includes raw/normalized collisions,wide signed INT64 strings,NULL/boolean versusnumeric,missing counterparts,duplicate handling,JOIN multiplication,temporal gaps/first observations and all4 format round trips. No mismatch-driven data adjustment.

| Bounded artifact | Measured bytes |
| --- | ---: |
| Original selected-record CSV |127,339,207 |
| gzip CSV,level6 |5,644,586 |
| Same-record Parquet ZSTD level3 |4,352,787 |
| Same-record Parquet SNAPPY |8,536,735 |
| Canonical3-file ZSTD bundle,exactly reconstructable |1,895,976 |

Four format measurements use the same491,368-record set;canonical bundle has a different physical schema/record count and is reported separately. All round trips PASS. Sizes/ratios are sample-only,not full-file forecasts. Private artifacts retained underPUBLIC_LOCAL_ARTIFACTS/sql28a_canonical_prototype_v1;no source file or prototype output deleted. Full CSV28A15,077,356,851 bytes,SHA25636dfff6dde1d0dffa9c8fe529e06f98e5ef1ec6f3bfb7716abccf658888b9250 before/after/recovery.

G00–G15/F01–F59 unchanged;no new finding. Full pipeline BLOCKED / NOT VERIFIED;source transfer,user-scoped evidence,board lookup and full-scale resource/storage/merge blockers remain. Next:review bounded contract,then separately authorize any larger bounded/sharded trial/durable private storage plan. No full conversion authorized. Changed .gitignore,prototype code/tests/receipt,preparation/progress only;earlier working-tree changes retained. BigQuery jobs0,DryRuns0,BigQuery SELECT0,B/C/D0,cloud staging0,dependencies0,Step2C0,PowerBI0,git add/commit/push0. Stop for review.


## Step2B — Sharded Canonical-Format Trial (2026-12-09)

[Plan/reconstruction/resource details](phase2_board_screen_identity_preparation.md#sharded-canonical-format-trial--bounded-result-2026-12-09),[data manifest — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence),[review/resource receipt — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence). **Bounded trial PASS;full pipeline BLOCKED / NOT VERIFIED.** Earlier491,368-row format benchmarks not repeated.

Deterministic complete groups:Normal family;Quickplay complete/retry/reset;mode-unknown post_score;all2,377 metadata rows. **1,968,235 original CSV aggregate rows under2m cap**;786,432 canonical pair facts,5 logical groups×4 physical parts. Hash routing keeps exact keys and gathers complete logical sets before FD/temporal reconstruction. No arbitrary truncation or inferred date union. Global compare **1,968,235 rows,0 schema/type/key/NULL/value/cardinality mismatches**.

Cross-part proof:1,054 split determinant groups,592 ambiguities hidden by local-part checks;476 of602 repeated histories span physical parts.798 temporal comparison rows/4 gap flags preserved.20 raw/normalized collision groups have nonadditive reported-date counts,16 cross-part;date-bound violations0. Actual DATE membership sets unavailable;counts retained exactly,synthetic overlapping unions tested. Engineering group counts are not user/attempt metrics.

Initial unpartitioned comparison OOM at512MB allocator limit aftergroup0 committed;no data mismatch. Original plan/failure retained. Separate revision002 frees only transient engine work and uses16 full-output-key comparison buckets with unchanged exact predicates. Same source/groups/routing,old commits reused. Real incomplete group1 and intentional uncommitted group2 attempts preserved;new attempts complete. Final no-op resume REUSED all5,executed none;all29 data artifacts size/SHA/mtime unchanged. New tests10 PASS. Pre-input-seal recovery not certified.

| Measured artifact/resource | Actual |
| --- | --- |
| Selected-input Parquet | 18747623 |
| Sharded canonical bundle | 8421520 |
| Reconstructed derivatives+shared metadata bytes | 21384518 |
| Peak process RSS bytes,all runs | 780812288 |
| Observed work/spill apparent-byte peak | 438874112 |
| Observed complete trial-directory apparent-byte peak | 471736441 |
| Active seconds including failed attempt | 547.845024 |
| Active successful-run seconds | 500.134209 |

Local free-space and machine-memory snapshots omitted from this public edition. DuckDB512MB/two threads,OS RSS measured independently. Disk sampling100ms+endpoints,apparent lengths not exact allocated-block peak;calendar time includes repair/operator pauses. Sample compressed sizes/time are not full-file forecasts. Private/tmp artifacts/work/attempts retained;no source deletion/move/modification.

Source CSV unchanged15,077,356,851 bytes,SHA25636dfff6dde1d0dffa9c8fe529e06f98e5ef1ec6f3bfb7716abccf658888b9250. Full57m-row conversion,largest-group scaling,durable storage,common source,user scope and B/C/D remain NOT VERIFIED. Next:review revision/recovery/resources,then separately authorize any largest-group or full-scale plan. G00–G15/F01–F59 preserved;no new finding. BigQuery jobs/DryRuns/SELECT0,full conversion0,originalCSV deletion/modification0,dependencies0,B/C/D0,cloud staging0,Step2C/PowerBI0,git add/commit/push0. Stop for review.


## Intermediate portfolio checkpoint — 2026-12-16

Recorded-open activation SQL29–30 accepted COMPLETE; F60–F65 and aggregate arithmetic published within measurement limits. SQL31 preparation/differential synthetic validation complete, but both Dry Runs1130801168 bytes exceed1GiB; NOT EXECUTED. SQL28A scalability research retained in reviewed summaries and methodological journal; full exact pipeline BLOCKED/NOT VERIFIED. Native/suspend/budget/historical-integration/largest-group engineering DEFERRED. Existing public content/English documentation retained. Private operational records/high-cardinality evidence/extreme single observations excluded. No BigQuery query was run for publication. See [checkpoint, availability and tests](phase2_intermediate_publication.md). Full localization/Power BI/final portfolio release remain separate.
