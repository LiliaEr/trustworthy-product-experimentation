# Phase 2.5 — Engagement & Sessionization: Final Validation

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


**Audit date:** 2026-12-07 · **Evidence window:** 2018-06-12–2018-10-03 · **Phase status:** Completed · **Session metrics and Recorded Engagement Time:** Requires Validation

## Scope and final assessment

The local audit found **no material calculation or cross-query reconciliation error** in the retained SQL/CSV17–21 evidence. Phase 2.5 is **Completed** for its implementation, sensitivity, aggregate validation and documentation scope. This does not validate behavioral measurement or make the demonstration sample representative. F01–F37 and their confirmed quantitative results remain preserved; no F38 is added because this audit introduces no new substantive analytical finding.

The audit used only SQL/CSV17–21, control CSV13–16, activity definitions, sessionization, metric definitions, data quality, progress and the cumulative report. Phase 1 was not reread. **No BigQuery query, Dry Run, network source retrieval, commit or push was performed.** Prior SQL/CSV files were not edited. No Power BI file, retention, funnel, revenue or session-level engagement calculation was created.

## Validation methodology

All arithmetic was recomputed directly from local CSV components using Python's standard library. Integer counts/millisecond subtotals are compared exactly. FLOAT64-derived summaries use `math.isclose(rel_tol=1e-12, abs_tol=1e-6)`; this numerical tolerance is not a statistical significance or robustness criterion. Difference below is actual minus expected, including small nonzero FLOAT64 differences. Approximate quantiles are assessed separately for order/bounds and observed differences, not exact equality or an invented error guarantee.

Static SQL review examined allowlists, filters, source dates, window partitions, ties, flags, date attribution and scalar extraction. Independent synthetic models exercised boundary and NULL cases without reading individual source IDs or sessions. The models test arithmetic and intended rules, not BigQuery execution equivalence or real-app semantics. DAX examples are reviewed proposals, not engine-executed tests.

The local working script is `PUBLIC_LOCAL_ARTIFACTS/phase25_step6_audit.py`, with machine-readable assertions in `PUBLIC_LOCAL_ARTIFACTS/phase25_step6_audit.json`; these temporary files are supporting work records, not permanent required inputs. This document retains formulas, expected/actual comparisons, synthetic outcomes, type mappings and source hashes. Assertion counts include repeated per-cell and per-row checks; they do not represent independent accuracy evidence or a blanket certification.

### Assertion results

| Check group | Assertions | PASS | FAIL |
|---|---:|---:|---:|
| grain | 19 | 19 | 0 |
| gap reconciliation | 18 | 18 | 0 |
| expected sessions | 12 | 12 | 0 |
| input preservation | 24 | 24 | 0 |
| session formulas | 48 | 48 | 0 |
| session bounds | 36 | 36 | 0 |
| quantiles | 12 | 12 | 0 |
| 18 vs 19 exact | 45 | 45 | 0 |
| monotonicity | 15 | 15 | 0 |
| 20 vs 18 sums | 18 | 18 | 0 |
| daily DAU | 5 | 5 | 0 |
| weighted means | 3 | 3 | 0 |
| weighted ratios | 19 | 19 | 0 |
| daily session rows | 3,420 | 3,420 | 0 |
| diagnostics | 6 | 6 | 0 |
| parameter audit | 2 | 2 | 0 |
| 21 vs parameter audit | 7 | 7 | 0 |
| daily engagement rows | 1,368 | 1,368 | 0 |
| types and bounds | 10,032 | 10,032 | 0 |
| SQL review | 56 | 56 | 0 |
| synthetic | 55 | 55 | 0 |
| **Total** | **15,220** | **15,220** | **0** |

## Cross-query reconciliation results

For daily comparisons, mismatch-date count=0 means every matching date agrees, not merely that sums agree. Cross-date checkpoint totals are checked against the previously retained result; they are not an independent reconstruction of source sessions. Expected values in the other reconciliation groups come from the stated CSV components. Grain rows record observed schemas and the explicitly requested dimensions.

### grain

| Check | Expected | Actual | Difference (actual − expected) | Result |
|---|---:|---:|---:|---|
| CSV17 unique definitions | 3 | 3 | 0 | PASS |
| CSV18 unique definitions | 3 | 3 | 0 | PASS |
| CSV19 unique scenarios | 9 | 9 | 0 | PASS |
| CSV20 unique date-definition keys | 342 | 342 | 0 | PASS |
| CSV15 date count | 114 | 114 | 0 | PASS |
| CSV16 date count | 114 | 114 | 0 | PASS |
| CSV21 date count | 114 | 114 | 0 | PASS |
| CSV17 column count | 19 | 19 | 0 | PASS |
| CSV18 column count | 20 | 20 | 0 | PASS |
| CSV19 column count | 20 | 20 | 0 | PASS |
| CSV20 column count | 22 | 22 | 0 | PASS |
| CSV21 column count | 27 | 27 | 0 | PASS |

### gap reconciliation

| Check | Expected | Actual | Difference (actual − expected) | Result |
|---|---:|---:|---:|---|
| Observed events = gaps + first | 5,700,000 | 5,700,000 | 0 | PASS |
| Engagement events = gaps + first | 1,979,914 | 1,979,914 | 0 | PASS |
| Gameplay events = gaps + first | 1,874,246 | 1,874,246 | 0 | PASS |

### expected sessions

| Check | Expected | Actual | Difference (actual − expected) | Result |
|---|---:|---:|---:|---|
| Observed/15 CSV17 → CSV19 | 95,880 | 95,880 | 0 | PASS |
| Observed/30 CSV17 → CSV19 | 90,131 | 90,131 | 0 | PASS |
| Observed/60 CSV17 → CSV19 | 83,541 | 83,541 | 0 | PASS |
| Observed CSV17 → CSV18 | 90,131 | 90,131 | 0 | PASS |
| Engagement/15 CSV17 → CSV19 | 79,820 | 79,820 | 0 | PASS |
| Engagement/30 CSV17 → CSV19 | 75,603 | 75,603 | 0 | PASS |
| Engagement/60 CSV17 → CSV19 | 70,947 | 70,947 | 0 | PASS |
| Engagement CSV17 → CSV18 | 75,603 | 75,603 | 0 | PASS |
| Gameplay/15 CSV17 → CSV19 | 79,491 | 79,491 | 0 | PASS |
| Gameplay/30 CSV17 → CSV19 | 75,266 | 75,266 | 0 | PASS |
| Gameplay/60 CSV17 → CSV19 | 70,620 | 70,620 | 0 | PASS |
| Gameplay CSV17 → CSV18 | 75,266 | 75,266 | 0 | PASS |

### 18 vs 19 exact

| Check | Expected | Actual | Difference (actual − expected) | Result |
|---|---:|---:|---:|---|
| Observed timeout_minutes | 30 | 30 | 0 | PASS |
| Observed unique_users | 15,175 | 15,175 | 0 | PASS |
| Observed total_events | 5,700,000 | 5,700,000 | 0 | PASS |
| Observed total_sessions | 90,131 | 90,131 | 0 | PASS |
| Observed sessions_per_user_over_period | 5.93943986820428 | 5.93943986820428 | 0 | PASS |
| Observed events_per_session | 63.2412821337831 | 63.2412821337831 | 0 | PASS |
| Observed single_event_sessions | 7,806 | 7,806 | 0 | PASS |
| Observed single_event_session_share | 0.0866072716379492 | 0.0866072716379492 | 0 | PASS |
| Observed zero_span_sessions | 7,806 | 7,806 | 0 | PASS |
| Observed total_session_span_seconds | 56387650.179233 | 56387650.179233 | 2.23517417907715e-08 | PASS |
| Observed mean_session_span_seconds | 625.618823481743 | 625.618823481743 | -1.13686837721616e-13 | PASS |
| Observed max_session_span_seconds | 21183.124252 | 21183.124252 | 0 | PASS |
| Observed first_observed_sessions | 15,175 | 15,175 | 0 | PASS |
| Observed last_observed_sessions | 15,175 | 15,175 | 0 | PASS |
| Observed potentially_boundary_censored_sessions | 23,273 | 23,273 | 0 | PASS |
| Engagement timeout_minutes | 30 | 30 | 0 | PASS |
| Engagement unique_users | 12,318 | 12,318 | 0 | PASS |
| Engagement total_events | 1,979,914 | 1,979,914 | 0 | PASS |
| Engagement total_sessions | 75,603 | 75,603 | 0 | PASS |
| Engagement sessions_per_user_over_period | 6.13760350706283 | 6.13760350706283 | 0 | PASS |
| Engagement events_per_session | 26.1882994061082 | 26.1882994061082 | 0 | PASS |
| Engagement single_event_sessions | 1,873 | 1,873 | 0 | PASS |
| Engagement single_event_session_share | 0.0247741491739746 | 0.0247741491739746 | 0 | PASS |
| Engagement zero_span_sessions | 1,873 | 1,873 | 0 | PASS |
| Engagement total_session_span_seconds | 46381847.774786 | 46381847.774786 | 4.4703483581543e-08 | PASS |
| Engagement mean_session_span_seconds | 613.492160030502 | 613.492160030501 | -1.13686837721616e-13 | PASS |
| Engagement max_session_span_seconds | 21076.13225 | 21076.13225 | 0 | PASS |
| Engagement first_observed_sessions | 12,318 | 12,318 | 0 | PASS |
| Engagement last_observed_sessions | 12,318 | 12,318 | 0 | PASS |
| Engagement potentially_boundary_censored_sessions | 18,666 | 18,666 | 0 | PASS |
| Gameplay timeout_minutes | 30 | 30 | 0 | PASS |
| Gameplay unique_users | 12,184 | 12,184 | 0 | PASS |
| Gameplay total_events | 1,874,246 | 1,874,246 | 0 | PASS |
| Gameplay total_sessions | 75,266 | 75,266 | 0 | PASS |
| Gameplay sessions_per_user_over_period | 6.17744583059751 | 6.17744583059751 | 0 | PASS |
| Gameplay events_per_session | 24.9016288895384 | 24.9016288895384 | 0 | PASS |
| Gameplay single_event_sessions | 7,589 | 7,589 | 0 | PASS |
| Gameplay single_event_session_share | 0.100829059601945 | 0.100829059601945 | 0 | PASS |
| Gameplay zero_span_sessions | 7,589 | 7,589 | 0 | PASS |
| Gameplay total_session_span_seconds | 45308351.275959 | 45308351.275959 | 2.23517417907715e-08 | PASS |
| Gameplay mean_session_span_seconds | 601.976340923644 | 601.976340923644 | 1.13686837721616e-13 | PASS |
| Gameplay max_session_span_seconds | 21076.13225 | 21076.13225 | 0 | PASS |
| Gameplay first_observed_sessions | 12,184 | 12,184 | 0 | PASS |
| Gameplay last_observed_sessions | 12,184 | 12,184 | 0 | PASS |
| Gameplay potentially_boundary_censored_sessions | 18,464 | 18,464 | 0 | PASS |

### 20 vs 18 sums

| Check | Expected | Actual | Difference (actual − expected) | Result |
|---|---:|---:|---:|---|
| Observed daily_sessions_started | 90,131 | 90,131 | 0 | PASS |
| Observed events_in_started_sessions | 5,700,000 | 5,700,000 | 0 | PASS |
| Observed total_started_session_span_seconds | 56387650.179233 | 56387650.179233 | 2.98023223876953e-08 | PASS |
| Observed single_event_sessions | 7,806 | 7,806 | 0 | PASS |
| Observed zero_span_sessions | 7,806 | 7,806 | 0 | PASS |
| Observed potentially_boundary_censored_sessions | 23,273 | 23,273 | 0 | PASS |
| Engagement daily_sessions_started | 75,603 | 75,603 | 0 | PASS |
| Engagement events_in_started_sessions | 1,979,914 | 1,979,914 | 0 | PASS |
| Engagement total_started_session_span_seconds | 46381847.774786 | 46381847.774786 | 2.23517417907715e-08 | PASS |
| Engagement single_event_sessions | 1,873 | 1,873 | 0 | PASS |
| Engagement zero_span_sessions | 1,873 | 1,873 | 0 | PASS |
| Engagement potentially_boundary_censored_sessions | 18,666 | 18,666 | 0 | PASS |
| Gameplay daily_sessions_started | 75,266 | 75,266 | 0 | PASS |
| Gameplay events_in_started_sessions | 1,874,246 | 1,874,246 | 0 | PASS |
| Gameplay total_started_session_span_seconds | 45308351.275959 | 45308351.275959 | -7.45058059692383e-09 | PASS |
| Gameplay single_event_sessions | 7,589 | 7,589 | 0 | PASS |
| Gameplay zero_span_sessions | 7,589 | 7,589 | 0 | PASS |
| Gameplay potentially_boundary_censored_sessions | 18,464 | 18,464 | 0 | PASS |

### daily DAU

| Check | Expected | Actual | Difference (actual − expected) | Result |
|---|---:|---:|---:|---|
| Observed CSV20 vs CSV16 mismatch dates | 0 | 0 | 0 | PASS |
| Engagement CSV20 vs CSV16 mismatch dates | 0 | 0 | 0 | PASS |
| Gameplay CSV20 vs CSV16 mismatch dates | 0 | 0 | 0 | PASS |
| CSV21 vs CSV15 Observed mismatch dates | 0 | 0 | 0 | PASS |
| CSV21 vs CSV16 Observed mismatch dates | 0 | 0 | 0 | PASS |

### weighted means

| Check | Expected | Actual | Difference (actual − expected) | Result |
|---|---:|---:|---:|---|
| Observed daily weighted span → CSV18 | 625.618823481743 | 625.618823481743 | 1.13686837721616e-13 | PASS |
| Engagement daily weighted span → CSV18 | 613.492160030502 | 613.492160030501 | -1.13686837721616e-13 | PASS |
| Gameplay daily weighted span → CSV18 | 601.976340923644 | 601.976340923644 | 0 | PASS |

### weighted ratios

| Check | Expected | Actual | Difference (actual − expected) | Result |
|---|---:|---:|---:|---|
| Observed sessions_started_per_dau | 1.52668665413215 | 1.52668665413215 | 0 | PASS |
| Observed sessions_per_session_start_user | 1.52930297271617 | 1.52930297271617 | 0 | PASS |
| Observed events_per_started_session | 63.2412821337831 | 63.2412821337831 | 0 | PASS |
| Observed single_event_session_share | 0.0866072716379492 | 0.0866072716379492 | 0 | PASS |
| Observed potentially_boundary_censored_share | 0.258213045456058 | 0.258213045456058 | 0 | PASS |
| Engagement sessions_started_per_dau | 1.50684631176131 | 1.50684631176131 | 0 | PASS |
| Engagement sessions_per_session_start_user | 1.50913228337026 | 1.50913228337026 | 0 | PASS |
| Engagement events_per_started_session | 26.1882994061082 | 26.1882994061082 | 0 | PASS |
| Engagement single_event_session_share | 0.0247741491739746 | 0.0247741491739746 | 0 | PASS |
| Engagement potentially_boundary_censored_share | 0.246894964485536 | 0.246894964485536 | 0 | PASS |
| Gameplay sessions_started_per_dau | 1.50894145950281 | 1.50894145950281 | 0 | PASS |
| Gameplay sessions_per_session_start_user | 1.511153050776 | 1.511153050776 | 0 | PASS |
| Gameplay events_per_started_session | 24.9016288895384 | 24.9016288895384 | 0 | PASS |
| Gameplay single_event_session_share | 0.100829059601945 | 0.100829059601945 | 0 | PASS |
| Gameplay potentially_boundary_censored_share | 0.245316610421704 | 0.245316610421704 | 0 | PASS |
| CSV21 reporting_user_coverage | 0.910293544726189 | 0.910293544726189 | 0 | PASS |
| CSV21 recorded_engagement_seconds_per_dau | 661.598587479039 | 661.598587479039 | 0 | PASS |
| CSV21 recorded_engagement_seconds_per_reporting_user | 726.796967101468 | 726.796967101468 | 0 | PASS |
| CSV21 recorded_engagement_seconds_per_valid_event | 28.7418720829522 | 28.7418720829522 | 0 | PASS |

### 21 vs parameter audit

| Check | Expected | Actual | Difference (actual − expected) | Result |
|---|---:|---:|---:|---|
| user_engagement_events | 1,358,958 | 1,358,958 | 0 | PASS |
| valid_engagement_events | 1,358,951 | 1,358,951 | 0 | PASS |
| missing_engagement_parameter_events | 7 | 7 | 0 | PASS |
| zero_engagement_events | 7 | 7 | 0 | PASS |
| negative_engagement_parameter_events | 0 | 0 | 0 | PASS |
| invalid_engagement_parameter_events | 0 | 0 | 0 | PASS |
| valid count vs CSV14 numeric count | 1,358,951 | 1,358,951 | 0 | PASS |

### diagnostics

| Check | Expected | Actual | Difference (actual − expected) | Result |
|---|---:|---:|---:|---|
| Observed ambiguous start dates | 0 | 0 | 0 | PASS |
| Observed cross-date retained checkpoint | 311 | 311 | 0 | PASS |
| Engagement ambiguous start dates | 0 | 0 | 0 | PASS |
| Engagement cross-date retained checkpoint | 231 | 231 | 0 | PASS |
| Gameplay ambiguous start dates | 0 | 0 | 0 | PASS |
| Gameplay cross-date retained checkpoint | 226 | 226 | 0 | PASS |

### Approximate quantiles: separate assessment

| Definition | Approximate metric | CSV18 | CSV19 at 30 min | Difference, s | Relative difference | Assessment |
|---|---|---:|---:|---:|---:|---|
| Observed | median_session_span_seconds | 248.893007 | 248.822010 | -0.070997 | -0.028525% | PASS: ordered/bounded; equality not required |
| Observed | p90_session_span_seconds | 1628.714388 | 1627.715994 | -0.998394 | -0.061300% | PASS: ordered/bounded; equality not required |
| Observed | p95_session_span_seconds | 2441.952016 | 2442.969058 | +1.017042 | +0.041649% | PASS: ordered/bounded; equality not required |
| Observed | p99_session_span_seconds | 5051.408197 | 5087.165026 | +35.756829 | +0.707859% | PASS: ordered/bounded; equality not required |
| Engagement | median_session_span_seconds | 242.427998 | 242.456027 | +0.028029 | +0.011562% | PASS: ordered/bounded; equality not required |
| Engagement | p90_session_span_seconds | 1590.122149 | 1586.037979 | -4.084170 | -0.256846% | PASS: ordered/bounded; equality not required |
| Engagement | p95_session_span_seconds | 2415.074012 | 2408.786123 | -6.287889 | -0.260360% | PASS: ordered/bounded; equality not required |
| Engagement | p99_session_span_seconds | 5025.298048 | 5049.005027 | +23.706979 | +0.471753% | PASS: ordered/bounded; equality not required |
| Gameplay | median_session_span_seconds | 231.964379 | 232.072993 | +0.108614 | +0.046824% | PASS: ordered/bounded; equality not required |
| Gameplay | p90_session_span_seconds | 1576.912061 | 1576.912061 | +0.000000 | +0.000000% | PASS: ordered/bounded; equality not required |
| Gameplay | p95_session_span_seconds | 2397.666009 | 2405.945963 | +8.279954 | +0.345334% | PASS: ordered/bounded; equality not required |
| Gameplay | p99_session_span_seconds | 4976.783221 | 5016.261035 | +39.477814 | +0.793240% | PASS: ordered/bounded; equality not required |

The largest observed relative difference is Gameplay P99, +0.793240%. This is a difference between approximate estimates from separate executions, not a measured error against the exact percentile. CSV20 daily quantiles and CSV21 reporting-user-day quantiles are different distributions; neither is pooled by averaging. Their order/bounds pass locally. Exact source-level quantiles were not reproduced.

## SQL logic review and frozen methodology

| Topic | Reviewed contract and result |
|---|---|
| baseline-v1 | Observed retains every eligible event; Gameplay has the documented 16 events; Engagement has those 16 plus select_content/challenge_a_friend/challenge_accepted. Membership and order match SQL17–20 and the activity definition document. No E/G inclusion of user_engagement. |
| Source date range | All SQL17–21 use suffixes 20180612–20181003 inclusive. Reported date is not claimed UTC; SQL20/21 use PARSE_DATE on reported event_date and fixed full calendars. No new invalid-date filter is added; prior quality evidence reports no invalid reported dates. |
| ID and timestamp eligibility | All retain non-NULL/nonblank opaque IDs, using TRIM only as an emptiness test. SQL17–20 additionally require positive safely representable timestamps. SQL21 does not use a timestamp filter because its measure is event-date/parameter based. This deliberate contract difference has no known numerical effect here, given the earlier zero-invalid-timestamp audit; it must not be generalized to new data. SQL15's all-row event numerator versus valid-ID denominator is an earlier documented reuse caveat, with no known discrepancy here. |
| Strict timeout and partitions | Baseline gap >1,800,000,000 microseconds; SQL17/19 sensitivity strictly >15/30/60 minutes. Exactly equal remains within-session. No midnight reset. SQL19 computes LAG before CROSS JOIN UNNEST; timeout is in subsequent numbering, session grouping and last-session partition. |
| Ties and duplicate candidates | SQL17 raw ties yield zero gaps. SQL18–20 group unique timestamps with COUNT(*) weights, then SUM(event_count); this changes representation, not retained event totals. No candidate event deletion. Arbitrary peer order does not create a timestamp-gap boundary. |
| Session date attribution | SQL20 assigns complete session to reported date at the first timestamp. ARRAY_AGG(STRUCT ... ORDER BY event_timestamp LIMIT 1)[SAFE_OFFSET(0)] preserves date and ambiguity together. MIN reported date breaks a tied-date conflict deterministically. Conflicts at a later timestamp do not mark the start ambiguous. |
| Cross-date sessions | MIN(group minimum date) != MAX(group maximum date) detects at least two reported dates, including differences inside a tied timestamp. Whole events/span stay with start date; DAU is independently computed by event reported date. Counts=311/231/226; ambiguous starts=0/0/0. Neither is a UTC-midnight or true-overnight-visit rate. |
| Singleton and zero span | Singleton=SUM(event_count)=1, zero-span=MAX timestamp−MIN timestamp=0. They need not be equivalent in general; all-session baselines include both, including all zeros. |
| Potential boundary censoring | First and last sessions are identified per full-period definition×ID (and timeout in SQL19). COUNTIF(first OR last) counts a single-session ID once. Flags express potential missing context, not proven incomplete visits; filtering the daily export must not reinterpret them as selected-range boundary flags. |
| Recorded Engagement Time | SQL21 baseline is only user_engagement, exactly one matching key with nonnegative INT64. Correlated scalar aggregate preserves event grain; ID×reported-date aggregation precedes daily totals/user quantiles. Missing key, unsuitable/present/repeated key and genuine zero remain distinct. All-zero reporting is valid reporting. |
| Typed-slot dependency | SQL21 reads key/int_value; it relies on CSV13/14 establishing INT64-only storage and no repeated/conflicting typed slots. It rejects repeated keys, NULL/non-INT-only and negative INT64; it does not independently detect an INT64 plus another populated slot on a changed source. Existing aggregate controls pass, but these exports alone cannot certify future schema changes. This is a documented dependency, not a new numerical mismatch. |
| Event-value diagnostics | Strict >60000/>300000/>1800000 msec applied before ID-day summation. Counts/time amounts are nested and retained without clipping. Sets overlap and must not be added. |
| NULL and denominator rules | SAFE_DIVIDE preserves undefined ratios. CSV20 covered no-start day has 0 counts/totals and NULL session-denominator averages/shares/quantiles; starts/DAU=0 if DAU>0. CSV21 no-valid day retains NULL time/quantiles/threshold time; coverage=0 if DAU>0. Valid all-zero reporting yields genuine zero time. No real empty session/no-valid engagement days occur, so those branches were reviewed structurally and synthetically. |

### Baseline and sensitivity boundaries

- SQL18 is the full-period 30-minute O/E/G baseline; all singleton and potential-boundary sessions are included.
- SQL19 is **period-level** sensitivity for three definitions × 15/30/60 minutes. It has no daily date dimension.
- SQL20 is **daily baseline at 30 minutes only**, using whole-session reported start-date attribution. It supplies no daily 15/60-minute sensitivity or narrower-range re-sessionization.
- SQL21 is daily **Observed-audience / user_engagement-only** Recorded Engagement Time. It is not strict Engagement (E) or Gameplay-specific time and supplies no session linkage.
- Thirty minutes is a working convention, not a true or optimal timeout. The 74,353 recorded session_start emissions remain a separate diagnostic and never a ground-truth target.

## Synthetic test results

| Check | Expected | Actual | Difference (actual − expected) | Result |
|---|---:|---:|---:|---|
| 15 exact threshold counts | 2 | 2 | — | PASS |
| 15 exact threshold span/flags | True | True | 0 | PASS |
| 15 over threshold counts | 1, 1 | 1, 1 | — | PASS |
| 15 over threshold span/flags | True | True | 0 | PASS |
| 15 tied events counts | 3 | 3 | — | PASS |
| 15 tied events span/flags | True | True | 0 | PASS |
| 15 midnight counts | 2 | 2 | — | PASS |
| 15 midnight span/flags | True | True | 0 | PASS |
| 15 singleton counts | 1 | 1 | — | PASS |
| 15 singleton span/flags | True | True | 0 | PASS |
| 15 zero span not singleton | True | True | 0 | PASS |
| 30 exact threshold counts | 2 | 2 | — | PASS |
| 30 exact threshold span/flags | True | True | 0 | PASS |
| 30 over threshold counts | 1, 1 | 1, 1 | — | PASS |
| 30 over threshold span/flags | True | True | 0 | PASS |
| 30 tied events counts | 3 | 3 | — | PASS |
| 30 tied events span/flags | True | True | 0 | PASS |
| 30 midnight counts | 2 | 2 | — | PASS |
| 30 midnight span/flags | True | True | 0 | PASS |
| 30 singleton counts | 1 | 1 | — | PASS |
| 30 singleton span/flags | True | True | 0 | PASS |
| 30 zero span not singleton | True | True | 0 | PASS |
| 60 exact threshold counts | 2 | 2 | — | PASS |
| 60 exact threshold span/flags | True | True | 0 | PASS |
| 60 over threshold counts | 1, 1 | 1, 1 | — | PASS |
| 60 over threshold span/flags | True | True | 0 | PASS |
| 60 tied events counts | 3 | 3 | — | PASS |
| 60 tied events span/flags | True | True | 0 | PASS |
| 60 midnight counts | 2 | 2 | — | PASS |
| 60 midnight span/flags | True | True | 0 | PASS |
| 60 singleton counts | 1 | 1 | — | PASS |
| 60 singleton span/flags | True | True | 0 | PASS |
| 60 zero span not singleton | True | True | 0 | PASS |
| daily carryover activity without start | True | True | 0 | PASS |
| ambiguous tied start minimum date | True | True | 0 | PASS |
| interior tied conflict not ambiguous start | True | True | 0 | PASS |
| several sessions one ID day | True | True | 0 | PASS |
| empty session stream |  |  | — | PASS |
| filtering can increase sessions | True | True | 0 | PASS |
| engagement missing | 1 | 1 | 0 | PASS |
| engagement presentNULL | 1 | 1 | 0 | PASS |
| engagement zero | 1 | 1 | 0 | PASS |
| engagement negative | 1 | 1 | 0 | PASS |
| engagement nonINT | 1 | 1 | 0 | PASS |
| engagement repeated | 1 | 1 | 0 | PASS |
| zero reports genuine zero | True | True | 0 | PASS |
| all missing unknown time | True | True | 0 | PASS |
| empty day engagement NULL | True | True | 0 | PASS |
| IDday first and nonreporting DAU | True | True | 0 | PASS |
| event threshold not userday threshold | True | True | 0 | PASS |
| engagement strict 60 | 1, 60001 | 1, 60001 | — | PASS |
| engagement strict 300 | 1, 300001 | 1, 300001 | — | PASS |
| engagement strict 1800 | 1, 1800001 | 1, 1800001 | — | PASS |
| large duplicate candidates retained | True | True | 0 | PASS |
| empty daily sessions ratio policy | True | True | 0 | PASS |

These 55 local assertions confirm the tested rules on artificial inputs only. They do not prove app instrumentation semantics, capture completeness, a true timeout or real user behavior. The empty-day checks also rely on explicit SQL aggregate/SAFE_DIVIDE behavior; source records were not exported to re-execute BigQuery logic locally.

## Metric readiness and unresolved limitations

| Layer | Assessment |
|---|---|
| Technical correctness within reviewed scope | PASS: inspected SQL implements the documented baseline, grouping, thresholds, weights, flags and aggregate export contracts; local arithmetic and synthetic assertions pass. This is not a new warehouse execution or a formal SQL proof. |
| Cross-query consistency | PASS: counts, preserved events/IDs, required sums, DAU and audit controls reconcile; exact metrics match within FLOAT64 tolerance. Approximate quantiles differ as disclosed. |
| Measurement validity | **Requires Validation** for reconstructed session counts/frequency/spans and Recorded Engagement Time. Event allowlists, timeout meaning, time units/accumulation/overlap and foreground semantics remain open. Session Span is not active gameplay time; Recorded Engagement Time is not exact interaction time. |
| Representativeness | **Not established**: obfuscated demonstration source with fixed 50,000 rows/day, unknown selection, no proven completeness/randomness/independence and no justified population scaling or causal inference. |

Unresolved constraints retained from the quality report and F01–F37:

1. Fixed 50,000 events/day and unknown selection can remove endpoints/bridges, change session fragmentation and distort duration/reporting coverage. Full table/date coverage is not full event capture.
2. Obfuscation and unknown reported timezone prevent claims about exact local/UTC behavioral calendars. Positive sorted timestamps do not validate original delivery order; prior first-touch ordering conflicts are not resolved here.
3. user_pseudo_id is not a verified person, install or cross-device identity. Period-distinct IDs cannot be recovered from summed daily users.
4. No verified session ID exists; screen IDs and duplicate-candidate tuples are not substitutes. Retained duplicate candidates may be legitimate repeated emissions; no deletion rule is justified.
5. Source boundaries censor context. First/last OR flags mean potential uncertainty, not proven truncation, and do not diagnose all missing internal events. All are retained in the baseline.
6. Strict E/G allowlists omit some possible interactions and may include automatic outcomes; populations differ and overlap. No cross-definition monotonicity of reconstructed sessions is assumed.
7. Coverage differs by denominator: 1,358,951 valid values from 1,358,958 user_engagement events, versus 53,741 reporting user-days out of 59,037 Observed active user-days (91.029354% pooled). Nonreporting does not prove zero interaction. Unknown parameter values remain unknown.
8. Large values remain untrimmed: 5,243,585 raw event units in the prior audit; maximum reporting user-day 86,400.396 seconds on 2018-07-05; >60-second event values contribute 67.394299% of recorded time. These motivate semantic review, not a proven overlap mechanism or a clipping rule.
9. Daily and period approximate quantiles have different populations/weights. Exact quantiles and period medians of reporting user-days are unavailable from these aggregate exports.
10. SQL21's prior typed-slot audit dependency is valid only for the audited snapshot; a future re-run on changed data needs renewed structural/semantic review. No such re-run is authorized by this close.

### Apparent contradictions and their disposition

- **No material numerical contradiction found.** Nonzero FLOAT64 sum differences are within the stated numerical tolerance; quantile differences are approximate estimates, not failed equality checks.
- Historical statements in earlier steps such as “15/60 not calculated,” “no engagement subtotal,” or “Phase 2.5 In Progress” describe their preparation checkpoint. The latest Step 6 completion explicitly supersedes phase status without silently rewriting historical numbers.
- The earlier boundary-exclusion/E-only proposal is explicitly superseded by implemented O/E/G all-session inclusion in the current metric definitions. No SQL or CSV adjustment is needed.
- SQL21's timestamp-free eligibility and prior typed-slot dependency, and SQL15's numerator caveat, are disclosed implementation/reuse limits; existing controls show no known numerical discrepancy in the audited sample.
- The maximum user-day slightly above 24 hours and the coverage-weighting difference remain semantic/aggregation findings F35–F37, not new source defects discovered by this audit. No duplicate F38 finding is introduced.

## Power BI readiness

### Fact grain, keys, filters and date-range limits

| Import | Grain and unique key | Permitted filters | Additivity and arbitrary-date-range limits |
|---|---|---|---|
| CSV18 / SessionBaseline | One row per definition at fixed timeout=30 and fixed full observation period. Minimal key=activity_definition; explicit stable composite=activity_definition×timeout_minutes. | One activity definition; fixed 30-minute label. | All values are full-period snapshots. Do not connect a date slicer as though these were daily facts. Counts/IDs cannot be summed across overlapping definitions. No arbitrary subperiod distinct audience, sessions or quantiles are recoverable. |
| CSV19 / SessionSensitivity | One row per definition×timeout_minutes; nine unique scenarios. | Definition and 15/30/60 scenario; multiple scenarios may be plotted separately, never pooled. | **Period-level sensitivity only**. Do not sum across thresholds or imply a date-filtered result. No daily sensitivity exists in this file. |
| CSV20 / DailySessions | One row per activity_date×activity_definition; timeout=30 constant. Composite key=date×definition (date×definition×timeout explicit). | Start-date range and one activity definition; whole sessions selected by start date. | Session/event/span/flag counts add over selected start dates within a definition. DAU/start-user sums are user-days. Cannot recover period-distinct ID unions or pooled quantiles. Complete spans/events can include dates outside the selected range. Global first/last flags do not become selected-range censoring flags. No clipping, re-sessionization or daily 15/60 option. |
| CSV21 / DailyEngagement | One row per reported activity_date; primary key=date. | Reported event-date range; baseline user_engagement and Observed audience remain fixed. | Counts and known time subtotals add over dates; daily users add only as user-days. No Gameplay/strict E/timeout/session filter is available. Interval values may accumulate across time not allocated to the event date; a date filter selects emissions, not proven foreground-time intervals. No arbitrary-range unique reporter count or pooled user-period distribution is recoverable. |

Use a Date dimension over the confirmed 114 dates for daily tables. Beyond the retained source window, absence means unavailable/uncovered, not a calendar zero. Data is fixed at import; slicers do not rerun source eligibility, fill outside-window observations or create session/context lookback. No joins between daily facts may multiply rows; use dimensions rather than fact-to-fact many-to-many joins. Keep CSV18/19 as disconnected fixed-period snapshots with explicit period labels.

### Column types and units

### CSV 18 and CSV 19 (same columns) — complete column type mapping

| Power BI type | Columns |

|---|---|

| Text | `activity_definition` |

| Whole Number | `timeout_minutes`, `unique_users`, `total_events`, `total_sessions`, `single_event_sessions`, `zero_span_sessions`, `first_observed_sessions`, `last_observed_sessions`, `potentially_boundary_censored_sessions` |

| Decimal Number | `sessions_per_user_over_period`, `events_per_session`, `single_event_session_share`, `total_session_span_seconds`, `mean_session_span_seconds`, `median_session_span_seconds`, `p90_session_span_seconds`, `p95_session_span_seconds`, `p99_session_span_seconds`, `max_session_span_seconds` |



### CSV 20 — complete column type mapping

| Power BI type | Columns |

|---|---|

| Date | `activity_date` |

| Text | `activity_definition` |

| Whole Number | `timeout_minutes`, `daily_active_users`, `daily_sessions_started`, `daily_session_start_users`, `events_in_started_sessions`, `single_event_sessions`, `zero_span_sessions`, `potentially_boundary_censored_sessions`, `cross_reported_date_sessions`, `ambiguous_start_date_sessions` |

| Decimal Number | `sessions_started_per_dau`, `sessions_per_session_start_user`, `events_per_started_session`, `total_started_session_span_seconds`, `mean_session_span_seconds`, `median_session_span_seconds`, `p90_session_span_seconds`, `p95_session_span_seconds`, `single_event_session_share`, `potentially_boundary_censored_share` |



### CSV 21 — complete column type mapping

| Power BI type | Columns |

|---|---|

| Date | `activity_date` |

| Whole Number | `observed_dau`, `user_engagement_events`, `valid_engagement_events`, `missing_engagement_parameter_events`, `invalid_engagement_parameter_events`, `zero_engagement_events`, `positive_engagement_events`, `engagement_reporting_users`, `positive_engagement_users`, `total_recorded_engagement_time_msec`, `valid_engagement_events_over_60_seconds`, `valid_engagement_events_over_300_seconds`, `valid_engagement_events_over_1800_seconds`, `recorded_engagement_time_msec_over_60_seconds`, `recorded_engagement_time_msec_over_300_seconds`, `recorded_engagement_time_msec_over_1800_seconds`, `negative_engagement_parameter_events` |

| Decimal Number | `reporting_user_coverage`, `total_recorded_engagement_time_seconds`, `recorded_engagement_seconds_per_dau`, `recorded_engagement_seconds_per_reporting_user`, `recorded_engagement_seconds_per_valid_event`, `median_daily_recorded_engagement_seconds_per_reporting_user`, `p90_daily_recorded_engagement_seconds_per_reporting_user`, `p95_daily_recorded_engagement_seconds_per_reporting_user`, `max_daily_recorded_engagement_seconds_per_reporting_user` |



Counts are nonnegative whole-number event/session/ID counts. Daily ID counts are distinct only within their row's date/definition. Session span fields are **seconds**; `_msec` engagement fields are **milliseconds**, and `_seconds` engagement fields use the /1000 conversion convention. Time sums remain known subtotals. Ratios named coverage/share are decimal proportions [0,1], displayed as percentages; other ratios retain named units (sessions/ID or user-day, events/session, seconds/user-day/event). `timeout_minutes` is minutes. Date is reported calendar Date, never silently relabelled UTC. Import ISO dates and empty CSV numeric cells explicitly; do not coerce NULL to 0.

### Aggregation and NULL policy

- Sum counts and session/start-attributed event/span amounts only across dates within one selected definition and the fixed baseline. Never sum O/E/G or timeout scenarios.
- Weighted mean span=SUM(span)/SUM(starts), not average daily means. Events/session and singleton/boundary/cross-date shares use their own matching summed components.
- SUM(DAU) and SUM(start users) are active user-days/start-user-days. Even an N/summed-start-users ratio must be labelled per start-user-day, not full-period sessions/unique ID.
- For CSV21, sum recorded amounts as known subtotals and publish valid/missing/invalid and coverage. If a selected date has no valid values, a known subtotal must not be presented as complete coverage; use an explicit coverage flag or BLANK measure. Time ratios must align numerator and denominator date eligibility.
- Genuine zero reporting remains zero, whereas all-unknown/no-valid time stays BLANK/NULL. Coverage may be 0 with DAU>0 and no reports. CSV20 no-start counts/totals are 0; session-denominator ratios/quantiles are BLANK. N/DAU may be 0 for carryover activity.
- Quantiles are nonadditive. Display a daily value under a single-date key, a full-period CSV18/19 value under one snapshot key, or explicitly labelled extrema of daily values. Never average daily quantiles to create pooled quantiles. MAX of daily user-day maxima is still a maximum user-day, not a period-person total or an event maximum.
- Event diagnostic thresholds in CSV21 overlap. Compute event share=threshold count/valid count and time share=threshold msec/total valid msec; do not sum threshold categories, clip values or call them invalid events.

### Recommended DAX measures

The following are proposed import-model measures, reviewed as templates but **not executed in a Power BI engine**. Table names are proposed aliases: `SessionBaseline`=CSV18, `SessionSensitivity`=CSV19, `DailySessions`=CSV20, `DailyEngagement`=CSV21. A shared Date dimension may filter only daily tables 20–21. Keep activity/timeout selectors scoped to their session facts; do not make CSV21 Gameplay-specific through a slicer or relationship. Single-definition guards deliberately return BLANK at totals spanning overlapping activity definitions. A zero denominator uses DAX DIVIDE's default BLANK; never supply an alternate 0 for an undefined ratio.

```dax
Baseline Sessions =
IF (
    HASONEVALUE ( SessionBaseline[activity_definition] ),
    SELECTEDVALUE ( SessionBaseline[total_sessions] )
)

Sensitivity Sessions =
IF (
    HASONEVALUE ( SessionSensitivity[activity_definition] )
        && HASONEVALUE ( SessionSensitivity[timeout_minutes] ),
    SELECTEDVALUE ( SessionSensitivity[total_sessions] )
)

Session Starts =
IF (
    HASONEVALUE ( DailySessions[activity_definition] ),
    SUM ( DailySessions[daily_sessions_started] )
)

Started Session Span s =
IF (
    HASONEVALUE ( DailySessions[activity_definition] ),
    SUM ( DailySessions[total_started_session_span_seconds] )
)

Mean Started Session Span s =
DIVIDE ( [Started Session Span s], [Session Starts] )

Started Events per Session =
IF (
    HASONEVALUE ( DailySessions[activity_definition] ),
    DIVIDE (
        SUM ( DailySessions[events_in_started_sessions] ),
        SUM ( DailySessions[daily_sessions_started] )
    )
)

Starts per Active User-Day =
IF (
    HASONEVALUE ( DailySessions[activity_definition] ),
    DIVIDE (
        SUM ( DailySessions[daily_sessions_started] ),
        SUM ( DailySessions[daily_active_users] )
    )
)

Starts per Start-User-Day =
IF (
    HASONEVALUE ( DailySessions[activity_definition] ),
    DIVIDE (
        SUM ( DailySessions[daily_sessions_started] ),
        SUM ( DailySessions[daily_session_start_users] )
    )
)

Singleton Share =
IF (
    HASONEVALUE ( DailySessions[activity_definition] ),
    DIVIDE (
        SUM ( DailySessions[single_event_sessions] ),
        SUM ( DailySessions[daily_sessions_started] )
    )
)

Potential Boundary Share =
IF (
    HASONEVALUE ( DailySessions[activity_definition] ),
    DIVIDE (
        SUM ( DailySessions[potentially_boundary_censored_sessions] ),
        SUM ( DailySessions[daily_sessions_started] )
    )
)

Cross-Reported-Date Share =
IF (
    HASONEVALUE ( DailySessions[activity_definition] ),
    DIVIDE (
        SUM ( DailySessions[cross_reported_date_sessions] ),
        SUM ( DailySessions[daily_sessions_started] )
    )
)

Daily Median Session Span s =
IF (
    HASONEVALUE ( DailySessions[activity_definition] )
        && HASONEVALUE ( DailySessions[activity_date] ),
    SELECTEDVALUE ( DailySessions[median_session_span_seconds] )
)

Observed Active User-Days =
SUM ( DailyEngagement[observed_dau] )

Reporting User-Days =
SUM ( DailyEngagement[engagement_reporting_users] )

Reporting Coverage =
DIVIDE ( [Reporting User-Days], [Observed Active User-Days] )

Mean Daily Reporting Coverage =
AVERAGEX (
    VALUES ( DailyEngagement[activity_date] ),
    CALCULATE ( [Reporting Coverage] )
)

Recorded Time Known Subtotal s =
SUM ( DailyEngagement[total_recorded_engagement_time_seconds] )

Dates Without Valid Reports =
COUNTROWS (
    FILTER ( DailyEngagement, DailyEngagement[valid_engagement_events] = 0 )
)

Recorded Time s - Complete Selected-Date Coverage =
IF (
    [Dates Without Valid Reports] > 0,
    BLANK (),
    [Recorded Time Known Subtotal s]
)

Recorded Seconds per DAU - Eligible Dates =
VAR EligibleRows =
    FILTER (
        DailyEngagement,
        NOT ISBLANK ( DailyEngagement[total_recorded_engagement_time_msec] )
    )
RETURN
    DIVIDE (
        SUMX ( EligibleRows, DailyEngagement[total_recorded_engagement_time_seconds] ),
        SUMX ( EligibleRows, DailyEngagement[observed_dau] )
    )

Recorded Seconds per Reporting User-Day =
DIVIDE (
    [Recorded Time Known Subtotal s],
    SUM ( DailyEngagement[engagement_reporting_users] )
)

Recorded Seconds per Valid Event =
DIVIDE (
    [Recorded Time Known Subtotal s],
    SUM ( DailyEngagement[valid_engagement_events] )
)

Event Share over 60 Seconds =
DIVIDE (
    SUM ( DailyEngagement[valid_engagement_events_over_60_seconds] ),
    SUM ( DailyEngagement[valid_engagement_events] )
)

Recorded Time Share over 60 Seconds =
DIVIDE (
    SUM ( DailyEngagement[recorded_engagement_time_msec_over_60_seconds] ),
    SUM ( DailyEngagement[total_recorded_engagement_time_msec] )
)
```

Use the same threshold formulas for 300/1800 seconds, and the same single-date guard for daily P90/P95 and CSV21 daily user-day quantiles. Use `SELECTEDVALUE` for the other CSV18/19 snapshot values under a single matching key; do not SUM timeout scenarios. A selected multi-date mean daily span can be computed as AVERAGEX over daily means only if explicitly labelled equal-date weighting; it is not the session-weighted mean. A pooled median/P90/P95 or period-distinct user measure is **unavailable** from daily aggregate values and should remain unavailable rather than display an invented number. These measures create no Power BI file.


## Completion and evidence preservation

**Phase 2.5: Completed (2026-12-07)**. Implemented artifacts and local checks are consistent within the declared sample and contracts. **Reconstructed session metrics and Recorded Engagement Time remain Requires Validation**. Measurement semantics, source representativeness and arbitrary-range limitations remain unresolved rather than upgraded by successful arithmetic checks.

No new finding is needed beyond F01–F37. Cohort Analysis & Retention was not started. Prior SQL/CSV, Phase 1, infrastructure, dependencies, billing and cloud settings remain unchanged. No Power BI file or commit/push was created. **Step 6 warehouse processing: 0 bytes; 0 queries, 0 Dry Runs.** Earlier processing receipts remain historical evidence only.

### Immutable local evidence fingerprints

These hashes identify the exact local SQL/CSV inputs inspected; they are not source-table hashes or proof of source completeness. Relative links resolve to the original unchanged artifacts.

| Immutable audit input | SHA-256 |
|---|---|
| [13_event_parameter_coverage.csv — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) | `6cf8242eb896bbc7e47f933e43df99fd95aca43010b50860a42cd9e5d632f105` |
| [14_numeric_parameter_quality.csv — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) | `305ee8736daebd7e052fd2cabc9be34161da4d9b6eed5081906915e858b0d95a` |
| [15_daily_product_metrics.csv](../data/processed/phase2/15_daily_product_metrics.csv) | `23633b81d162b977e7ef46bffe4927e2413ce0938795dbfa12bb224679df85fc` |
| [16_activity_definition_comparison.csv](../data/processed/phase2/16_activity_definition_comparison.csv) | `d511b258da471192e41ec8f7326c308d4648c5474fad25d5b58ff7fb66feba5d` |
| [17_event_gap_analysis.csv](../data/processed/phase2/17_event_gap_analysis.csv) | `fa232724e950e50dd0fbb589c4ebb97d32306579facd53bf3e8e9910fe025384` |
| [18_session_reconstruction.csv](../data/processed/phase2/18_session_reconstruction.csv) | `23e39aacc151577b2c35ee994914597839d9a4684af8b46deb5e2d227a5fb18c` |
| [19_session_timeout_sensitivity.csv](../data/processed/phase2/19_session_timeout_sensitivity.csv) | `020eec39cf4ede4bb3ef8f40bfc7179dd790c58df99cde31fe929d2da3daa769` |
| [20_daily_session_metrics.csv — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) | `e468acd6011a1c7d26d6293fcfa3cce426340c56f35307585db8a17dc63d894e` |
| [21_daily_engagement_time.csv — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) | `3dda2294c93fd9c9da2a9018ea54f5133d4eaaed7521bc433dee4392fc2f9675` |
| [17_event_gap_analysis.sql](../sql/phase2/17_event_gap_analysis.sql) | `6b2e89088ce913450d3500a3ae129d0b58a1a70dedfdc64762e349b93e1541d5` |
| [18_session_reconstruction.sql](../sql/phase2/18_session_reconstruction.sql) | `0eeee3c6e423f12fefb06d7fa1f1d28d6b60164ed8c2e88ec9cfc5859e33a0d4` |
| [19_session_timeout_sensitivity.sql](../sql/phase2/19_session_timeout_sensitivity.sql) | `aa4d13a137e5cbf2c67b917b85463b1866907271cf60e3cfdfa5222c82bd8ecc` |
| [20_daily_session_metrics.sql](../sql/phase2/20_daily_session_metrics.sql) | `dd2f107f61ff29aeae0a82a00fdb6ba0fece9a23829a3d6618799e0318501d38` |
| [21_daily_engagement_time.sql](../sql/phase2/21_daily_engagement_time.sql) | `11aad08552316ccfb4b609bf11ae7eff060ddf06299153cc8bd24eb36d66691d` |
