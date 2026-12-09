# Phase 2.6 — Cohort Analysis & Retention: Final Validation

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


Дата: 2026-12-08. Step 6 — Final Validation & Documentation.

## Executive Summary

**Phase 2.6 Completed в пределах локальной технической валидации. Содержательная интерпретация: Requires Validation.** Необъяснённых существенных числовых расхождений не обнаружено. C reported First Observed Activity остаётся baseline; это первая активность в доступной записи, не подтверждённая установка.

Проверены все восемь CSV22–26, вложенные агрегаты CSV22 и diagnostics JSON SQL26, все 1 026 пересекающихся ячеек SQL24/25 и все 18 пересекающихся summaries. Пересчитаны 18 summaries SQL24, 186 summaries SQL25 и 117 сравнений SQL26. 288 строк sensitivity отвечают 32 slots × 3 определения × 3 горизонта. Повторные assertions не считаются независимыми доказательствами.

Новый реестр: **322 PASS, 0 FAIL, 7 NOT VERIFIED, 3 NOT APPLICABLE**. Внутри PASS — 13 дополнительных synthetic assertions и 151 проверка строк таблиц F44–F55. Повторно выполнены прежние блоки: 409 / 3 765 / 9 623 / 101 721 / 4 735 assertions, все PASS; отдельно 22 mock safety tests PASS. Эти числа не складываются в число независимых свойств.


**Execution receipt этого Step 6: BigQuery SELECT = 0; Dry Runs = 0; bytes processed = 0.** Только локальные чтения и Python standard library, существующая .venv; облачные клиенты не создавались. Предыдущие SQL/CSV, Phase 1, зависимости и инфраструктура не изменялись. Power BI файлы, commit/push и Funnel Analysis не выполнялись.

## Validation Scope

Полный контроль предоставленных агрегатов и SQL22–26, cross-query reconciliation с существующими CSV09/10/12/15/16/20, воспроизведение summaries и описательной статистики. Не выполнено повторное построение результатов из 5.7 млн исходных событий: raw events и индивидуальные memberships в локальных CSV отсутствуют; cloud execution запрещён. Статический анализ SQL подтверждает алгоритм, но не заменяет независимую проверку исходных записей.

Reported observation window: 2018-06-12–2018-10-03 включительно, 114 дней. SQL26 primary UTC: 2018-06-13–2018-10-02; UTC_boundary_diagnostic: 2018-06-12–2018-10-03. Фактический timestamp span UTC: 2018-06-12 07:00:10.908005–2018-10-04 07:01:23.482, 115 UTC дат. Ни зрелость, ни внутренние даты не гарантируют полное наблюдение событий.

## Source Files

Контракты: [methodology](phase2_cohort_methodology.md), [metric definitions](phase2_metric_definitions.md), [activity definitions](phase2_activity_definitions.md), [quality report](phase2_data_quality_report.md), [product report](../reports/phase2_product_analytics_report.md). Phase 1 не перечитывалась.

| Source | Rows | Columns | SHA256 retained evidence |
| --- | ---: | ---: | --- |
| [22_cohort_anchor_validation.csv](../data/processed/phase2/22_cohort_anchor_validation.csv) | 1 | 7 | `d326b2e1a6b94503aee148283e97aaf9b6ca3835c703eb3f4326d53aeb36f541` |
| [23_cohort_construction.csv](../data/processed/phase2/23_cohort_construction.csv) | 114 | 17 | `5901bbb8f2003e294adf51f4ba26d2128d8392a771c3b84133a2d569e6647b93` |
| [24_cohort_retention.csv — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) | 1026 | 8 | `cb55a7effb7207fb54ee5f5f872584db1a53d3a7ff223558c61382b4bd750362` |
| [24_cohort_retention_summary.csv](../data/processed/phase2/24_cohort_retention_summary.csv) | 18 | 8 | `11b8015510ad485fb1ae056dc6ca35d79688a8bd2ac00d627958f892cc321ec8` |
| [25_retention_curve_summary.csv](../data/processed/phase2/25_retention_curve_summary.csv) | 186 | 8 | `6d2375faa9d52a95c5b02fbac6570bf023a89a3409db7145e22dc13b40faaf2b` |
| [25_retention_matrix.csv — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) | 10602 | 8 | `870a4fc065b27af288292b9b89b907d8f1f714a302c56c730f240fa17ff03945` |
| [26_retention_sensitivity.csv](../data/processed/phase2/26_retention_sensitivity.csv) | 288 | 12 | `cfead13d77bb26f0f553a7004571e327276f7e1ac0e3a9217194d7486098a4e3` |
| [26_retention_sensitivity_comparison.csv](../data/processed/phase2/26_retention_sensitivity_comparison.csv) | 117 | 35 | `4597604161fb4bf820074bad7d8d64c6f1f7d9c82f5b5b49156b14247a08a4fd` |

SQL inspected: [SQL22](../sql/phase2/22_cohort_anchor_validation.sql), [SQL23](../sql/phase2/23_cohort_construction.sql), [SQL24](../sql/phase2/24_cohort_retention.sql), [SQL25](../sql/phase2/25_retention_matrix.sql), [SQL26](../sql/phase2/26_retention_sensitivity.sql). CSV09/10 establish recorded daily volume/date/timestamp diagnostics; CSV12 supplies prior anchor reconciliation; CSV15/16/20 supply compatible first-observed and activity-day totals. Все ссылки ведут к локальному сохранённому evidence, не к новому запросу.

## Validation Methodology

1. Проверка полного набора строк: schemas, типы после явного parsing, keys, domains, NULLs, bounds, date arithmetic и maturity.
2. Сверка сопоставимых populations: reported C baseline отдельно от UTC/native/common/matched. Integer counts сравниваются точно; для исходных float rates применяется `math.isclose(rel_tol=1e-12, abs_tol=1e-14)`. Это допускает двоичное округление при делении и суммировании, но не заменяет точное сравнение числителей/знаменателей.
3. Независимый пересчёт summaries из cohort cells, mean из fractions `retained/cohort_size`, covariance через суммы произведений, Spearman через средние ranks ties. Выводимые в отчёте шесть знаков проверяются с абсолютным допуском 0.0000005 в показанной единице (%/pp/correlation); целочисленные значения в таблицах также не могут отличиться на 1 при таком допуске.
4. Rerun ранее документированных проверок сохраняет их первоначальное покрытие, повторения и ограничения. SQL26 comparison generator воспроизводит арифметику из SQL26 aggregate counts, но не извлекает membership заново.
5. Каждый новый тест имеет expected, actual, status, source в реестре ниже. Строка с числом ошибок равным нулю означает проверку всех соответствующих строк, а не sample. PASS относится к указанной проверке, не к полноте источника.

## Structural Validation

| Table | Expected → actual | Grain / key | NULL / numeric / calendar result |
| --- | --- | --- | --- |
| CSV22 | 1×7 → 1×7 | singleton JSON envelope; nested keys below | All seven fields parse as JSON; no user IDs exported |
| CSV23 | 114×17 → 114×17 | cohort_date | All cohort sizes positive; dates continuous; follow-up 113..0; flags exact |
| CSV24 | 1 026×8 → 1 026×8 | cohort_date × day_n × activity_definition | D1/7/30; 912 mature, 114 immature; 70 mature zeros |
| CSV24 summary | 18×8 → 18×8 | maturity_scenario × activity_definition × day_n | two scenarios × 3 × 3; all denominators positive |
| CSV25 | 10 602×8 → 10 602×8 | cohort_date × day_n × activity_definition | D0..30; 9 207 mature, 1 395 immature; 896 mature zeros |
| CSV25 summary | 186×8 → 186×8 | maturity_scenario × activity_definition × day_n | two scenarios × 3 × 31; all denominators positive |
| CSV26 | 288×12 → 288×12 | basis × scenario × group × anchor × definition × N | single JSON payload; all 288 denominators positive; rates in [0,1] |
| CSV26 comparison | 117×35 → 117×35 | comparison_type × basis × group × definition × N | signed differences may be negative; pairwise matched fields only |

CSV22 nested keys: `anchor_summary(anchor)`; `cohorts(anchor,anchor_date)`; `cohort_size_distribution(anchor)`; `maturity(anchor,day_n)`; `pair_summary(pair,basis)`; `pair_signed_distribution(pair,basis,signed_days)`; diagnostics singleton. Anchors A/B/C only. Counts nonnegative except signed day differences; date/timestamp anomalies remain diagnostic evidence. Approx quantiles tested for length/order/endpoints, not independently recomputed as exact BigQuery approximate quantiles. Exact median is independently reconstructed from signed distributions.

O/E/G categorical domain is exactly Observed/Engagement/Gameplay. Summary scenarios exactly horizon_specific/common_d30. Boolean CSV values True/False parse explicitly; empty string is imported as NULL, never an empty numerical string or 0. CSV22 JSON scalar/array types remain nested, not Power BI numeric inference. SQL26 allowable categorical combinations are the 32 declared slots, not the Cartesian product of all distinct labels.

All SQL23–25 use the same reported-date parsing, non-NULL/nonblank-ID exclusion (TRIM only as predicate), all-event O membership and G/E 16/19 event allowlists. No timestamp requirement or D0 E/G condition is added. SQL26 retains the allowlists and explicitly switches both anchor and return date together; B has no reported-calendar result. Static review found no cross-calendar numerator mixing.

## Cross-query Reconciliation

| Pair | Expected | Actual / result | Source |
| --- | --- | --- | --- |
| SQL22 ↔ SQL23 | C: 114 cohorts, 15 175 IDs, all daily sizes equal | exact equality; D1 113/15 079, D7 107/14 494, D30 84/11 782 | CSV22 cohorts/maturity; CSV23; prior block1 |
| SQL23 ↔ SQL15/16/20 | daily first observed equal CSV15; O/E/G user-days equal compatible daily sums | all daily first-observed sizes and period sums equal; reported calendars consistent | independent ledger; prior block1 |
| SQL23 ↔ SQL24 | each size/flag/target and eligible population equal | all 1 026 sizes/flags/targets equal; common D30 selects 84 cohorts/11 782 IDs | CSV23/24; prior block2 |
| SQL23 ↔ SQL25 | 342 D0 counts; shared size/maturity; O D0 100% | 114×3 counts equal; O 15 175/15 175; E 11 374, G 11 220 | CSV23/25 |
| SQL24 ↔ SQL25 | 1 026 matrix cells, 18 summaries | every integer, flag and target exact; weighted and mean rates within tolerance; both maturity scenarios | independent ledger + prior block3 |
| SQL24/25 ↔ SQL26 | reported C native baseline only | 9 comparable horizon-specific rows: integer counts exact, rates within tolerance | CSV24/25 horizon_specific; CSV26 reported/native/C |
| SQL22 ↔ SQL26 | same A/B/C definitions; reported A/C maturity equal; B diagnostic differences explained | reported A/C exact; B edge-inclusive counts 6 003/5 715/4 426 versus strict UTC 5 888/5 608/4 312 | CSV22/26 diagnostics, static SQL review |

Native C reported D1 O/E/G counts 2 382/1 850/1 835 on 15 079 eligible; D7 1 072/868/866 on 14 494; D30 340/303/303 on 11 782. Common D30 D1 2 024/1 546/1 536, D7 955/760/758, D30 340/303/303, all on 11 782. These populations are deliberately different at D1/D7.

SQL26 reported C native has no common_d30 scenario and no cohort-level mean: it cannot be compared to CSV24 common D1/D7 as identical or used to reconstruct an unweighted mean. SQL22 B provisional maturity uses UTC dates against reported-label bounds; strict UTC instead excludes boundary-adjacent dates. B within-window diagnostics 6 078 versus 5 949: 54 additional IDs before strict start and 75 after strict end. D1/D7/D30 eligibility differences 115/107/114 are explained by the declared windows, not a counting defect. SQL22 matched-date totals over all eligible anchors are not identical to SQL26 matched/mature/in-window sets.

## Methodological Invariants

| Invariant | Outcome | Evidence / qualification |
| --- | --- | --- |
| One ID / one cohort within anchor | NOT VERIFIED independently | SQL MIN/PARTITION/GROUP BY enforce construction; exported multiple_anchor_ids=0 is reported diagnostic only |
| Unique ID-day | NOT VERIFIED independently | GROUP BY and zero duplicate diagnostics; no raw local ID-day table |
| Nonnegative age C | PASS aggregate/static | C=min(date), negative_age_user_days=0; raw independent verification unavailable |
| G ≤ E ≤ O | PASS all aggregate cells | same ID membership, nested flags/allowlists; not an independent raw set audit |
| retained ≤ eligible | PASS | all mature cells and sensitivity rows; exact integer bounds |
| Exact-day; no D0 E/G gate | PASS static + synthetic | equality target=anchor+N; E/G numerator flags only; no survival monotonicity restriction |
| Immature NULL, mature zero | PASS | 114/1 395 immature cells SQL24/25; 70/896 mature zeros retained |
| Matched equality | PASS aggregate | all 72 matched output rows equal paired returns/denominators; actual identity/date matching NOT VERIFIED independently |
| Common subset | PASS bounds/static | numerators/denominators/inversion counts bounded; ID-set inclusion NOT VERIFIED independently |
| Equal common denominators | PASS | pairwise, three-way and same-ID calendar comparisons; cohort-date counts may differ by anchor |
| Decomposition | PASS | all 117 comparisons satisfy (NL−CL)+(CL−CR)+(CR−NR)=NL−NR; arithmetic, not causal |
| Zero-denominator NULL | PASS synthetic/static | SAFE_DIVIDE and local model; empirical CSV26 exercise NOT APPLICABLE (no empty populations) |

SQL26 memberships and slots each contain 32 unique tuples and form a bijection. Each tuple expands to 9 output keys, giving all 288 rows without duplicate key. Pairwise requires both eligibility flags, matched adds date equality, three-way requires all three flags; calendar_common requires both calendar eligibilities; B_quality requires uB AND inversion_events=0; boundary uses wA/wB/wC with UTC activity. The nonblank diagnostics payload is emitted once. All synthetic membership conditions agree with these declared rules; no independent raw membership audit is claimed.

## Reproducibility

| Calculation | Local reproduction | Independence boundary |
| --- | --- | --- |
| SQL24 summary | all 18 rows; integer counts exact, weighted/mean within tolerance | recalculated from cohort CSV24; no new raw-event query |
| SQL25 curves | all 186 rows; integer counts exact, weighted/mean within tolerance | recalculated from CSV25 fractions; same upstream source |
| SQL26 comparison | all 117 rows and all numeric columns reproduced | same documented generator rerun; additional independent decomposition check |
| Early/late | all 18 F50 rows independently rebuilt | fixed 42-day groups, 8 125 versus 3 657 IDs, same D30 horizon coverage |
| Pearson/Spearman | all 9 pairs independently recalculated | covariance via sum-products; average tied ranks; prior formula and standard-library checks also reproduced |
| Sensitivity | native/common/matched/calendar/quality/boundary arithmetic reproduced | membership source retained SQL26 aggregates, not re-extracted raw records |

All three generated summary/comparison files in /tmp were compared with repository evidence; exact integer and floating tolerance checks pass. Byte equality is an additional reproduction property, not required for equivalent float formatting. Existing synthetic cases in all five prior validation blocks rerun successfully; their code remains in methodology.

### Re-run commands

Run from repository root with existing `.venv/bin/python`, without cloud clients. The complete independent Step6 script is embedded in the final section of this report. First extract and run the six historical Python blocks in methodology (block4 is descriptive calculations, the others validation); they write only to /tmp. Then run the embedded Step6 script. Do not copy BigQuery execution receipts as commands.

```python
import re, subprocess
from pathlib import Path
text = Path('notes/phase2_cohort_methodology.md').read_text()
blocks = re.findall(r'```python\n(.*?)```', text, re.S)
assert len(blocks) == 6
for i, block in enumerate(blocks):
    p = Path(f'PUBLIC_LOCAL_ARTIFACTS/cohort_prior_{i}.py')
    p.write_text(block)
    result = subprocess.run(['.venv/bin/python', str(p)], capture_output=True, text=True)
    Path(f'PUBLIC_LOCAL_ARTIFACTS/cohort_prior_{i}.log').write_text(result.stdout + result.stderr)
    assert result.returncode == 0, (i, result.stderr)
# Extract the single script under Independent Step6 Script below and execute it.
```

## Synthetic Tests

New Step6: 13 assertions PASS, zero failures. Cases: empty denominator→NULL; NULL anchor exclusion; mature zero; neighboring D6/D8 do not count as D7; four repeated events count once; qualifying E/G D7 without E/G D0; exact final-date D30 eligibility; one-day immature exclusion; before-window anchor; 1970 first-touch eligible syntax but outside incident window; average ties; local D7→D8 rise; unequal cohort weights (0.5 weighted versus 2/3 mean).

Previously documented cases also cover timestamp representability/positivity, first_open timestamp ties including invalid tied date/no later substitution, inconsistent first_touch, reported/UTC return differences, same-date absolute inversion, empty common and matched populations, D0 final observation date, D31 excluded, and arithmetic decomposition. Counts: Step2 27, Step3 14, Step4 14, Step5 24; Step1 synthetic groups remain in its 409 assertions. These overlap conceptually and are not independent samples. Synthetic data exercises local reference models and static policies, not execution of BigQuery SQL or Power BI DAX.

## Findings Review

F01–F55 preserved; no F56 added. Historical scope statements inside older findings remain verbatim checkpoints, including “Step6 not started” inside F55; current status is controlled by this validation and the current progress header.

| Finding | Checked evidence | Result and interpretive status |
| --- | --- | --- |
| F44 | all 9 horizon-specific table rows from CSV24/25 | PASS numeric; definition sensitivity, Requires Validation |
| F45 | all 9 common rows and 84/11 782 membership totals | PASS numeric; fixed common population does not establish representativeness |
| F46 | all 6 activity-gap rows; weighted vs mean range 0.523614–2.724320 pp | PASS arithmetic; scope limited to D1/7/30 |
| F47 | full 31-day common curve, transition analysis | PASS; 10/9/9 local rises; maximum D11→12, not survival |
| F48 | all 6 selected horizon rows; D0/weighting gaps via descriptive recalculation | PASS; E/G D0 coverage remains below 100% |
| F49 | all 3 zero-distribution rows, 896 mature zeros and 1 395 immature cells | PASS; zero recorded activity is not proven churn |
| F50 | all 18 early/late rows independently reconstructed | PASS; descriptive, confounded calendar/population comparison |
| F51 | all 9 Pearson/Spearman rows; two independent covariance implementations | PASS; aggregate associations, no individual or causal claims |
| F52 | 15 native rows; 12 pairwise rows traced to comparison CSV; decomposition | PASS numerical; native and common are different populations |
| F53 | 9 three-way and 12 matched rows; 72 output rows | PASS aggregate equality; actual membership NOT VERIFIED independently |
| F54 | all 6 calendar-control rows; boundary deltas and offsets from diagnostics | PASS; strict window is policy, not full-capture assurance |
| F55 | all 3 quality rows and source inversion counts | PASS; removes 3 847/3 650/2 762 from 5 888/5 608/4 312, leaves 2 041/1 958/1 550; not corrected truth |

All numerical checks concern descriptive evidence. No new substantive analytical finding was necessary for completing validation.

## Analytical Limitations

| Risk | Consequence / interpretation rule |
| --- | --- |
| Unknown sampling mechanism; exactly 50 000 recorded events/day | Recorded sample volume is controlled/selected in an unknown way; randomness and representativeness are not established |
| Obfuscation | Placeholder values and internal inconsistencies constrain semantic validation |
| Incomplete capture | Missing qualifying recorded event does not prove no real activity, inactivity or churn |
| user_pseudo_id identity | IDs may reset, split or merge real usage; counts are pseudonymous IDs, not people |
| Left truncation | Earliest observed date may follow real acquisition/earlier activity; first cohort especially affected; C is not installation |
| Right censoring | Immature cells are unavailable, not zero; maturity only makes target date nominally observable |
| Reported vs UTC | Reported timezone unknown; reported date cannot be converted to UTC by assumption; both anchor/return must share basis |
| Partial UTC boundaries | Recorded extrema and 115 dates do not show continuous capture; strict UTC excludes edges conservatively and still has unknown capture |
| First-touch anomalies | Positive/representable timestamps can be semantically implausible; 1970 dates and absolute inversions remain diagnosed |
| Selection bias | Anchor eligibility, fixed common/matched sets and anomaly exclusions select different populations |
| Population composition | Horizon-specific denominators change by N; common D30 excludes later cohorts; early/late differ in size and event/calendar mix |
| Activity sensitivity | O includes technical/background events; E/G are recorded allowlist proxies with Requires Validation semantics |
| Non-causal interpretation | Definition/calendar/population differences, correlations and decomposition are descriptive; no intervention or true product-retention effect established |

Do not label mature cohorts “fully observed”. Do not label First Observed Activity “installation date”. Do not label zero qualifying returns “proven churn”. Retention interpretation remains **Requires Validation** after technical acceptance.

## Power BI Data Contract

Contract is preliminary; no Power BI model/file is created. All imports must preserve column names, parse ISO dates explicitly, use Whole Number for counts/day, True/False for flags, Decimal Number for ratios/pp and Text for categories/JSON. Rates stored as fractions (0..1), formatted as Percentage; pp fields already in percentage points, never percent-format again. Relative differences are fractions and can be negative. Every raw CSV is evidence, not automatically a ready fact table.

### Table purposes, keys and date roles

| Table | Purpose / grain / primary key | Date roles and aggregation restrictions |
| --- | --- | --- |
| CSV22 flattened diagnostics | singleton source quality | no date role; nonadditive diagnostics; staging JSON only |
| CSV22 anchor_summary | per anchor summary; anchor | before/within/after categories add within anchor only; eligible/missing complement, not extra populations |
| CSV22 cohorts | anchor × anchor_date | cohort date role; cohort_ids additive across disjoint dates within one anchor only |
| CSV22 cohort_size_distribution | one row/anchor | no date relation; mean/quantiles nonadditive; do not expand quantile array into cohort fact |
| CSV22 maturity | anchor × N | provisional calendar convention; mature_ids repeated horizons; do not join to all cohort rows |
| CSV22 pair_summary | pair × basis | full eligible common population diagnostics; no target-date role; no mixing with mature SQL26 sets |
| CSV22 pair_signed_distribution | pair × basis × signed_days | count IDs additive over difference bins only within one pair/basis |
| CSV23 | daily C cohort dimension/size and diagnostics; cohort_date | cohort role; size additive across distinct cohorts only; period user-days/events additive across disjoint cohorts, not arbitrary activity dates |
| CSV24 | D1/7/30 exact-day fact; cohort_date × N × definition | cohort and target roles separate; repeated size semi-additive across cohort dates only |
| CSV24 summary | scenario × definition × N | whole-population summary; no cohort/target date slicing, no fabricated date relation |
| CSV25 | D0..30 exact-day fact; cohort_date × N × definition | primary matrix/curve source; D0 coverage; same semi-additivity restrictions as CSV24 |
| CSV25 summary | scenario × definition × N | precomputed whole-population display, not source for arbitrary cohort-date slicers |
| CSV26 | basis × scenario × group × anchor × definition × N | aggregate sensitivity fact, no individual cohort/target date column; all rows already mature per selected policy |
| CSV26 comparison | type × basis × group × definition × N | ordered comparison display; left/right anchor text identifies measures; no date relation; comparisons nonadditive |

### Column-level import manifest

All exported columns are listed below. INT units are IDs unless stated otherwise: cohort counts=dates, user_days=ID-days, events=recorded rows, day_n/followup/signed_days=calendar days. Nullable means empty CSV field → BLANK. Nonnullable imported fields must fail refresh validation on missing/invalid value, rather than silently coercing it.

**22_cohort_anchor_validation.csv**

| Column | Type | Units / NULL semantics | Aggregation |
| --- | --- | --- | --- |
| `diagnostics` | Text (JSON) | aggregate payload; staging only; nonnullable | non-additive |
| `anchor_summary` | Text (JSON) | aggregate payload; staging only; nonnullable | non-additive |
| `cohorts` | Text (JSON) | aggregate payload; staging only; nonnullable | non-additive |
| `cohort_size_distribution` | Text (JSON) | aggregate payload; staging only; nonnullable | non-additive |
| `maturity` | Text (JSON) | aggregate payload; staging only; nonnullable | non-additive |
| `pair_summary` | Text (JSON) | aggregate payload; staging only; nonnullable | non-additive |
| `pair_signed_distribution` | Text (JSON) | aggregate payload; staging only; nonnullable | non-additive |

**23_cohort_construction.csv**

| Column | Type | Units / NULL semantics | Aggregation |
| --- | --- | --- | --- |
| `cohort_date` | Date | reported calendar date; nonnullable | non-additive |
| `cohort_size` | Whole Number | IDs / diagnostic counts; nonnullable | additive over disjoint C cohorts; diagnostic totals as labelled |
| `available_followup_days` | Whole Number | days; nonnullable | non-additive |
| `is_d1_mature` | Boolean | calendar maturity; nonnullable | non-additive |
| `is_d7_mature` | Boolean | calendar maturity; nonnullable | non-additive |
| `is_d30_mature` | Boolean | calendar maturity; nonnullable | non-additive |
| `d0_observed_users` | Whole Number | IDs / diagnostic counts; nonnullable | additive over disjoint C cohorts; diagnostic totals as labelled |
| `d0_engagement_users` | Whole Number | IDs / diagnostic counts; nonnullable | additive over disjoint C cohorts; diagnostic totals as labelled |
| `d0_gameplay_users` | Whole Number | IDs / diagnostic counts; nonnullable | additive over disjoint C cohorts; diagnostic totals as labelled |
| `observed_user_days` | Whole Number | ID-days; nonnullable | additive over disjoint C cohorts; diagnostic totals as labelled |
| `engagement_user_days` | Whole Number | ID-days; nonnullable | additive over disjoint C cohorts; diagnostic totals as labelled |
| `gameplay_user_days` | Whole Number | ID-days; nonnullable | additive over disjoint C cohorts; diagnostic totals as labelled |
| `negative_age_user_days` | Whole Number | ID-days; nonnullable | additive over disjoint C cohorts; diagnostic totals as labelled |
| `multiple_anchor_ids` | Whole Number | IDs / diagnostic counts; nonnullable | additive over disjoint C cohorts; diagnostic totals as labelled |
| `invalid_d0_membership_ids` | Whole Number | IDs / diagnostic counts; nonnullable | additive over disjoint C cohorts; diagnostic totals as labelled |
| `duplicate_user_day_count` | Whole Number | IDs / diagnostic counts; nonnullable | additive over disjoint C cohorts; diagnostic totals as labelled |
| `source_event_count` | Whole Number | recorded events; nonnullable | additive over disjoint C cohorts; diagnostic totals as labelled |

**24_cohort_retention.csv**

| Column | Type | Units / NULL semantics | Aggregation |
| --- | --- | --- | --- |
| `cohort_date` | Date | reported calendar date; nonnullable | non-additive |
| `day_n` | Whole Number | days; nonnullable | non-additive |
| `target_date` | Date | reported calendar date; nonnullable | non-additive |
| `activity_definition` | Text | categorical key; nonnullable | non-additive |
| `cohort_size` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `is_mature` | Boolean | calendar maturity; nonnullable | non-additive |
| `retained_users` | Whole Number | IDs / diagnostic counts; NULL→BLANK (unavailable/not applicable, never 0) | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `retention_rate` | Decimal Number | fraction; NULL→BLANK (unavailable/not applicable, never 0) | non-additive; recompute |

**24_cohort_retention_summary.csv**

| Column | Type | Units / NULL semantics | Aggregation |
| --- | --- | --- | --- |
| `maturity_scenario` | Text | categorical key; nonnullable | non-additive |
| `activity_definition` | Text | categorical key; nonnullable | non-additive |
| `day_n` | Whole Number | days; nonnullable | non-additive |
| `mature_cohort_count` | Whole Number | cohort dates; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `eligible_users` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `retained_users` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `weighted_retention` | Decimal Number | fraction; nonnullable | non-additive; recompute |
| `mean_cohort_retention` | Decimal Number | fraction; nonnullable | non-additive; recompute |

**25_retention_curve_summary.csv**

| Column | Type | Units / NULL semantics | Aggregation |
| --- | --- | --- | --- |
| `maturity_scenario` | Text | categorical key; nonnullable | non-additive |
| `activity_definition` | Text | categorical key; nonnullable | non-additive |
| `day_n` | Whole Number | days; nonnullable | non-additive |
| `mature_cohort_count` | Whole Number | cohort dates; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `eligible_users` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `retained_users` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `weighted_retention` | Decimal Number | fraction; nonnullable | non-additive; recompute |
| `mean_cohort_retention` | Decimal Number | fraction; nonnullable | non-additive; recompute |

**25_retention_matrix.csv**

| Column | Type | Units / NULL semantics | Aggregation |
| --- | --- | --- | --- |
| `cohort_date` | Date | reported calendar date; nonnullable | non-additive |
| `day_n` | Whole Number | days; nonnullable | non-additive |
| `target_date` | Date | reported calendar date; nonnullable | non-additive |
| `activity_definition` | Text | categorical key; nonnullable | non-additive |
| `cohort_size` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `is_mature` | Boolean | calendar maturity; nonnullable | non-additive |
| `retained_users` | Whole Number | IDs / diagnostic counts; NULL→BLANK (unavailable/not applicable, never 0) | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `retention_rate` | Decimal Number | fraction; NULL→BLANK (unavailable/not applicable, never 0) | non-additive; recompute |

**26_retention_sensitivity.csv**

| Column | Type | Units / NULL semantics | Aggregation |
| --- | --- | --- | --- |
| `calendar_basis` | Text | categorical key; nonnullable | non-additive |
| `population_scenario` | Text | categorical key; nonnullable | non-additive |
| `comparison_group` | Text | categorical key; nonnullable | non-additive |
| `anchor_definition` | Text | categorical key; nonnullable | non-additive |
| `activity_definition` | Text | categorical key; nonnullable | non-additive |
| `day_n` | Whole Number | days; nonnullable | non-additive |
| `mature_cohort_count` | Whole Number | cohort dates; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `eligible_users` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `retained_users` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `weighted_retention` | Decimal Number | fraction; nonnullable | non-additive; recompute |
| `eligible_touch_inversion_ids` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `diagnostics_json` | Text (JSON) | aggregate payload; staging only; NULL→BLANK (unavailable/not applicable, never 0) | non-additive |

**26_retention_sensitivity_comparison.csv**

| Column | Type | Units / NULL semantics | Aggregation |
| --- | --- | --- | --- |
| `comparison_type` | Text | categorical key; nonnullable | non-additive |
| `calendar_basis` | Text | categorical key; nonnullable | non-additive |
| `comparison_group` | Text | categorical key; nonnullable | non-additive |
| `activity_definition` | Text | categorical key; nonnullable | non-additive |
| `day_n` | Whole Number | days; nonnullable | non-additive |
| `left_anchor` | Text | categorical key; nonnullable | non-additive |
| `right_anchor` | Text | categorical key; nonnullable | non-additive |
| `native_left_eligible` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `native_right_eligible` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `common_left_eligible` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `common_right_eligible` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `excluded_left_from_native` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `excluded_right_from_native` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `native_left_retained` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `native_right_retained` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `common_left_retained` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `common_right_retained` | Whole Number | IDs / diagnostic counts; nonnullable | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `native_left_rate` | Decimal Number | fraction; nonnullable | non-additive; recompute |
| `native_right_rate` | Decimal Number | fraction; nonnullable | non-additive; recompute |
| `common_left_rate` | Decimal Number | fraction; nonnullable | non-additive; recompute |
| `common_right_rate` | Decimal Number | fraction; nonnullable | non-additive; recompute |
| `native_difference_pp` | Decimal Number | pp; nonnullable | non-additive; recompute |
| `common_difference_pp` | Decimal Number | pp; nonnullable | non-additive; recompute |
| `absolute_native_difference_pp` | Decimal Number | pp; nonnullable | non-additive; recompute |
| `absolute_common_difference_pp` | Decimal Number | pp; nonnullable | non-additive; recompute |
| `native_relative_difference` | Decimal Number | fraction; nonnullable | non-additive; recompute |
| `common_relative_difference` | Decimal Number | fraction; nonnullable | non-additive; recompute |
| `left_population_component_pp` | Decimal Number | pp; nonnullable | non-additive; recompute |
| `anchor_or_calendar_component_pp` | Decimal Number | pp; nonnullable | non-additive; recompute |
| `right_population_component_pp` | Decimal Number | pp; nonnullable | non-additive; recompute |
| `matched_eligible` | Whole Number | IDs / diagnostic counts; NULL→BLANK (unavailable/not applicable, never 0) | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `matched_left_retained` | Whole Number | IDs / diagnostic counts; NULL→BLANK (unavailable/not applicable, never 0) | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `matched_right_retained` | Whole Number | IDs / diagnostic counts; NULL→BLANK (unavailable/not applicable, never 0) | semi-additive: fixed definition/horizon/scenario/basis/anchor/group |
| `matched_difference_pp` | Decimal Number | pp; NULL→BLANK (unavailable/not applicable, never 0) | non-additive; recompute |
| `decomposition_sum_pp` | Decimal Number | pp; nonnullable | non-additive; recompute |

CSV22 flattened columns and nested types are defined by SQL22 SELECT/STRUCT: dates Date; calendar/anchor/pair/basis Text; counts and signed_days Whole Number; exact median/mean Decimal; percentile arrays staging JSON until explicitly expanded to a separate quantile-grain table. Missing anchor values are counted in summary, not imported as a fictitious date; historical B dates retained. For CSV24/25 immature rows numerator/rate BLANK; mature zeros explicit 0. For comparison CSV26 matched fields BLANK outside pairwise comparison; a future zero reference makes relative difference BLANK. SQL26 diagnostics_json blank on 287 rows is payload sparsity, not missing measurement.


### CSV22 flattened column manifest

Each nested result is a separate staging table at the key declared above. Arrays are not expanded into other fact rows. Types below follow JSON values and the SQL22 SELECT; all retained nested fields are non-NULL. No absent anchor is zero-filled. Counts in diagnostics are per source/ID universe and remain nonadditive across anchor/scenario tables.

**diagnostics**

| Column | Type | Units / aggregation |
| --- | --- | --- |
| `total_ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `total_events` | Whole Number | recorded events; only aggregate within declared disjoint grain |
| `ids_with_first_open` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `ids_with_repeated_first_open` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `first_open_events` | Whole Number | recorded events; only aggregate within declared disjoint grain |
| `ids_with_earliest_first_open_ties` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `ids_with_ambiguous_first_open_tie_dates` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `invalid_first_open_timestamp_events` | Whole Number | recorded events; only aggregate within declared disjoint grain |
| `ids_missing_valid_first_touch` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `ids_with_inconsistent_first_touch` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `max_distinct_first_touch_values` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `ids_activity_before_first_open_timestamp` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `ids_activity_before_first_open_same_utc_day` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `first_touch_absolute_inversion_events` | Whole Number | recorded events; only aggregate within declared disjoint grain |
| `first_touch_absolute_inversion_ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `touch_after_event_utc_date_events` | Whole Number | recorded events; only aggregate within declared disjoint grain |
| `touch_after_event_reported_mixed_events` | Whole Number | recorded events; only aggregate within declared disjoint grain |
| `touch_different_reported_mixed_events` | Whole Number | recorded events; only aggregate within declared disjoint grain |
| `invalid_event_timestamp_events` | Whole Number | recorded events; only aggregate within declared disjoint grain |
| `invalid_touch_timestamp_events` | Whole Number | recorded events; only aggregate within declared disjoint grain |
| `invalid_reported_date_events` | Whole Number | recorded events; only aggregate within declared disjoint grain |

**anchor_summary**

| Column | Type | Units / aggregation |
| --- | --- | --- |
| `anchor` | Text | categorical key / label |
| `calendar_basis` | Text | categorical key / label |
| `total_ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `eligible_ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `missing_ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `before_period_ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `within_period_ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `after_period_ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `distinct_cohort_dates` | Whole Number | distinct cohort dates; only aggregate within declared disjoint grain |
| `ids_with_reported_events_before_anchor` | Whole Number | recorded events; only aggregate within declared disjoint grain |
| `ids_with_reported_activity_on_anchor` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `ids_with_utc_events_before_utc_anchor` | Whole Number | recorded events; only aggregate within declared disjoint grain |
| `ids_with_utc_activity_on_utc_anchor` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |

**cohorts**

| Column | Type | Units / aggregation |
| --- | --- | --- |
| `anchor` | Text | categorical key / label |
| `calendar_basis` | Text | categorical key / label |
| `anchor_date` | Date | calendar date role |
| `cohort_ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |

**cohort_size_distribution**

| Column | Type | Units / aggregation |
| --- | --- | --- |
| `anchor` | Text | categorical key / label |
| `cohort_dates` | Whole Number | distinct cohort dates; only aggregate within declared disjoint grain |
| `min_cohort_ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `max_cohort_ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `mean_cohort_ids` | Decimal Number | IDs per cohort; non-additive mean / median |
| `approx_size_percentiles` | Array of Whole Number | quantile indexed vector; non-additive |

**maturity**

| Column | Type | Units / aggregation |
| --- | --- | --- |
| `anchor` | Text | categorical key / label |
| `day_n` | Whole Number | days; non-additive coordinate; only aggregate within declared disjoint grain |
| `mature_ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `mature_cohort_dates` | Whole Number | distinct cohort dates; only aggregate within declared disjoint grain |

**pair_summary**

| Column | Type | Units / aggregation |
| --- | --- | --- |
| `pair` | Text | categorical key / label |
| `basis` | Text | categorical key / label |
| `common_eligible_ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `equal_dates` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `left_earlier_dates` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `left_later_dates` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |
| `min_signed_days` | Whole Number | days; non-additive coordinate; only aggregate within declared disjoint grain |
| `max_signed_days` | Whole Number | days; non-additive coordinate; only aggregate within declared disjoint grain |
| `exact_median_abs_days` | Decimal Number | days; non-additive mean / median |
| `approx_abs_percentiles` | Array of Whole Number | quantile indexed vector; non-additive |

**pair_signed_distribution**

| Column | Type | Units / aggregation |
| --- | --- | --- |
| `pair` | Text | categorical key / label |
| `basis` | Text | categorical key / label |
| `signed_days` | Whole Number | days; non-additive coordinate; only aggregate within declared disjoint grain |
| `ids` | Whole Number | IDs / source diagnostics; only aggregate within declared disjoint grain |

### Filters, relationships and denominator protection

- Separate `DimCohortDate` and `DimTargetDate`, each unique date with 1:* single-direction relationships to CSV25 role columns. Shared `DimActivity` and `DimAge` connect to facts through unique keys. CSV23 can be a 1:* cohort size dimension for CSV25 on unique cohort_date, but never activate two ambiguous paths alongside duplicate date dimensions. Prefer a separate cohort dimension and separate facts.
- CSV24 and CSV25 overlap: use CSV25 as the sole curve/matrix fact; hide CSV24 as audit evidence or separate page, never append both into one fact. No fact-to-fact many-to-many links by date, horizon, definition, or anchor. Never expand CSV22 nested arrays together in one table: Cartesian products multiply counts.
- Summary facts and SQL26 sensitivity do not carry cohort-date detail. Keep them disconnected from cohort-date slicing (or clearly show a whole-population label); never imply arbitrary date-filter support. SQL26 comparison should use dedicated group/type/left/right-anchor context, not a simple anchor relationship that drops one side.
- `Scenario` is a disconnected selector for CSV25 with exactly horizon_specific/common_d30; a common-D30 flag can be derived on import as cohort_date≤2018-09-03. Do not duplicate source matrix rows for both scenarios unless scenario is in the fact key and every measure enforces one scenario. Filtering on available rows must not normalize E/G D0 to their own D0 activity.
- For a CSV25 measure choose one age, one activity definition, one scenario, C anchor and reported basis; apply is_mature=True. A common-D30 measure additionally restricts cohorts to the D30 cutoff. D0 title is coverage. At missing/multi-selection return BLANK, including totals over ages/definitions. Date roles may intersect deliberately but must be labelled; date filters select cohorts or exact target dates, not full-period active users.
- For SQL26 choose one basis, scenario, group, anchor, activity definition and N. Use eligible_users once per selected key; never sum across overlapping native/common/three-way/matched/calendar/quality/boundary contexts. Mature_cohort_count is distinct anchor dates in that population, not a common denominator to sum across anchors.
- Counts are additive only over disjoint cohorts for fixed definition/horizon/context. Across ages the same ID may return repeatedly; across O/E/G sets overlap; across scenarios/anchors/calendars populations overlap. Thus all these counts are semi-additive. Rates, means, percentages, percentiles, correlations, pp differences, decompositions and excluded-population comparisons are non-additive. Never average summary rates; never SUM cohort_size over ages/definitions or both scenarios.

### Preliminary DAX templates

**Not tested in Power BI.** These templates describe a proposed import model and require model/runtime verification before use. `RetentionMatrix` is CSV25 only, with constant import metadata `anchor_definition="C"`, `calendar_basis="reported"`. `Scenario[maturity_scenario]` is disconnected. Source composite-key uniqueness is a refresh gate; the measure also rejects duplicated visible cohorts in a single horizon/definition context.

```dax
Weighted Retention :=
VAR ScenarioName = SELECTEDVALUE(Scenario[maturity_scenario])
VAR ValidContext =
    HASONEVALUE(RetentionMatrix[day_n]) &&
    HASONEVALUE(RetentionMatrix[activity_definition]) &&
    SELECTEDVALUE(RetentionMatrix[anchor_definition]) = "C" &&
    SELECTEDVALUE(RetentionMatrix[calendar_basis]) = "reported" &&
    ScenarioName IN { "horizon_specific", "common_d30" }
VAR MatureRows =
    FILTER(RetentionMatrix,
        RetentionMatrix[is_mature] = TRUE() &&
        (ScenarioName = "horizon_specific" ||
         RetentionMatrix[cohort_date] <= DATE(2018, 9, 3)))
VAR CohortCount = COUNTROWS(DISTINCT(SELECTCOLUMNS(
    MatureRows, "Cohort", RetentionMatrix[cohort_date])))
VAR UniqueRows = COUNTROWS(MatureRows) = CohortCount
RETURN IF(ValidContext && UniqueRows,
    DIVIDE(SUMX(MatureRows, RetentionMatrix[retained_users]),
           SUMX(MatureRows, RetentionMatrix[cohort_size])), BLANK())

Mean Cohort Retention :=
VAR ScenarioName = SELECTEDVALUE(Scenario[maturity_scenario])
VAR ValidContext =
    HASONEVALUE(RetentionMatrix[day_n]) &&
    HASONEVALUE(RetentionMatrix[activity_definition]) &&
    SELECTEDVALUE(RetentionMatrix[anchor_definition]) = "C" &&
    SELECTEDVALUE(RetentionMatrix[calendar_basis]) = "reported" &&
    ScenarioName IN { "horizon_specific", "common_d30" }
VAR MatureRows =
    FILTER(RetentionMatrix,
        RetentionMatrix[is_mature] = TRUE() &&
        (ScenarioName = "horizon_specific" ||
         RetentionMatrix[cohort_date] <= DATE(2018, 9, 3)))
VAR CohortCount = COUNTROWS(DISTINCT(SELECTCOLUMNS(
    MatureRows, "Cohort", RetentionMatrix[cohort_date])))
RETURN IF(ValidContext && COUNTROWS(MatureRows) = CohortCount,
    AVERAGEX(MatureRows,
        DIVIDE(RetentionMatrix[retained_users], RetentionMatrix[cohort_size])),
    BLANK())
```

Mature zero stays in AVERAGEX as zero; immature rows excluded. DIVIDE without alternate result returns BLANK for zero denominator; no COALESCE to zero. Empty selection also returns BLANK. Pre-aggregated CSV26 weighted rate can only use a single full-key row: guard HASONEVALUE on all six key dimensions, then DIVIDE(SUM(retained_users),SUM(eligible_users)); do not compute mean cohort retention from that table. DAX cannot restore absent cohort detail or prove source semantics.

## Acceptance Criteria

| Criterion | Status | Reason |
| --- | --- | --- |
| All local CSV22–26 structural / numerical checks | PASS | no unexplained discrepancy in tested aggregates |
| All required pair reconciliations | PASS within comparable scope | different windows/populations labelled explicitly |
| Summary / descriptive reproducibility | PASS | all available local derivations reproduced |
| F44–F55 evidence | PASS arithmetic, Requires Validation interpretation | no new causal/installation/churn claims |
| Raw membership / source capture proof | NOT VERIFIED | local aggregate-only restriction; not a hidden PASS |
| Power BI contract | documented | all tables/columns/date roles/filters/additivity/relationships; preliminary templates |
| Power BI DAX execution | NOT VERIFIED | no runtime/model created |
| No BigQuery / immutable prior SQL/CSV / Phase1 | PASS | zero executions; final diff restricted to requested documentation |

## Final Status

**Step6 Completed; Phase2.6 Completed (local technical validation and documentation). Interpretation remains Requires Validation.** No unexplained material numeric differences block closure. This acceptance does not certify raw-source completeness, per-ID membership equivalence, Power BI runtime or installation/product-retention semantics. No F56; F01–F55 remain unchanged. Funnel Analysis not started. Stop after final report.

## Expected / Actual Test Register

Each row is one named test or explicitly unavailable check. PASS/FAIL counts use these rows, not their number of underlying cell comparisons; prior assertion counters remain separate. Sources refer to repository CSV names above and documented methodology blocks. Long identical schema/grid expectations are condensed only for presentation.

| Test | Expected | Actual | Status | Source |
| --- | --- | --- | --- | --- |
| 22_cohort_anchor_validation.csv row count | 1 | 1 | PASS | 22_cohort_anchor_validation.csv |
| 22_cohort_anchor_validation.csv duplicate composite keys | 0 | 0 | PASS | 22_cohort_anchor_validation.csv |
| 22_cohort_anchor_validation.csv key NULLs | 0 | 0 | PASS | 22_cohort_anchor_validation.csv |
| 22_cohort_anchor_validation.csv declared type parsing | 0 | 0 | PASS | 22_cohort_anchor_validation.csv |
| 23_cohort_construction.csv row count | 114 | 114 | PASS | 23_cohort_construction.csv |
| 23_cohort_construction.csv duplicate composite keys | 0 | 0 | PASS | 23_cohort_construction.csv |
| 23_cohort_construction.csv key NULLs | 0 | 0 | PASS | 23_cohort_construction.csv |
| 23_cohort_construction.csv declared type parsing | 0 | 0 | PASS | 23_cohort_construction.csv |
| 24_cohort_retention.csv row count | 1026 | 1026 | PASS | 24_cohort_retention.csv |
| 24_cohort_retention.csv duplicate composite keys | 0 | 0 | PASS | 24_cohort_retention.csv |
| 24_cohort_retention.csv key NULLs | 0 | 0 | PASS | 24_cohort_retention.csv |
| 24_cohort_retention.csv activity domain | True | True | PASS | 24_cohort_retention.csv |
| 24_cohort_retention.csv declared type parsing | 0 | 0 | PASS | 24_cohort_retention.csv |
| 24_cohort_retention_summary.csv row count | 18 | 18 | PASS | 24_cohort_retention_summary.csv |
| 24_cohort_retention_summary.csv duplicate composite keys | 0 | 0 | PASS | 24_cohort_retention_summary.csv |
| 24_cohort_retention_summary.csv key NULLs | 0 | 0 | PASS | 24_cohort_retention_summary.csv |
| 24_cohort_retention_summary.csv activity domain | True | True | PASS | 24_cohort_retention_summary.csv |
| 24_cohort_retention_summary.csv declared type parsing | 0 | 0 | PASS | 24_cohort_retention_summary.csv |
| 25_retention_curve_summary.csv row count | 186 | 186 | PASS | 25_retention_curve_summary.csv |
| 25_retention_curve_summary.csv duplicate composite keys | 0 | 0 | PASS | 25_retention_curve_summary.csv |
| 25_retention_curve_summary.csv key NULLs | 0 | 0 | PASS | 25_retention_curve_summary.csv |
| 25_retention_curve_summary.csv activity domain | True | True | PASS | 25_retention_curve_summary.csv |
| 25_retention_curve_summary.csv declared type parsing | 0 | 0 | PASS | 25_retention_curve_summary.csv |
| 25_retention_matrix.csv row count | 10602 | 10602 | PASS | 25_retention_matrix.csv |
| 25_retention_matrix.csv duplicate composite keys | 0 | 0 | PASS | 25_retention_matrix.csv |
| 25_retention_matrix.csv key NULLs | 0 | 0 | PASS | 25_retention_matrix.csv |
| 25_retention_matrix.csv activity domain | True | True | PASS | 25_retention_matrix.csv |
| 25_retention_matrix.csv declared type parsing | 0 | 0 | PASS | 25_retention_matrix.csv |
| 26_retention_sensitivity.csv row count | 288 | 288 | PASS | 26_retention_sensitivity.csv |
| 26_retention_sensitivity.csv duplicate composite keys | 0 | 0 | PASS | 26_retention_sensitivity.csv |
| 26_retention_sensitivity.csv key NULLs | 0 | 0 | PASS | 26_retention_sensitivity.csv |
| 26_retention_sensitivity.csv activity domain | True | True | PASS | 26_retention_sensitivity.csv |
| 26_retention_sensitivity.csv declared type parsing | 0 | 0 | PASS | 26_retention_sensitivity.csv |
| 26_retention_sensitivity_comparison.csv row count | 117 | 117 | PASS | 26_retention_sensitivity_comparison.csv |
| 26_retention_sensitivity_comparison.csv duplicate composite keys | 0 | 0 | PASS | 26_retention_sensitivity_comparison.csv |
| 26_retention_sensitivity_comparison.csv key NULLs | 0 | 0 | PASS | 26_retention_sensitivity_comparison.csv |
| 26_retention_sensitivity_comparison.csv activity domain | True | True | PASS | 26_retention_sensitivity_comparison.csv |
| 26_retention_sensitivity_comparison.csv declared type parsing | 0 | 0 | PASS | 26_retention_sensitivity_comparison.csv |
| C daily calendar | 114 continuous dates 2018-06-12..2018-10-03 | 114 continuous dates 2018-06-12..2018-10-03 | PASS | SQL23 |
| C total IDs | 15175 | 15175 | PASS | CSV23 |
| C D1 mature cohorts | 113 | 113 | PASS | CSV23/22 |
| C D1 eligible IDs | 15079 | 15079 | PASS | CSV23/22 |
| C D1 maturity flags | 0 | 0 | PASS | CSV23 |
| C D7 mature cohorts | 107 | 107 | PASS | CSV23/22 |
| C D7 eligible IDs | 14494 | 14494 | PASS | CSV23/22 |
| C D7 maturity flags | 0 | 0 | PASS | CSV23 |
| C D30 mature cohorts | 84 | 84 | PASS | CSV23/22 |
| C D30 eligible IDs | 11782 | 11782 | PASS | CSV23/22 |
| C D30 maturity flags | 0 | 0 | PASS | CSV23 |
| reported diagnostic negative_age_user_days | 0 | 0 | PASS | CSV23 (not independent ID proof) |
| reported diagnostic multiple_anchor_ids | 0 | 0 | PASS | CSV23 (not independent ID proof) |
| reported diagnostic invalid_d0_membership_ids | 0 | 0 | PASS | CSV23 (not independent ID proof) |
| reported diagnostic duplicate_user_day_count | 0 | 0 | PASS | CSV23 (not independent ID proof) |
| observed user-days ↔ CSV16 | 59037 | 59037 | PASS | CSV23/16 |
| observed user-days ↔ CSV20 | 59037 | 59037 | PASS | CSV23/20 |
| engagement user-days ↔ CSV16 | 50173 | 50173 | PASS | CSV23/16 |
| engagement user-days ↔ CSV20 | 50173 | 50173 | PASS | CSV23/20 |
| gameplay user-days ↔ CSV16 | 49880 | 49880 | PASS | CSV23/16 |
| gameplay user-days ↔ CSV20 | 49880 | 49880 | PASS | CSV23/20 |
| first observed daily ↔ CSV15 | 0 | 0 | PASS | CSV23/15 |
| Observed user-days ↔ CSV15 | 59037 | 59037 | PASS | CSV23/15 |
| CSV24 cohort sizes errors | 0 | 0 | PASS | CSV24/CSV23 |
| CSV24 target date errors | 0 | 0 | PASS | CSV24/CSV23 |
| CSV24 maturity errors | 0 | 0 | PASS | CSV24/CSV23 |
| CSV24 NULL semantics errors | 0 | 0 | PASS | CSV24/CSV23 |
| CSV24 bounds errors | 0 | 0 | PASS | CSV24/CSV23 |
| CSV24 rate formula errors | 0 | 0 | PASS | CSV24/CSV23 |
| CSV24 horizon domain | {1, 30, 7} | {1, 30, 7} | PASS | CSV24 |
| CSV24 G≤E≤O errors | 0 | 0 | PASS | CSV24 |
| CSV25 cohort sizes errors | 0 | 0 | PASS | CSV25/CSV23 |
| CSV25 target date errors | 0 | 0 | PASS | CSV25/CSV23 |
| CSV25 maturity errors | 0 | 0 | PASS | CSV25/CSV23 |
| CSV25 NULL semantics errors | 0 | 0 | PASS | CSV25/CSV23 |
| CSV25 bounds errors | 0 | 0 | PASS | CSV25/CSV23 |
| CSV25 rate formula errors | 0 | 0 | PASS | CSV25/CSV23 |
| CSV25 horizon domain | {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30} | {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30} | PASS | CSV25 |
| CSV25 G≤E≤O errors | 0 | 0 | PASS | CSV25 |
| SQL24 ↔ SQL25 all overlapping cells | 1026 | 1026 | PASS | CSV24/25 |
| D0 Observed counts ↔ CSV23 | 0 | 0 | PASS | CSV23/25 |
| D0 Engagement counts ↔ CSV23 | 0 | 0 | PASS | CSV23/25 |
| D0 Gameplay counts ↔ CSV23 | 0 | 0 | PASS | CSV23/25 |
| D0 O 100% | 114 | 114 | PASS | CSV25 |
| CSV24 summary independent mature_cohort_count errors | 0 | 0 | PASS | CSV24 summary from cohort cells |
| CSV24 summary independent eligible_users errors | 0 | 0 | PASS | CSV24 summary from cohort cells |
| CSV24 summary independent retained_users errors | 0 | 0 | PASS | CSV24 summary from cohort cells |
| CSV24 summary independent weighted_retention errors | 0 | 0 | PASS | CSV24 summary from cohort cells |
| CSV24 summary independent mean_cohort_retention errors | 0 | 0 | PASS | CSV24 summary from cohort cells |
| CSV25 summary independent mature_cohort_count errors | 0 | 0 | PASS | CSV25 summary from cohort cells |
| CSV25 summary independent eligible_users errors | 0 | 0 | PASS | CSV25 summary from cohort cells |
| CSV25 summary independent retained_users errors | 0 | 0 | PASS | CSV25 summary from cohort cells |
| CSV25 summary independent weighted_retention errors | 0 | 0 | PASS | CSV25 summary from cohort cells |
| CSV25 summary independent mean_cohort_retention errors | 0 | 0 | PASS | CSV25 summary from cohort cells |
| SQL24 ↔ SQL25 all summary rows | 18 | 18 | PASS | CSV24/25 summaries |
| SQL26 comparison reproduced native_left_eligible | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced native_right_eligible | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced common_left_eligible | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced common_right_eligible | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced excluded_left_from_native | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced excluded_right_from_native | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced native_left_retained | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced native_right_retained | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced common_left_retained | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced common_right_retained | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced native_left_rate | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced native_right_rate | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced common_left_rate | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced common_right_rate | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced native_difference_pp | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced common_difference_pp | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced absolute_native_difference_pp | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced absolute_common_difference_pp | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced native_relative_difference | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced common_relative_difference | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced left_population_component_pp | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced anchor_or_calendar_component_pp | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced right_population_component_pp | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced matched_eligible | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced matched_left_retained | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced matched_right_retained | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced matched_difference_pp | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 comparison reproduced decomposition_sum_pp | 0 | 0 | PASS | CSV26 → comparison generator |
| SQL26 independent decomposition errors | 0 | 0 | PASS | CSV26 comparison |
| SQL26 membership slots count | 32 | 32 | PASS | SQL26 memberships |
| SQL26 slots count | 32 | 32 | PASS | SQL26 slots |
| SQL26 membership ↔ slots bijection | same 32 unique slots | same 32 unique slots | PASS | SQL26 |
| SQL26 output full grid | 288 | 288 | PASS | CSV26 |
| independent pearson_size_vs_rate Observed D1 | 0.36057350058149923 | 0.36057350058149923 | PASS | CSV25/Step4 analysis |
| independent spearman_size_vs_rate Observed D1 | 0.06750892591331871 | 0.06750892591331872 | PASS | CSV25/Step4 analysis |
| independent pearson_size_vs_rate Engagement D1 | 0.1943776221130052 | 0.19437762211300535 | PASS | CSV25/Step4 analysis |
| independent spearman_size_vs_rate Engagement D1 | 0.036984151932619544 | 0.036984151932619544 | PASS | CSV25/Step4 analysis |
| independent pearson_size_vs_rate Gameplay D1 | 0.1998557226706672 | 0.1998557226706671 | PASS | CSV25/Step4 analysis |
| independent spearman_size_vs_rate Gameplay D1 | 0.047916593855505 | 0.047916593855505 | PASS | CSV25/Step4 analysis |
| independent pearson_size_vs_rate Observed D7 | 0.550879989348164 | 0.5508799893481642 | PASS | CSV25/Step4 analysis |
| independent spearman_size_vs_rate Observed D7 | -0.036609820081736376 | -0.036609820081736376 | PASS | CSV25/Step4 analysis |
| independent pearson_size_vs_rate Engagement D7 | 0.4514830762317804 | 0.4514830762317803 | PASS | CSV25/Step4 analysis |
| independent spearman_size_vs_rate Engagement D7 | -0.029156497709178653 | -0.02915649770917865 | PASS | CSV25/Step4 analysis |
| independent pearson_size_vs_rate Gameplay D7 | 0.45169946163781693 | 0.45169946163781705 | PASS | CSV25/Step4 analysis |
| independent spearman_size_vs_rate Gameplay D7 | -0.035243005219847766 | -0.03524300521984776 | PASS | CSV25/Step4 analysis |
| independent pearson_size_vs_rate Observed D30 | 0.26074470395107385 | 0.26074470395107374 | PASS | CSV25/Step4 analysis |
| independent spearman_size_vs_rate Observed D30 | 0.1824307131386523 | 0.18243071313865233 | PASS | CSV25/Step4 analysis |
| independent pearson_size_vs_rate Engagement D30 | 0.3580594721130941 | 0.358059472113094 | PASS | CSV25/Step4 analysis |
| independent spearman_size_vs_rate Engagement D30 | 0.2695956726351779 | 0.2695956726351779 | PASS | CSV25/Step4 analysis |
| independent pearson_size_vs_rate Gameplay D30 | 0.3580594721130941 | 0.358059472113094 | PASS | CSV25/Step4 analysis |
| independent spearman_size_vs_rate Gameplay D30 | 0.2695956726351779 | 0.2695956726351779 | PASS | CSV25/Step4 analysis |
| synthetic empty denominator | (0, 0, None) | (0, 0, None) | PASS | local independent set model |
| synthetic NULL anchor | (0, 0, None) | (0, 0, None) | PASS | local independent set model |
| synthetic mature zero | (1, 0, 0) | (1, 0, 0.0) | PASS | local independent set model |
| synthetic exact day excludes neighboring returns | (1, 0, 0) | (1, 0, 0.0) | PASS | local independent set model |
| synthetic duplicates count once | (1, 1, 1) | (1, 1, 1.0) | PASS | local independent set model |
| synthetic no E/G D0 required | (1, 1, 1) | (1, 1, 1.0) | PASS | local independent set model |
| synthetic maturity exact boundary | (1, 1, 1) | (1, 1, 1.0) | PASS | local independent set model |
| synthetic one day immature | (0, 0, None) | (0, 0, None) | PASS | local independent set model |
| synthetic left of window | (0, 0, None) | (0, 0, None) | PASS | local independent set model |
| synthetic historical anomaly retained but ineligible | (0, 0, None) | (0, 0, None) | PASS | local independent set model |
| synthetic ranks ties | [4, 1.5, 1.5, 3] | [4.0, 1.5, 1.5, 3.0] | PASS | local rank model |
| synthetic nonmonotone exact-day | (0, 1) | (0, 1) | PASS | local set model |
| synthetic unequal cohort weighting | (0.5, 0.6666666666666666) | (0.5, 0.6666666666666666) | PASS | local arithmetic |
| ID-level unique anchor assignment for A/B/C | independent underlying records/runtime | aggregate exports or runtime absent | NOT VERIFIED | scope limitation |
| ID-level unique user-day grain | independent underlying records/runtime | aggregate exports or runtime absent | NOT VERIFIED | scope limitation |
| Actual ID membership equality across queries | independent underlying records/runtime | aggregate exports or runtime absent | NOT VERIFIED | scope limitation |
| Actual common-ID subset membership | independent underlying records/runtime | aggregate exports or runtime absent | NOT VERIFIED | scope limitation |
| Actual matched-date ID/date membership | independent underlying records/runtime | aggregate exports or runtime absent | NOT VERIFIED | scope limitation |
| Complete event capture / sampling representativeness | independent underlying records/runtime | aggregate exports or runtime absent | NOT VERIFIED | scope limitation |
| Power BI DAX runtime and relationships | independent underlying records/runtime | aggregate exports or runtime absent | NOT VERIFIED | scope limitation |
| Mandatory monotone Classic Retention | applicability | not applicable: exact-day / missing cohort rates / all denominators positive | NOT APPLICABLE | metric contract |
| Mean cohort rate reconstruction from SQL26 native summaries | applicability | not applicable: exact-day / missing cohort rates / all denominators positive | NOT APPLICABLE | metric contract |
| Zero-denominator empirical CSV26 rows | applicability | not applicable: exact-day / missing cohort rates / all denominators positive | NOT APPLICABLE | metric contract |
| F44 Observed D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F44 Observed D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F44 Observed D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F44 Engagement D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F44 Engagement D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F44 Engagement D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F44 Gameplay D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F44 Gameplay D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F44 Gameplay D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F45 Observed D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F45 Observed D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F45 Observed D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F45 Engagement D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F45 Engagement D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F45 Engagement D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F45 Gameplay D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F45 Gameplay D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F45 Gameplay D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F46 horizon_specific D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F46 horizon_specific D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F46 horizon_specific D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F46 common_d30 D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F46 common_d30 D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F46 common_d30 D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D0 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D2 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D3 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D4 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D5 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D6 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D8 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D9 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D10 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D11 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D12 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D13 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D14 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D15 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D16 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D17 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D18 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D19 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D20 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D21 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D22 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D23 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D24 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D25 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D26 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D27 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D28 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D29 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 curve D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F48 selected D0 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F48 selected D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F48 selected D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F48 selected D14 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F48 selected D21 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F48 selected D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F49 Observed | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F49 Engagement | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F49 Gameplay | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 early Observed D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 early Engagement D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 early Gameplay D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 early Observed D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 early Engagement D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 early Gameplay D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 early Observed D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 early Engagement D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 early Gameplay D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 late Observed D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 late Engagement D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 late Gameplay D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 late Observed D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 late Engagement D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 late Gameplay D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 late Observed D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 late Engagement D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F50 late Gameplay D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F51 Observed D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F51 Engagement D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F51 Gameplay D1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F51 Observed D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F51 Engagement D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F51 Gameplay D7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F51 Observed D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F51 Engagement D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F51 Gameplay D30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native reportedA1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native reportedA7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native reportedA30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native reportedC1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native reportedC7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native reportedC30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native UTCA1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native UTCA7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native UTCA30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native UTCB1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native UTCB7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native UTCB30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native UTCC1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native UTCC7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 native UTCC30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 three-way A1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 three-way B1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 three-way C1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 three-way A7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 three-way B7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 three-way C7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 three-way A30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 three-way B30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 three-way C30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 matched reportedA-C1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 matched reportedA-C7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 matched reportedA-C30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 matched UTCA-C1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 matched UTCA-C7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 matched UTCA-C30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 matched UTCA-B1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 matched UTCA-B7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 matched UTCA-B30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 matched UTCB-C1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 matched UTCB-C7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F53 matched UTCB-C30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F54 calendar A1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F54 calendar A7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F54 calendar A30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F54 calendar C1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F54 calendar C7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F54 calendar C30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F55 quality 1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F55 quality 7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F55 quality 30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| 24_cohort_retention.csv exact schema | ['cohort_date', 'day_n', 'target_date', 'activity_definition', 'cohort_size', 'is_mature', 'retained_users', 'retention_rate'] | ['cohort_date', 'day_n', 'target_date', 'activity_definition', 'cohort_size', 'is_mature', 'retained_users', 'retention_rate'] | PASS | 24_cohort_retention.csv SQL contract |
| 24_cohort_retention_summary.csv exact schema | ['maturity_scenario', 'activity_definition', 'day_n', 'mature_cohort_count', 'eligible_users', 'retained_users', 'weighted_retention', 'mean_cohort_retention'] | ['maturity_scenario', 'activity_definition', 'day_n', 'mature_cohort_count', 'eligible_users', 'retained_users', 'weighted_retention', 'mean_cohort_retention'] | PASS | 24_cohort_retention_summary.csv SQL contract |
| 25_retention_curve_summary.csv exact schema | ['maturity_scenario', 'activity_definition', 'day_n', 'mature_cohort_count', 'eligible_users', 'retained_users', 'weighted_retention', 'mean_cohort_retention'] | ['maturity_scenario', 'activity_definition', 'day_n', 'mature_cohort_count', 'eligible_users', 'retained_users', 'weighted_retention', 'mean_cohort_retention'] | PASS | 25_retention_curve_summary.csv SQL contract |
| 25_retention_matrix.csv exact schema | ['cohort_date', 'day_n', 'target_date', 'activity_definition', 'cohort_size', 'is_mature', 'retained_users', 'retention_rate'] | ['cohort_date', 'day_n', 'target_date', 'activity_definition', 'cohort_size', 'is_mature', 'retained_users', 'retention_rate'] | PASS | 25_retention_matrix.csv SQL contract |
| F52 pairwise reportedA-C1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 pairwise reportedA-C7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 pairwise reportedA-C30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 pairwise UTCA-C1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 pairwise UTCA-C7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 pairwise UTCA-C30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 pairwise UTCA-B1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 pairwise UTCA-B7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 pairwise UTCA-B30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 pairwise UTCB-C1 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 pairwise UTCB-C7 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F52 pairwise UTCB-C30 | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 transitions Observed | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 transitions Engagement | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| F47 transitions Gameplay | True | True | PASS | report F44–55; displayed precision ±0.0000005 |
| 22_cohort_anchor_validation.csv exact schema | ['diagnostics', 'anchor_summary', 'cohorts', 'cohort_size_distribution', 'maturity', 'pair_summary', 'pair_signed_distribution'] | ['diagnostics', 'anchor_summary', 'cohorts', 'cohort_size_distribution', 'maturity', 'pair_summary', 'pair_signed_distribution'] | PASS | 22_cohort_anchor_validation.csv declared contract |
| 23_cohort_construction.csv exact schema | ['cohort_date', 'cohort_size', 'available_followup_days', 'is_d1_mature', 'is_d7_mature', 'is_d30_mature', 'd0_observed_users', 'd0_engagement_users', 'd0_gameplay_users', 'observed_user_days', 'engagement_user_days', 'gameplay_user_days', 'negative_age_user_days', 'multiple_anchor_ids', 'invalid_d0_membership_ids', 'duplicate_user_day_count', 'source_event_count'] | ['cohort_date', 'cohort_size', 'available_followup_days', 'is_d1_mature', 'is_d7_mature', 'is_d30_mature', 'd0_observed_users', 'd0_engagement_users', 'd0_gameplay_users', 'observed_user_days', 'engagement_user_days', 'gameplay_user_days', 'negative_age_user_days', 'multiple_anchor_ids', 'invalid_d0_membership_ids', 'duplicate_user_day_count', 'source_event_count'] | PASS | 23_cohort_construction.csv declared contract |
| 26_retention_sensitivity.csv exact schema | ['calendar_basis', 'population_scenario', 'comparison_group', 'anchor_definition', 'activity_definition', 'day_n', 'mature_cohort_count', 'eligible_users', 'retained_users', 'weighted_retention', 'eligible_touch_inversion_ids', 'diagnostics_json'] | ['calendar_basis', 'population_scenario', 'comparison_group', 'anchor_definition', 'activity_definition', 'day_n', 'mature_cohort_count', 'eligible_users', 'retained_users', 'weighted_retention', 'eligible_touch_inversion_ids', 'diagnostics_json'] | PASS | 26_retention_sensitivity.csv declared contract |
| 26_retention_sensitivity_comparison.csv exact schema | declared schema / grid (see reproducible code) | matches declared schema / grid | PASS | 26_retention_sensitivity_comparison.csv declared contract |
| CSV23 followup arithmetic | 0 | 0 | PASS | CSV23 |
| CSV23 source events | 5700000 | 5700000 | PASS | CSV23/09 |
| CSV09 exactly 50000 recorded daily events | 114 | 114 | PASS | CSV09 |
| 24_cohort_retention_summary.csv byte reproduction | True | True | PASS | prior local generator (format check) |
| 25_retention_curve_summary.csv byte reproduction | True | True | PASS | prior local generator (format check) |
| 26_retention_sensitivity_comparison.csv byte reproduction | True | True | PASS | prior local generator (format check) |

## Independent Step6 Script

The script below is executed after the historical block runner above. Only /tmp outputs are written.

```python
import csv,json,math,re,statistics,hashlib
from pathlib import Path
from datetime import date,timedelta
from collections import Counter,defaultdict
csv.field_size_limit(10000000)
base=Path('data/processed/phase2'); ledger=[]
def check(name,expected,actual,source,close=False):
 ok=math.isclose(expected,actual,rel_tol=1e-12,abs_tol=1e-14) if close else expected==actual
 ledger.append((name,str(expected),str(actual),'PASS' if ok else 'FAIL',source))
def read(name):return list(csv.DictReader((base/name).open()))
files={p.name:list(csv.DictReader(p.open())) for p in sorted(base.glob('*.csv')) if p.name[:2] in ['22','23','24','25','26']}
expected_rows=[1,114,1026,18,186,10602,288,117]
keys={
'22':[], '23':['cohort_date'],
'24_cohort_retention.csv':['cohort_date','day_n','activity_definition'],
'25_retention_matrix.csv':['cohort_date','day_n','activity_definition'],
'26_retention_sensitivity.csv':['calendar_basis','population_scenario','comparison_group','anchor_definition','activity_definition','day_n'],
'26_retention_sensitivity_comparison.csv':['comparison_type','calendar_basis','comparison_group','activity_definition','day_n']}
summarykey=['maturity_scenario','activity_definition','day_n']
# CSV type contract comes from declared SQL/result columns, not inferred CSV numeric types.
for (name,rows),n in zip(files.items(),expected_rows):
 check(name+' row count',n,len(rows),name)
 key=keys.get(name,keys.get(name[:2],summarykey))
 check(name+' duplicate composite keys',0,len(rows)-len({tuple(r[k] for k in key) for r in rows}),name)
 check(name+' key NULLs',0,sum(not r[k] for r in rows for k in key),name)
 if 'activity_definition' in rows[0]:check(name+' activity domain',True,{r['activity_definition'] for r in rows}<={'Observed','Engagement','Gameplay'},name)
 bad=0
 for r in rows:
  for k,v in r.items():
   if not v:continue
   if k in ['cohort_date','target_date']:bad+=date.fromisoformat(v).isoformat()!=v
   elif k.startswith('is_'):bad+=v not in ['True','False']
   elif k in ['diagnostics_json'] or name[:2]=='22':json.loads(v)
   elif k not in key and k not in ['left_anchor','right_anchor','activity_definition']:
    if k in ['maturity_scenario','calendar_basis','population_scenario','comparison_group','anchor_definition','comparison_type']:continue
    if any(s in k for s in ['rate','retention','difference','component']) or k.endswith('_pp'):
     bad+=not math.isfinite(float(v))
    else:bad+=not bool(re.fullmatch(r'\d+',v))
 check(name+' declared type parsing',0,bad,name)
p23=files['23_cohort_construction.csv'];p24=files['24_cohort_retention.csv'];m=files['25_retention_matrix.csv'];s24=files['24_cohort_retention_summary.csv'];s25=files['25_retention_curve_summary.csv'];s26=files['26_retention_sensitivity.csv'];comp=files['26_retention_sensitivity_comparison.csv']
coh={r['cohort_date']:r for r in p23};end=date(2018,10,3);start=date(2018,6,12)
check('C daily calendar', [ (start+timedelta(days=n)).isoformat() for n in range(114)], sorted(coh),'SQL23')
# replace long vectors with concise evidence after equality has been evaluated
ledger[-1]=(ledger[-1][0],'114 continuous dates 2018-06-12..2018-10-03','114 continuous dates 2018-06-12..2018-10-03',ledger[-1][3],ledger[-1][4])
check('C total IDs',15175,sum(int(r['cohort_size']) for r in p23),'CSV23')
for n in [1,7,30]:
 mature=[r for r in p23 if date.fromisoformat(r['cohort_date'])+timedelta(days=n)<=end]
 check(f'C D{n} mature cohorts',{1:113,7:107,30:84}[n],len(mature),'CSV23/22')
 check(f'C D{n} eligible IDs',{1:15079,7:14494,30:11782}[n],sum(int(r['cohort_size']) for r in mature),'CSV23/22')
 check(f'C D{n} maturity flags',0,sum((r[f'is_d{n}_mature']=='True')!=(date.fromisoformat(r['cohort_date'])+timedelta(days=n)<=end) for r in p23),'CSV23')
for k in ['negative_age_user_days','multiple_anchor_ids','invalid_d0_membership_ids','duplicate_user_day_count']:check('reported diagnostic '+k,0,sum(int(r[k]) for r in p23),'CSV23 (not independent ID proof)')
for a in ['observed','engagement','gameplay']:
 actual=sum(int(r[a+'_user_days']) for r in p23)
 p16=read('16_activity_definition_comparison.csv');p20=read('20_daily_session_metrics.csv')
 check(a+' user-days ↔ CSV16',sum(int(r[a+'_dau']) for r in p16),actual,'CSV23/16')
 check(a+' user-days ↔ CSV20',sum(int(r['daily_active_users']) for r in p20 if r['activity_definition'].lower()==a),actual,'CSV23/20')
p15=read('15_daily_product_metrics.csv')
check('first observed daily ↔ CSV15',0,sum(int(r['new_observed_users'])!=int(coh[r['activity_date']]['cohort_size']) for r in p15),'CSV23/15')
check('Observed user-days ↔ CSV15',sum(int(r['observed_dau']) for r in p15),sum(int(r['observed_user_days']) for r in p23),'CSV23/15')
for name,rows in [('CSV24',p24),('CSV25',m)]:
 errors=Counter()
 for r in rows:
  c=date.fromisoformat(r['cohort_date']);n=int(r['day_n']);mat=c+timedelta(days=n)<=end
  errors['cohort sizes']+=r['cohort_size']!=coh[r['cohort_date']]['cohort_size']
  errors['target date']+=date.fromisoformat(r['target_date'])!=c+timedelta(days=n)
  errors['maturity']+=(r['is_mature']=='True')!=mat
  errors['NULL semantics']+=(r['retained_users']=='' or r['retention_rate']=='') if mat else (r['retained_users']!='' or r['retention_rate']!='')
  if mat:
   num=int(r['retained_users']);den=int(r['cohort_size']);v=float(r['retention_rate'])
   errors['bounds']+=not (0<=num<=den and 0<=v<=1)
   errors['rate formula']+=not math.isclose(v,num/den,rel_tol=1e-12,abs_tol=1e-14)
 for k,v in errors.items():check(name+' '+k+' errors',0,v,name+'/CSV23')
 check(name+' horizon domain',set([1,7,30] if name=='CSV24' else range(31)),{int(r['day_n']) for r in rows},name)
 groups=defaultdict(dict)
 for r in rows:
  if r['is_mature']=='True':groups[r['cohort_date'],r['day_n']][r['activity_definition']]=int(r['retained_users'])
 check(name+' G≤E≤O errors',0,sum(not g['Gameplay']<=g['Engagement']<=g['Observed'] for g in groups.values()),name)
idx={(r['cohort_date'],r['day_n'],r['activity_definition']):r for r in m}
check('SQL24 ↔ SQL25 all overlapping cells',1026,sum(r==idx[r['cohort_date'],r['day_n'],r['activity_definition']] for r in p24),'CSV24/25')
for a in ['Observed','Engagement','Gameplay']:
 d0=[r for r in m if r['day_n']=='0' and r['activity_definition']==a]
 check('D0 '+a+' counts ↔ CSV23',0,sum(int(r['retained_users'])!=int(coh[r['cohort_date']]['d0_'+a.lower()+'_users']) for r in d0),'CSV23/25')
check('D0 O 100%',114,sum(r['day_n']=='0' and r['activity_definition']=='Observed' and float(r['retention_rate'])==1 for r in m),'CSV25')
for fname,rows,source in [('CSV24 summary',s24,p24),('CSV25 summary',s25,m)]:
 for col in ['mature_cohort_count','eligible_users','retained_users','weighted_retention','mean_cohort_retention']:
  errors=0
  for r in rows:
   chosen=[x for x in source if x['day_n']==r['day_n'] and x['activity_definition']==r['activity_definition'] and x['is_mature']=='True' and (r['maturity_scenario']=='horizon_specific' or x['cohort_date']<='2018-09-03')]
   den=sum(int(x['cohort_size']) for x in chosen);num=sum(int(x['retained_users']) for x in chosen)
   calc={'mature_cohort_count':len(chosen),'eligible_users':den,'retained_users':num,'weighted_retention':num/den,'mean_cohort_retention':statistics.mean(int(x['retained_users'])/int(x['cohort_size']) for x in chosen)}[col]
   errors+=not (math.isclose(float(r[col]),calc,rel_tol=1e-12,abs_tol=1e-14) if col.endswith('retention') else int(r[col])==calc)
  check(fname+' independent '+col+' errors',0,errors,fname+' from cohort cells')
check('SQL24 ↔ SQL25 all summary rows',18,sum(r in s25 for r in s24),'CSV24/25 summaries')
# Prior comparison generator rerun is a reproducibility check, not independent source validation.
regen=list(csv.DictReader(open('PUBLIC_LOCAL_ARTIFACTS/26_retention_sensitivity_comparison.csv')))
for k in comp[0]:
 if k in ['comparison_type','calendar_basis','comparison_group','activity_definition','day_n','left_anchor','right_anchor']:continue
 errors=0
 for x,y in zip(comp,regen):
  if x[k]=='' or y[k]=='':errors+=x[k]!=y[k]
  elif any(z in k for z in ['rate','difference','component','pp']):errors+=not math.isclose(float(x[k]),float(y[k]),rel_tol=1e-12,abs_tol=1e-14)
  else:errors+=int(x[k])!=int(y[k])
 check('SQL26 comparison reproduced '+k,0,errors,'CSV26 → comparison generator')
# Independently check all 117 decomposition bridges from stored components.
check('SQL26 independent decomposition errors',0,sum(not math.isclose(float(r['native_difference_pp']),sum(float(r[k]) for k in ['left_population_component_pp','anchor_or_calendar_component_pp','right_population_component_pp']),rel_tol=1e-12,abs_tol=1e-14) for r in comp),'CSV26 comparison')
# SQL26 static membership/slot bijection, not empirical ID membership verification.
sql=Path('sql/phase2/26_retention_sensitivity.sql').read_text()
member=re.findall(r"STRUCT\('([^']+)' AS calendar_basis, '([^']+)' AS population_scenario, '([^']+)' AS comparison_group, '([^']+)' AS anchor_definition, (\w+) AS anchor_date, \((.*?)\) AS included\)",sql)
slots=re.findall(r"SELECT '([^']+)' AS calendar_basis, '([^']+)' AS population_scenario, '([^']+)' AS comparison_group, '([^']+)' AS anchor_definition",sql)
check('SQL26 membership slots count',32,len(member),'SQL26 memberships')
check('SQL26 slots count',32,len(slots),'SQL26 slots')
check('SQL26 membership ↔ slots bijection',set(slots),{tuple(r[:4]) for r in member},'SQL26')
ledger[-1]=(ledger[-1][0],'same 32 unique slots','same 32 unique slots',ledger[-1][3],ledger[-1][4])
check('SQL26 output full grid',288,len({tuple(r[k] for k in keys['26_retention_sensitivity.csv']) for r in s26}),'CSV26')
# Independent correlation calculation through pairwise covariance identity and average tied ranks.
def corr(x,y):
 n=len(x);return (n*sum(a*b for a,b in zip(x,y))-sum(x)*sum(y))/math.sqrt((n*sum(a*a for a in x)-sum(x)**2)*(n*sum(b*b for b in y)-sum(y)**2))
def rank(xs):return [(sum(z<v for z in xs)+1+sum(z<=v for z in xs))/2 for v in xs]
analysis=json.loads(Path('PUBLIC_LOCAL_ARTIFACTS/step4_analysis.json').read_text())
for r in analysis['correlations']:
 chosen=[x for x in m if x['cohort_date']<='2018-09-03' and int(x['day_n'])==r['day_n'] and x['activity_definition']==r['activity_definition']]
 x=[int(z['cohort_size']) for z in chosen];y=[int(z['retained_users'])/int(z['cohort_size']) for z in chosen]
 for k,v in [('pearson_size_vs_rate',corr(x,y)),('spearman_size_vs_rate',corr(rank(x),rank(y)))]:check('independent '+k+' '+r['activity_definition']+' D'+str(r['day_n']),r[k],v,'CSV25/Step4 analysis',True)
# Extra edge models, explicit expected/actual.
def retention(ids,anchors,events,n,lo=start,hi=end):
 eligible={u for u in ids if anchors.get(u) is not None and lo<=anchors[u] and anchors[u]+timedelta(days=n)<=hi}
 ret=sum((u,anchors[u]+timedelta(days=n)) in set(events) for u in eligible)
 return (len(eligible),ret,None if not eligible else ret/len(eligible))
a={'u':start};d=start
cases=[('empty denominator',set(),{},[],1,(0,0,None)),('NULL anchor',{'u'},{'u':None},[],1,(0,0,None)),('mature zero',{'u'},a,[],7,(1,0,0)),('exact day excludes neighboring returns',{'u'},a,[('u',d+timedelta(days=6)),('u',d+timedelta(days=8))],7,(1,0,0)),('duplicates count once',{'u'},a,[('u',d+timedelta(days=7))]*4,7,(1,1,1)),('no E/G D0 required',{'u'},a,[('u',d+timedelta(days=7))],7,(1,1,1)),('maturity exact boundary',{'u'},{'u':end-timedelta(days=30)},[('u',end)],30,(1,1,1)),('one day immature',{'u'},{'u':end-timedelta(days=29)},[('u',end)],30,(0,0,None)),('left of window',{'u'},{'u':start-timedelta(days=1)},[],1,(0,0,None)),('historical anomaly retained but ineligible',{'u'},{'u':date(1970,2,8)},[],30,(0,0,None))]
for label,ids,anchors,ev,n,exp in cases:check('synthetic '+label,exp,retention(ids,anchors,ev,n),'local independent set model')
check('synthetic ranks ties',[4,1.5,1.5,3],rank([4,1,1,2]),'local rank model')
check('synthetic nonmonotone exact-day',(0,1),(retention({'u'},a,[('u',d+timedelta(days=8))],7)[1],retention({'u'},a,[('u',d+timedelta(days=8))],8)[1]),'local set model')
check('synthetic unequal cohort weighting',(0.5,2/3),(sum([1,1,0])/sum([1,1,2]),statistics.mean([1,1,0])),'local arithmetic')
# Track limitations explicitly as ledger units, never PASS.
for label in ['ID-level unique anchor assignment for A/B/C','ID-level unique user-day grain','Actual ID membership equality across queries','Actual common-ID subset membership','Actual matched-date ID/date membership','Complete event capture / sampling representativeness','Power BI DAX runtime and relationships']:
 ledger.append((label,'independent underlying records/runtime','aggregate exports or runtime absent','NOT VERIFIED','scope limitation'))
for label in ['Mandatory monotone Classic Retention','Mean cohort rate reconstruction from SQL26 native summaries','Zero-denominator empirical CSV26 rows']:
 ledger.append((label,'applicability','not applicable: exact-day / missing cohort rates / all denominators positive','NOT APPLICABLE','metric contract'))
Path('PUBLIC_LOCAL_ARTIFACTS/step6_ledger.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False))
print(Counter(r[3] for r in ledger));print([r for r in ledger if r[3]=='FAIL'])
report=Path('reports/phase2_product_analytics_report.md').read_text()
def tables(f):
 sec=re.search(r'### F'+str(f)+r'\..*?(?=\n### F|\n## |\Z)',report,re.S).group()
 return [[ [c.strip() for c in line.strip('|').split('|')] for line in block.splitlines()[2:]] for block in re.findall(r'(?:^\|.*\n)+',sec,re.M)]
def nums(s):return [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?',s)]
def rowcheck(label,cells,expected):
 actual=[v for c in cells for v in nums(c)]
 check(label,True,len(actual)==len(expected) and all(abs(x-y)<=5.00001e-7 for x,y in zip(actual,expected)),'report F44–55; displayed precision ±0.0000005')
SL={(r['maturity_scenario'],r['activity_definition'],int(r['day_n'])):r for r in s25}
get=lambda scenario,a,n:SL[scenario,a,n]
for f,sc in [(44,'horizon_specific'),(45,'common_d30')]:
 for row in tables(f)[0]:
  a=row[0];n=int(row[1]);r=get(sc,a,n)
  rowcheck(f'F{f} {a} D{n}',row[1:],[n,int(r['mature_cohort_count']),int(r['retained_users']),int(r['eligible_users']),100*float(r['weighted_retention']),100*float(r['mean_cohort_retention']),100*(float(r['weighted_retention'])-float(r['mean_cohort_retention']))])
for row in tables(46)[0]:
 sc=row[0];n=int(row[1]);o,e,g=[100*float(get(sc,a,n)['weighted_retention']) for a in ['Observed','Engagement','Gameplay']]
 rowcheck(f'F46 {sc} D{n}',row[1:],[n,o-e,o-g,e-g])
for row in tables(47)[0]:
 n=int(row[0]);rowcheck('F47 curve D'+str(n),row,[n,84,11782]+[100*float(get('common_d30',a,n)['weighted_retention']) for a in ['Observed','Engagement','Gameplay']])
for row in tables(48)[0]:
 n=int(row[0]);r=get('horizon_specific','Observed',n);vs=[n,int(r['mature_cohort_count']),int(r['eligible_users'])]
 for a in ['Observed','Engagement','Gameplay']:
  x=get('horizon_specific',a,n);vs +=[int(x['retained_users']),100*float(x['weighted_retention'])]
 rowcheck('F48 selected D'+str(n),row,vs)
for row in tables(49)[0]:
 a=row[0];rs=[r for r in m if r['activity_definition']==a and r['is_mature']=='True'];zs=[r for r in rs if r['retained_users']=='0']
 rowcheck('F49 '+a,row[1:],[len(zs),len(rs),100*len(zs)/len(rs),len({r['cohort_date'] for r in zs}),sum(r['cohort_date']<='2018-09-03' for r in zs)])
for row in tables(50)[0]:
 label=row[0].split()[0];a=row[1];n=int(row[2]);rs=[r for r in m if r['activity_definition']==a and int(r['day_n'])==n and (('2018-06-12'<=r['cohort_date']<='2018-07-23') if label=='early' else ('2018-07-24'<=r['cohort_date']<='2018-09-03'))]
 den=sum(int(r['cohort_size']) for r in rs);num=sum(int(r['retained_users']) for r in rs)
 rowcheck('F50 '+label+' '+a+' D'+str(n),row[2:],[n,len(rs),num,den,100*num/den,100*statistics.mean(int(r['retained_users'])/int(r['cohort_size']) for r in rs)])
for row in tables(51)[0]:
 a=row[0];n=int(row[1]);r=next(x for x in analysis['correlations'] if x['activity_definition']==a and x['day_n']==n)
 rowcheck('F51 '+a+' D'+str(n),row[1:],[n,84,11782,r['pearson_size_vs_rate'],r['spearman_size_vs_rate']])
L26={(r['calendar_basis'],r['population_scenario'],r['comparison_group'],r['anchor_definition'],r['activity_definition'],int(r['day_n'])):r for r in s26}
def q(b,s,g,a,t,n):return L26[b,s,g,a,t,n]
for row in tables(52)[0]:
 b,a,n=row[0],row[1],int(row[2]);x=q(b,'native','native',a,'Observed',n);vs=[n,int(x['mature_cohort_count']),int(x['eligible_users'])]
 for t in ['Observed','Engagement','Gameplay']:
  x=q(b,'native','native',a,t,n);vs +=[int(x['retained_users']),100*float(x['weighted_retention'])]
 rowcheck('F52 native '+b+a+str(n),row[2:],vs)
for row in tables(53)[0]:
 a,n=row[0],int(row[1]);vs=[n,int(q('UTC','three_way_common','A-B-C',a,'Observed',n)['eligible_users'])]
 for t in ['Observed','Engagement','Gameplay']:
  x=q('UTC','three_way_common','A-B-C',a,t,n);vs +=[int(x['retained_users']),100*float(x['weighted_retention'])]
 rowcheck('F53 three-way '+a+str(n),row[1:],vs)
for row in tables(53)[1]:
 b,g=row[0].split();n=int(row[1]);a=g.split('-')[0];vs=[n,int(q(b,'matched_dates',g,a,'Observed',n)['eligible_users'])]+[int(q(b,'matched_dates',g,a,t,n)['retained_users']) for t in ['Observed','Engagement','Gameplay']]+[0,0,0]
 rowcheck('F53 matched '+b+g+str(n),row[1:],vs)
for row in tables(54)[0]:
 a,n=row[0],int(row[1]);g=a+'_calendar';vs=[n,int(q('reported','calendar_common',g,a,'Observed',n)['eligible_users'])]
 for t in ['Observed','Engagement','Gameplay']:vs +=[int(q(b,'calendar_common',g,a,t,n)['retained_users']) for b in ['reported','UTC']]
 vs +=[100*(float(q('reported','calendar_common',g,a,'Observed',n)['weighted_retention'])-float(q('UTC','calendar_common',g,a,'Observed',n)['weighted_retention']))]
 rowcheck('F54 calendar '+a+str(n),row[1:],vs)
for row in tables(55)[0]:
 n=int(row[0]);native=q('UTC','native','native','B','Observed',n);clean=q('UTC','no_touch_inversion','B_quality','B','Observed',n);vs=[n,int(native['eligible_users']),int(native['eligible_touch_inversion_ids']),int(clean['eligible_users'])]
 for t in ['Observed','Engagement','Gameplay']:
  x=q('UTC','no_touch_inversion','B_quality','B',t,n);vs +=[int(x['retained_users']),100*float(x['weighted_retention'])]
 rowcheck('F55 quality '+str(n),row,vs)
# Explicit schemas independent of headers for the two matrix and two summary exports.
matrix_schema=['cohort_date','day_n','target_date','activity_definition','cohort_size','is_mature','retained_users','retention_rate']
summary_schema=['maturity_scenario','activity_definition','day_n','mature_cohort_count','eligible_users','retained_users','weighted_retention','mean_cohort_retention']
for name in files:
 expected=(matrix_schema if name in ['24_cohort_retention.csv','25_retention_matrix.csv'] else summary_schema if 'summary' in name else None)
 if expected:check(name+' exact schema',expected,list(files[name][0]),name+' SQL contract')
Path('PUBLIC_LOCAL_ARTIFACTS/step6_ledger.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False))
print('FINAL',Counter(r[3] for r in ledger));print([r for r in ledger if r[3]=='FAIL'])
for row in tables(52)[1]:
 b,g=row[0].split();a,z=g.split('-');n=int(row[1]);cr=next(r for r in comp if r['comparison_type']=='pairwise' and r['calendar_basis']==b and r['comparison_group']==g and int(r['day_n'])==n and r['activity_definition']=='Observed')
 vs=[n,int(cr['common_left_eligible'])]
 for t in ['Observed','Engagement','Gameplay']:vs +=[int(q(b,'pairwise_common',g,x,t,n)['retained_users']) for x in [a,z]]
 vs +=[float(cr['native_difference_pp']),float(cr['common_difference_pp']),int(cr['excluded_left_from_native']),int(cr['excluded_right_from_native'])]
 rowcheck('F52 pairwise '+b+g+str(n),row[1:],vs)
for row in tables(47)[1]:
 a=row[0];curve=[100*float(get('common_d30',a,n)['weighted_retention']) for n in range(31)];ds=[curve[n]-curve[n-1] for n in range(1,31)];drops=sorted(range(1,30),key=lambda j:ds[j])[:3];rise=max(range(1,30),key=lambda j:ds[j]);expected=[ds[0]]
 for j in drops:expected +=[j,j+1,ds[j]]
 expected +=[sum(v>0 for v in ds[1:]),rise,rise+1,ds[rise]]
 rowcheck('F47 transitions '+a,row[1:],expected)
explicit={
'22_cohort_anchor_validation.csv':'diagnostics anchor_summary cohorts cohort_size_distribution maturity pair_summary pair_signed_distribution',
'23_cohort_construction.csv':'cohort_date cohort_size available_followup_days is_d1_mature is_d7_mature is_d30_mature d0_observed_users d0_engagement_users d0_gameplay_users observed_user_days engagement_user_days gameplay_user_days negative_age_user_days multiple_anchor_ids invalid_d0_membership_ids duplicate_user_day_count source_event_count',
'26_retention_sensitivity.csv':'calendar_basis population_scenario comparison_group anchor_definition activity_definition day_n mature_cohort_count eligible_users retained_users weighted_retention eligible_touch_inversion_ids diagnostics_json',
'26_retention_sensitivity_comparison.csv':'comparison_type calendar_basis comparison_group activity_definition day_n left_anchor right_anchor native_left_eligible native_right_eligible common_left_eligible common_right_eligible excluded_left_from_native excluded_right_from_native native_left_retained native_right_retained common_left_retained common_right_retained native_left_rate native_right_rate common_left_rate common_right_rate native_difference_pp common_difference_pp absolute_native_difference_pp absolute_common_difference_pp native_relative_difference common_relative_difference left_population_component_pp anchor_or_calendar_component_pp right_population_component_pp matched_eligible matched_left_retained matched_right_retained matched_difference_pp decomposition_sum_pp'}
for name,cols in explicit.items():check(name+' exact schema',cols.split(),list(files[name][0]),name+' declared contract')
check('CSV23 followup arithmetic',0,sum(int(r['available_followup_days'])!=(end-date.fromisoformat(r['cohort_date'])).days for r in p23),'CSV23')
check('CSV23 source events',5700000,sum(int(r['source_event_count']) for r in p23),'CSV23/09')
check('CSV09 exactly 50000 recorded daily events',114,sum(int(r['event_count'])==50000 for r in read('09_daily_data_quality.csv')),'CSV09')
# Saved /tmp derivations byte equality adds format reproducibility only.
for original,temp in [('24_cohort_retention_summary.csv','PUBLIC_LOCAL_ARTIFACTS/24_cohort_retention_summary.csv'),('25_retention_curve_summary.csv','PUBLIC_LOCAL_ARTIFACTS/25_retention_curve_summary.csv'),('26_retention_sensitivity_comparison.csv','PUBLIC_LOCAL_ARTIFACTS/26_retention_sensitivity_comparison.csv')]:
 if Path(temp).exists():check(original+' byte reproduction',True,(base/original).read_bytes()==Path(temp).read_bytes(),'prior local generator (format check)')
Path('PUBLIC_LOCAL_ARTIFACTS/step6_ledger.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False))
print('FINAL_COMPLETE',Counter(r[3] for r in ledger));print([r for r in ledger if r[3]=='FAIL'])

```
