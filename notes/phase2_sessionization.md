# Phase 2.5 — Session Reconstruction and Timeout Sensitivity

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


Обновлено 2026-12-07: **Phase 2.5 Completed**; шаги 1–6 выполнены. Session metrics и Recorded Engagement Time сохраняют **Requires Validation**. Исторические checkpoints ниже относятся к состоянию на момент соответствующего шага. Ниже сохранён исторический baseline шага 2; результаты шага 3 приведены в отдельном разделе.

Шаг 2 выполнен 2026-12-07. Статус session metrics: **Requires Validation**. Шаг 2 выполнен; Phase 2.5 в целом не объявлена завершённой. Timeout 30 минут — рабочее предположение, не доказанная естественная граница визита.

## Контракт и методология

Источник: `firebase-public-project.analytics_153293282.events_*`, суффиксы `20180612`–`20181003`, включительно. Observed включает любые события; Engagement и Gameplay используют неизменённые baseline-v1 allowlists из [activity definitions](phase2_activity_definitions.md) и [SQL 17](../sql/phase2/17_event_gap_analysis.sql). Состав CTE events, включая фильтры, сверён с SQL 17 посимвольно после удаления внешнего пробельного оформления.

Сохраняются непустые ненулевые opaque ID и положительные представимые timestamps. TRIM проверяет пустоту, но не изменяет идентичность. Период ограничен суффиксами таблиц, а не датой UTC timestamp. Никакого дополнительного отсечения timestamp на календарной границе нет. Ранее подтверждено отсутствие невалидных ID/timestamps; итоговые события и ID полностью совпали с SQL 17.

1. Отбор O/E/G применяется **до оконных функций**; UNION ALL сохраняет отдельные потоки.
2. События агрегируются до `activity_definition × user_pseudo_id × event_timestamp`, с `COUNT(*) AS event_count`. Это сжатие timestamp ties с сохранением веса, а не удаление duplicate candidates. Все исходные строки остаются учтёнными.
3. LAG получает предыдущий уникальный timestamp в потоке определения и ID за весь период. Нет разделения по полуночи, event_date или таблице.
4. CASE WHEN помечает первое наблюдение или строго `gap > 1800000000` микросекунд. Ровно 30 минут остаются внутри сессии. Порог задаёт максимальную паузу между соседними наблюдениями, а не максимальный span сессии.
5. Накопительный SUM назначает session_number, начиная с 1 отдельно для каждого определения и ID.
6. GROUP BY собирает сессии: MIN/MAX timestamp, **SUM(event_count)**, span=(MAX−MIN)/1000000.0, singleton=SUM(event_count)=1. Номер, начало, конец и флаги остаются только внутри запроса.
7. Первая и последняя наблюдаемые сессии помечаются отдельно для каждого определения/ID. Это **потенциальная цензура границами наблюдения**, а не доказанная неполнота: отсутствие контекста не позволяет установить истинные начало/конец. Последняя определяется максимальным session_number.
8. Потенциально цензурированные сессии считаются через `COUNTIF(first OR last)`. У ID с единственной сессией оба флага истинны, но сессия считается один раз.

**Базовые показатели включают все singleton и все потенциально цензурированные сессии**, включая их нулевые spans и события. Это явно заменяет для SQL 18 прежнее предложение в metric definitions исключать крайние сессии из primary span summaries. Предыдущий файл определений не изменён. Здесь реализованы три O/E/G-варианта; прежнее E-only предложение не ограничивает этот шаг. На шаге 2 варианты 15/60 минут не рассчитывались; они добавлены на шаге 3 ниже.

## Знаменатели и смысл метрик

- unique_users — точное число pseudonymous ID с подходящими событиями в данном потоке, не люди.
- total_events — сумма events_in_session; total_sessions — число восстановленных сессий.
- sessions_per_user_over_period = total_sessions / unique_users за весь период, не за день и не только среди многосессионных ID.
- events_per_session = total_events / total_sessions; single_event_session_share = single_event_sessions / total_sessions.
- zero_span_sessions имеют одинаковое начало и конец; в общем случае могут содержать несколько tied events. В этой выборке их число совпало с singleton во всех трёх потоках.
- total_session_span_seconds — сумма spans; mean = total span / **все** сессии. Медиана/P90/P95/P99 оцениваются APPROX_QUANTILES(...,100), с весом одна сессия, не один ID и не одно событие. Перцентили приближённые; среднее, сумма и максимум не являются приближёнными квантилями. FLOAT64 допускает малую погрешность суммирования.
- SAFE_DIVIDE возвращает NULL при нулевом знаменателе; в полученном результате таких случаев нет. Экстремумы/квантили пустого набора не превращаются в ноль.
- first_observed_sessions и last_observed_sessions должны равняться unique_users. Объединение = first + last − число ID с одной сессией; оно не равно автоматически 2×unique_users.

**Reconstructed sessions**, recorded `session_start` events, **session span** и фактическое engagement time — разные сущности. Исторический инвентарь содержит 74 353 session_start emissions у 12 261 ID; это не session IDs и не контрольная сумма реконструкции. Span — расстояние между первым и последним сохранёнными событиями, включает внутренние паузы и не учитывает время после последнего события. Singleton span=0 не доказывает нулевое взаимодействие. engagement_time_msec не рассчитывался и не использовался.

## Полный агрегированный результат

Все spans — секунды, доли — 0..1. Только 3 строки и 20 столбцов, без ID или строк отдельных сессий.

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

## Аналитические выводы

- **F22:** при одном рабочем timeout получены 90 131 / 75 603 / 75 266 reconstructed sessions (O/E/G); 5.9394 / 6.1376 / 6.1774 на ID за период. Меньшее число сессий вместе с большим числом сессий на ID возможно из-за изменения обоих компонентов. Это не сравнение фиксированной популяции. Универсальная монотонность количества сессий между allowlists не предполагается: удаление промежуточного события способно разделить последовательность, а удаление всех событий ID — убрать его сессии.
- **F23:** средние spans 625.62 / 613.49 / 601.98 с против медиан 248.89 / 242.43 / 231.96 с показывают правый хвост. Максимумы 21 183.12 / 21 076.13 / 21 076.13 с превышают 30 минут: длинная цепочка с допустимыми соседними паузами сохраняется целой. Это не фактическое активное время и не свидетельство непрерывной игры.
- **F24:** singleton shares 8.6607% / 2.4774% / 10.0829%. Engagement и Gameplay существенно различаются, несмотря на близкие общие session counts: добавленные E-события могут менять наполнение/связность и охват. Без matched-ID/session linkage нельзя приписать всю разницу конкретному механизму или качеству продукта.
- **F25:** 23 273 / 18 666 / 18 464 сессии потенциально затронуты границами (25.8213% / 24.6895% / 24.5317%). Пересечение first/last соответствует 7 077 / 5 970 / 5 904 ID с одной сессией. Флаги показывают неопределённость контекста; базовые показатели их включают, это не оценка частоты доказанно неполных визитов.

## Валидация

**70 проверок пройдены**: 18 синтетических/структурных и 52 проверки агрегатов. Эти проверки подтверждают реализацию в указанном объёме, не валидируют поведенческую семантику.

Контроль session counts: Observed 15175+74956=90131; Engagement 12318+63285=75603; Gameplay 12184+63082=75266. Timestamp ties сохраняются через event_count; после всех группировок total_events совпал с SQL 17 (5700000 / 1979914 / 1874246), где zero_gaps=290/154/152. Равенство totals — агрегатная сверка сохранения, не повторный доступ к индивидуальным событиям.

Span неотрицателен по конструкции MIN/MAX; дополнительно проверены неотрицательность агрегатов, порядок квантилей и синтетические случаи. Индивидуальные spans не экспортировались и независимо локально не пересчитывались. Перцентили проверены на порядок/границы, не на точное воспроизведение. Boundary union проверен по SQL OR, синтетическим случаям и арифметическим границам; число ID с одной сессией выведено из агрегатов, не получено отдельным независимым запросом.

Синтетические входы ниже — микросекунды, один ID и одно определение на пример. Это искусственные данные, не исходные ID.

| Пример | Timestamps | Ожидаемые events_in_session | Проверенный результат |
|---|---|---|---|
| Ровно 30 минут | 1, 1800000001 | [2] | одна сессия |
| Более 30 минут | 1, 1800000002 | [1,1] | две сессии |
| Timestamp ties | 1,1,1 | [3] | одна сессия, span=0, не singleton |
| Полночь | 86399000000,86401000000 | [2] | одна сессия через полночь |
| Одно событие | 1 | [1] | singleton, span=0, first=last; union=1 |

Для каждого случая проверены counts, неотрицательные spans и отсутствие двойного подсчёта boundary union. Дополнительно искусственный поток O=[1,1200000001,2400000001] даёт одну сессию, а E=[1,2400000001] — две: это контрпример универсальной монотонности.

Полный журнал локальных проверок:

- PASS: synthetic exact30: sessions and counts
- PASS: synthetic exact30: nonnegative spans
- PASS: synthetic exact30: boundary union
- PASS: synthetic over30: sessions and counts
- PASS: synthetic over30: nonnegative spans
- PASS: synthetic over30: boundary union
- PASS: synthetic ties: sessions and counts
- PASS: synthetic ties: nonnegative spans
- PASS: synthetic ties: boundary union
- PASS: synthetic midnight: sessions and counts
- PASS: synthetic midnight: nonnegative spans
- PASS: synthetic midnight: boundary union
- PASS: synthetic singleton: sessions and counts
- PASS: synthetic singleton: nonnegative spans
- PASS: synthetic singleton: boundary union
- PASS: synthetic ties: multiple events zero span
- PASS: no universal cross-definition session monotonicity
- PASS: baseline-v1 source filters and allowlists unchanged
- PASS: three unique activity definitions
- PASS: Observed total_events matches SQL17
- PASS: Observed unique_users matches SQL17
- PASS: Observed session count identity and expected
- PASS: Observed all source events including ties conserved
- PASS: Observed singleton <= zero-span <= sessions
- PASS: Observed sessions_per_user_over_period denominator
- PASS: Observed events_per_session denominator
- PASS: Observed single_event_session_share denominator
- PASS: Observed mean_session_span_seconds denominator
- PASS: Observed share bounds
- PASS: Observed ordered nonnegative span quantiles
- PASS: Observed nonnegative numeric metrics
- PASS: Observed first = last = unique users
- PASS: Observed boundary union and overlap bounds
- PASS: Observed timeout 30
- PASS: Observed zero-span excess bounded by tied events
- PASS: Observed mean within max
- PASS: Engagement total_events matches SQL17
- PASS: Engagement unique_users matches SQL17
- PASS: Engagement session count identity and expected
- PASS: Engagement all source events including ties conserved
- PASS: Engagement singleton <= zero-span <= sessions
- PASS: Engagement sessions_per_user_over_period denominator
- PASS: Engagement events_per_session denominator
- PASS: Engagement single_event_session_share denominator
- PASS: Engagement mean_session_span_seconds denominator
- PASS: Engagement share bounds
- PASS: Engagement ordered nonnegative span quantiles
- PASS: Engagement nonnegative numeric metrics
- PASS: Engagement first = last = unique users
- PASS: Engagement boundary union and overlap bounds
- PASS: Engagement timeout 30
- PASS: Engagement zero-span excess bounded by tied events
- PASS: Engagement mean within max
- PASS: Gameplay total_events matches SQL17
- PASS: Gameplay unique_users matches SQL17
- PASS: Gameplay session count identity and expected
- PASS: Gameplay all source events including ties conserved
- PASS: Gameplay singleton <= zero-span <= sessions
- PASS: Gameplay sessions_per_user_over_period denominator
- PASS: Gameplay events_per_session denominator
- PASS: Gameplay single_event_session_share denominator
- PASS: Gameplay mean_session_span_seconds denominator
- PASS: Gameplay share bounds
- PASS: Gameplay ordered nonnegative span quantiles
- PASS: Gameplay nonnegative numeric metrics
- PASS: Gameplay first = last = unique users
- PASS: Gameplay boundary union and overlap bounds
- PASS: Gameplay timeout 30
- PASS: Gameplay zero-span excess bounded by tied events
- PASS: Gameplay mean within max

## Выполнение и объёмы

Существующий `src/floodit_bigquery.py` использован без изменений: create_client, dry_run, execute_query(allow_execution=True), export_results. Проект YOUR_EXECUTION_PROJECT_ID, US; maximum_bytes_billed=1073741824 (1 GiB), cache отключён. Выполнен **ровно один реальный SELECT**, без повторов и дополнительных BigQuery SQL.

Первый локальный Dry Run без сетевого доступа ожидал ответа и был остановлен, не отправляя реальное задание. После предоставления сетевого доступа успешны три Dry Run: первоначальный preflight, preflight скрипта запуска и обязательный внутренний preflight модуля; каждый оценил 332489198 байт. Dry Run не является обработкой данных рабочего запроса.

- estimated_bytes = actual_bytes_processed = **332489198** байт = **317.086408615 MiB = 0.309654696 GiB**.
- actual_bytes_billed = **333447168** байт = 318 MiB. Это объём, сообщённый BigQuery, не доказательство денежного списания.
- job ID: **REDACTED_EXECUTION_ID**, execution_succeeded.
- Журнал выполнения: `PUBLIC_LOCAL_ARTIFACTS/phase25_session_bigquery_log.jsonl`.
- Проверочный скрипт текущей рабочей сессии: `PUBLIC_LOCAL_ARTIFACTS/phase25_step2_validate.py`; полный список проверок выше сохраняется в репозитории.

## SUM OVER — объяснение на русском

`SUM(is_new_session) OVER (PARTITION BY activity_definition, user_pseudo_id ORDER BY event_timestamp ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)` — накопительная сумма признака начала сессии. PARTITION BY начинает отдельный счётчик для каждой пары «определение активности + ID». ORDER BY задаёт хронологию. ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW включает все строки от начала этого потока до текущей включительно. Каждый флаг 1 увеличивает номер сессии; флаг 0 оставляет прежний. Например, флаги [1,0,0,1,0] дают номера [1,1,1,2,2]. В отличие от GROUP BY, оконная функция сохраняет строки timestamps; следующая GROUP BY объединяет их в сессии. Предварительная агрегация ties делает порядок timestamps уникальным внутри partition и сохраняет число событий через event_count.

## Ограничения и остановка

Обфусцированная демонстрационная выборка с неизвестным отбором и ровно 50 000 строк/день не доказывает полноту, случайность или репрезентативность. Пропущенные события могут разрывать последовательности; фоновые O-события — соединять паузы; строгие E/G — пропускать реальное взаимодействие. O/E/G имеют разные популяции и не являются независимыми группами. Pseudonymous ID не равен человеку или установке. UTC используется только как абсолютная шкала timestamps; property timezone не установлен. Нет внешнего session ground truth или проверенного session ID. Крайние сессии потенциально цензурированы, и включение их в baseline влияет на интерпретацию spans. 30 минут остаются рабочей конвенцией; session metrics — Requires Validation.

Предыдущие SQL/CSV, Phase 1, инфраструктура, зависимости, биллинг и облачные настройки не изменялись. На шаге 2 анализ 15/60 минут, retention, funnel, revenue и engagement_time_msec не выполнялся; sensitivity 15/60 добавлена на шаге 3 ниже. Power BI, commit и push не создавались/не выполнялись. Работа остановлена после шага 2.

## Источники

[SQL 18](../sql/phase2/18_session_reconstruction.sql) · [CSV 18](../data/processed/phase2/18_session_reconstruction.csv) · [SQL 17](../sql/phase2/17_event_gap_analysis.sql) · [CSV 17](../data/processed/phase2/17_event_gap_analysis.csv) · [Metric definitions (предложение до этого шага)](phase2_metric_definitions.md) · [Activity definitions baseline-v1](phase2_activity_definitions.md) · [Накопительный отчёт](../reports/phase2_product_analytics_report.md)


## Step 3 — Session Timeout Sensitivity Analysis (2026-12-07)

Шаг 3 выполнен; Phase 2.5 в целом остаётся In Progress. **Session metrics: Requires Validation**. Утверждения выше «15/60 минут не рассчитывались» и «остановка после шага 2» относятся только к историческому состоянию шага 2 и заменены данным обновлением. Результаты F22–F25 и CSV 18 сохранены без изменения; приблизительные квантили из нового выполнения не заменяют исторические оценки молча.

[SQL 19](../sql/phase2/19_session_timeout_sensitivity.sql) / [CSV 19](../data/processed/phase2/19_session_timeout_sensitivity.csv)

### Контракт SQL 19 и объяснение CROSS JOIN / UNNEST

SQL 19 наследует SQL 18 без изменения baseline-v1 allowlists, фильтров, периода, timestamp ties и duplicate-candidate policy. Все singleton и потенциально boundary-censored сессии включены. Сохраняются все 20 показателей/полей CSV 18 для девяти сценариев. Все spans — секунды, экспортируемая singleton share — 0..1. Доли и средние используют все сессии своего определения и timeout за полный период.

`UNNEST([15, 30, 60])` разворачивает массив из трёх чисел в три строки одного столбца `timeout_minutes`. `CROSS JOIN` — декартово соединение: каждой строке предыдущего набора сопоставляются все три строки порогов. Например, строка timestamp с уже рассчитанным previous_timestamp порождает варианты timeout=15, 30 и 60 с теми же timestamp, previous_timestamp и event_count. Это намеренное расширение сценариев, а не три события внутри одного сценария; нельзя складывать total_events девяти сценариев как непересекающиеся исходные события.

Расширение выполняется **после LAG** по уникальным timestamps, поэтому на уровне структуры SQL предыдущие timestamps не рассчитываются заново для каждого порога. Физический план исполнения выбирает BigQuery. Строгое условие `gap > timeout_minutes * 60 * 1000000` применяется в целых микросекундах. Ровно 15/30/60 минут остаются внутри соответствующей сессии. Нет разделения по полуночи. `timeout_minutes` включён в PARTITION BY накопительной SUM и MAX для last flag, в GROUP BY сессий и итоговых агрегатов. First flag `session_number=1` относится к уже независимо пронумерованным сценариям.

### Все девять сценариев: полный агрегированный результат

### Observed
| Metric | 15 min | 30 min | 60 min |
|---|---:|---:|---:|
| timeout_minutes | 15 | 30 | 60 |
| unique_users | 15175 | 15175 | 15175 |
| total_events | 5700000 | 5700000 | 5700000 |
| total_sessions | 95880 | 90131 | 83541 |
| sessions_per_user_over_period | 6.31828665568369 | 5.939439868204284 | 5.505172981878089 |
| events_per_session | 59.449311639549435 | 63.24128213378305 | 68.22997091248608 |
| single_event_sessions | 9218 | 7806 | 6600 |
| single_event_session_share | 0.0961410095953275 | 0.0866072716379492 | 0.07900312421445757 |
| zero_span_sessions | 9218 | 7806 | 6600 |
| total_session_span_seconds | 48937805.46782598 | 56387650.17923299 | 73994789.31899501 |
| mean_session_span_seconds | 510.4068154758655 | 625.618823481743 | 885.7302320895728 |
| median_session_span_seconds | 233.711003 | 248.82201 | 269.105029 |
| p90_session_span_seconds | 1247.925121 | 1627.715994 | 2460.802008 |
| p95_session_span_seconds | 1895.982012 | 2442.969058 | 3853.260024 |
| p99_session_span_seconds | 3973.772178 | 5087.165026 | 8109.489017 |
| max_session_span_seconds | 21183.124252 | 21183.124252 | 79183.714003 |
| first_observed_sessions | 15175 | 15175 | 15175 |
| last_observed_sessions | 15175 | 15175 | 15175 |
| potentially_boundary_censored_sessions | 23411 | 23273 | 23095 |
| potentially_boundary_censored_share (local) | 0.244169795578 | 0.258213045456 | 0.276451083899 |

### Engagement
| Metric | 15 min | 30 min | 60 min |
|---|---:|---:|---:|
| timeout_minutes | 15 | 30 | 60 |
| unique_users | 12318 | 12318 | 12318 |
| total_events | 1979914 | 1979914 | 1979914 |
| total_sessions | 79820 | 75603 | 70947 |
| sessions_per_user_over_period | 6.4799480435135575 | 6.137603507062835 | 5.759620068192889 |
| events_per_session | 24.804735655224256 | 26.18829940610822 | 27.906944620632302 |
| single_event_sessions | 2099 | 1873 | 1658 |
| single_event_session_share | 0.02629666750187923 | 0.024774149173974577 | 0.023369557557049628 |
| zero_span_sessions | 2099 | 1873 | 1658 |
| total_session_span_seconds | 40911584.39489499 | 46381847.774786025 | 58575227.72822797 |
| mean_session_span_seconds | 512.5480380217365 | 613.4921600305014 | 825.6195149650866 |
| median_session_span_seconds | 229.776008 | 242.456027 | 257.293204 |
| p90_session_span_seconds | 1259.751166 | 1586.037979 | 2295.072011 |
| p95_session_span_seconds | 1913.081041 | 2408.786123 | 3662.062997 |
| p99_session_span_seconds | 3924.374083 | 5049.005027 | 7482.871071 |
| max_session_span_seconds | 18620.672243 | 21076.13225 | 33534.937054 |
| first_observed_sessions | 12318 | 12318 | 12318 |
| last_observed_sessions | 12318 | 12318 | 12318 |
| potentially_boundary_censored_sessions | 18748 | 18666 | 18552 |
| potentially_boundary_censored_share (local) | 0.234878476572 | 0.246894964486 | 0.261490972134 |

### Gameplay
| Metric | 15 min | 30 min | 60 min |
|---|---:|---:|---:|
| timeout_minutes | 15 | 30 | 60 |
| unique_users | 12184 | 12184 | 12184 |
| total_events | 1874246 | 1874246 | 1874246 |
| total_sessions | 79491 | 75266 | 70620 |
| sessions_per_user_over_period | 6.524212081418254 | 6.177445830597505 | 5.79612606697308 |
| events_per_session | 23.578090601451738 | 24.901628889538436 | 26.5398753894081 |
| single_event_sessions | 8163 | 7589 | 6958 |
| single_event_session_share | 0.10269087066460354 | 0.1008290596019451 | 0.09852732936845086 |
| zero_span_sessions | 8163 | 7589 | 6958 |
| total_session_span_seconds | 39834292.66752699 | 45308351.27595903 | 57468239.643987976 |
| mean_session_span_seconds | 501.11701535427915 | 601.9763409236442 | 813.7671997166244 |
| median_session_span_seconds | 219.843994 | 232.072993 | 246.741115 |
| p90_session_span_seconds | 1248.908058 | 1576.912061 | 2280.411992 |
| p95_session_span_seconds | 1899.524006 | 2405.945963 | 3648.435005 |
| p99_session_span_seconds | 3912.271019 | 5016.261035 | 7480.469992 |
| max_session_span_seconds | 18620.672243 | 21076.13225 | 33534.937054 |
| first_observed_sessions | 12184 | 12184 | 12184 |
| last_observed_sessions | 12184 | 12184 | 12184 |
| potentially_boundary_censored_sessions | 18544 | 18464 | 18353 |
| potentially_boundary_censored_share (local) | 0.233284271175 | 0.245316610422 | 0.259883885585 |

### Сравнение с 30 минутами по локальному CSV 19

Δ = metric(timeout) − metric(30); relative Δ% = 100×Δ / metric(30). Для долей абсолютное изменение в процентных пунктах = 100×Δ доли, а относительное процентное изменение считается отдельно. Baseline для всех сравнений — **30 минут из этого же CSV 19**, включая приближённые квантили. Расчёты выполнены по неокруглённым значениям; таблицы округлены для чтения. pp = процентные пункты. Полные исходные значения выше позволяют восстановить абсолютное изменение доли в шкале 0..1, разделив pp на 100.

### Observed — 15/60 versus 30

| Metric | 30-minute baseline | 15 − 30: absolute | Relative % | 60 − 30: absolute | Relative % |
|---|---:|---:|---:|---:|---:|
| Total sessions | 90,131 | +5,749 | +6.3785% | -6,590 | -7.3116% |
| Sessions / ID over period | 5.9394 | +0.3788 | +6.3785% | -0.4343 | -7.3116% |
| Events / session | 63.2413 | -3.7920 | -5.9960% | +4.9887 | +7.8883% |
| Mean span, s | 625.62 | -115.21 | -18.4157% | +260.11 | +41.5767% |
| Median span, s (approx.) | 248.82 | -15.11 | -6.0730% | +20.28 | +8.1516% |
| P90 span, s (approx.) | 1,627.72 | -379.79 | -23.3327% | +833.09 | +51.1813% |
| P95 span, s (approx.) | 2,442.97 | -546.99 | -22.3903% | +1,410.29 | +57.7286% |
| Total span, s | 56,387,650.18 | -7,449,844.71 | -13.2118% | +17,607,139.14 | +31.2252% |
| Singleton share | 8.6607% | +0.9534 pp | +11.0080% | -0.7604 pp | -8.7800% |
| Potential boundary-censored share | 25.8213% | -1.4043 pp | -5.4386% | +1.8238 pp | +7.0632% |

### Engagement — 15/60 versus 30

| Metric | 30-minute baseline | 15 − 30: absolute | Relative % | 60 − 30: absolute | Relative % |
|---|---:|---:|---:|---:|---:|
| Total sessions | 75,603 | +4,217 | +5.5778% | -4,656 | -6.1585% |
| Sessions / ID over period | 6.1376 | +0.3423 | +5.5778% | -0.3780 | -6.1585% |
| Events / session | 26.1883 | -1.3836 | -5.2831% | +1.7186 | +6.5626% |
| Mean span, s | 613.49 | -100.94 | -16.4540% | +212.13 | +34.5770% |
| Median span, s (approx.) | 242.46 | -12.68 | -5.2298% | +14.84 | +6.1195% |
| P90 span, s (approx.) | 1,586.04 | -326.29 | -20.5724% | +709.03 | +44.7047% |
| P95 span, s (approx.) | 2,408.79 | -495.71 | -20.5790% | +1,253.28 | +52.0294% |
| Total span, s | 46,381,847.77 | -5,470,263.38 | -11.7940% | +12,193,379.95 | +26.2891% |
| Singleton share | 2.4774% | +0.1523 pp | +6.1456% | -0.1405 pp | -5.6696% |
| Potential boundary-censored share | 24.6895% | -1.2016 pp | -4.8670% | +1.4596 pp | +5.9118% |

### Gameplay — 15/60 versus 30

| Metric | 30-minute baseline | 15 − 30: absolute | Relative % | 60 − 30: absolute | Relative % |
|---|---:|---:|---:|---:|---:|
| Total sessions | 75,266 | +4,225 | +5.6134% | -4,646 | -6.1728% |
| Sessions / ID over period | 6.1774 | +0.3468 | +5.6134% | -0.3813 | -6.1728% |
| Events / session | 24.9016 | -1.3235 | -5.3151% | +1.6382 | +6.5789% |
| Mean span, s | 601.98 | -100.86 | -16.7547% | +211.79 | +35.1826% |
| Median span, s (approx.) | 232.07 | -12.23 | -5.2695% | +14.67 | +6.3205% |
| P90 span, s (approx.) | 1,576.91 | -328.00 | -20.8004% | +703.50 | +44.6125% |
| P95 span, s (approx.) | 2,405.95 | -506.42 | -21.0488% | +1,242.49 | +51.6424% |
| Total span, s | 45,308,351.28 | -5,474,058.61 | -12.0818% | +12,159,888.37 | +26.8381% |
| Singleton share | 10.0829% | +0.1862 pp | +1.8465% | -0.2302 pp | -2.2828% |
| Potential boundary-censored share | 24.5317% | -1.2032 pp | -4.9048% | +1.4567 pp | +5.9382% |

### Проверки и их ограничения

**268 локальных проверок пройдены** (220 проверок структуры/агрегатов и 48 синтетических). Проверочный скрипт: `PUBLIC_LOCAL_ARTIFACTS/phase25_step3_validate.py`; машинный журнал с расчётами: `PUBLIC_LOCAL_ARTIFACTS/phase25_step3_validation.json`. Воспроизводимые формулы и результаты сохранены ниже; временные файлы не являются постоянным evidence register.

- Ровно девять уникальных пар O/E/G × 15/30/60, ровно те же 20 экспортируемых столбцов, что в CSV 18; ID и отдельные сессии не экспортированы.
- CTE от events до previous_timestamps посимвольно совпадают с SQL 18. Один LAG стоит до расширения сценариев; timeout включён в накопительную SUM, GROUP BY сессий, MAX номера последней сессии и итоговую группировку. First flag — session_number=1, вычисленный в соответствующем потоке timeout.
- Для каждого сценария total_events/unique_users совпадают с CSV 17, остаются неизменными между порогами. COUNT(*) timestamp-группы сохраняется через SUM(event_count); duplicate candidates не удаляются. Сверка totals подтверждает сохранение агрегатного числа исходных событий, а не независимый повторный просмотр строк.
- Все девять total_sessions = first_events + gaps_over_{15/30/60}_min из CSV 17 и совпадают с заданными контрольными counts.
- Для 30 минут все 15 числовых метрик, кроме четырёх приблизительных квантилей (и строкового activity_definition), сверены с CSV 18: целые — точно; FLOAT64 — math.isclose(rel_tol=1e-12, abs_tol=1e-6). Это вычислительный допуск, не статистический критерий устойчивости.
- Положительные знаменатели; sessions/user=N/U, events/session=E/N, singleton share=S/N, mean span=T/N, boundary share=B/N. Последняя доля вычислена локально, не добавлена в экспорт SQL 18/19.
- 0≤singletons≤zero_span≤sessions; zero_span−singletons≤zero_gaps SQL17; E≥S+2(N−S). Во всех девяти сценариях zero_span=singletons. Равные timestamps в общем случае могут давать нулевой span у нескольких событий.
- First=last=unique_users; U≤B≤min(2U,N); intersection=2U−B в [0,U]; N≥intersection+2(U−intersection). SQL OR и синтетические first=last проверены. Intersection выведен из агрегатов, не измерен отдельным независимым запросом.
- Все числовые агрегаты конечны и неотрицательны; 0≤median≤P90≤P95≤P99≤max, 0≤mean≤max≤total span≤N×max. Неотрицательность каждого span следует из MAX−MIN; исходные индивидуальные spans локально не пересчитывались.
- Внутри каждого определения: sessions и sessions/user убывают (15≥30≥60), total span, mean span и events/session возрастают (15≤30≤60). Монотонность медианы, перцентилей, singleton share и boundary share между порогами **не предполагалась и не использовалась как проверка**.
- Для каждого timeout независимый локальный синтетический расчёт проверил gap ровно на пороге (одна сессия), на 1 микросекунду выше (две), timestamp ties с весом 3, переход через полночь и singleton; проверены event counts, неотрицательные spans, first/last OR без двойного счёта. Отдельно проверен нулевой span с тремя событиями, который не является singleton.

**Приблизительные перцентили 30 минут проверены отдельно:** порядок, границы и наблюдаемое отклонение от SQL 18. Побитовое или числовое совпадение не требовалось; произвольный допуск качества APPROX_QUANTILES не вводился. Максимальное наблюдаемое относительное расхождение — 0.793240% (Gameplay P99); это описание результата, а не заявленная гарантия ошибки относительно точного перцентиля. Точные перцентили не рассчитывались, повторных warehouse jobs нет.

| Definition | Approximate metric | SQL 18, s | SQL 19 (30), s | Δ s | Δ % |
|---|---|---:|---:|---:|---:|
| Observed | median_session_span_seconds | 248.893007 | 248.822010 | -0.070997 | -0.028525% |
| Observed | p90_session_span_seconds | 1628.714388 | 1627.715994 | -0.998394 | -0.061300% |
| Observed | p95_session_span_seconds | 2441.952016 | 2442.969058 | +1.017042 | +0.041649% |
| Observed | p99_session_span_seconds | 5051.408197 | 5087.165026 | +35.756829 | +0.707859% |
| Engagement | median_session_span_seconds | 242.427998 | 242.456027 | +0.028029 | +0.011562% |
| Engagement | p90_session_span_seconds | 1590.122149 | 1586.037979 | -4.084170 | -0.256846% |
| Engagement | p95_session_span_seconds | 2415.074012 | 2408.786123 | -6.287889 | -0.260360% |
| Engagement | p99_session_span_seconds | 5025.298048 | 5049.005027 | +23.706979 | +0.471753% |
| Gameplay | median_session_span_seconds | 231.964379 | 232.072993 | +0.108614 | +0.046824% |
| Gameplay | p90_session_span_seconds | 1576.912061 | 1576.912061 | +0.000000 | +0.000000% |
| Gameplay | p95_session_span_seconds | 2397.666009 | 2405.945963 | +8.279954 | +0.345334% |
| Gameplay | p99_session_span_seconds | 4976.783221 | 5016.261035 | +39.477814 | +0.793240% |

### Аналитические выводы F26–F29

Ниже выводы на языке накопительного отчёта. Устойчивость оценивается описательно по величине изменений, без произвольного порога или критериев статистической значимости.

### F26. Session counts move less than span summaries across the tested timeouts

- **Finding:** On fixed input events and IDs within each activity definition, counts and frequency ratios change with timeout while audience and event totals remain identical.
- **Quantitative Evidence:** At 15/30/60 minutes, O sessions are **95,880 / 90,131 / 83,541**, E **79,820 / 75,603 / 70,947**, G **79,491 / 75,266 / 70,620**. Relative to 30 minutes, 15-minute counts increase **6.3785% / 5.5778% / 5.6134%**; 60-minute counts decrease **7.3116% / 6.1585% / 6.1728%**. Sessions/ID has the same relative change; events/session moves inversely: −5.9960% / −5.2831% / −5.3151% at 15, and +7.8883% / +6.5626% / +6.5789% at 60.
- **Interpretation:** Larger thresholds merge sequences within the same stream. Identical event and ID totals are invariants of the design, not evidence that observed behavior itself is stable. Count changes are smaller in relative magnitude than the mean and upper-tail span changes in F27; no arbitrary stable/unstable cutoff is imposed.
- **Analytical or Business Implication:** Keep 30 minutes as a provisional reporting convention, publish the 15/60 comparison and use a fixed definition when tracking frequency. Even count changes of this size should not be mistaken for product changes.
- **Limitations:** O/E/G still represent different populations; the fixed-population statement applies only across thresholds within a definition. All session metrics remain Requires Validation; no significance test or population inference is supported.
- **Source:** [SQL 19](../sql/phase2/19_session_timeout_sensitivity.sql) / [CSV 19](../data/processed/phase2/19_session_timeout_sensitivity.csv); [Sessionization methodology](../notes/phase2_sessionization.md); [SQL 17 results](../data/processed/phase2/17_event_gap_analysis.csv); [SQL 18 results](../data/processed/phase2/18_session_reconstruction.csv)

### F27. Mean and upper-tail spans are especially sensitive to timeout

- **Finding:** Duration-like summaries depend more strongly on the session convention than reconstructed counts in this comparison.
- **Quantitative Evidence:** Relative to 30 minutes, mean spans change **−18.4157% / −16.4540% / −16.7547%** at 15 and **+41.5767% / +34.5770% / +35.1826%** at 60 (O/E/G). Total span changes **−13.2118% / −11.7940% / −12.0818%** and **+31.2252% / +26.2891% / +26.8381%**. Approximate P95 changes **−22.3903% / −20.5790% / −21.0488%** and **+57.7286% / +52.0294% / +51.6424%**; medians move less: −6.0730% / −5.2298% / −5.2695% and +8.1516% / +6.1195% / +6.3205%.
- **Interpretation:** Merging adjacent sequences adds the previously excluded bridging gap to total span and reduces the number of sessions. Both changes increase the mean. Median and percentile movement is empirical here; monotonicity of these quantiles is not guaranteed. Total span is therefore convention-dependent even though no events change.
- **Analytical or Business Implication:** Label every span view with timeout and all-session inclusion. Avoid presenting a 30-minute mean, P95 or total as timeout-independent engagement time; retain sensitivity beside comparisons that use these quantities.
- **Limitations:** Quantiles are approximate and the local baseline uses SQL 19's 30-minute row, rather than mixing quantile estimates from separate jobs. Spans include pauses, omit time after the last event and inherit source selection and boundary uncertainty. Actual active time was not measured.
- **Source:** [SQL 19](../sql/phase2/19_session_timeout_sensitivity.sql) / [CSV 19](../data/processed/phase2/19_session_timeout_sensitivity.csv); [Sessionization methodology](../notes/phase2_sessionization.md); [SQL 17 results](../data/processed/phase2/17_event_gap_analysis.csv); [SQL 18 results](../data/processed/phase2/18_session_reconstruction.csv)

### F28. Composition shares require both percentage-point and relative changes

- **Finding:** Singleton share moves modestly in absolute percentage points for E/G, while potential boundary-censored share rises with timeout in all three observed streams.
- **Quantitative Evidence:** Singleton share at 15→30→60 is O **9.6141%→8.6607%→7.9003%**, E **2.6297%→2.4774%→2.3370%**, G **10.2691%→10.0829%→9.8527%**. At 15 versus 30, differences are **+0.9534 / +0.1523 / +0.1862 pp**, or **+11.0080% / +6.1456% / +1.8465%** relatively. At 60: **−0.7604 / −0.1405 / −0.2302 pp**, or **−8.7800% / −5.6696% / −2.2828%**. Boundary shares are O **24.4170% / 25.8213% / 27.6451%**, E **23.4878% / 24.6895% / 26.1491%**, G **23.3284% / 24.5317% / 25.9884%**.
- **Interpretation:** Boundary counts fall at 60 minutes to 23,095 / 18,552 / 18,353, yet their shares rise because session denominators fall faster. First and last counts each remain equal to eligible IDs. Share direction is an observed outcome, not a required cross-timeout invariant.
- **Analytical or Business Implication:** Publish percentage-point differences separately from relative percentages and preserve numerator/denominator context. The lower E singleton level persists throughout the tested range; it does not prove better product engagement.
- **Limitations:** Boundary flags identify missing surrounding context, not proven incomplete visits. All singletons and flagged sessions remain included; no matched-session decomposition or uncensored-only sensitivity was performed.
- **Source:** [SQL 19](../sql/phase2/19_session_timeout_sensitivity.sql) / [CSV 19](../data/processed/phase2/19_session_timeout_sensitivity.csv); [Sessionization methodology](../notes/phase2_sessionization.md); [SQL 17 results](../data/processed/phase2/17_event_gap_analysis.csv); [SQL 18 results](../data/processed/phase2/18_session_reconstruction.csv)

### F29. Thirty minutes remains a usable convention rather than an identified optimum

- **Finding:** The tested range quantifies dependence on a modeling choice but does not reveal the true visit boundary.
- **Quantitative Evidence:** Against **74,353 recorded session_start emissions**, reconstructed counts differ by +21,527 / +15,778 / +9,188 for O at 15/30/60; +5,467 / +1,250 / −3,406 for E; and +5,138 / +913 / −3,733 for G. These are descriptive differences between unlike measures. Event and ID counts are identical across each definition's thresholds; session and span summaries are not.
- **Interpretation:** The existing 30-minute convention provides an intermediate, reproducible baseline between more splitting at 15 and more merging at 60. Closeness to raw session_start emissions cannot validate a timeout, especially without session identity, complete observation or a common event contract.
- **Analytical or Business Implication:** Retain 30 minutes for continuity as a documented working convention with 15/60 sensitivity. Validate behavioral/event semantics before treating these metrics as product KPIs; do not select a threshold by matching session_start counts.
- **Limitations:** No true or optimal timeout, statistical significance, causal explanation or full-app performance estimate is established. Session metrics remain Requires Validation. The 15–60-minute range is a sensitivity range, not a confidence interval.
- **Source:** [SQL 19](../sql/phase2/19_session_timeout_sensitivity.sql) / [CSV 19](../data/processed/phase2/19_session_timeout_sensitivity.csv); [Sessionization methodology](../notes/phase2_sessionization.md); [SQL 17 results](../data/processed/phase2/17_event_gap_analysis.csv); [SQL 18 results](../data/processed/phase2/18_session_reconstruction.csv); recorded session_start total retained in F02 and the metric definitions.

### Выполнение SQL 19 и объёмы

Выполнен один Dry Run и **ровно один реальный SELECT SQL 19**, через неизменённый `src/floodit_bigquery.py` (`execute_query` делает обязательный Dry Run перед отправкой). Проект `YOUR_EXECUTION_PROJECT_ID`, регион US, cache отключён, maximum_bytes_billed=1073741824 (1 GiB). В инфраструктуре, зависимостях, биллинге и облачных настройках изменений нет.

- Dry Run estimate = actual processed = **332489198 bytes = 317.086408615 MiB = 0.309654696 GiB**.
- Billed volume = **333447168 bytes = 318 MiB**; сообщённый объём не доказывает денежное списание.
- Job ID: **REDACTED_EXECUTION_ID**, `execution_succeeded`.
- Dry Run: 2026-12-07 13:57:34 UTC; выполнение завершено к 13:57:42 UTC. Журнал: `PUBLIC_LOCAL_ARTIFACTS/phase25_step3_bigquery_log.jsonl`.
- Дополнительных BigQuery SQL или повторных реальных выполнений нет. Расширение строк сценариев увеличивает промежуточную работу, но не означает три отдельных сканирования; объём чтения подтверждён самим BigQuery.

### Ограничения и остановка после шага 3

Неизвестный отбор демонстрационных данных, обфускация, 50000 строк/день, неполное наблюдение и отсутствие session ground truth сохраняются. 30 минут остаются рабочей конвенцией; истинный/оптимальный timeout не найден. Спаны не равны реальному активному времени. Предыдущие SQL/CSV, Phase 1, инфраструктура, зависимости, биллинг и облачные настройки не изменены. Дополнительные BigQuery запросы, retention, funnel, revenue, engagement_time_msec, Power BI, commit и push не выполнялись. Работа остановлена после шага 3.


## Step 4 — Detailed Daily Session Metrics (2026-12-07)

Шаг 4 выполнен. **Session metrics: Requires Validation**; Phase 2.5 в целом остаётся In Progress. Предыдущие разделы — сохранённые checkpoints шагов 2–3. Текущий шаг добавляет reported-date атрибуцию и дневную агрегацию без изменения границ сессий SQL 18.

[SQL 20](../sql/phase2/20_daily_session_metrics.sql) / [CSV 20 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [контракт всех 22 полей и Power BI aggregation rules](phase2_metric_definitions.md#daily-session-metrics--implemented-contract-sql-20).

### Grain, reported dates и полные сессии

Grain CSV: одна строка на **activity_date × activity_definition**, timeout_minutes=30; полный календарь 2018-06-12–2018-10-03, 114×3=342 строки и 22 столбца. Даты — ISO DATE, определения — STRING, counts/timeout — INT64, spans/ratios/quantiles — FLOAT64; пустое CSV-поле означает NULL. Индивидуальные ID/сессии не экспортируются.

Исходный event_date преобразуется PARSE_DATE('%Y%m%d',event_date), без новых фильтров. Сохраняются baseline-v1 O/E/G, валидные opaque IDs/timestamps, все duplicate candidates и event_count для timestamp ties. До LAG дата не включается в GROUP BY ключ timestamps: поток остаётся definition×ID×timestamp, поэтому нет искусственного split. Каждая timestamp-группа сохраняет min/max reported date и число различных дат. По всем timestamp-группам сессии MIN(min date) != MAX(max date) определяет наличие хотя бы двух reported dates, включая различия внутри tied timestamps.

**session_start_date** — reported date первого timestamp сессии, не UTC-дата timestamp, не минимальная дата за всю сессию и не дата последнего события. Если на первом timestamp несколько reported dates, выбирается минимальная из них; ambiguous_start_date_sessions считает такую сессию один раз. Это явное детерминированное правило для неопределённого порядка ties, а не утверждение о фактическом порядке событий. На последующих timestamps неоднозначность дат не делает start ambiguous, но учитывается в cross-date.

Все session-based counts, события, spans, доли и квантили относятся к дате начала и включают сессию **целиком**, в том числе события следующей даты. events_in_started_sessions не является числом событий, фактически зарегистрированных в данный день. total_started_session_span_seconds не является временем активности внутри календарного дня. DAU рассчитывается независимо по reported date qualifying events **до** session attribution. Пользователь с продолжающейся сессией может иметь DAU без нового старта; один ID может начать несколько сессий за день. daily_session_start_users ≤ DAU и ≤ daily_sessions_started; daily_sessions_started ≥ DAU не является обязательным условием.

First/last flags определяются на всём исходном периоде по definition×ID, а не заново каждый день. Boundary count — first OR last без двойного счёта единственной сессии. Все singleton и potentially boundary-censored сессии включены.

### ARRAY_AGG — объяснение на русском

`ARRAY_AGG(STRUCT(min_reported_date AS reported_date, reported_date_count > 1 AS is_ambiguous) ORDER BY event_timestamp LIMIT 1)[SAFE_OFFSET(0)]` собирает значения timestamp-групп сессии в массив структур, упорядочивает по timestamp и оставляет только первую структуру. STRUCT хранит вместе выбранную reported date и флаг её неоднозначности. SAFE_OFFSET(0) берёт первый элемент по индексу 0, а при отсутствии элемента возвращает NULL. Поскольку timestamps уже уникальны внутри definition×ID, порядок между timestamp-группами однозначен; конфликт дат внутри первого timestamp разрешён заранее через MIN(reported_event_date). LIMIT 1 не удаляет события из event_count: SUM(event_count) и span считаются отдельными агрегатами по всей сессии.

### Знаменатели, NULL и агрегация

N=daily_sessions_started, D=DAU, U=daily_session_start_users, E=events_in_started_sessions, T=total span, S=singletons, B=boundary count. SAFE_DIVIDE: N/D, N/U, E/N, S/N, B/N; mean=T/N (SQL AVG по сессиям). Для покрытого дня без starts counts/totals=0, mean/квантили и отношения с нулевым знаменателем=NULL. N/D=0 при D>0 и N=0; при D=0 — NULL. Календарь относится к ранее подтверждённому покрытию источника; его заполнение не утверждает полноту событий приложения.

По датам внутри одного определения counts сессий и start-attributed totals аддитивны. Mean периода=SUM(T)/SUM(N), эквивалентно SUM(N×daily_mean)/SUM(N). Для events/session и долей тоже пересчитываются числители/знаменатели. Среднее дневных отношений даёт одинаковый вес датам, отношение сумм N/D — вес DAU. Сумма DAU — user-days, сумма start users — start-user-days; ни одна не даёт уникальных ID периода. Периодные квантили нельзя восстановить усреднением дневных квантилей. O/E/G перекрываются и не складываются.

### Основные результаты: локальный расчёт по CSV 20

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

### Сверка сумм с SQL 18

| Summed daily metric | Observed | Engagement | Gameplay |
|---|---:|---:|---:|
| daily_sessions_started | 90131 | 75603 | 75266 |
| events_in_started_sessions | 5700000 | 1979914 | 1874246 |
| total_started_session_span_seconds | 56387650.179233 | 46381847.774786 | 45308351.275959 |
| single_event_sessions | 7806 | 1873 | 7589 |
| zero_span_sessions | 7806 | 1873 | 7589 |
| potentially_boundary_censored_sessions | 23273 | 18666 | 18464 |

### Проверки и их границы

**5,185 local checks passed**: structural checks, repeated checks on all 342 aggregate rows, period reconciliation, weighted recovery and 10 synthetic checks. This is a count of assertions, not a blanket accuracy certification. Script: `PUBLIC_LOCAL_ARTIFACTS/phase25_step4_validate.py`; machine-readable results: `PUBLIC_LOCAL_ARTIFACTS/phase25_step4_validation.json`. The formulas and reconciliation below retain the reproducible evidence in the repository; temporary files are supporting work records.

- Exactly 342 unique keys = 114 dates × three definitions; no missing or extra dates, 22 requested columns, timeout=30 everywhere. No individual IDs/session records exported.
- SQL 18 input allowlists/filters match after accounting solely for the added reported-date projection. LAG, strict boundary CASE and cumulative numbering match SQL 18 unchanged. No day partition is added. Tied timestamps retain COUNT(*), MIN/MAX reported dates and distinct date count; SUM(event_count) preserves all events and duplicate candidates.
- Every daily DAU equals the matching O/E/G CSV 16 value (342 comparisons). Daily start users ≤ DAU and ≤ starts; positive start users iff positive starts.
- Sums of starts, events, spans, singleton, zero-span and potential boundary counts reconcile to CSV 18. Integers match exactly. FLOAT64 comparisons use rel_tol=1e-12 and abs_tol=1e-6 (seconds), a computation tolerance, not a statistical decision threshold.
- Every denominator and NULL branch is checked for sessions/DAU, sessions/start-user, events/session, mean span and singleton/boundary shares. Counts/totals are finite and nonnegative. 0≤singletons≤zero-span≤starts; events≥S+2(N−S); 0≤ambiguous≤cross-date≤N−S; 0≤boundary≤N. Shares lie in [0,1]. Approximate quantiles are non-NULL for nonempty groups, ordered and bounded by the total nonnegative span; exact quantiles were not reproduced and daily maxima were not exported.
- No real output day has zero starts. Empty-day behavior is therefore checked structurally and synthetically, rather than claimed as empirically exercised in CSV 20. Counts/totals become 0; session-denominator averages/shares/quantiles are NULL. If DAU>0 with zero starts, sessions_started_per_dau=0; if DAU=0 it is NULL.
- Session-weighted daily means reconstruct CSV 18 period means; denominator-weighted ratio checks also recover corresponding ratios of sums. Period quantiles are not reconstructed from daily quantiles. Summed daily DAU/start users are explicitly user-days, not distinct period IDs.
- Cross-reported-date counts are 311 / 231 / 226; ambiguous first-timestamp counts are 0 / 0 / 0. These diagnostics are measured in SQL 20; no second query independently inspected source sessions.
- Synthetic examples use artificial IDs/timestamps only: a two-second midnight crossing remains one full session on its first reported date; its next day has DAU=1 and starts=0; an empty calendar day has 0 counts/totals and NULL undefined ratios; conflicting tied start dates choose the earlier date with ambiguity flag; three tied rows retain event_count=3 and zero span without being singleton; first=last contributes once to OR; two sessions of one ID in one day give starts=2 and start users=DAU=1; exactly 30 minutes stays one session; an earlier reported date at a later timestamp does not override the first timestamp date, and ambiguity at an interior timestamp does not mark the start ambiguous.

Daily starts ≥ DAU was **not** an assumed invariant or acceptance test. It happens to hold on all observed dates here; the synthetic continuation case demonstrates why it need not hold in general. Source-level individual sessions/spans and exact quantiles were not exported or independently recomputed locally.

### Аналитические выводы F30–F33

### F30. Daily reconstructed session counts vary within the fixed-row sample

- **Finding:** Session starts fluctuate over the 114-day reported calendar, with different extrema for Observed versus Engagement/Gameplay.
- **Quantitative Evidence:** O/E/G mean daily starts are **790.622807 / 663.184211 / 660.228070**; medians **725 / 632 / 626.5**. Observed ranges from **546 on 2018-07-19** to **1,938 on 2018-06-18**. Engagement ranges **475–1,296**, Gameplay **471–1,296**, with minima on **2018-08-10** and maxima on **2018-06-25** for both. Daily counts sum to **90,131 / 75,603 / 75,266**, preserving SQL 18.
- **Interpretation:** Fixed 50,000 source rows per day do not force constant reconstructed starts. These descriptive differences reflect the retained streams and the reconstruction contract; they do not establish causes of user behavior.
- **Analytical or Business Implication:** Use the daily table to describe start-attributed sequences, showing activity definition, 30-minute convention and Requires Validation status. Investigating a peak would require separately scoped evidence, not a behavioral explanation inferred from the peak alone.
- **Limitations:** Unknown selection, obfuscation, ID semantics and boundary uncertainty still apply. This is not a representative app-wide session trend or a causal diagnosis.
- **Source:** [SQL 20](../sql/phase2/20_daily_session_metrics.sql) / [CSV 20 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [Sessionization methodology](../notes/phase2_sessionization.md); [Metric definitions](../notes/phase2_metric_definitions.md); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [CSV 18](../data/processed/phase2/18_session_reconstruction.csv)

### F31. Daily sessions per DAU and period frequency answer different questions

- **Finding:** The mean daily ratio and the ratio of sums differ because they weight dates differently; neither uses period-distinct IDs.
- **Quantitative Evidence:** Mean daily sessions_started_per_dau is **1.526397354 / 1.505406617 / 1.507494075** (O/E/G). Ratios of total starts to summed DAU are **1.526686654 / 1.506846312 / 1.508941460**. The summed DAU denominators are **59,037 / 50,173 / 49,880 user-days**, not the **15,175 / 12,318 / 12,184** period-distinct IDs in CSV 18. Start-user-days sum to **58,936 / 50,097 / 49,807**, a different denominator again.
- **Interpretation:** Mean daily ratios weight each date equally; ratio of sums weights each daily ratio by DAU. DAU includes qualifying activity in a session carried from an earlier date. Daily start users count only IDs with at least one start on that date. Multiple starts by one ID can raise starts above DAU; carryover activity can produce DAU without a start.
- **Analytical or Business Implication:** Name the denominator and estimand. Recompute a ratio of sums from additive components; show a mean of daily ratios only when equal-date weighting is intended. Keep sessions_per_session_start_user distinct from sessions_started_per_dau.
- **Limitations:** CSV 20 cannot reconstruct a period-distinct audience by summing daily users. A multi-day ratio using summed start users is sessions per start-user-day, not CSV 18's period sessions/ID. No activity or engagement improvement follows from a ratio difference.
- **Source:** [SQL 20](../sql/phase2/20_daily_session_metrics.sql) / [CSV 20 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [Sessionization methodology](../notes/phase2_sessionization.md); [Metric definitions](../notes/phase2_metric_definitions.md); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [CSV 18](../data/processed/phase2/18_session_reconstruction.csv)

### F32. Period mean span requires session weights

- **Finding:** Averaging daily mean spans equally does not reproduce the average span of all reconstructed sessions.
- **Quantitative Evidence:** Session-weighted daily means recover CSV 18: **625.618823482 / 613.492160031 / 601.976340924 seconds**. Unweighted daily means are **641.488258975 / 616.823918324 / 604.733548580 seconds**, higher by **15.869435494 / 3.331758294 / 2.757207656 seconds**. Daily span totals sum to **56,387,650.179233 / 46,381,847.774786 / 45,308,351.275959 seconds**, within FLOAT64 tolerance of SQL 18.
- **Interpretation:** A period session mean weights each day by the number of sessions started that day. An unweighted average gives a small-session day the same weight as a large-session day. This is an aggregation difference, not evidence of a change in behavior.
- **Analytical or Business Implication:** Aggregate mean span as SUM(total_started_session_span_seconds)/SUM(daily_sessions_started). Aggregate events/session and shares from their components. Daily medians/P90/P95 cannot be averaged to recover pooled period quantiles.
- **Limitations:** Whole-session spans are attributed to their start date and can include pauses and following-date time. They are not actual activity time within a calendar day. All singleton and potentially boundary-censored sessions remain included; quantiles are approximate.
- **Source:** [SQL 20](../sql/phase2/20_daily_session_metrics.sql) / [CSV 20 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [Sessionization methodology](../notes/phase2_sessionization.md); [Metric definitions](../notes/phase2_metric_definitions.md); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [CSV 18](../data/processed/phase2/18_session_reconstruction.csv)

### F33. Reported-date crossings require separate activity and session calendars

- **Finding:** Some reconstructed sessions contain events from more than one reported date, while no ambiguous first-timestamp dates were observed.
- **Quantitative Evidence:** Cross-reported-date sessions: **311 / 231 / 226**, or **0.345053% / 0.305543% / 0.300268%** of O/E/G sessions. Ambiguous first-timestamp dates: **0 / 0 / 0**. Independent daily DAU matches CSV 16 on all 342 rows; all session/event/span totals reconcile with SQL 18.
- **Interpretation:** A complete session belongs to the reported date of its first timestamp, whereas DAU belongs to each qualifying event's reported date. Events and span attributed to a session-start date can include subsequent dates. For conflicting dates tied at the first timestamp, SQL chooses the earliest reported date and flags ambiguity; this fallback was not needed in observed output.
- **Analytical or Business Implication:** In future Power BI, label events_in_started_sessions and total_started_session_span_seconds as start-attributed complete-session measures. Do not label them events emitted that day or activity time inside that day. Preserve the independent DAU denominator and the crossing/ambiguity diagnostics.
- **Limitations:** Reported timezone is unknown; crossing reported dates is not the same diagnostic as crossing UTC midnight. Zero ambiguous starts does not prove complete timestamp/calendar consistency, and cross-date share is not an estimate of all real overnight visits. Daily start attribution does not cure source censoring.
- **Source:** [SQL 20](../sql/phase2/20_daily_session_metrics.sql) / [CSV 20 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [Sessionization methodology](../notes/phase2_sessionization.md); [Metric definitions](../notes/phase2_metric_definitions.md); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [CSV 18](../data/processed/phase2/18_session_reconstruction.csv)

### Выполнение и объёмы SQL 20

One successful Dry Run and exactly **one SQL 20 SELECT**, via unchanged `src/floodit_bigquery.py` and existing ADC/project `YOUR_EXECUTION_PROJECT_ID`, region US. `maximum_bytes_billed=1073741824`, query cache disabled. No additional BigQuery queries or repeat execution.

- Estimated = processed: **389489198 bytes = 371.445844650 MiB = 0.362740083 GiB**, below 1 GiB.
- Billed volume: **390070272 bytes = 372 MiB**; reported bytes do not establish a monetary charge.
- Job ID: **REDACTED_EXECUTION_ID**, execution_succeeded.
- Dry Run completed at 2026-12-07 14:23:32 UTC; execution completed by 14:23:49 UTC.
- Execution log: `PUBLIC_LOCAL_ARTIFACTS/phase25_step4_bigquery_log.jsonl`.

### Ограничения для будущего Power BI и остановка

Визуализация должна сохранять grain definition×date×timeout и различать event-day DAU от start-day session metrics. Counts/totals можно суммировать по датам внутри определения; отношения пересчитываются из компонентов, period mean взвешивается по starts. Уникальные ID периода и pooled quantiles из дневного экспорта не выводятся. Не заменять NULL на 0 для неопределённых средних/долей/квантилей. Экстремумы дат и различия средних не доказывают поведенческих причин. Unknown selection, 50000 source rows/day, obfuscation, неизвестный reported timezone, opaque identity и потенциальная цензура остаются ограничениями; 30 минут — рабочая конвенция, session metrics — Requires Validation.

Предыдущие SQL/CSV, Phase 1, инфраструктура, зависимости, биллинг и облачные настройки не изменены. Дополнительных BigQuery запросов, engagement_time_msec, retention, funnel, revenue, Power BI, commit/push нет. Работа остановлена после шага 4.


## Step 5 — Recorded Engagement Time Analysis (2026-12-07)

Шаг 5 выполнен; Phase 2.5 в целом остаётся In Progress. **Recorded Engagement Time: Requires Validation**. Предыдущие session metrics также остаются Requires Validation. Исторические statements «engagement_time_msec не рассчитывался» относятся к шагам 1–4 и заменены этим checkpoint; session-level engagement time по-прежнему не рассчитывается.

[SQL 21](../sql/phase2/21_daily_engagement_time.sql) / [CSV 21 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [полная схема и правила Power BI](phase2_metric_definitions.md#daily-recorded-engagement-time--implemented-contract-sql-21).

### Источник, baseline и существующий аудит

CSV13/14 проверены по всем строкам parameter_key=engagement_time_msec: параметр встречается **только в user_engagement**. В CSV13 1358951 key records на 1358958 events; все значения INT64, другие typed slots=0, all-NULL/multiple-type/repeated-key=0. CSV14: 1358951 finite INT64, отрицательных=0, нулей=7, максимум=5243585 raw units. В других event_name параметр в существующем аудите не обнаружен; baseline всё равно явно ограничен user_engagement и не должен автоматически расширяться, если другие события появятся.

SQL21 извлекает только key/int_value, опираясь на prior audit отсутствия конфликтов typed slots; повторный аудит STRING/FLOAT/DOUBLE не выполняется и не заявляется. Валидность: ровно один matching key, INT64 не NULL и ≥0. Missing=нет ключа; invalid=ключ есть, но повторён, не имеет подходящего INT64 или отрицателен. MIN(int_value) используется только вместе с parameter_count=1 и не выбирает произвольное значение из repeated key. Нулевые, большие значения и duplicate candidate rows сохранены. Invalid/missing события остаются в user_engagement_events, но их время остаётся NULL. Отдельный negative diagnostic считает события с отрицательным INT64 slot.

Grain CSV: одна строка на reported **activity_date**, полный календарь 2018-06-12–2018-10-03, 114 строк × 27 полей (20 запрошенных + 6 threshold counts/time contributions + negative diagnostic). Валидные opaque IDs как в activity metrics; TRIM проверяет пустоту, не изменяя ID. Timestamp не нужен для этого event-date контракта и не задаёт новых границ/сессий. DAU получается из всех подходящих событий независимо от наличия user_engagement или параметра.

### Коррелированный скалярный подзапрос — объяснение на русском

Подзапрос внутри SELECT обращается к event_params **текущей внешней строки события** — поэтому он коррелированный. Он разворачивает массив только внутри этой строки и агрегирует matching key в одну STRUCT: parameter_count, int_value и negative_slots. Агрегат без GROUP BY возвращает одну структуру даже при отсутствии ключа: COUNT=0, MIN=NULL. Внешняя строка остаётся одной строкой, в отличие от внешнего CROSS JOIN UNNEST, который мог бы размножить события по параметрам. IF ограничивает извлечение user_engagement; остальные события остаются для независимого Observed DAU.

### Порядок агрегации, единицы и NULL

Сначала события классифицируются, diagnostic thresholds применяются к **отдельным валидным event values** строго >60000/>300000/>1800000 msec. Затем GROUP BY ID×reported date суммирует valid INT64 и counts; только после этого GROUP BY date считает пользователей и приближённые квантили user-day сумм. Reporting user имеет хотя бы одно валидное значение, включая 0; positive user — хотя бы одно >0. User-day без валидных значений имеет NULL time и не входит в reporting-user квантили. Duplicate candidates не удаляются.

msec — сохранённая единица параметра; seconds=msec/1000, hours=msec/3600000. Это явная конвенция перевода по имени параметра, а не независимое подтверждение точного активного времени. Накопление, перекрытия и foreground semantics не подтверждены. Неизвестные значения не превращаются в нулевую активность.

Для дня без valid values total time, time ratios, user-day quantiles/max и threshold time subtotals=NULL; соответствующие counts=0, но missing/invalid counts и DAU могут быть ненулевыми. Reporting coverage=0 при DAU>0 и отсутствии valid reports, NULL при DAU=0. Если валидные значения есть, но все равны нулю, reporting users/counts положительны, time totals/ratios/quantiles=0. Если valid reporting есть, но нет threshold exceedances, threshold time subtotal=0. В текущем CSV все 114 дней имеют valid values.

### Основные результаты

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

### Взвешенные и невзвешенные отношения

| Daily ratio | Equal-date mean | Denominator-weighted mean = ratio of sums | Weight denominator sum |
|---|---:|---:|---:|
| reporting_user_coverage | 0.939832939 | 0.910293545 | 59,037 |
| recorded_engagement_seconds_per_dau | 686.805237308 | 661.598587479 | 59,037 |
| recorded_engagement_seconds_per_reporting_user | 733.062966059 | 726.796967101 | 53,741 |
| recorded_engagement_seconds_per_valid_event | 28.647057875 | 28.741872083 | 1,358,951 |

Coverage в таблице — доля 0..1. Equal-date mean coverage=93.983294%, ratio of sums=91.029354%; разница 2.953939 п.п. Все сравнения имеют одинаковые 114 eligible dates. Веса для pooled coverage и seconds/DAU — DAU, для seconds/reporting user — reporting users, для seconds/valid event — valid events. Ни одна сумма дневных users не равна distinct users периода. Периодная медиана не вычислялась; дневные медианы не усреднялись.

### Вклад diagnostic thresholds

| Event-level threshold (strict >) | Valid events | Share of valid events | Recorded milliseconds | Recorded hours | Share of recorded subtotal |
|---|---:|---:|---:|---:|---:|
| 60 s | 212,744 | 15.655016% | 26,323,401,827 | 7,312.056063056 | 67.394299% |
| 300 s | 6,337 | 0.466316% | 5,168,537,586 | 1,435.704885000 | 13.232711% |
| 1800 s | 738 | 0.054307% | 2,525,203,666 | 701.445462778 | 6.465134% |

Пороги строго event-level; значения ровно на пороге не входят. Это вложенные, перекрывающиеся наборы, а не непересекающиеся категории. Доли counts используют total valid events, доли времени — весь valid recorded subtotal. Ничего не удаляется по этим порогам.

### Экстремумы всех дневных показателей

Все даты достижения min/max сохранены; All 114 dates означает постоянный показатель. Доли в raw scale 0..1, временные единицы указаны в именах. Это экстремумы **дневных** метрик, а не периодные user/event quantiles.

| Daily metric | Minimum | All minimum dates | Maximum | All maximum dates |
|---|---:|---|---:|---|
| observed_dau | 346.000000000 | 2018-07-19 | 1283.000000000 | 2018-06-18 |
| user_engagement_events | 10581.000000000 | 2018-09-20 | 21620.000000000 | 2018-06-25 |
| valid_engagement_events | 10581.000000000 | 2018-09-20 | 21620.000000000 | 2018-06-25 |
| missing_engagement_parameter_events | 0.000000000 | 2018-06-12, 2018-06-13, 2018-06-14, 2018-06-15, 2018-06-16, 2018-06-17, 2018-06-18, 2018-06-19, 2018-06-20, 2018-06-21, 2018-06-22, 2018-06-23, 2018-06-24, 2018-06-25, 2018-06-26, 2018-06-27, 2018-06-28, 2018-06-29, 2018-06-30, 2018-07-01, 2018-07-02, 2018-07-03, 2018-07-04, 2018-07-05, 2018-07-06, 2018-07-07, 2018-07-08, 2018-07-09, 2018-07-10, 2018-07-11, 2018-07-12, 2018-07-13, 2018-07-14, 2018-07-15, 2018-07-16, 2018-07-17, 2018-07-18, 2018-07-20, 2018-07-21, 2018-07-22, 2018-07-23, 2018-07-24, 2018-07-25, 2018-07-26, 2018-07-27, 2018-07-28, 2018-07-29, 2018-07-30, 2018-07-31, 2018-08-01, 2018-08-02, 2018-08-03, 2018-08-04, 2018-08-05, 2018-08-06, 2018-08-07, 2018-08-08, 2018-08-09, 2018-08-10, 2018-08-11, 2018-08-12, 2018-08-13, 2018-08-14, 2018-08-15, 2018-08-16, 2018-08-18, 2018-08-19, 2018-08-20, 2018-08-21, 2018-08-22, 2018-08-24, 2018-08-25, 2018-08-26, 2018-08-27, 2018-08-28, 2018-08-29, 2018-08-31, 2018-09-01, 2018-09-02, 2018-09-03, 2018-09-04, 2018-09-05, 2018-09-06, 2018-09-07, 2018-09-08, 2018-09-09, 2018-09-10, 2018-09-11, 2018-09-14, 2018-09-15, 2018-09-16, 2018-09-17, 2018-09-19, 2018-09-20, 2018-09-21, 2018-09-22, 2018-09-23, 2018-09-24, 2018-09-25, 2018-09-26, 2018-09-27, 2018-09-28, 2018-09-29, 2018-09-30, 2018-10-01, 2018-10-02, 2018-10-03 | 1.000000000 | 2018-07-19, 2018-08-17, 2018-08-23, 2018-08-30, 2018-09-12, 2018-09-13, 2018-09-18 |
| invalid_engagement_parameter_events | 0.000000000 | All 114 dates | 0.000000000 | All 114 dates |
| zero_engagement_events | 0.000000000 | 2018-06-12, 2018-06-13, 2018-06-14, 2018-06-15, 2018-06-16, 2018-06-17, 2018-06-18, 2018-06-19, 2018-06-20, 2018-06-21, 2018-06-22, 2018-06-23, 2018-06-24, 2018-06-25, 2018-06-27, 2018-06-28, 2018-06-29, 2018-06-30, 2018-07-01, 2018-07-02, 2018-07-03, 2018-07-04, 2018-07-05, 2018-07-06, 2018-07-07, 2018-07-08, 2018-07-09, 2018-07-10, 2018-07-11, 2018-07-12, 2018-07-13, 2018-07-14, 2018-07-15, 2018-07-16, 2018-07-17, 2018-07-18, 2018-07-19, 2018-07-20, 2018-07-21, 2018-07-22, 2018-07-23, 2018-07-24, 2018-07-25, 2018-07-26, 2018-07-27, 2018-07-28, 2018-07-29, 2018-07-30, 2018-07-31, 2018-08-01, 2018-08-02, 2018-08-03, 2018-08-04, 2018-08-05, 2018-08-06, 2018-08-07, 2018-08-08, 2018-08-09, 2018-08-10, 2018-08-11, 2018-08-12, 2018-08-13, 2018-08-14, 2018-08-15, 2018-08-16, 2018-08-18, 2018-08-19, 2018-08-20, 2018-08-22, 2018-08-23, 2018-08-24, 2018-08-25, 2018-08-26, 2018-08-27, 2018-08-28, 2018-08-30, 2018-08-31, 2018-09-01, 2018-09-02, 2018-09-03, 2018-09-04, 2018-09-05, 2018-09-06, 2018-09-07, 2018-09-08, 2018-09-09, 2018-09-10, 2018-09-11, 2018-09-13, 2018-09-14, 2018-09-15, 2018-09-16, 2018-09-17, 2018-09-18, 2018-09-19, 2018-09-20, 2018-09-21, 2018-09-22, 2018-09-23, 2018-09-24, 2018-09-25, 2018-09-26, 2018-09-28, 2018-09-29, 2018-09-30, 2018-10-01, 2018-10-02, 2018-10-03 | 2.000000000 | 2018-08-17 |
| positive_engagement_events | 10581.000000000 | 2018-09-20 | 21620.000000000 | 2018-06-25 |
| engagement_reporting_users | 332.000000000 | 2018-07-19 | 845.000000000 | 2018-06-25 |
| positive_engagement_users | 332.000000000 | 2018-07-19 | 845.000000000 | 2018-06-25 |
| reporting_user_coverage | 0.441153546 | 2018-06-18 | 0.982332155 | 2018-09-23 |
| total_recorded_engagement_time_msec | 263876837.000000000 | 2018-06-17 | 702514089.000000000 | 2018-06-30 |
| total_recorded_engagement_time_seconds | 263876.837000000 | 2018-06-17 | 702514.089000000 | 2018-06-30 |
| recorded_engagement_seconds_per_dau | 343.998947779 | 2018-06-18 | 1024.289817961 | 2018-06-21 |
| recorded_engagement_seconds_per_reporting_user | 520.994424679 | 2018-09-27 | 1084.851940874 | 2018-06-21 |
| recorded_engagement_seconds_per_valid_event | 23.935710085 | 2018-06-16 | 36.540601351 | 2018-06-21 |
| median_daily_recorded_engagement_seconds_per_reporting_user | 192.439000000 | 2018-08-05 | 328.322000000 | 2018-07-06 |
| p90_daily_recorded_engagement_seconds_per_reporting_user | 1192.053000000 | 2018-09-23 | 2315.692000000 | 2018-07-07 |
| p95_daily_recorded_engagement_seconds_per_reporting_user | 1885.407000000 | 2018-09-27 | 3899.090000000 | 2018-06-18 |
| max_daily_recorded_engagement_seconds_per_reporting_user | 7235.377000000 | 2018-09-28 | 86400.396000000 | 2018-07-05 |
| valid_engagement_events_over_60_seconds | 1269.000000000 | 2018-06-20 | 3515.000000000 | 2018-06-30 |
| valid_engagement_events_over_300_seconds | 17.000000000 | 2018-06-16 | 130.000000000 | 2018-06-30 |
| valid_engagement_events_over_1800_seconds | 0.000000000 | 2018-06-13, 2018-06-15, 2018-06-16, 2018-06-17, 2018-07-10, 2018-07-13, 2018-07-15, 2018-07-20, 2018-08-01, 2018-08-13, 2018-08-14, 2018-08-18, 2018-08-19, 2018-08-24, 2018-08-25, 2018-08-26, 2018-08-28, 2018-08-31, 2018-09-04, 2018-09-08, 2018-09-10, 2018-09-12, 2018-09-13, 2018-09-14, 2018-09-16, 2018-09-17, 2018-09-18, 2018-09-25, 2018-09-26, 2018-09-27, 2018-09-28, 2018-09-30, 2018-10-01, 2018-10-03 | 38.000000000 | 2018-06-21 |
| recorded_engagement_time_msec_over_60_seconds | 150863447.000000000 | 2018-06-16 | 502614227.000000000 | 2018-06-30 |
| recorded_engagement_time_msec_over_300_seconds | 7605955.000000000 | 2018-06-16 | 161214434.000000000 | 2018-06-30 |
| recorded_engagement_time_msec_over_1800_seconds | 0.000000000 | 2018-06-13, 2018-06-15, 2018-06-16, 2018-06-17, 2018-07-10, 2018-07-13, 2018-07-15, 2018-07-20, 2018-08-01, 2018-08-13, 2018-08-14, 2018-08-18, 2018-08-19, 2018-08-24, 2018-08-25, 2018-08-26, 2018-08-28, 2018-08-31, 2018-09-04, 2018-09-08, 2018-09-10, 2018-09-12, 2018-09-13, 2018-09-14, 2018-09-16, 2018-09-17, 2018-09-18, 2018-09-25, 2018-09-26, 2018-09-27, 2018-09-28, 2018-09-30, 2018-10-01, 2018-10-03 | 135516860.000000000 | 2018-06-21 |
| negative_engagement_parameter_events | 0.000000000 | All 114 dates | 0.000000000 | All 114 dates |

### Проверки и их ограничения

**1,974 local checks passed**, including checks repeated across 114 rows and 15 synthetic assertions. This count records assertions performed, not a blanket accuracy certification. Script: `PUBLIC_LOCAL_ARTIFACTS/phase25_step5_validate.py`; machine-readable results: `PUBLIC_LOCAL_ARTIFACTS/phase25_step5_validation.json`. Formulas, controls, extrema and threshold contributions are retained below as durable evidence; temporary files are supporting work records.

- 114 unique continuous ordered dates, 2018-06-12–2018-10-03; 27 aggregate columns; no IDs or user-day rows exported. Every Observed DAU matches CSV 16.
- CSV 13 contains this parameter only in user_engagement, entirely INT64, with no repeated keys, all-NULL values or mixed populated slots. CSV 14 confirms 1,358,951 values, 7 zeros, no negative values. SQL 21 reads key/int_value and relies on that prior cross-slot audit; it does not re-audit other typed slots. Non-INT-only or NULL-valued keys fail eligibility, repeated matching keys are invalid, and duplicate candidate events remain separate retained rows.
- Totals match controls exactly: 1,358,958 user_engagement events; 1,358,951 valid, 7 missing, 0 invalid, 7 zero, 1,358,944 positive and 0 negative events. UE = valid + missing + invalid; valid = zero + positive on every date. No adjustment to force agreement was needed.
- Daily reporting users ≤ Observed DAU and ≤ valid events; positive users ≤ reporting users and ≤ positive events. A valid zero counts as reporting. Coverage equals reporting users/DAU and lies in [0,1].
- Integer millisecond totals are preserved exactly; seconds=msec/1000, hours=msec/3600000. All three time ratios use the named matching denominator; weighted daily ratios recover ratios of sums on identical eligible dates (all 114 dates here). FLOAT64 comparisons use rel_tol=1e-12, abs_tol=1e-6; this is a computation tolerance, not statistical significance.
- Daily user-day quantiles are ordered 0≤median≤P90≤P95≤max≤daily known subtotal; reporting-user mean≤max. These are approximate quantiles of summed ID-day values, not event-level quantiles. Exact quantiles were not reproduced; daily medians were not averaged into a period median.
- For thresholds 60/300/1800 seconds, counts and time contributions are nested and bounded by positive/valid event counts and total recorded time. Positive contributions exceed threshold×count strictly. Thresholds apply before ID-day summation; sets overlap and must not be added together.
- All real output dates contain valid values. No-valid-day behavior is therefore checked structurally and synthetically, rather than claimed as exercised in CSV 21: counts=0 where appropriate, total time and threshold-time subtotals=NULL, undefined time ratios/user quantiles/max=NULL. Reporting coverage=0 if DAU>0, NULL if DAU=0. Genuine all-zero reporting is different: valid/reporting counts positive, total and time ratios=0, user quantiles/max=0.
- Synthetic checks cover absent key, present NULL, non-INT values, repeated key, negative INT64, valid zero, all-missing day, empty day, several events of one ID, ID without user_engagement retained in DAU, event threshold before user-day sum, equality versus > at all three thresholds, and retained large values/duplicate candidates. Missing/zero/multiple-event cases preserve source event grain; parameter arrays do not multiply the outer rows.

No individual source IDs or user-days were independently recomputed locally. Summed reporting users are reporting user-days, not period-distinct users; no session-level engagement or ratio to Gameplay Session Span was calculated.

### Аналитические выводы F34–F37

### F34. Recorded Engagement Time has near-complete event-key coverage but incomplete user-day reporting

- **Finding:** The observed subtotal can be reproduced while preserving a distinction between missing parameters, zero and absence of qualifying reports.
- **Quantitative Evidence:** Of **1,358,958 user_engagement events**, **1,358,951** contain eligible nonnegative INT64 values; **7** lack the key, **7** valid values are zero, **0** are invalid or negative. The subtotal is **39,058,795,809 milliseconds = 10,849.6655025 hours** under the /1000 conversion convention. Reporting user-days total **53,741**, versus **59,037 Observed active user-days**, giving **91.029354%** pooled coverage. The parameter appears only in user_engagement in CSV 13–14.
- **Interpretation:** Almost complete parameter presence among user_engagement events is different from reporting coverage among all Observed active IDs on each day. The remaining 5,296 active user-days have no valid baseline report; this is not evidence that they had zero real engagement. Zero is retained as a valid report.
- **Analytical or Business Implication:** Publish the measure as Recorded Engagement Time with valid/missing/invalid counts and reporting coverage. Keep the denominator label and distinguish the known subtotal from a complete measurement of all active IDs.
- **Limitations:** Seconds/hours use the parameter's millisecond naming convention; units, accumulation, overlap and foreground semantics are not independently validated. Large values and duplicate candidates remain retained. Requires Validation persists; the subtotal is not exact active time.
- **Source:** [SQL 21](../sql/phase2/21_daily_engagement_time.sql) / [CSV 21 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [CSV 13 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [CSV 14 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [Metric definitions](../notes/phase2_metric_definitions.md)

### F35. Daily weighting changes coverage and time-ratio summaries

- **Finding:** Equal-date averages and ratios of sums answer different questions, even on the same 114 dates.
- **Quantitative Evidence:** Mean daily coverage is **93.983294%**, versus **91.029354%** when weighted by Observed DAU, a **2.953939 percentage-point** difference. Equal-date versus denominator-weighted seconds are **686.805237 / 661.598587 per DAU**, **733.062966 / 726.796967 per reporting user-day**, and **28.647058 / 28.741872 per valid event**. The mean daily subtotal is **342,621.015868 seconds (95.172504 hours)** across reporting IDs combined.
- **Interpretation:** A ratio of sums weights each daily ratio by its denominator; an equal-date mean weights dates equally. Reporting-user-day and active-user-day weights differ from valid-event weights. These are aggregation effects, not behavioral improvements or declines.
- **Analytical or Business Implication:** For future Power BI, recompute coverage and time ratios from additive components on the same eligible dates; show an equal-date mean only when that estimand is intended. Keep raw subtotal, reporting coverage and unknown/no-valid flags together.
- **Limitations:** Summed daily reporting users are 53,741 user-days, not unique people or period-distinct IDs. Daily user medians/P90/P95 cannot recover a period distribution by averaging. If future dates lack valid values, denominator eligibility and unknown subtotals must remain explicit rather than filled with zero.
- **Source:** [SQL 21](../sql/phase2/21_daily_engagement_time.sql) / [CSV 21 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [CSV 13 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [CSV 14 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [Metric definitions](../notes/phase2_metric_definitions.md)

### F36. A minority of large event values contributes much of the recorded subtotal

- **Finding:** The recorded time sum is concentrated in large event-level parameter values.
- **Quantitative Evidence:** Values **>60 seconds**: **212,744 events (15.655016%)**, contributing **26,323,401,827 msec (67.394299%)**. Values **>300 seconds**: **6,337 (0.466316%)**, contributing **5,168,537,586 msec (13.232711%)**. Values **>1800 seconds**: **738 (0.054307%)**, contributing **2,525,203,666 msec (6.465134%)**. Shares use all 1,358,951 valid events and the full valid subtotal, respectively.
- **Interpretation:** Count share and time share describe different concentration. These are nested event-level sets, so their counts or contributions must not be added. Thresholds are diagnostics, not evidence that values are erroneous.
- **Analytical or Business Implication:** Preserve large values in the baseline and expose their contribution when reviewing accumulation or instrumentation semantics. Do not silently clip, drop, or convert the thresholds into behavioral classifications.
- **Limitations:** No threshold identifies invalidity, true inactivity or the cause of the tail. No capped sensitivity or session-level mapping was authorized. The event-level maximum from CSV 14 remains 5,243,585 raw units; daily user sums are a different distribution.
- **Source:** [SQL 21](../sql/phase2/21_daily_engagement_time.sql) / [CSV 21 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [CSV 13 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [CSV 14 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [Metric definitions](../notes/phase2_metric_definitions.md)

### F37. Daily user totals and calendar extrema require semantic caution

- **Finding:** Daily Recorded Engagement Time and coverage vary, and a large user-day sum reinforces the need to validate accumulation semantics.
- **Quantitative Evidence:** Daily subtotal ranges from **263,876.837 seconds on 2018-06-17** to **702,514.089 on 2018-06-30**. Coverage ranges **44.115355% on 2018-06-18** to **98.233216% on 2018-09-23**. The largest summed reporting user-day is **86,400.396 seconds on 2018-07-05**, slightly above 24 hours under the chosen conversion; it is retained without clipping.
- **Interpretation:** User-day sums aggregate several event emissions, whereas event quantiles summarize single values. The maximum is a measurement diagnostic, not proof of continuous use, a specific overlap mechanism or a known instrumentation defect. The property timezone and full capture are unresolved.
- **Analytical or Business Implication:** Keep day totals, user-day quantiles and event-tail diagnostics separate. Validate units, interval accumulation, overlap and clock/calendar behavior before treating the measure as active or foreground time; retain Requires Validation.
- **Limitations:** Unknown selection and obfuscation prevent representative app-wide or causal conclusions. Recorded Engagement Time is not reconstructed session span. No ratio to Gameplay Session Span or session-level engagement time has been calculated.
- **Source:** [SQL 21](../sql/phase2/21_daily_engagement_time.sql) / [CSV 21 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [CSV 13 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [CSV 14 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [Metric definitions](../notes/phase2_metric_definitions.md)

### Выполнение и объёмы SQL 21

One successful Dry Run and exactly **one SQL 21 SELECT**, using the unchanged `src/floodit_bigquery.py`, existing ADC, project `YOUR_EXECUTION_PROJECT_ID`, region US. Cache disabled; maximum_bytes_billed=1073741824 (1 GiB). No additional BigQuery queries or repeat execution.

- Estimated = processed: **951545586 bytes = 907.464586258 MiB = 0.886195885 GiB**, below the cap.
- Billed volume: **952107008 bytes = 908 MiB**; reported bytes do not establish a monetary charge.
- Job ID: **REDACTED_EXECUTION_ID**, execution_succeeded.
- Dry Run completed at 2026-12-07 14:48:29 UTC; execution completed by 14:48:35 UTC.
- Log: `PUBLIC_LOCAL_ARTIFACTS/phase25_step5_bigquery_log.jsonl`.

### Power BI, ограничения и остановка

По датам суммируются counts и известные time subtotals; известная сумма не становится полным активным временем. Coverage и time ratios пересчитываются из компонентов на одинаковых eligible dates; mean daily ratios — отдельный estimand. No-valid days сохраняют NULL; SUM с пропусками должен быть помечен как subtotal с покрытием, а не полный периодный результат. Daily users суммируются только как user-days. Дневные user-day quantiles не складываются и не усредняются в периодные; периодный max user-day можно получить как MAX дневных max. Диагностические пороги event-level и перекрываются. Recorded Engagement Time не делится на Gameplay Session Span: разные activity definitions и методологии; session-level engagement не рассчитан.

Сохраняются неизвестный отбор демонстрационных данных, обфускация, 50000 rows/day, неизвестный reported timezone и неподтверждённая идентичность людей. Units/accumulation/overlap/foreground semantics и точное активное время не подтверждены. Никаких причинных, retention, funnel или revenue выводов нет. Предыдущие SQL/CSV, Phase 1, инфраструктура, зависимости, биллинг и облачные настройки не изменены; дополнительных BigQuery запросов, Power BI, commit/push нет. Работа остановлена после шага 5.


## Step 6 — Final Validation & Documentation (2026-12-07)

**Phase 2.5: Completed.** [Final validation and Power BI contract](phase2_engagement_sessionization_validation.md). Итоговый аудит выполнен только локально по разрешённым SQL/CSV17–21, контрольным CSV13–16 и указанным методологическим документам. BigQuery queries=0, Dry Runs=0, обработано в Step6=0 bytes. Phase1 не перечитывалась.

**15220 assertions: PASS; FAIL=0**, в том числе 56 структурных SQL-проверок и 55 синтетических assertions. В новом validation report сохранены expected/actual/difference/PASS, 45 точных сравнений CSV18/19, 12 отдельных approximate-quantile comparisons, полная сверка дневных сумм/DAU/parameter counts и взвешенных формул. Существенных ошибок не обнаружено. Отличия FLOAT64 укладываются в rel_tol=1e-12, abs_tol=1e-6; approximate quantiles не обязаны совпадать. Это техническая и агрегатная проверка, не подтверждение поведенческой семантики или репрезентативности.

Baseline-v1 заморожен: O/E/G, 30 минут, strict gap, no midnight split, weighted ties, retained duplicate candidates, all singleton/potential-boundary inclusion. CSV19 — full-period 15/30/60 sensitivity, CSV20 — только daily 30-minute start-attributed baseline. CSV21 — Observed/user_engagement-only, не Gameplay-specific. Timestamp eligibility SQL17–20 отличается от event-date eligibility SQL21; отсутствие известных invalid timestamps и контрольные сверки сохраняются. SQL21 опирается на prior typed-slot audit CSV13/14 и не повторяет проверку других typed slots.

Валидация документирует Power BI grain/keys/types/units/filters, nonadditivity, NULL, рекомендуемые DAX templates и ограничения arbitrary date ranges. Целая сессия сохраняет events/span по дате старта даже вне выбранного диапазона; boundary flags остаются full-period. Дневные users не дают period-distinct ID; daily quantiles не дают pooled quantiles. DAX templates не исполнялись в Power BI; файл не создавался.

Session metrics и Recorded Engagement Time остаются **Requires Validation**. Не доказаны true/optimal timeout, exact active time, units/accumulation/overlap, timezone, полнота и репрезентативность. session_start emissions не ground truth. F01–F37 сохранены; F38 не добавлен, поскольку нового самостоятельного аналитического результата нет. Исторические In Progress checkpoints заменены только текущим completion status. Предыдущие SQL/CSV не исправлялись; retention/funnel/revenue, новые запросы, инфраструктура/зависимости/billing/cloud, commit/push отсутствуют. Работа остановлена после шага6.
