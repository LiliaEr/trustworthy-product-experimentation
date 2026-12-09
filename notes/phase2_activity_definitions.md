# Phase 2.4 Activity Definition Sensitivity

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


Prepared 2026-12-07. Source: `firebase-public-project.analytics_153293282.events_*`, 2018-06-12–2018-10-03. Definitions version: baseline-v1.

## Activity contracts

Observed (O): any recorded event. Gameplay (G) and Engagement (E) implement exactly the baseline candidates in phase2_event_taxonomy.md. G ⊆ E ⊆ O at event, identifier-day and window-union levels. These are explicit descriptive proxies; instrumentation semantics remain Requires Validation, including E/G stickiness. This task authorizes their implementation for sensitivity, not a claim of verified behavior.

### Gameplay allowlist (16 events; all also included in Engagement)

| Event | Inclusion rationale |
|---|---|
| `level_start` | Recorded standard level entry. |
| `level_start_quickplay` | Recorded Quickplay level entry. |
| `level_end` | Standard gameplay endpoint evidence; no success inference. |
| `level_end_quickplay` | Quickplay endpoint evidence; no success inference. |
| `level_complete` | Standard completion emission implies gameplay context, not a unique successful attempt. |
| `level_complete_quickplay` | Quickplay completion emission implies gameplay context, not a unique successful attempt. |
| `level_fail` | Standard failure emission implies gameplay context. |
| `level_fail_quickplay` | Quickplay failure emission implies gameplay context. |
| `level_retry` | Standard retry action/context. |
| `level_retry_quickplay` | Quickplay retry action/context. |
| `level_reset` | Standard reset action/context. |
| `level_reset_quickplay` | Quickplay reset action/context. |
| `post_score` | Score emission is gameplay evidence; score/time validity is not required for presence. |
| `use_extra_steps` | Extra-step use is a gameplay action candidate; no monetary inference. |
| `level_up` | Progression emission implies gameplay context; not an additional completion. |
| `completed_5_levels` | Milestone emission implies gameplay context; not five additional attempts. |

### Engagement allowlist (19 events)

All 16 Gameplay events above, plus exactly:

| Event | Inclusion rationale |
|---|---|
| `select_content` | Explicit content-selection action candidate; values/instrumentation are unverified. |
| `challenge_a_friend` | Social invitation action candidate, beyond gameplay itself. |
| `challenge_accepted` | Social acceptance action candidate; sparse observations do not invalidate presence. |

### Exclusions from both E and G

- `screen_view`: may be automatic; a screen observation does not guarantee interaction.
- `user_engagement`: automatic time emission; positive-time sensitivity is a separate proposed variant, not calculated here.
- `no_more_extra_steps`: exhaustion/notification versus deliberate action is unresolved.
- `firebase_campaign`, `first_open`, `dynamic_link_app_open`, `dynamic_link_first_open`: acquisition/open context alone does not establish a qualifying action.
- `session_start`: automatic start emission alone is insufficient.
- `spend_virtual_currency`, `ad_reward`, `in_app_purchase`: economy/reward/purchase emissions alone are not verified interaction; gameplay-specific `use_extra_steps` is retained for its action meaning.
- `app_exception`, `os_update`, `app_remove`, `app_update`, `error`, `app_clear_data`, `notification_foreground`: technical, lifecycle or notification emissions do not establish interaction.
- Any future/unknown event: excluded unless explicitly reviewed and versioned. O continues to include it.

## Calendar, identity, windows and NULL contract

Use reported `event_date`, safely parsed, not claimed UTC; exclude invalid dates and NULL/blank IDs without trimming or merging valid identifiers. Aggregate first to user_pseudo_id × activity_date with LOGICAL_OR flags. Preserve source rows; no parameter flattening or candidate deduplication. No level/board key requirement.

Source coverage uses the previously audited 114 continuous daily tables, independently of E/G event presence. The fixed source calendar is an explicit dataset-specific coverage contract, not dynamic discovery: rerunning on a changed source requires revalidation. Earlier audits established event_date/table-suffix agreement and no missing source days. Calendar coverage is not complete event capture.

WAU/MAU are exact distinct-ID unions over inclusive [d−6,d] / [d−29,d], never sums of DAU. First complete WAU: 2018-06-18; MAU: 2018-07-11. Incomplete window counts and stickiness are NULL. Covered empty sets yield zero counts. SAFE_DIVIDE yields NULL for zero denominators. Daily shares remain available independently of rolling-window completeness.

## Consistency review (reconciled at Phase 2.4 close, 2026-12-07)

- E/G match the existing taxonomy and metric definitions exactly. Their semantic Requires Validation status is retained; implementation and numerical checks do not verify event contracts.
- Existing Ready stickiness definitions apply to O only. Here explicit E and G variants use the matching activity set in numerator and denominator and inherit Requires Validation.
- **New Observed Users conflict resolved:** phase2_metric_definitions.md now defines IDs first observed through ANY recorded O event in the entire available sample, matching unchanged SQL/CSV 15. **New Engaged Users** (first E event) and **New Gameplay Users** (first G event) are separately named potential metrics, both Requires Validation and uncomputed here. Their first dates can differ from first O; IDs with no qualifying event have no corresponding E/G anchor. None of these three metrics is equivalent to new installations. The former E-based New Observed Users proposal is superseded explicitly, without recalculating any result.
- **Events per Active User potential eligibility mismatch:** the definitions require valid-ID O rows in the numerator; SQL 15 counts all event rows while excluding invalid IDs from DAU. Prior audit reports no invalid IDs, so no known numerical discrepancy in this sample; this is a contract difference if reused on other data. Not recalculated here.
- SQL 15 infers window coverage from observed dates; SQL 16 uses the independently audited source calendar. Equivalent for this confirmed source, but a covered day without qualifying E/G events must never invalidate a window.
- UTC/calendar boundary sensitivity remains unresolved and uncomputed. No retention, sessions or revenue metrics are computed.

## Interpretation limits

Obfuscated demonstration sample; exactly 50,000 rows per day, unknown selection mechanism. Counts describe retained pseudonymous identifiers, not people or representative app-wide activity. The strict Engagement allowlist does not cover all potential interactions with the application, including interactions represented only by excluded events. Narrower allowlists may also miss genuine activity absent from retained records. Outcomes and milestones can be automatic results of play; including them establishes recorded gameplay context, not a deliberate action on each emission or a unique attempt. Differences quantify definition sensitivity, not causal effects, retention or product success.


## Execution and local validation (2026-12-07)

BigQuery execution receipts (volume fields are not monetary charges):

```json
[
  {
    "timestamp_utc": "2026-12-07",
    "request_id": "REDACTED_EXECUTION_ID",
    "sql_file": "16_activity_definition_comparison.sql",
    "estimated_bytes": 343889198,
    "actual_bytes_processed": null,
    "actual_bytes_billed": null,
    "job_id": null,
    "status": "dry_run_succeeded"
  },
  {
    "timestamp_utc": "2026-12-07",
    "request_id": "REDACTED_EXECUTION_ID",
    "sql_file": "16_activity_definition_comparison.sql",
    "estimated_bytes": 343889198,
    "actual_bytes_processed": null,
    "actual_bytes_billed": null,
    "job_id": null,
    "status": "dry_run_succeeded"
  },
  {
    "timestamp_utc": "2026-12-07",
    "request_id": "REDACTED_EXECUTION_ID",
    "sql_file": "16_activity_definition_comparison.sql",
    "estimated_bytes": 343889198,
    "actual_bytes_processed": null,
    "actual_bytes_billed": null,
    "job_id": null,
    "status": "execution_submitting"
  },
  {
    "timestamp_utc": "2026-12-07",
    "request_id": "REDACTED_EXECUTION_ID",
    "sql_file": "16_activity_definition_comparison.sql",
    "estimated_bytes": 343889198,
    "actual_bytes_processed": 343889198,
    "actual_bytes_billed": 343932928,
    "job_id": "REDACTED_EXECUTION_ID",
    "status": "execution_succeeded"
  }
]
```

Export: 114 aggregate rows, 17 columns; no individual IDs. Validation: **31 checks passed**. No additional SQL was executed.

- PASS: 114 rows and 17 columns
- PASS: Unique continuous ordered dates
- PASS: Observed DAU equals CSV 15 on every date
- PASS: wau flags and first valid date
- PASS: wau agrees with CSV15 coverage
- PASS: engagement wau NULL pattern
- PASS: engagement DAU <= wau
- PASS: engagement wau ratio formula and NULLs
- PASS: gameplay wau NULL pattern
- PASS: gameplay DAU <= wau
- PASS: gameplay wau ratio formula and NULLs
- PASS: mau flags and first valid date
- PASS: mau agrees with CSV15 coverage
- PASS: engagement mau NULL pattern
- PASS: engagement DAU <= mau
- PASS: engagement mau ratio formula and NULLs
- PASS: gameplay mau NULL pattern
- PASS: gameplay DAU <= mau
- PASS: gameplay mau ratio formula and NULLs
- PASS: Gameplay <= Engagement <= Observed dau
- PASS: Gameplay <= Engagement <= Observed wau
- PASS: Gameplay <= Engagement <= Observed mau
- PASS: observed DAU <= WAU <= MAU on complete windows
- PASS: engagement DAU <= WAU <= MAU on complete windows
- PASS: gameplay DAU <= WAU <= MAU on complete windows
- PASS: engagement share of observed formula and NULLs
- PASS: gameplay share of observed formula and NULLs
- PASS: gameplay share of engagement formula and NULLs
- PASS: All ratios in [0,1]
- PASS: No negative numeric values
- PASS: Counts are integers

Zero-denominator cases are absent in this result. NULL behavior for zero is verified by SAFE_DIVIDE semantics and local formula validation; it cannot be empirically exercised by these nonzero source counts. Leading NULLs: 6 per WAU count/ratio, 29 per MAU count/ratio. Daily shares have no NULLs.

## Matched-date comparison

All means below use exactly the same **85 dates, 2018-07-11–2018-10-03**, across all three definitions and all five metrics. Stickiness is the arithmetic mean of daily ratios (equal date weights), not ratio of means. DAU/WAU/MAU units are identifiers; stickiness is a proportion.

| Definition | Mean DAU | Mean WAU | Mean MAU | Mean DAU/WAU | Mean DAU/MAU |
|---|---:|---:|---:|---:|---:|
| observed | 479.129411765 | 1874.847058824 | 5360.694117647 | 0.258062698 | 0.091666564 |
| engagement | 425.470588235 | 1610.917647059 | 4366.094117647 | 0.267405820 | 0.099127932 |
| gameplay | 422.482352941 | 1595.294117647 | 4320.235294118 | 0.268152961 | 0.099541650 |

Absolute and relative differences of the matched-date means (ratio differences are proportion units; multiply by 100 for percentage points):

| Comparison (A − B) | Metric | Absolute difference | Relative difference (%) vs B |
|---|---|---:|---:|
| engagement − observed | dau | -53.658823529 | -11.199234 |
| engagement − observed | wau | -263.929411765 | -14.077384 |
| engagement − observed | mau | -994.600000000 | -18.553567 |
| engagement − observed | dau_wau_ratio | 0.009343122 | 3.620485 |
| engagement − observed | dau_mau_ratio | 0.007461369 | 8.139684 |
| gameplay − observed | dau | -56.647058824 | -11.822914 |
| gameplay − observed | wau | -279.552941176 | -14.910706 |
| gameplay − observed | mau | -1040.458823529 | -19.409032 |
| gameplay − observed | dau_wau_ratio | 0.010090263 | 3.910004 |
| gameplay − observed | dau_mau_ratio | 0.007875086 | 8.591013 |
| gameplay − engagement | dau | -2.988235294 | -0.702337 |
| gameplay − engagement | wau | -15.623529412 | -0.969853 |
| gameplay − engagement | mau | -45.858823529 | -1.050340 |
| gameplay − engagement | dau_wau_ratio | 0.000747141 | 0.279403 |
| gameplay − engagement | dau_mau_ratio | 0.000413718 | 0.417357 |

## Last date: 2018-10-03

| Definition | DAU | WAU | MAU | DAU/WAU | DAU/MAU |
|---|---:|---:|---:|---:|---:|
| observed | 484.000000000 | 2200.000000000 | 6038.000000000 | 0.220000000 | 0.080158993 |
| engagement | 407.000000000 | 1848.000000000 | 5172.000000000 | 0.220238095 | 0.078692962 |
| gameplay | 402.000000000 | 1831.000000000 | 5116.000000000 | 0.219552157 | 0.078577013 |

| Comparison (A − B) | Metric | Absolute difference | Relative difference (%) vs B |
|---|---|---:|---:|
| engagement − observed | dau | -77.000000000 | -15.909091 |
| engagement − observed | wau | -352.000000000 | -16.000000 |
| engagement − observed | mau | -866.000000000 | -14.342498 |
| engagement − observed | dau_wau_ratio | 0.000238095 | 0.108225 |
| engagement − observed | dau_mau_ratio | -0.001466031 | -1.828904 |
| gameplay − observed | dau | -82.000000000 | -16.942149 |
| gameplay − observed | wau | -369.000000000 | -16.772727 |
| gameplay − observed | mau | -922.000000000 | -15.269957 |
| gameplay − observed | dau_wau_ratio | -0.000447843 | -0.203565 |
| gameplay − observed | dau_mau_ratio | -0.001581980 | -1.973552 |
| gameplay − engagement | dau | -5.000000000 | -1.228501 |
| gameplay − engagement | wau | -17.000000000 | -0.919913 |
| gameplay − engagement | mau | -56.000000000 | -1.082753 |
| gameplay − engagement | dau_wau_ratio | -0.000685938 | -0.311453 |
| gameplay − engagement | dau_mau_ratio | -0.000115949 | -0.147343 |

Last-date daily shares:

- engagement_share_of_observed_dau: 0.840909090909 (84.090909%).
- gameplay_share_of_observed_dau: 0.830578512397 (83.057851%).
- gameplay_share_of_engagement_dau: 0.987714987715 (98.771499%).

Both last-date completeness flags are TRUE. A narrower activity definition can change numerator and denominator at different rates; stickiness need not decrease with audience size. Differences do not identify technical-only people: O minus E means no retained qualifying E observation in the specific window. It does not prove no real interaction.

## Объяснение SQL-конструкций

- `WITH` задаёт последовательные именованные этапы одного SELECT, а не дополнительные запросы.
- `GENERATE_DATE_ARRAY` и `UNNEST` создают календарь ранее подтверждённых дат источника. Здесь UNNEST разворачивает только календарный массив, не параметры событий.
- Постоянный фильтр `_TABLE_SUFFIX` ограничивает чтение дневными таблицами периода; выбираются только нужные поля.
- `SAFE.PARSE_DATE` возвращает NULL при ошибке преобразования даты. `GROUP BY user_pseudo_id, activity_date` сначала сводит события к одному идентификатору за день.
- `LOGICAL_OR(event_name IN (...))` отмечает наличие хотя бы одного события allowlist в этом user-day. Повторные события не увеличивают число активных идентификаторов.
- `TRIM` используется только для проверки пустого ID: само значение ID не преобразуется, идентификаторы не объединяются.
- Отдельный `coverage` соединяет календарь с календарём и считает 7/30 покрытых дат. Флаги не зависят от наличия Engagement/Gameplay.
- `LEFT JOIN ... BETWEEN` сопоставляет каждой дате user-days за последние 30 дней включительно и сохраняет дату даже при отсутствии подходящих идентификаторов.
- `COUNT(DISTINCT IF(условие, user_pseudo_id, NULL))` считает точное объединение подходящих ID, игнорируя NULL. Дополнительное условие последних 7 дней даёт WAU; весь интервал соединения даёт MAU. Это не сумма DAU и не приближённый подсчёт.
- `IF(is_complete_..._window, count, NULL)` скрывает неполные окна. `SAFE_DIVIDE` возвращает NULL при нулевом знаменателе, а NULL неполного знаменателя распространяется в stickiness.
- `ORDER BY activity_date` фиксирует календарный порядок CSV. Финальный SELECT содержит только дневные агрегаты и флаги, без индивидуальных ID.


## Phase 2.4 completion

Phase 2.4 is complete as of 2026-12-07. The documentation-only close reconciles first-observation terminology; existing Engagement and Gameplay definitions, allowlists and Requires Validation statuses are unchanged. No SQL/CSV changes, new metric calculations or BigQuery requests were made during this close.
