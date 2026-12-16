> Current intermediate checkpoint (2026-12-16): SQL29–30 COMPLETE within recorded-open scope; F60–F65 appended. SQL31 COST-BLOCKED, NOT EXECUTED. Exact SQL29 extreme delays withheld in the public derivative. Prior F01–F59 are unchanged from the sanitized public snapshot.

# Phase 2 Product Analytics Report — Flood-It!

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](../notes/phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


**Prepared:** 2026-12-08 · **Evidence period:** 2018-06-12–2018-10-03, inclusive · **Evidence cutoff:** SQL/CSV01–27, through Phase2.7 Step2A executed level identity and completed offline validation (Phase2.5/2.6 Completed; Phase2.7 In Progress; Step2B not started)

**Audience:** Hiring Manager, Lead Data Analyst, Product Analytics Manager. This cumulative report evaluates what the retained data can support about activity and engagement, and identifies the measurement gates before retention, sessions, funnels and monetization can inform product decisions. It consolidates prior evidence and the separately authorized SQL 18 baseline, SQL 19 timeout-sensitivity, SQL 20 daily-session and SQL 21 Recorded Engagement Time executions, plus the separately authorized SQL22 anchor-validation, SQL23 cohort-construction, SQL24 exact-day retention, SQL25 daily-matrix and SQL26 anchor-sensitivity SELECTs.

## 1. Executive Summary

**Phase2.7 Steps1/2A Completed; Step2B not started.** SQL27 validates level/name coverage and conditional mappings, without reconstructing event sequences or attempts. Joint-valid rows are462,309/511,802 and DOUBLE-only; excluded INT64 rows prevent a global identity claim. Both dependency directions are one-to-one on observed named subsets; temporal gaps remain unobserved. See [F56](#f56-joint-level-name-coverage-selects-a-storage-specific-subset), [F57](#f57-observed-level-name-dependencies-are-conditional-on-joint-valid-support) and [full validation](../notes/phase2_level_identity_preparation.md#executed-step2a-results-and-completed-offline-validation). Funnel interpretation stays Requires Validation; attempt conversion Blocked. Phase2.6 and F01–F55 remain unchanged.

The retained Flood-It! sample supports reproducible descriptions of observed activity and sensitivity to measurement choices. It does not establish representative application performance. The source contains **5,700,000 events across 114 consecutive dates and 15,175 pseudonymous identifiers**, with **exactly 50,000 rows on every day** and an unknown event-selection mechanism. Complete table coverage therefore does not imply complete behavioral observation ([F01](#f01-the-source-has-a-complete-table-calendar), [F03](#f03-constant-daily-row-counts-constrain-product-inference)).

On the same **85 dates, July 11–October 3**, mean Observed / Engagement / Gameplay DAU is **479.13 / 425.47 / 422.48**. Mean daily DAU/MAU is **9.167% / 9.913% / 9.954%**. The stricter definitions reduce audience counts while changing numerator and denominator at different rates; the higher average ratio is a definition effect, not evidence of improved engagement ([F13](#f13-observed-activity-varies-despite-fixed-event-volume), [F14](#f14-activity-definitions-materially-change-audience-and-stickiness)).

Event gaps also depend on the input event set: median Observed / Engagement / Gameplay gaps are **3.99 / 11.00 / 11.19 seconds**; shares above 30 minutes are **1.319% / 3.216% / 3.388%**. At the working **strict >30-minute** convention, reconstructed sessions total **90,131 / 75,603 / 75,266**, with mean spans **625.62 / 613.49 / 601.98 seconds**. All singleton and potentially boundary-censored sessions are included. Session metrics remain **Requires Validation**: spans are not actual engagement time, and 30 minutes is not a validated final timeout. The 15-minute counts are 5.58–6.38% above the 30-minute baseline; 60-minute counts are 6.16–7.31% below it. Mean spans at 60 minutes are 34.58–41.58% higher, showing greater relative sensitivity than counts. Thirty minutes remains a provisional convention with published sensitivity, rather than a true or optimal timeout ([F26–F29](#f26-session-counts-move-less-than-span-summaries-across-the-tested-timeouts), [F16](#f16-filtering-changes-the-observed-gap-distribution), [F17](#f17-timeout-thresholds-change-gap-classification), [F22–F25](#f22-reconstruction-counts-depend-on-the-activity-contract)).

The new daily view attributes complete sessions to their first timestamp’s reported date and computes DAU independently. Mean daily starts are **790.62 / 663.18 / 660.23**; **311 / 231 / 226** sessions cross reported dates, with no ambiguous first-timestamp dates observed. Session-weighted mean spans recover the baseline, while unweighted daily means differ. Start-attributed events and spans must not be interpreted as events or activity time inside that calendar day ([F30–F33](#f30-daily-reconstructed-session-counts-vary-within-the-fixed-row-sample)).

Recorded Engagement Time now totals **10,849.6655025 recorded hours** from valid user_engagement INT64 values, under the millisecond conversion convention. Pooled reporting coverage is **91.029354% of Observed active user-days**; values above 60 seconds contribute **67.394299%** of the registered subtotal. Units, accumulation and overlap remain unvalidated, so the measure remains **Requires Validation** and is not exact active time ([F34–F37](#f34-recorded-engagement-time-has-near-complete-event-key-coverage-but-incomplete-user-day-reporting)).

**Phase 2.5 is Completed** for implementation, sensitivity, local validation and documentation. The final audit found no material numerical discrepancy across SQL/CSV17–21; 15,220 local assertions pass, including 55 synthetic assertions. Session metrics and Recorded Engagement Time retain **Requires Validation**; measurement validity and source representativeness remain unresolved ([Final validation and Power BI contract](../notes/phase2_engagement_sessionization_validation.md)).

**Phase2.6 Steps1–6 are Completed for implementation, local technical validation and documentation. Substantive interpretation remains Requires Validation.** Anchor C (First Observed Activity, all recorded events, reported calendar) covers all 15,175 IDs and matches SQL15 New Observed Users on all 114 dates. A covers 4,319 IDs; B has 9,086 dates before the window, 6,078 within and 11 after. D30 calendar-mature IDs are 2,963 / 4,426 / 11,782 for A/B/C; B maturity is provisional because UTC anchors and reported observation boundaries differ. C is the preliminary baseline recommendation for observed-activity cohorts, with A/B sensitivities and source/left-truncation caveats. No anchor is a confirmed installation date; recorded exact-day retention is now calculated and substantive interpretation remains Requires Validation ([F38–F42](#f38-anchor-eligibility-and-calendar-coverage-differ), [Cohort methodology](../notes/phase2_cohort_methodology.md)).

**Shared cohorts are now constructed:** 114 daily First Observed Activity cohorts contain 15,175 IDs, with one common membership for O/E/G. D0 O/E/G counts are **15,175 / 11,374 / 11,220**; all 114 cohorts have qualifying E/G D0 counts below cohort_size. This is compatible with O-based entry and does not indicate failed returns. Cohort sizes, user-days and maturity reconcile to retained evidence. Steps5–6 anchor sensitivity and local final validation are completed ([F43](#f43-d0-qualifying-activity-is-incomplete-within-shared-observed-cohorts), [Step2 methodology](../notes/phase2_cohort_methodology.md#step-2--cohort-construction-2026-12-08)).

**Exact-day recorded-event retention is now available:** horizon-specific weighted Observed D1/D7/D30 = **15.796804% / 7.396164% / 2.885758%**. Engagement = **12.268718% / 5.988685% / 2.571720%**; Gameplay = **12.169242% / 5.974886% / 2.571720%**. Common D30-mature cohorts hold the84-cohort,11,782-ID population fixed and yield Observed **17.178747% / 8.105585% / 2.885758%**. These are sample recorded-event returns, not installation retention or causal outcomes; weighting, calendar composition and missing capture matter ([F44–F46](#f44-exact-day-return-counts-depend-on-the-activity-definition), [Step3 methodology](../notes/phase2_cohort_methodology.md#step-3--classic-exact-day-d1d7d30-retention-2026-12-08)).

**Daily D0–D30 matrix is now complete:**10,602 aggregate cells and186 locally generated curve-summary rows, with all prior D0/D1/D7/D30 results reconciled. The common84-cohort curve contains10 local O increases and9 E/G increases fromD1 toD30; largest rise isD11→D12 (+1.527754/+0.695977/+0.679002 pp O/E/G). D0 is coverage, not normalized E/G return. Early/late comparisons and cohort-size correlations remain descriptive and source-constrained ([F47–F51](#f47-daily-exact-day-curves-have-local-increases), [Step4 methodology](../notes/phase2_cohort_methodology.md#step-4--daily-retention-matrix-d0d30-2026-12-08)).

**Anchor sensitivity retains C reported as baseline.** Reported A−C native Observed D1 differs by+5.727544 pp, but the same-ID difference is+0.047048 pp. Consistent UTC comparisons use a conservativeJune13–October2 anchor/target window; the three-way common population has4,147/3,909/2,882 IDs forD1/D7/D30. All three anchors give identical O/E/G counts atD7/D30 within that restricted population, while calendar-rule, boundary and first-touch-inversion exclusion diagnostics remain material. No anchor is a confirmed installation date ([F52–F55](#f52-native-anchor-differences-change-after-matching-eligible-ids), [Step5 methodology](../notes/phase2_cohort_methodology.md#step-5--retention-sensitivity-cohort-anchors-2026-12-08)).

The next decision is to strengthen measurement contracts before interpreting outcomes. Schema drift, **34,128 first-touch-after-event records**, ambiguous cohort anchors, absent session/attempt identity and unverified monetary units limit interpretation. Recommendations focus on source transparency, event contracts and separately authorized validation; no causal business effects or financial opportunity estimates are asserted ([Section 12](#12-business-recommendations)).

## 2. Business Objectives

The analytical objectives are to:

1. Establish whether source structure, calendar coverage and event semantics are suitable for product measurement.
2. Describe the retained active audience using explicit Observed, Engagement and Gameplay definitions, and quantify sensitivity to those choices.
3. Describe reconstructed sessions under an explicit working convention and retain the evidence needed to validate it.
4. Identify the conditions required for defensible cohort retention, ordered attempt funnels and monetary analysis.
5. Prepare a consistent evidence base for a future Power BI dashboard.

These are measurement and decision-support objectives. No product targets, experiment effects, acquisition efficiency claims or population forecasts have been established. **Ready** means implementable as a clearly labelled observed-sample description; **Requires Validation** means an unresolved semantic or methodological condition remains; **Blocked** means essential evidence is missing. Completion of a project step does not upgrade a metric's semantic status. [Source: metric definitions](../notes/phase2_metric_definitions.md).

## 3. Dataset Overview

**Status: Completed for discovery scope 01–07; later audits refine the initial inventory.**

The source is `firebase-public-project.analytics_153293282.events_*`, an obfuscated demonstration dataset. The unit of observation is a recorded event row. `user_pseudo_id` is an opaque identifier, not a verified person or a cross-device identity.

### F01. The source has a complete table calendar

- **Finding:** The retained source spans a continuous reported-date observation window.
- **Quantitative Evidence:** 114 daily BASE TABLE entries; June 12–October 3, 2018; 0 missing days and 0 invalid suffix dates. The overview contains 5,700,000 events, 15,175 distinct IDs, 37 event types and 114 distinct event dates.
- **Interpretation:** The source supports explicitly bounded calendar-based descriptions. Period-distinct IDs differ from user-days.
- **Analytical or Business Implication:** Use the audited period to define trailing-window eligibility; keep identity and observation units explicit.
- **Limitations:** Table existence and valid dates do not establish full capture within a day. IDs are not necessarily unique people.
- **Source:** [SQL 01](../sql/phase2/01_table_inventory.sql) / [CSV 01](../data/processed/phase2/01_table_inventory.csv); [SQL 02](../sql/phase2/02_observation_period.sql) / [CSV 02](../data/processed/phase2/02_observation_period.csv); [SQL 04](../sql/phase2/04_dataset_overview.sql) / [CSV 04](../data/processed/phase2/04_dataset_overview.csv); [Metric definitions](../notes/phase2_metric_definitions.md); [Data quality report](../notes/phase2_data_quality_report.md)

### F02. Automatic and screen emissions dominate the event inventory

- **Finding:** Recorded activity includes a substantial volume of events that do not independently establish deliberate interaction.
- **Quantitative Evidence:** `screen_view`: 2,247,623 records; `user_engagement`: 1,358,958; together 63.27% of all rows. Recorded `session_start`: 74,353 emissions across 12,261 IDs. The inventory includes 37 event names.
- **Interpretation:** Observed activity intentionally mixes gameplay, interaction candidates, acquisition, lifecycle and technical emissions.
- **Analytical or Business Implication:** Separate all-event reach from action-qualified activity; do not treat screen views as guaranteed interaction or raw session starts as reconstructed sessions.
- **Limitations:** Event categories are provisional semantic hypotheses. Distinct ID counts overlap across event names and cannot be summed.
- **Source:** [SQL 05](../sql/phase2/05_event_inventory.sql) / [CSV 05 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [Event taxonomy](../notes/phase2_event_taxonomy.md); [Activity definitions](../notes/phase2_activity_definitions.md)

## 4. Data Quality Findings

**Status: Completed for the retained 01–14 audit scope; semantic and source-completeness gates remain open.**

### F03. Constant daily row counts constrain product inference

- **Finding:** Every daily table has the same round event count.
- **Quantitative Evidence:** **50,000 events on each of 114 days**, totaling 5,700,000; daily minimum, maximum and mean are all 50,000.
- **Interpretation:** A selection constraint is a plausible explanation, but the mechanism is unknown. The observed flat series is not evidence that real application activity was stable.
- **Analytical or Business Implication:** Do not extrapolate to the full app, infer a random sample, or interpret event-volume stability as a product outcome. Carry the selection caveat into every downstream metric.
- **Limitations:** Neither the direction nor magnitude of selection bias can be estimated from these exports. Obfuscation and unknown capture can affect event mix and sequence continuity.
- **Source:** [SQL 04](../sql/phase2/04_dataset_overview.sql) / [CSV 04](../data/processed/phase2/04_dataset_overview.csv); [SQL 09](../sql/phase2/09_daily_data_quality.sql) / [CSV 09](../data/processed/phase2/09_daily_data_quality.csv); [Data quality report](../notes/phase2_data_quality_report.md); [Analytical checkpoints](../notes/phase2_progress.md)

### F04. Basic identity and date checks pass within a limited scope

- **Finding:** The audit found no missing or malformed values in the checked core fields.
- **Quantitative Evidence:** Across 5,700,000 rows: 0 NULL IDs, blank IDs, NULL/blank event names, NULL event timestamps, invalid reported dates or date/suffix mismatches. The sum of daily distinct IDs is 59,037 user-days.
- **Interpretation:** Core fields can support the implemented identity/date filters without known exclusions in this sample.
- **Analytical or Business Implication:** Retain the explicit filters and diagnostics; distinguish 59,037 user-days from 15,175 period-distinct IDs.
- **Limitations:** Passing these checks does not prove identity stability across reinstalls/devices, event authenticity, completeness or parameter validity.
- **Source:** [SQL 04](../sql/phase2/04_dataset_overview.sql) / [CSV 04](../data/processed/phase2/04_dataset_overview.csv); [SQL 09](../sql/phase2/09_daily_data_quality.sql) / [CSV 09](../data/processed/phase2/09_daily_data_quality.csv); [Data quality report](../notes/phase2_data_quality_report.md); [Metric definitions](../notes/phase2_metric_definitions.md)

### F05. Schema drift affects field availability and nested structures

- **Finding:** The first table is not a sufficient schema contract for the whole period.
- **Quantitative Evidence:** Initial table: 16 top-level columns, 14 nullable YES. Full-period union: 20 column names and 23 column/type/nullability combinations; 14 combinations appear in all 114 tables. `device` variants occur in 77/25/12 tables; `geo` variants in 77/37. `event_bundle_sequence_id` and `event_server_timestamp_offset`: 94 tables each; `event_value_in_usd`: 99; `event_dimensions`: 37.
- **Interpretation:** Field presence and nested structure vary across source tables; schema nullable flags describe constraints rather than measured population coverage.
- **Analytical or Business Implication:** Use named typed projections and schema-presence flags before future device, geography or money comparisons.
- **Limitations:** The aggregate audit does not identify transition dates or a migration direction. Presence of a revenue-like field does not validate its monetary meaning.
- **Source:** [SQL 03](../sql/phase2/03_dataset_schema.sql) / [CSV 03](../data/processed/phase2/03_dataset_schema.csv); [SQL 06](../sql/phase2/06_nested_schema.sql) / [CSV 06](../data/processed/phase2/06_nested_schema.csv); [SQL 08](../sql/phase2/08_schema_consistency.sql) / [CSV 08](../data/processed/phase2/08_schema_consistency.csv); [Data dictionary](../notes/phase2_data_dictionary.md); [Data quality report](../notes/phase2_data_quality_report.md)

### F06. Valid timestamps still contain ordering and calendar anomalies

- **Finding:** Representable positive timestamps do not guarantee consistent cohort timing.
- **Quantitative Evidence:** Event timestamps: 0 NULL, nonpositive or out-of-range values. First-touch timestamps: 0 NULL/invalid values. **34,128 rows** have first-touch after the event (0.598737%). UTC event date minus reported date is 0 for 3,764,482 rows and +1 for 1,935,518. UTC event range: June 12, 2018 07:00:10.908005 to October 4, 2018 07:01:23.482000.
- **Interpretation:** A one-day date offset may reflect timezone differences; the absolute first-touch-after-event inconsistency cannot be resolved by calendar conversion.
- **Analytical or Business Implication:** Keep reported `event_date` for the established daily metrics, preserve absolute timestamps for ordering, and validate anchor/calendar alignment before retention.
- **Limitations:** The property timezone and anomaly causes are unknown. October 4 UTC records need not be outside the reported-date source window; obfuscation is context, not a proven per-row cause.
- **Source:** [SQL 10](../sql/phase2/10_timestamp_quality.sql) / [CSV 10](../data/processed/phase2/10_timestamp_quality.csv); [Metric definitions](../notes/phase2_metric_definitions.md); [Data quality report](../notes/phase2_data_quality_report.md)

### F07. Repeated event tuples are duplicate candidates rather than proven duplicates

- **Finding:** The candidate event key is not unique.
- **Quantitative Evidence:** 207 repeated groups on `(event_date, user_pseudo_id, event_timestamp, event_name)`; 414 rows in those groups; 207 excess-to-one rows; maximum group size 2.
- **Interpretation:** Records sharing the tuple may still have different payloads or represent legitimate repeated emissions.
- **Analytical or Business Implication:** Preserve baseline rows and zero gaps. Require payload/lineage evidence before any deduplication rule is introduced.
- **Limitations:** This tests one candidate tuple, not complete event equivalence. Removing all candidates could alter activity, sequence and funnel evidence.
- **Source:** [SQL 11](../sql/phase2/11_duplicate_candidates.sql) / [CSV 11](../data/processed/phase2/11_duplicate_candidates.csv); [Data quality report](../notes/phase2_data_quality_report.md); [Data dictionary](../notes/phase2_data_dictionary.md)

### F08. Parameter structure is consistent in the audited records

- **Finding:** Whole-period parameter checks found no tested structural conflicts.
- **Quantitative Evidence:** First-day inventory: 162 event/key pairs, 36 keys, 31 event types with parameters. Full-period inventory: 205 event/key pairs, 52 keys, 26,089,449 parameter records and 37 event summaries. Empty parameter arrays, all-NULL values, multi-slot values and repeated keys within an original event: all 0. No populated FLOAT slots were found.
- **Interpretation:** The period-wide audit extends the initial one-day inspection and provides event-specific extraction coverage.
- **Analytical or Business Implication:** Keep source-event denominators before array expansion and normalize arrays separately to avoid inflating counts.
- **Limitations:** Structural consistency does not verify units, placeholders, category values, uniqueness of board IDs or business semantics. One-day absence must not be interpreted as whole-period absence.
- **Source:** [SQL 06](../sql/phase2/06_nested_schema.sql) / [CSV 06](../data/processed/phase2/06_nested_schema.csv); [SQL 07](../sql/phase2/07_event_parameter_inventory_sample.sql) / [CSV 07 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [SQL 13](../sql/phase2/13_event_parameter_coverage.sql) / [CSV 13 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [Data dictionary](../notes/phase2_data_dictionary.md); [Data quality report](../notes/phase2_data_quality_report.md)

### F09. Missing keys and mixed storage types remain metric-specific risks

- **Finding:** Complete parameter arrays do not mean every event has each required parameter.
- **Quantitative Evidence:** `engagement_time_msec`: 1,358,951/1,358,958 user_engagement rows, missing on 7. `level_complete.level` and `.value`: 32,714/33,986; `.level_name`: 32,709/33,986. Quickplay `board` coverage is 100% on all six start/end/complete/fail/reset/retry events. `post_score.time`: 144,753/242,051. Several numeric keys occur in both INT64 and DOUBLE slots.
- **Interpretation:** An absent key differs from a recorded zero; the same key can also mean different things across event types.
- **Analytical or Business Implication:** Use event-scoped typed extraction, explicit missingness and semantic checks. Do not require a level key merely to count a completion emission.
- **Limitations:** Coverage does not establish a stable attempt ID, a one-to-one board/level mapping or comparable values across event families.
- **Source:** [SQL 13](../sql/phase2/13_event_parameter_coverage.sql) / [CSV 13 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [Data dictionary](../notes/phase2_data_dictionary.md); [Metric definitions](../notes/phase2_metric_definitions.md)

### F10. Numeric validity does not establish usable duration or level semantics

- **Finding:** Some well-formed numeric fields remain unsuitable for their apparent analytical purpose.
- **Quantitative Evidence:** The numeric audit returns 31 typed rows for 21 event/key pairs, with 0 negative, fractional, NaN or Infinity values in the investigated slots. All **144,753 observed `post_score.time` values are zero**. `post_score.level` contains 206,387 zeros; `level_retry.level` reaches 31 while level_start reaches 30.
- **Interpretation:** The score-time field carries no observed duration variation; unusual level values need event-contract interpretation.
- **Analytical or Business Implication:** Do not substitute post_score.time for session duration or silently remove/remap level 0/31. Preserve original typed values and diagnostic flags.
- **Limitations:** The audit covers five named numeric keys, not every numeric field. Approximate quantiles remain separate by event/key/storage type and must not be averaged into a pooled percentile.
- **Source:** [SQL 14](../sql/phase2/14_numeric_parameter_quality.sql) / [CSV 14 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [Data dictionary](../notes/phase2_data_dictionary.md); [Data quality report](../notes/phase2_data_quality_report.md)

## 5. Activity Definitions

**Status: Implemented for descriptive sensitivity; Engagement and Gameplay remain Requires Validation.**

The baseline-v1 sets satisfy **Gameplay ⊆ Engagement ⊆ Observed**:

| Definition | Qualifying event set | Interpretation status |
|---|---|---|
| Observed (O) | Any recorded event, including technical/background emissions | Ready as an observed-sample description |
| Gameplay (G) | The 16 events listed below | Requires Validation |
| Engagement (E) | All G events plus `select_content`, `challenge_a_friend`, `challenge_accepted` | Requires Validation |

Gameplay allowlist: `level_start`, `level_start_quickplay`, `level_end`, `level_end_quickplay`, `level_complete`, `level_complete_quickplay`, `level_fail`, `level_fail_quickplay`, `level_retry`, `level_retry_quickplay`, `level_reset`, `level_reset_quickplay`, `post_score`, `use_extra_steps`, `level_up`, `completed_5_levels`.

### F11. The strict engagement proxy measures a selected form of activity

- **Finding:** E/G retain the established baseline allowlists without adding screen or automatic time emissions.
- **Quantitative Evidence:** G has 16 event names; E has 19. Over the full retained period, SQL 17 contains 1,979,914 E events across 12,318 IDs and 1,874,246 G events across 12,184 IDs, versus 5,700,000 O events across 15,175 IDs.
- **Interpretation:** Progression/result events establish recorded gameplay context rather than a unique attempt or deliberate action on every emission. E adds explicit content/social action candidates.
- **Analytical or Business Implication:** Publish O/E/G labels together. The strict E allowlist does not cover all potential application interactions, including interactions represented only by excluded events.
- **Limitations:** `screen_view` is not guaranteed interaction. `user_engagement`, acquisition/session-start-only, technical, purchase/reward/spend-only events and ambiguous `no_more_extra_steps` do not independently qualify for baseline E/G. Absence of E does not prove absence of real interaction.
- **Source:** [SQL 16](../sql/phase2/16_activity_definition_comparison.sql) / [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [SQL 17](../sql/phase2/17_event_gap_analysis.sql) / [CSV 17](../data/processed/phase2/17_event_gap_analysis.csv); [Activity definitions](../notes/phase2_activity_definitions.md); [Event taxonomy](../notes/phase2_event_taxonomy.md); [Metric definitions](../notes/phase2_metric_definitions.md)

### F12. New Observed Users is an observation anchor rather than an install metric

- **Finding:** The reconciled definition uses the first ANY recorded O event in the entire available sample.
- **Quantitative Evidence:** SQL 15 assigns one first-observed date per eligible ID; the daily New Observed Users counts sum to 15,175. On October 3: 96 new-observed and 388 returning-observed IDs, summing to DAU 484.
- **Interpretation:** The formerly proposed first-E definition has been separated explicitly. Potential **New Engaged Users** and **New Gameplay Users** would use the first E/G event, respectively; neither has been calculated.
- **Analytical or Business Implication:** Keep the O anchor consistent with SQL/CSV 15, label the observation-start cohort as left-truncated, and use distinct names for future E/G anchors.
- **Limitations:** None of the three metrics is equivalent to new installations or newly acquired people. Extending sample history can change an anchor. New Observed Users retains its existing Requires Validation status; E/G metrics also retain Requires Validation.
- **Source:** [SQL 15](../sql/phase2/15_daily_product_metrics.sql) / [CSV 15](../data/processed/phase2/15_daily_product_metrics.csv); [Metric definitions](../notes/phase2_metric_definitions.md); [Activity definitions](../notes/phase2_activity_definitions.md); [Analytical checkpoints](../notes/phase2_progress.md)

## 6. DAU, WAU, MAU & Stickiness

**Status: Completed for Phase 2.4 descriptive scope.**

DAU is the distinct eligible ID count on the reported date. WAU and MAU are exact distinct-ID unions over trailing **7 and 30 calendar days inclusive**, respectively; MAU is not a calendar-month metric. First complete WAU: **2018-06-18**; first complete MAU: **2018-07-11**. Incomplete windows and their stickiness ratios are NULL, as are zero-denominator ratios. Daily metrics use `event_date`, whose timezone is unknown. SQL 16 uses the independently audited source calendar for completeness, regardless of qualifying E/G activity.

### F13. Observed activity varies despite fixed event volume

- **Finding:** Daily and rolling recorded audiences change within a constant-volume sample.
- **Quantitative Evidence:** The available-window summaries are:

  | Metric | Valid endpoints | Mean | Minimum (date) | Maximum (date) |
  |---|---:|---:|---|---|
  | Observed DAU | 114 | 517.87 | 346 (2018-07-19) | 1,283 (2018-06-18) |
  | Observed WAU | 108 | 2,075.41 | 1,490 (2018-07-20) | 3,830 (2018-07-01) |
  | Observed MAU | 85 | 5,360.69 | 4,268 (2018-07-31) | 7,041 (2018-07-11) |

  Mean daily Observed DAU/WAU is **25.457%** over its 108 complete endpoints; DAU/MAU is **9.167%** over 85. On October 3: DAU **484**, WAU **2,200**, MAU **6,038**, DAU/WAU **22.000%**, DAU/MAU **8.016%**.
- **Interpretation:** These are sample audience changes and rolling-window effects. The means above intentionally retain each metric's available endpoint count; they are not a common-date comparison of DAU versus MAU.
- **Analytical or Business Implication:** Use the common-date comparison in F14 for definition sensitivity; retain exact unions and complete-window NULLs in downstream reporting.
- **Limitations:** No acquisition, retention or causal driver has been identified. Daily audience changes can reflect selection as well as behavior. Calendar coverage is not full-app event coverage.
- **Source:** [SQL 09](../sql/phase2/09_daily_data_quality.sql) / [CSV 09](../data/processed/phase2/09_daily_data_quality.csv); [SQL 15](../sql/phase2/15_daily_product_metrics.sql) / [CSV 15](../data/processed/phase2/15_daily_product_metrics.csv); [Metric definitions](../notes/phase2_metric_definitions.md); [Analytical checkpoints](../notes/phase2_progress.md)

### F14. Activity definitions materially change audience and stickiness

- **Finding:** Narrower allowlists reduce audience counts and can increase average stickiness.
- **Quantitative Evidence:** All means below use the **same 85 dates, 2018-07-11–2018-10-03**. Stickiness is the equally weighted mean of daily ratios.

  | Definition | Mean DAU | Mean WAU | Mean MAU | Mean DAU/WAU | Mean DAU/MAU |
  |---|---:|---:|---:|---:|---:|
  | Observed | 479.13 | 1,874.85 | 5,360.69 | 25.806% | 9.167% |
  | Engagement | 425.47 | 1,610.92 | 4,366.09 | 26.741% | 9.913% |
  | Gameplay | 422.48 | 1,595.29 | 4,320.24 | 26.815% | 9.954% |

  Matched-date differences (relative change uses the second definition as baseline):

  | Comparison | DAU difference | WAU difference | MAU difference | DAU/WAU difference | DAU/MAU difference |
  |---|---:|---:|---:|---:|---:|
  | E − O | −53.66 (−11.20%) | −263.93 (−14.08%) | −994.60 (−18.55%) | +0.934 pp (+3.62%) | +0.746 pp (+8.14%) |
  | G − O | −56.65 (−11.82%) | −279.55 (−14.91%) | −1,040.46 (−19.41%) | +1.009 pp (+3.91%) | +0.788 pp (+8.59%) |
  | G − E | −2.99 (−0.70%) | −15.62 (−0.97%) | −45.86 (−1.05%) | +0.075 pp (+0.28%) | +0.041 pp (+0.42%) |

  Last endpoint, **2018-10-03**, both rolling windows complete:

  | Definition | DAU | WAU | MAU | DAU/WAU | DAU/MAU |
  |---|---:|---:|---:|---:|---:|
  | Observed | 484 | 2,200 | 6,038 | 22.000% | 8.016% |
  | Engagement | 407 | 1,848 | 5,172 | 22.024% | 7.869% |
  | Gameplay | 402 | 1,831 | 5,116 | 21.955% | 7.858% |

  Last-date E/O DAU share: **84.091%**; G/O: **83.058%**; G/E: **98.771%**.
- **Interpretation:** Numerators and rolling denominators contract differently. The average E/G DAU/MAU ratios exceed O, but both are below O at the last endpoint; direction depends on the endpoint set.
- **Analytical or Business Implication:** Version the activity definition alongside each metric. A ratio change caused by changing the allowlist is not a product improvement.
- **Limitations:** E/G semantic contracts remain Requires Validation. O minus E means no retained qualifying E observation in the window, not a known technical-only person. Whole-period E/G populations also differ.
- **Source:** [SQL 15](../sql/phase2/15_daily_product_metrics.sql) / [CSV 15](../data/processed/phase2/15_daily_product_metrics.csv); [SQL 16](../sql/phase2/16_activity_definition_comparison.sql) / [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [Activity definitions](../notes/phase2_activity_definitions.md); [Metric definitions](../notes/phase2_metric_definitions.md)

## 7. Engagement & Sessionization

**Status: Completed for Phase 2.5 implementation, sensitivity, local validation and documentation (Steps 1–6).** Event-gap analysis, baseline reconstruction, timeout sensitivity, detailed daily session metrics and Recorded Engagement Time analysis are complete. Recorded Engagement Time remains **Requires Validation**. All session metrics remain **Requires Validation**. The baseline includes singleton and potentially boundary-censored sessions. No final timeout or actual engagement duration is established; 15/30/60-minute scenarios are now available in SQL/CSV 19 (F26–F29).

### F15. Recorded engagement time is not a validated session duration

- **Finding:** The engagement-time parameter has high coverage but unresolved measurement semantics.
- **Quantitative Evidence:** 1,358,951 populated `engagement_time_msec` values; 7 events missing the key and 7 recorded values equal to zero. Raw-unit approximate median: 3,609; P95: 110,509; P99: 211,061; maximum: 5,243,585.
- **Interpretation:** The name suggests milliseconds, but units, accumulation, overlap and foreground behavior have not been independently verified.
- **Analytical or Business Implication:** The original audit supplies parameter diagnostics. Step 5 adds a separately authorized Recorded Engagement Time subtotal (F34–F37), preserving semantic validation requirements and keeping session span distinct.
- **Limitations:** At the original audit checkpoint no total was calculated; SQL 21 now adds the known valid-value subtotal (F34–F37), without validating actual active time. SQL 18 event spans (F23) remain a separate measure. Automatic emissions can occur; zero and absent key are different states.
- **Source:** [SQL 13](../sql/phase2/13_event_parameter_coverage.sql) / [CSV 13 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [SQL 14](../sql/phase2/14_numeric_parameter_quality.sql) / [CSV 14 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [Data dictionary](../notes/phase2_data_dictionary.md); [Metric definitions](../notes/phase2_metric_definitions.md)

### F16. Filtering changes the observed gap distribution

- **Finding:** E/G-filtered event streams show longer typical gaps and a heavy right tail.
- **Quantitative Evidence:** Sequences are ordered by timestamp per ID over the entire period, with no midnight reset and no duplicate-candidate removal. Each definition is filtered before LAG; first events have NULL gap. Counts are:

  | Metric | Observed | Engagement | Gameplay |
  |---|---:|---:|---:|
  | Events | 5,700,000 | 1,979,914 | 1,874,246 |
  | IDs / first events | 15,175 | 12,318 | 12,184 |
  | Valid gaps, including zero | 5,684,825 | 1,967,596 | 1,862,062 |
  | Zero gaps | 290 | 154 | 152 |
  | Negative gaps | 0 | 0 | 0 |

  Gap distribution in **seconds**; quantiles are approximate (`APPROX_QUANTILES`, 100 intervals), mean and maximum use all valid gaps:

  | Statistic | Observed | Engagement | Gameplay |
  |---|---:|---:|---:|
  | Mean | 4,422.18 | 10,009.04 | 10,519.04 |
  | Median | 3.988 | 11.001 | 11.192 |
  | P90 | 18.515 | 57.659 | 60.636 |
  | P95 | 30.152 | 129.936 | 151.600 |
  | P99 | 11,466.075 | 117,255.517 | 139,465.394 |
  | Maximum | 9,241,132.165 | 9,374,394.888 | 9,374,398.891 |
- **Interpretation:** Removing intermediate events can merge several intervals between retained events. It also removes endpoint events and some IDs, changing the weighting. Means substantially exceed medians because of the long right tail.
- **Analytical or Business Implication:** Recompute gaps on each intended input set before evaluating timeouts; do not reuse all-event gap statistics as engagement-only evidence.
- **Limitations:** This is interval-weighted rather than ID-weighted and not a matched-ID comparison. Maxima span roughly 107–108 days. Sorted gaps being nonnegative is expected by construction, not a delivery-order audit. First/last sample boundaries are censored; ties and zero gaps do not prove duplicate semantics.
- **Source:** [SQL 17](../sql/phase2/17_event_gap_analysis.sql) / [CSV 17](../data/processed/phase2/17_event_gap_analysis.csv); [Activity definitions](../notes/phase2_activity_definitions.md); [Metric definitions](../notes/phase2_metric_definitions.md); [Analytical checkpoints](../notes/phase2_progress.md)

### F17. Timeout thresholds change gap classification

- **Finding:** The 15/30/60-minute candidates produce different exceedance counts, without establishing a final session boundary.
- **Quantitative Evidence:** Shares use all valid gaps, including zero, within the same definition; NULL first events are excluded. Comparisons are strictly `>` 900,000,000 / 1,800,000,000 / 3,600,000,000 microseconds, without rounded minutes.

  | Candidate threshold | Observed count / share | Engagement count / share | Gameplay count / share |
  |---|---:|---:|---:|
  | >15 minutes | 80,705 / 1.420% | 67,502 / 3.431% | 67,307 / 3.615% |
  | >30 minutes | 74,956 / 1.319% | 63,285 / 3.216% | 63,082 / 3.388% |
  | >60 minutes | 68,366 / 1.203% | 58,629 / 2.980% | 58,436 / 3.138% |

  All three thresholds fall above P95 and below P99 for each definition. No session identifier was found among the 52 audited parameter names.
- **Interpretation:** A 15-minute convention is more sensitive to pauses; 60 minutes can merge more separated visits; 30 minutes is an intermediate candidate. The earlier methodological proposal used 30 minutes with 15/60 sensitivity, but no final timeout is established by these results.
- **Analytical or Business Implication:** Step 2 implemented the 30-minute baseline (F22–F25); Step 3 now adds separately authorized 15/60-minute sensitivity with the same input and inclusion contracts (F26–F29). Gap exceedances remain a distinct measure from session counts.
- **Limitations:** Quantile summaries do not identify a density minimum or true visit boundary. Selection can create gaps; background events can bridge idle time; strict E/G can omit real interactions. Do not assume cross-definition monotonicity of long-gap counts. These exceedances are not session counts; screen/ad IDs and raw session_start emissions are not validated session identity.
- **Source:** [SQL 05](../sql/phase2/05_event_inventory.sql) / [CSV 05 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [SQL 13](../sql/phase2/13_event_parameter_coverage.sql) / [CSV 13 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [SQL 17](../sql/phase2/17_event_gap_analysis.sql) / [CSV 17](../data/processed/phase2/17_event_gap_analysis.csv); [Metric definitions](../notes/phase2_metric_definitions.md); [Activity definitions](../notes/phase2_activity_definitions.md); [Data quality report](../notes/phase2_data_quality_report.md); [Analytical checkpoints](../notes/phase2_progress.md)

### F22. Reconstruction counts depend on the activity contract

- **Finding:** A common working timeout yields different session totals and period frequency across O/E/G.
- **Quantitative Evidence:** The unchanged baseline-v1 event sets, filtered before windows, yield:

  | Metric | Observed | Engagement | Gameplay |
  |---|---:|---:|---:|
  | Eligible IDs | 15,175 | 12,318 | 12,184 |
  | Events preserved | 5,700,000 | 1,979,914 | 1,874,246 |
  | Reconstructed sessions | 90,131 | 75,603 | 75,266 |
  | Sessions per ID over period | 5.9394 | 6.1376 | 6.1774 |
  | Events per session | 63.2413 | 26.1883 | 24.9016 |

  Counts equal SQL 17 first events plus >30-minute gaps: 15,175+74,956; 12,318+63,285; 12,184+63,082. Timestamp ties are grouped with event_count before LAG; session event counts use SUM(event_count), retaining duplicate candidates. No midnight split occurs.
- **Interpretation:** Frequency ratios change with both session and ID counts. Filtering can remove bridging events or whole ID sequences; cross-definition session counts have no universal monotonic order. These are different populations, not a matched-ID comparison.
- **Analytical or Business Implication:** Version the activity allowlist, strict timeout and population alongside every session KPI. Recorded session_start emissions (74,353 across 12,261 IDs, F02) remain a separate measurement, not a session-reconstruction target.
- **Limitations:** 30 minutes is a working assumption, without validated session identity or full event capture. All reconstructed session metrics remain Requires Validation. This finding preserves the Step 2 baseline; the subsequent Step 3 sensitivity is documented in F26–F29.
- **Source:** [SQL 18](../sql/phase2/18_session_reconstruction.sql) / [CSV 18](../data/processed/phase2/18_session_reconstruction.csv); [Sessionization methodology and validation](../notes/phase2_sessionization.md); [SQL 17](../sql/phase2/17_event_gap_analysis.sql) / [CSV 17](../data/processed/phase2/17_event_gap_analysis.csv); [Activity definitions](../notes/phase2_activity_definitions.md)

### F23. Session spans describe observed sequences rather than active time

- **Finding:** Typical spans are substantially below the mean, while long chains can exceed the inactivity timeout.
- **Quantitative Evidence:** Seconds, all sessions included; quantiles approximate:

  | Span statistic | Observed | Engagement | Gameplay |
  |---|---:|---:|---:|
  | Total | 56,387,650.18 | 46,381,847.77 | 45,308,351.28 |
  | Mean | 625.62 | 613.49 | 601.98 |
  | Median | 248.89 | 242.43 | 231.96 |
  | P90 | 1,628.71 | 1,590.12 | 1,576.91 |
  | P95 | 2,441.95 | 2,415.07 | 2,397.67 |
  | P99 | 5,051.41 | 5,025.30 | 4,976.78 |
  | Maximum | 21,183.12 | 21,076.13 | 21,076.13 |

- **Interpretation:** The right tail lifts the mean. Timeout restricts adjacent gaps, not total span: a chain can last hours with every consecutive gap at most 30 minutes. Span is last minus first retained timestamp and includes internal pauses.
- **Analytical or Business Implication:** Label duration views as reconstructed session span. Do not equate span totals with time playing, foreground time or recorded engagement_time_msec; that parameter was not calculated here.
- **Limitations:** Approximate quantiles weight sessions, not IDs. Singletons and potentially censored sessions are included in every baseline summary, explicitly superseding the earlier proposal to exclude boundary sequences from primary span summaries. Sampling can remove endpoints or bridging observations. Session span remains Requires Validation as a behavioral proxy.
- **Source:** [SQL 18](../sql/phase2/18_session_reconstruction.sql) / [CSV 18](../data/processed/phase2/18_session_reconstruction.csv); [Sessionization methodology and validation](../notes/phase2_sessionization.md); [SQL 17](../sql/phase2/17_event_gap_analysis.sql) / [CSV 17](../data/processed/phase2/17_event_gap_analysis.csv); [Activity definitions](../notes/phase2_activity_definitions.md)

### F24. Singleton shares vary sharply between Engagement and Gameplay

- **Finding:** Similar total session counts can hide materially different session composition.
- **Quantitative Evidence:** Single-event sessions: O **7,806 (8.6607%)**, E **1,873 (2.4774%)**, G **7,589 (10.0829%)**. Zero-span counts are identical to singleton counts in each stream; multi-event ties could yield zero spans in general, but do not do so at the session level here. Shares use all sessions of the corresponding definition.
- **Interpretation:** Additional E events can change membership, event counts and connectivity. The aggregate comparison does not isolate those mechanisms. A zero span means only one observed timestamp, not zero actual interaction.
- **Analytical or Business Implication:** Retain both singleton and zero-span diagnostics beside duration KPIs. Do not interpret the lower E singleton share as better product engagement or impute singleton active duration from span.
- **Limitations:** No matched-session or matched-ID decomposition was authorized; the full difference cannot be attributed to specific events. Tied events and duplicate candidates remain retained.
- **Source:** [SQL 18](../sql/phase2/18_session_reconstruction.sql) / [CSV 18](../data/processed/phase2/18_session_reconstruction.csv); [Sessionization methodology and validation](../notes/phase2_sessionization.md); [SQL 17](../sql/phase2/17_event_gap_analysis.sql) / [CSV 17](../data/processed/phase2/17_event_gap_analysis.csv); [Activity definitions](../notes/phase2_activity_definitions.md)

### F25. Boundary uncertainty affects about one quarter of reconstructed sessions

- **Finding:** A substantial share of reconstructed sessions lacks surrounding observation context.
- **Quantitative Evidence:** First and last observed session counts each equal the eligible IDs: **15,175 / 12,318 / 12,184**. Their unions are **23,273 / 18,666 / 18,464** sessions, or **25.8213% / 24.6895% / 24.5317%** of totals. The implied intersections are **7,077 / 5,970 / 5,904** IDs with one session: first+last−union. SQL counts `first OR last`, preventing double counting.
- **Interpretation:** These flags mark potential observation-boundary censoring, not proven incomplete visits. They apply separately within each activity definition and include single-session IDs only once.
- **Analytical or Business Implication:** Keep this uncertainty visible beside session KPIs and specify inclusion policy. The baseline retains these sessions and all singletons in counts, ratios and span summaries.
- **Limitations:** The union is not a measured rate of true truncation. No outside-window context or uncensored-only sensitivity is available, and missing observations can affect internal sessions too. Inferred intersection counts are aggregate arithmetic, not an independent extra warehouse result.
- **Source:** [SQL 18](../sql/phase2/18_session_reconstruction.sql) / [CSV 18](../data/processed/phase2/18_session_reconstruction.csv); [Sessionization methodology and validation](../notes/phase2_sessionization.md); [SQL 17](../sql/phase2/17_event_gap_analysis.sql) / [CSV 17](../data/processed/phase2/17_event_gap_analysis.csv); [Activity definitions](../notes/phase2_activity_definitions.md)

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

#### Full timeout comparison against 30 minutes

[SQL 19](../sql/phase2/19_session_timeout_sensitivity.sql) / [CSV 19](../data/processed/phase2/19_session_timeout_sensitivity.csv); all changes calculated locally from CSV 19. Absolute differences use the metric unit; pp means percentage points. Relative changes use the matching 30-minute value as denominator. Quantiles are approximate; SQL 19 supplies its own 30-minute baseline.

**Observed**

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

**Engagement**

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

**Gameplay**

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

### F30. Daily reconstructed session counts vary within the fixed-row sample

- **Finding:** Session starts fluctuate over the 114-day reported calendar, with different extrema for Observed versus Engagement/Gameplay.
- **Quantitative Evidence:** O/E/G mean daily starts are **790.622807 / 663.184211 / 660.228070**; medians **725 / 632 / 626.5**. Observed ranges from **546 on 2018-07-19** to **1,938 on 2018-06-18**. Engagement ranges **475–1,296**, Gameplay **471–1,296**, with minima on **2018-08-10** and maxima on **2018-06-25** for both. Daily counts sum to **90,131 / 75,603 / 75,266**, preserving SQL 18.
- **Interpretation:** Fixed 50,000 source rows per day do not force constant reconstructed starts. These descriptive differences reflect the retained streams and the reconstruction contract; they do not establish causes of user behavior.
- **Analytical or Business Implication:** Use the daily table to describe start-attributed sequences, showing activity definition, 30-minute convention and Requires Validation status. Investigating a peak would require separately scoped evidence, not a behavioral explanation inferred from the peak alone.
- **Limitations:** Unknown selection, obfuscation, ID semantics and boundary uncertainty still apply. This is not a representative app-wide session trend or a causal diagnosis.
- **Source:** [SQL 20](../sql/phase2/20_daily_session_metrics.sql) / [CSV 20 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [Sessionization methodology](../notes/phase2_sessionization.md); [Metric definitions](../notes/phase2_metric_definitions.md); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [CSV 18](../data/processed/phase2/18_session_reconstruction.csv)

### F31. Daily sessions per DAU and period frequency answer different questions

- **Finding:** The mean daily ratio and the ratio of sums differ because they weight dates differently; neither uses period-distinct IDs.
- **Quantitative Evidence:** Mean daily sessions_started_per_dau is **1.526397354 / 1.505406617 / 1.507494075** (O/E/G). Ratios of total starts to summed DAU are **1.526686654 / 1.506846312 / 1.508941460**. The summed DAU denominators are **59,037 / 50,173 / 49,880 user-days**, not the **15,175 / 12,318 / 12,184** period-distinct IDs in CSV 18. Start-user-days sum to **58,936 / 50,097 / 49,807**, a different denominator again.
- **Interpretation:** Mean daily ratios weight each date equally; ratio of sums weights each daily ratio by DAU. DAU includes qualifying activity in a session carried from an earlier date. Daily start users count only IDs with at least one start on that date. Multiple starts by one ID can raise starts above DAU; carryover activity can produce DAU without a start.
- **Analytical or Business Implication:** Name the denominator and estimand. Recompute a ratio of sums from additive components; show a mean of daily ratios only when equal-date weighting is intended. Keep sessions_per_session_start_user distinct from sessions_started_per_dau.
- **Limitations:** CSV 20 cannot reconstruct a period-distinct audience by summing daily users. A multi-day ratio using summed start users is sessions per start-user-day, not CSV 18's period sessions/ID. No activity or engagement improvement follows from a ratio difference.
- **Source:** [SQL 20](../sql/phase2/20_daily_session_metrics.sql) / [CSV 20 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [Sessionization methodology](../notes/phase2_sessionization.md); [Metric definitions](../notes/phase2_metric_definitions.md); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [CSV 18](../data/processed/phase2/18_session_reconstruction.csv)

### F32. Period mean span requires session weights

- **Finding:** Averaging daily mean spans equally does not reproduce the average span of all reconstructed sessions.
- **Quantitative Evidence:** Session-weighted daily means recover CSV 18: **625.618823482 / 613.492160031 / 601.976340924 seconds**. Unweighted daily means are **641.488258975 / 616.823918324 / 604.733548580 seconds**, higher by **15.869435494 / 3.331758294 / 2.757207656 seconds**. Daily span totals sum to **56,387,650.179233 / 46,381,847.774786 / 45,308,351.275959 seconds**, within FLOAT64 tolerance of SQL 18.
- **Interpretation:** A period session mean weights each day by the number of sessions started that day. An unweighted average gives a small-session day the same weight as a large-session day. This is an aggregation difference, not evidence of a change in behavior.
- **Analytical or Business Implication:** Aggregate mean span as SUM(total_started_session_span_seconds)/SUM(daily_sessions_started). Aggregate events/session and shares from their components. Daily medians/P90/P95 cannot be averaged to recover pooled period quantiles.
- **Limitations:** Whole-session spans are attributed to their start date and can include pauses and following-date time. They are not actual activity time within a calendar day. All singleton and potentially boundary-censored sessions remain included; quantiles are approximate.
- **Source:** [SQL 20](../sql/phase2/20_daily_session_metrics.sql) / [CSV 20 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [Sessionization methodology](../notes/phase2_sessionization.md); [Metric definitions](../notes/phase2_metric_definitions.md); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [CSV 18](../data/processed/phase2/18_session_reconstruction.csv)

### F33. Reported-date crossings require separate activity and session calendars

- **Finding:** Some reconstructed sessions contain events from more than one reported date, while no ambiguous first-timestamp dates were observed.
- **Quantitative Evidence:** Cross-reported-date sessions: **311 / 231 / 226**, or **0.345053% / 0.305543% / 0.300268%** of O/E/G sessions. Ambiguous first-timestamp dates: **0 / 0 / 0**. Independent daily DAU matches CSV 16 on all 342 rows; all session/event/span totals reconcile with SQL 18.
- **Interpretation:** A complete session belongs to the reported date of its first timestamp, whereas DAU belongs to each qualifying event's reported date. Events and span attributed to a session-start date can include subsequent dates. For conflicting dates tied at the first timestamp, SQL chooses the earliest reported date and flags ambiguity; this fallback was not needed in observed output.
- **Analytical or Business Implication:** In future Power BI, label events_in_started_sessions and total_started_session_span_seconds as start-attributed complete-session measures. Do not label them events emitted that day or activity time inside that day. Preserve the independent DAU denominator and the crossing/ambiguity diagnostics.
- **Limitations:** Reported timezone is unknown; crossing reported dates is not the same diagnostic as crossing UTC midnight. Zero ambiguous starts does not prove complete timestamp/calendar consistency, and cross-date share is not an estimate of all real overnight visits. Daily start attribution does not cure source censoring.
- **Source:** [SQL 20](../sql/phase2/20_daily_session_metrics.sql) / [CSV 20 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [Sessionization methodology](../notes/phase2_sessionization.md); [Metric definitions](../notes/phase2_metric_definitions.md); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [CSV 18](../data/processed/phase2/18_session_reconstruction.csv)

#### Daily session summary

[SQL 20](../sql/phase2/20_daily_session_metrics.sql) / [CSV 20 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); all comparisons calculated locally from CSV 20. Spans are seconds; crossing shares use all reconstructed sessions as denominator. Daily extrema include all tied dates.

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

### F34. Recorded Engagement Time has near-complete event-key coverage but incomplete user-day reporting

- **Finding:** The observed subtotal can be reproduced while preserving a distinction between missing parameters, zero and absence of qualifying reports.
- **Quantitative Evidence:** Of **1,358,958 user_engagement events**, **1,358,951** contain eligible nonnegative INT64 values; **7** lack the key, **7** valid values are zero, **0** are invalid or negative. The subtotal is **39,058,795,809 milliseconds = 10,849.6655025 hours** under the /1000 conversion convention. Reporting user-days total **53,741**, versus **59,037 Observed active user-days**, giving **91.029354%** pooled coverage. The parameter appears only in user_engagement in CSV 13–14.
- **Interpretation:** Almost complete parameter presence among user_engagement events is different from reporting coverage among all Observed active IDs on each day. The remaining 5,296 active user-days have no valid baseline report; this is not evidence that they had zero real engagement. Zero is retained as a valid report.
- **Analytical or Business Implication:** Publish the measure as Recorded Engagement Time with valid/missing/invalid counts and reporting coverage. Keep the denominator label and distinguish the known subtotal from a complete measurement of all active IDs.
- **Limitations:** Seconds/hours use the parameter's millisecond naming convention; units, accumulation, overlap and foreground semantics are not independently validated. Large values and duplicate candidates remain retained. Requires Validation persists; the subtotal is not exact active time.
- **Source:** [SQL 21](../sql/phase2/21_daily_engagement_time.sql) / [CSV 21 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [CSV 13 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [CSV 14 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [Metric definitions](../notes/phase2_metric_definitions.md)

### F35. Daily weighting changes coverage and time-ratio summaries

- **Finding:** Equal-date averages and ratios of sums answer different questions, even on the same 114 dates.
- **Quantitative Evidence:** Mean daily coverage is **93.983294%**, versus **91.029354%** when weighted by Observed DAU, a **2.953939 percentage-point** difference. Equal-date versus denominator-weighted seconds are **686.805237 / 661.598587 per DAU**, **733.062966 / 726.796967 per reporting user-day**, and **28.647058 / 28.741872 per valid event**. The mean daily subtotal is **342,621.015868 seconds (95.172504 hours)** across reporting IDs combined.
- **Interpretation:** A ratio of sums weights each daily ratio by its denominator; an equal-date mean weights dates equally. Reporting-user-day and active-user-day weights differ from valid-event weights. These are aggregation effects, not behavioral improvements or declines.
- **Analytical or Business Implication:** For future Power BI, recompute coverage and time ratios from additive components on the same eligible dates; show an equal-date mean only when that estimand is intended. Keep raw subtotal, reporting coverage and unknown/no-valid flags together.
- **Limitations:** Summed daily reporting users are 53,741 user-days, not unique people or period-distinct IDs. Daily user medians/P90/P95 cannot recover a period distribution by averaging. If future dates lack valid values, denominator eligibility and unknown subtotals must remain explicit rather than filled with zero.
- **Source:** [SQL 21](../sql/phase2/21_daily_engagement_time.sql) / [CSV 21 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [CSV 13 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [CSV 14 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [Metric definitions](../notes/phase2_metric_definitions.md)

### F36. A minority of large event values contributes much of the recorded subtotal

- **Finding:** The recorded time sum is concentrated in large event-level parameter values.
- **Quantitative Evidence:** Values **>60 seconds**: **212,744 events (15.655016%)**, contributing **26,323,401,827 msec (67.394299%)**. Values **>300 seconds**: **6,337 (0.466316%)**, contributing **5,168,537,586 msec (13.232711%)**. Values **>1800 seconds**: **738 (0.054307%)**, contributing **2,525,203,666 msec (6.465134%)**. Shares use all 1,358,951 valid events and the full valid subtotal, respectively.
- **Interpretation:** Count share and time share describe different concentration. These are nested event-level sets, so their counts or contributions must not be added. Thresholds are diagnostics, not evidence that values are erroneous.
- **Analytical or Business Implication:** Preserve large values in the baseline and expose their contribution when reviewing accumulation or instrumentation semantics. Do not silently clip, drop, or convert the thresholds into behavioral classifications.
- **Limitations:** No threshold identifies invalidity, true inactivity or the cause of the tail. No capped sensitivity or session-level mapping was authorized. The event-level maximum from CSV 14 remains 5,243,585 raw units; daily user sums are a different distribution.
- **Source:** [SQL 21](../sql/phase2/21_daily_engagement_time.sql) / [CSV 21 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [CSV 13 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [CSV 14 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [Metric definitions](../notes/phase2_metric_definitions.md)

### F37. Daily user totals and calendar extrema require semantic caution

- **Finding:** Daily Recorded Engagement Time and coverage vary, and a large user-day sum reinforces the need to validate accumulation semantics.
- **Quantitative Evidence:** Daily subtotal ranges from **263,876.837 seconds on 2018-06-17** to **702,514.089 on 2018-06-30**. Coverage ranges **44.115355% on 2018-06-18** to **98.233216% on 2018-09-23**. The largest summed reporting user-day is **86,400.396 seconds on 2018-07-05**, slightly above 24 hours under the chosen conversion; it is retained without clipping.
- **Interpretation:** User-day sums aggregate several event emissions, whereas event quantiles summarize single values. The maximum is a measurement diagnostic, not proof of continuous use, a specific overlap mechanism or a known instrumentation defect. The property timezone and full capture are unresolved.
- **Analytical or Business Implication:** Keep day totals, user-day quantiles and event-tail diagnostics separate. Validate units, interval accumulation, overlap and clock/calendar behavior before treating the measure as active or foreground time; retain Requires Validation.
- **Limitations:** Unknown selection and obfuscation prevent representative app-wide or causal conclusions. Recorded Engagement Time is not reconstructed session span. No ratio to Gameplay Session Span or session-level engagement time has been calculated.
- **Source:** [SQL 21](../sql/phase2/21_daily_engagement_time.sql) / [CSV 21 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [CSV 13 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [CSV 14 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [Metric definitions](../notes/phase2_metric_definitions.md)

#### Recorded Engagement Time summary

[SQL 21](../sql/phase2/21_daily_engagement_time.sql) / [CSV 21 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); local calculations from the daily aggregate CSV. Hours/seconds use the millisecond conversion convention. Reporting-user counts summed across days are user-days.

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

| Daily metric | Minimum | All minimum dates | Maximum | All maximum dates |
|---|---:|---|---:|---|
| total_recorded_engagement_time_seconds | 263876.837000000 | 2018-06-17 | 702514.089000000 | 2018-06-30 |
| reporting_user_coverage | 0.441153546 | 2018-06-18 | 0.982332155 | 2018-09-23 |
| recorded_engagement_seconds_per_dau | 343.998947779 | 2018-06-18 | 1024.289817961 | 2018-06-21 |
| recorded_engagement_seconds_per_reporting_user | 520.994424679 | 2018-09-27 | 1084.851940874 | 2018-06-21 |
| recorded_engagement_seconds_per_valid_event | 23.935710085 | 2018-06-16 | 36.540601351 | 2018-06-21 |
| max_daily_recorded_engagement_seconds_per_reporting_user | 7235.377000000 | 2018-09-28 | 86400.396000000 | 2018-07-05 |

#### Phase 2.5 final validation

[Final validation and Power BI contract](../notes/phase2_engagement_sessionization_validation.md) documents direct cross-query expected/actual/difference checks, SQL logic, synthetic cases and Power BI contracts. No material calculation error was found; all 15,220 local assertions pass. Approximate quantiles differ between executions and are not required to match exactly. Completion does not validate behavioral measurement. No F38 is added because reconciliation confirms the existing F01–F37 evidence rather than adding a new analytical finding. No warehouse query or Dry Run was performed in Step 6.

## 8. Cohort Analysis & Retention

**Current acceptance, 2026-12-08:** Phase2.6 Completed within local aggregate validation. The [final validation report and Power BI contract](../notes/phase2_cohort_retention_validation.md) records 322 PASS, 0 FAIL, 7 NOT VERIFIED and 3 NOT APPLICABLE checks, all required query-pair reconciliations, 18/186/117 reproduced summary/comparison rows, 13 additional synthetic assertions and 151 displayed finding-table checks. All 1,026 overlapping matrix cells, 18 overlapping summaries and 342 D0 counts agree. No unexplained material numeric discrepancy was found. Prior validation blocks and 22 offline safety tests also pass; repeated assertions are not independent source proofs. Per-ID membership and complete event capture cannot be independently established from aggregate exports. Preliminary DAX templates are not tested in Power BI. Requires Validation remains; F01–F55 below retain their original checkpoint wording. Step6 used zero BigQuery SELECT/Dry Runs/bytes; no new finding or Funnel Analysis.

**Status: Phase2.6 Steps1–6 Completed (2026-12-08); Phase2.6 Completed within local technical scope. C reported baseline retained; interpretation Requires Validation.**

Earlier F18/F38–F43 statements describe their original evidence checkpoints, including then-uncomputed rates. F44–F46 retain their D1/D7/D30 scope; F47–F51 retain daily-matrix scope; F52–F55 and Step5 methodology govern anchor sensitivity. Prior findings and their then-uncomputed/no-matrix/no-sensitivity limitations remain historical checkpoints.

### F18. Available cohort anchors identify different populations and dates

- **Finding:** Neither first_open nor first-touch is a validated installation anchor for this sample.
- **Quantitative Evidence:** Of 15,175 IDs: 4,319 have first_open, 10,856 do not, and 3 have multiple first_open emissions. 3,598 have activity before their first observed first_open, including 3,585 within the same UTC day. Every ID has one distinct valid recorded first-touch; its UTC date is before the window for 9,086 IDs, within for 6,078 and after for 11. First_open and first-touch UTC dates agree for 4,306 IDs; 12 show positive gaps of 84–796 days.
- **Interpretation:** Anchor choice changes eligibility and timing. Small date offsets can be calendar-related; months-long differences and earlier activity remain unresolved.
- **Analytical or Business Implication:** Before exact-day D1/D7/D30 retention, define anchor and return set, common calendar, complete follow-up and a common-ID/mature-cohort comparison. Treat late cohorts as censored, not failed returns.
- **Limitations:** No retention rates or cohort curves exist. First observed O/E/G dates are observation conventions, not installs. The first-day cohort is left-truncated; full calendar coverage does not guarantee complete return capture. The 11 after-window IDs are classified using UTC and are calendar-sensitive.
- **Source:** [SQL 10](../sql/phase2/10_timestamp_quality.sql) / [CSV 10](../data/processed/phase2/10_timestamp_quality.csv); [SQL 12](../sql/phase2/12_cohort_eligibility.sql) / [CSV 12 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [SQL 15](../sql/phase2/15_daily_product_metrics.sql) / [CSV 15](../data/processed/phase2/15_daily_product_metrics.csv); [Metric definitions](../notes/phase2_metric_definitions.md); [Data quality report](../notes/phase2_data_quality_report.md); [Activity definitions](../notes/phase2_activity_definitions.md)

### F38. Anchor eligibility and calendar coverage differ

- **Finding:** C covers all observed IDs on the reported calendar, while A changes the eligible population and B mostly lies before the observation window.
- **Quantitative Evidence:**

| Anchor | Eligible | Missing | Before | Within | After | Cohort dates | Reported before | Reported on | UTC before | UTC on |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 4319 | 10856 | 0 | 4319 | 0 | 109 | 12 | 4319 | 13 | 4319 |
| B | 15175 | 0 | 9086 | 6078 | 11 | 861 | 1557 | 3856 | 3 | 4992 |
| C | 15175 | 0 | 0 | 15175 | 0 | 114 | 0 | 15175 | 0 | 15175 |

- **Interpretation:** Eligible includes any nonmissing anchor; before/within/after partition eligible IDs. A/C reported dates are not UTC. For B, reported-before/on fields are mixed basis; the UTC fields are a separate same-calendar sensitivity. C's UTC sensitivity uses earliest UTC event date, without converting the unknown reported timezone.
- **Analytical or Business Implication:** C is the preliminary baseline for observed-activity cohorts; use A as a restricted first_open sensitivity and B as a UTC diagnostic. All 114 C cohort sizes equal SQL15 New Observed Users; this does not establish acquisition or installation dates.
- **Limitations:** Unknown source selection and pseudonymous identity remain. C has 449 first-day IDs with left-truncated history, and later first-observed dates can also hide earlier activity. No anchor is a confirmed install.
- **Source:** [SQL22](../sql/phase2/22_cohort_anchor_validation.sql) / [CSV22](../data/processed/phase2/22_cohort_anchor_validation.csv); [Cohort methodology](../notes/phase2_cohort_methodology.md); SQL/CSV12 and SQL/CSV15 for compatible reconciliations.

### F39. Pairwise agreement depends on the calendar basis

- **Finding:** Most A/C dates agree, while B/C often differ by months; A/B agreement is sensitive to mixed versus UTC calendars.
- **Quantitative Evidence:**

| Pair | Basis | Common IDs | Equal | Left earlier | Left later | Exact median abs days | Approx P90/P95/P99 abs days | Signed range days |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-B | UTC sensitivity | 4319 | 4306 | 1 | 12 | 0.0 | 0 / 0 / 0 | -1..796 |
| A-B | mixed: A reported minus B UTC | 4319 | 2974 | 1333 | 12 | 0.0 | 1 / 1 / 1 | -1..796 |
| A-C | reported | 4319 | 4307 | 0 | 12 | 0.0 | 0 / 0 / 0 | 0..96 |
| B-C | UTC sensitivity: C earliest UTC event date | 15175 | 4989 | 10183 | 3 | 88.0 | 628 / 737 / 809 | -17724..1 |
| B-C | mixed: B UTC minus C reported | 15175 | 3458 | 10160 | 1557 | 88.0 | 628 / 737 / 809 | -17724..1 |

- **Interpretation:** Signed differences are left minus right in days; negative means left earlier. Twelve IDs have A 17–96 days later than C. All absolute medians are zero except B–C (88 days). B–C approximate P75/P90/P95/P99 absolute differences are 366/628/737/809 days on both bases. Full signed histograms and 101 approximate percentile points are retained in CSV22.
- **Analytical or Business Implication:** Keep populations and calendars matched before comparing future retention. UTC sensitivity reduces calendar offsets but does not validate anchors or full UTC-day follow-up.
- **Limitations:** These are common-eligible, not common-mature, comparisons. Mixed-calendar date differences are not evidence of timestamp errors; exact median is separately recomputed from aggregate histograms.
- **Source:** [SQL22](../sql/phase2/22_cohort_anchor_validation.sql) / [CSV22](../data/processed/phase2/22_cohort_anchor_validation.csv); [Cohort methodology](../notes/phase2_cohort_methodology.md); both A/B distributions also reconcile to CSV12.

### F40. Absolute first-touch inversions persist despite stable per-ID values

- **Finding:** One consistent first-touch value per ID does not imply a valid temporal anchor.
- **Quantitative Evidence:** All 15,175 IDs have exactly one distinct valid recorded first-touch; 34,128 absolute first-touch-after-event rows affect 3,975 IDs. Only 14 rows have first-touch UTC date later than event UTC date, versus 140,684 rows for UTC first-touch date later than reported event_date (mixed basis). B has a recorded date as early as 1970-02-08 and B/C absolute gaps reach 17,724 days. A has 4,322 first_open emissions across 4,319 IDs, 3 repeated-emission IDs, 0 earliest-timestamp ties and 0 ambiguous tie-date IDs. There are 3,598 IDs with absolute activity before first_open, versus 12 on earlier reported dates and 13 on earlier UTC dates.
- **Interpretation:** Same-day ordering and calendar-day comparisons answer different questions. Syntactic timestamp validity and within-ID consistency do not establish an installation time; extreme historical dates remain unresolved.
- **Analytical or Business Implication:** Retain first-touch anomaly diagnostics; do not silently remove or reinterpret earlier activity. A uses a deterministic minimum-reported-date tie fallback, explicitly tested on synthetic cases.
- **Limitations:** The source is obfuscated; the cause of each inversion/extreme value is unknown. Ordinary UTC/reported offsets alone are not timestamp-error evidence.
- **Source:** [SQL22](../sql/phase2/22_cohort_anchor_validation.sql) / [CSV22](../data/processed/phase2/22_cohort_anchor_validation.csv); [Cohort methodology](../notes/phase2_cohort_methodology.md); 34,128 events and compatible absolute first_open ordering reconcile to CSV10/12.

### F41. Calendar maturity varies substantially by anchor

- **Finding:** The available eligible follow-up denominator depends on anchor and horizon.
- **Quantitative Evidence:**

| Anchor | N | Calendar-mature IDs | Mature cohort dates |
| --- | --- | --- | --- |
| A | 1 | 4251 | 108 |
| A | 7 | 3998 | 102 |
| A | 30 | 2963 | 79 |
| B | 1 | 6003 | 113 |
| B | 7 | 5715 | 107 |
| B | 30 | 4426 | 84 |
| C | 1 | 15079 | 113 |
| C | 7 | 14494 | 107 |
| C | 30 | 11782 | 84 |

- **Interpretation:** Anchor must be within 2018-06-12–2018-10-03 and anchor+N no later than October3. Last mature anchor dates are October2 / September26 / September3 for D1/D7/D30. All ID and actual cohort-date counts satisfy D30 <= D7 <= D1. B counts are **provisional calendar estimates** because UTC anchor and reported observation boundaries differ.
- **Analytical or Business Implication:** Late cohorts are right-censored, not failed returns. Use horizon-specific mature denominators only after finalizing calendar and return-set contracts.
- **Limitations:** Calendar maturity does not establish complete behavioral capture; no return-day numerators or retention rates were calculated.
- **Source:** [SQL22](../sql/phase2/22_cohort_anchor_validation.sql) / [CSV22](../data/processed/phase2/22_cohort_anchor_validation.csv); [Cohort methodology](../notes/phase2_cohort_methodology.md).

### F42. Cohort sizes have different distributions across anchors

- **Finding:** Anchor choice changes the number and size of nonempty cohort dates.
- **Quantitative Evidence:**

| Anchor | Dates | Min | Approx P50 | Mean | Approx P90 | Approx P95 | Approx P99 | Max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 109 | 1 | 38 | 39.623853 | 56 | 64 | 68 | 71 |
| B | 861 | 1 | 11 | 17.624855 | 44 | 57 | 78 | 97 |
| C | 114 | 50 | 101 | 133.114035 | 174 | 375 | 545 | 949 |

- **Interpretation:** Each distribution weights distinct nonempty dates equally. B includes before/after-window dates; this is not an in-window-only comparison. C's largest cohort is 949 IDs on 2018-06-18. CSV22 retains 1,084 aggregate anchor-date rows.
- **Analytical or Business Implication:** Report cohort sizes and eligibility alongside future retention to avoid treating populations defined by different anchors as interchangeable.
- **Limitations:** Quantiles are approximate; uneven sizes do not establish acquisition changes or sample representativeness.
- **Source:** [SQL22](../sql/phase2/22_cohort_anchor_validation.sql) / [CSV22](../data/processed/phase2/22_cohort_anchor_validation.csv); [Cohort methodology](../notes/phase2_cohort_methodology.md).

### F43. D0 qualifying activity is incomplete within shared observed cohorts

- **Finding:** Common O-based membership does not imply Engagement or Gameplay activity on the first observed date.
- **Quantitative Evidence:** Across 114 daily cohorts and 15,175 IDs, D0 Observed = 15,175, D0 Engagement = 11,374 and D0 Gameplay = 11,220. Thus 3,801 IDs have no qualifying E activity on D0, and 3,955 have no qualifying G activity on D0. All114 cohorts have E/G D0 counts below cohort_size; every row satisfies D0 O = cohort_size and 0 <= G <= E <= O.
- **Interpretation:** Every ID enters exactly one cohort on its earliest reported date across all events. The O/E/G definitions describe activity among the same members; they do not create different acquisition cohorts or move membership when gameplay appears later.
- **Analytical or Business Implication:** Preserve cohort_size as the common membership denominator in future horizon-specific mature analyses. Do not substitute D0 E/G counts as acquisition denominators or require 100% E/G on D0.
- **Limitations:** No absence on D0 is interpreted as failed retention, lack of later engagement or an installation outcome. Event semantics, source selection, left truncation, pseudonymous identity and unknown reported timezone remain; substantive retention interpretation is Requires Validation.
- **Source:** [SQL23](../sql/phase2/23_cohort_construction.sql) / [CSV23](../data/processed/phase2/23_cohort_construction.csv); [Step2 methodology](../notes/phase2_cohort_methodology.md#step-2--cohort-construction-2026-12-08).

Cohort construction reconciles existing evidence:114 consecutive unique dates, total size15,175, size min/max50/949, mean133.114035 and exact median101; every date matches CSV15 New Observed Users and CSV22 C. Full-period cohort-grouped O/E/G user-days =59,037/50,173/49,880, matching CSV16 and CSV20 event-date DAU, not session-start metrics. Mature IDs for D1/D7/D30 =15,079/14,494/11,782 across113/107/84 actual cohort dates. Negative ages, multiple anchors, invalid D0 memberships and duplicate ID-days are all zero. These are compatible reconciliations, not new acquisition findings. CSV23 has114 rows ×17 columns and exports no IDs or assignments. The [methodology](../notes/phase2_cohort_methodology.md#step-2--cohort-construction-2026-12-08) retains expected/actual validation and the complete future Power BI grain/type/additivity/filter contract.

### F44. Exact-day return counts depend on the activity definition

- **Finding:** On identical common O-based members and mature cohorts, stricter activity definitions count fewer recorded exact-day returns.
- **Quantitative Evidence — horizon-specific mature cohorts:**

| Definition | Day | Mature cohorts | Retained / eligible IDs | Weighted % | Mean cohort % | Weighted minus mean, pp |
| --- | --- | --- | --- | --- | --- | --- |
| Observed | 1 | 113 | 2382 / 15079 | 15.796804 | 13.966055 | 1.830749 |
| Observed | 7 | 107 | 1072 / 14494 | 7.396164 | 5.086440 | 2.309724 |
| Observed | 30 | 84 | 340 / 11782 | 2.885758 | 2.362144 | 0.523614 |
| Engagement | 1 | 113 | 1850 / 15079 | 12.268718 | 11.318370 | 0.950348 |
| Engagement | 7 | 107 | 868 / 14494 | 5.988685 | 4.343327 | 1.645358 |
| Engagement | 30 | 84 | 303 / 11782 | 2.571720 | 1.953696 | 0.618024 |
| Gameplay | 1 | 113 | 1835 / 15079 | 12.169242 | 11.188015 | 0.981227 |
| Gameplay | 7 | 107 | 866 / 14494 | 5.974886 | 4.329683 | 1.645204 |
| Gameplay | 30 | 84 | 303 / 11782 | 2.571720 | 1.953696 | 0.618024 |

- **Interpretation:** Numerators count qualifying events exactly on anchor+N, with one count per ID-day. E/G D0 activity is not a denominator condition. O includes technical/background events; E/G retain their existing allowlists. These are not rolling or cumulative returns, and cross-horizon monotonicity is not required.
- **Analytical or Business Implication:** Report the return definition, numerator, common membership denominator and maturity population together. Broader O counts cannot be equated to gameplay return.
- **Limitations:** Unknown source selection and event/identity/calendar semantics remain; rates describe recorded sample returns, not installation retention, permanent departure or causal effects. No Retention Matrix visualization is built.
- **Source:** [SQL24](../sql/phase2/24_cohort_retention.sql), [cohort CSV24 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence), [local summary CSV24](../data/processed/phase2/24_cohort_retention_summary.csv); [Step3 methodology](../notes/phase2_cohort_methodology.md#step-3--classic-exact-day-d1d7d30-retention-2026-12-08).

### F45. A common mature population changes D1 and D7 summaries

- **Finding:** Holding cohort membership constant across horizons changes summary values compared with using all mature cohorts separately.
- **Quantitative Evidence — common D30-mature cohorts:**

| Definition | Day | Mature cohorts | Retained / eligible IDs | Weighted % | Mean cohort % | Weighted minus mean, pp |
| --- | --- | --- | --- | --- | --- | --- |
| Observed | 1 | 84 | 2024 / 11782 | 17.178747 | 15.057180 | 2.121567 |
| Observed | 7 | 84 | 955 / 11782 | 8.105585 | 5.381265 | 2.724320 |
| Observed | 30 | 84 | 340 / 11782 | 2.885758 | 2.362144 | 0.523614 |
| Engagement | 1 | 84 | 1546 / 11782 | 13.121711 | 12.101186 | 1.020525 |
| Engagement | 7 | 84 | 760 / 11782 | 6.450518 | 4.530137 | 1.920380 |
| Engagement | 30 | 84 | 303 / 11782 | 2.571720 | 1.953696 | 0.618024 |
| Gameplay | 1 | 84 | 1536 / 11782 | 13.036836 | 11.982233 | 1.054603 |
| Gameplay | 7 | 84 | 758 / 11782 | 6.433543 | 4.512756 | 1.920786 |
| Gameplay | 30 | 84 | 303 / 11782 | 2.571720 | 1.953696 | 0.618024 |

- **Interpretation:** All nine cells share the84 cohorts through2018-09-03 and11,782 IDs. Versus horizon-specific cohorts, weighted D1 O/E/G differs by+1.381944/+0.852993/+0.867594 pp; D7 by+0.709421/+0.461833/+0.458657 pp. D30 is identical. This is sensitivity to the selected cohort population, not improvement over time.
- **Analytical or Business Implication:** Use the common scenario when describing horizon differences on the same membership; retain the horizon-specific scenario to show all eligible evidence. Never combine overlapping scenarios as separate populations.
- **Limitations:** Fixed membership does not establish representative return capture, continuous survival or causal effects. Later cohorts are deliberately excluded even where short-horizon follow-up exists.
- **Source:** [SQL24](../sql/phase2/24_cohort_retention.sql), [cohort CSV24 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence), [local summary CSV24](../data/processed/phase2/24_cohort_retention_summary.csv); [Step3 methodology](../notes/phase2_cohort_methodology.md#step-3--classic-exact-day-d1d7d30-retention-2026-12-08).

### F46. Cohort weighting and activity scope change reported percentages

- **Finding:** ID-weighted retention and equally weighted mean cohort retention differ for this sample.
- **Quantitative Evidence:** Across all18 summaries, weighted values exceed mean-cohort values by0.523614–2.724320 pp, as shown above. Weighted-rate gaps between activity definitions are:

| Scenario | Day | O minus E, pp | O minus G, pp | E minus G, pp |
| --- | --- | --- | --- | --- |
| horizon_specific | 1 | 3.528085 | 3.627562 | 0.099476 |
| horizon_specific | 7 | 1.407479 | 1.421278 | 0.013799 |
| horizon_specific | 30 | 0.314038 | 0.314038 | 0.000000 |
| common_d30 | 1 | 4.057036 | 4.141911 | 0.084875 |
| common_d30 | 7 | 1.655067 | 1.672042 | 0.016975 |
| common_d30 | 30 | 0.314038 | 0.314038 | 0.000000 |

- **Interpretation:** Weighted=SUM(returning IDs)/SUM(eligible IDs), while the mean gives each eligible daily cohort equal weight. O/E/G gaps compare nested activity sets within identical denominators; they are definition differences, not effects or distinct lost audiences. Equal E/G D30 totals imply equal nested recorded return sets in that horizon, not general equivalence of definitions.
- **Analytical or Business Implication:** Recompute weighted ratios from matching components under the chosen cohort/horizon/definition/scenario filter. Label the unweighted statistic explicitly; do not average summary rates or add overlapping audiences.
- **Limitations:** These are descriptive point estimates from an obfuscated sample with unknown selection; no population uncertainty, installation or causal interpretation is established. Requires Validation remains.
- **Source:** [SQL24](../sql/phase2/24_cohort_retention.sql), [cohort CSV24 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence), [local summary CSV24](../data/processed/phase2/24_cohort_retention_summary.csv); [Step3 methodology](../notes/phase2_cohort_methodology.md#step-3--classic-exact-day-d1d7d30-retention-2026-12-08).

Step3 produces1,026 unique cohort×horizon×definition rows and18 locally derived summary rows. There are912 mature cells (70 zero-return cells) and114 immature cells with NULL numerator/rate. All cohort sizes match CSV23; maturity reconciles to CSV22/23. The [methodology](../notes/phase2_cohort_methodology.md#step-3--classic-exact-day-d1d7d30-retention-2026-12-08) retains full expected/actual validation,14 synthetic assertions, type/key/NULL/filter/additivity contracts and reproducible local summary code. No user identifiers or individual assignments are exported.

### F47. Daily exact-day curves have local increases

- **Finding:** On a fixed common D30-mature population, exact-day recorded-return curves are not monotone.
- **Quantitative Evidence:** The common84 cohorts/11,782 IDs produce the full weighted curve below. D0 is Day-zero Activity Coverage, not return after entry.

| Day | Mature cohorts | Eligible IDs | O weighted % | E weighted % | G weighted % |
| --- | --- | --- | --- | --- | --- |
| 0 | 84 | 11782 | 100.000000 | 72.704125 | 71.804447 |
| 1 | 84 | 11782 | 17.178747 | 13.121711 | 13.036836 |
| 2 | 84 | 11782 | 10.583942 | 9.149550 | 9.098625 |
| 3 | 84 | 11782 | 9.191988 | 7.893397 | 7.842472 |
| 4 | 84 | 11782 | 7.740621 | 6.654218 | 6.611781 |
| 5 | 84 | 11782 | 7.723646 | 6.543880 | 6.509930 |
| 6 | 84 | 11782 | 7.664234 | 6.009167 | 6.000679 |
| 7 | 84 | 11782 | 8.105585 | 6.450518 | 6.433543 |
| 8 | 84 | 11782 | 6.611781 | 5.347140 | 5.338652 |
| 9 | 84 | 11782 | 4.897301 | 4.133424 | 4.107961 |
| 10 | 84 | 11782 | 6.034629 | 4.710575 | 4.668138 |
| 11 | 84 | 11782 | 4.914276 | 4.099474 | 4.090986 |
| 12 | 84 | 11782 | 6.442030 | 4.795451 | 4.769988 |
| 13 | 84 | 11782 | 6.840944 | 5.050076 | 5.041589 |
| 14 | 84 | 11782 | 5.347140 | 4.447462 | 4.430487 |
| 15 | 84 | 11782 | 4.617213 | 3.836361 | 3.827873 |
| 16 | 84 | 11782 | 5.033101 | 4.209812 | 4.184349 |
| 17 | 84 | 11782 | 4.252249 | 3.615685 | 3.615685 |
| 18 | 84 | 11782 | 4.812426 | 3.844848 | 3.844848 |
| 19 | 84 | 11782 | 4.150399 | 3.479885 | 3.471397 |
| 20 | 84 | 11782 | 3.598710 | 3.242234 | 3.233746 |
| 21 | 84 | 11782 | 3.547785 | 3.182821 | 3.157359 |
| 22 | 84 | 11782 | 3.649635 | 3.369547 | 3.335597 |
| 23 | 84 | 11782 | 3.411984 | 3.063996 | 3.047021 |
| 24 | 84 | 11782 | 3.428959 | 3.191309 | 3.174334 |
| 25 | 84 | 11782 | 3.471397 | 3.140384 | 3.106434 |
| 26 | 84 | 11782 | 3.259209 | 2.919708 | 2.902733 |
| 27 | 84 | 11782 | 3.208284 | 2.894245 | 2.877270 |
| 28 | 84 | 11782 | 3.547785 | 3.208284 | 3.199796 |
| 29 | 84 | 11782 | 3.191309 | 2.834833 | 2.817858 |
| 30 | 84 | 11782 | 2.885758 | 2.571720 | 2.571720 |

Adjacent-day changes, with D0→D1 separated from return-day transitions:

| Definition | D0→D1 pp | Largest D1–D30 drops, pp | Local increases /29 steps | Largest rise, pp |
| --- | --- | --- | --- | --- |
| Observed | -82.821253 | D1→D2: -6.594806; D8→D9: -1.714480; D7→D8: -1.493804 | 10 | D11→D12: 1.527754 |
| Engagement | -59.582414 | D1→D2: -3.972161; D2→D3: -1.256153; D3→D4: -1.239178 | 9 | D11→D12: 0.695977 |
| Gameplay | -58.767612 | D1→D2: -3.938211; D2→D3: -1.256153; D3→D4: -1.230691 | 9 | D11→D12: 0.679002 |

- **Interpretation:** D11→D12 is the largest local increase for all definitions: O+180 recorded returning IDs, E+82, G+80. Missing an earlier day does not bar a later exact-day return. D0→D1 contrasts entry-day coverage with next-day activity; E/G D0 is not normalized to100%.
- **Analytical or Business Implication:** Preserve local rises and exact-day semantics in curves; common population is the primary basis for age dynamics. Do not force a survival-style monotone curve.
- **Limitations:** Peaks do not establish interventions, weekly mechanisms or causal effects. Unknown source selection and event/identity/calendar semantics remain; absence of a recorded event does not establish actual inactivity/permanent departure. Requires Validation remains.
- **Source:** [SQL25](../sql/phase2/25_retention_matrix.sql), [matrix CSV25 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence), [local curve summary CSV25](../data/processed/phase2/25_retention_curve_summary.csv); [Step4 methodology](../notes/phase2_cohort_methodology.md#step-4--daily-retention-matrix-d0d30-2026-12-08).

### F48. D0 coverage and daily curves expose definition and weighting differences

- **Finding:** The broader age scope reveals E/G D0 coverage differences and mean-versus-weighted contrasts absent from the earlier three-horizon summaries.
- **Quantitative Evidence:** Selected horizon-specific cells retain explicit numerators and denominators:

| Day | Mature cohorts | Eligible IDs | O numerator / % | E numerator / % | G numerator / % |
| --- | --- | --- | --- | --- | --- |
| 0 | 114 | 15175 | 15175 / 100.000000 | 11374 / 74.952224 | 11220 / 73.937397 |
| 1 | 113 | 15079 | 2382 / 15.796804 | 1850 / 12.268718 | 1835 / 12.169242 |
| 7 | 107 | 14494 | 1072 / 7.396164 | 868 / 5.988685 | 866 / 5.974886 |
| 14 | 100 | 13791 | 711 / 5.155536 | 595 / 4.314408 | 593 / 4.299906 |
| 21 | 93 | 13048 | 462 / 3.540773 | 411 / 3.149908 | 408 / 3.126916 |
| 30 | 84 | 11782 | 340 / 2.885758 | 303 / 2.571720 | 303 / 2.571720 |

Common84-cohort O/E/G D0 coverage is100%/72.704125%/71.804447%, versus horizon-specific100%/74.952224%/73.937397%. Common O−E gap declines from27.295875 pp atD0 to4.057036 atD1 and0.314038 atD30; minimum0.237651 atD24. Common O−G minimum is0.254626 atD24. E−G return-day gap is at most0.084875 pp (D1).

- **Interpretation:** Common-minus-horizon-specific D1 differences reach+1.381944/+0.852993/+0.867594 pp O/E/G; D0 E/G differences are−2.248099/−2.132950 pp. This is population composition sensitivity. Common E/G D0 weighted-minus-mean differences are−4.315657/−4.002913 pp, whereas O D0 is100% under either weighting. F46 applied only toD1/D7/D30 and is preserved; D0 is a different scope.
- **Analytical or Business Implication:** Label D0 as coverage, keep one common O-based denominator and show changing maturity populations. Publish weighted/equal-cohort means as distinct estimands; never normalize E/G D0 to100%.
- **Limitations:** Definition/population/weighting gaps are descriptive, not effects or an explanation of product behavior. Unknown selection and left truncation remain.
- **Source:** [SQL25](../sql/phase2/25_retention_matrix.sql), [matrix CSV25 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence), [local curve summary CSV25](../data/processed/phase2/25_retention_curve_summary.csv); [Step4 methodology](../notes/phase2_cohort_methodology.md#step-4--daily-retention-matrix-d0d30-2026-12-08).

### F49. Mature zero-return cells are present and must remain distinct from unavailable cells

- **Finding:** Zero recorded exact-day returns occur across many mature cohort-day cells; they are not missing follow-up.
- **Quantitative Evidence:**

| Definition | Mature zero cells / mature cells | Share % | Cohorts with ≥1 zero | Common84 zero cells /2604 |
| --- | --- | --- | --- | --- |
| Observed | 246 /3069 | 8.015640 | 63 | 205 |
| Engagement | 324 /3069 | 10.557185 | 72 | 275 |
| Gameplay | 326 /3069 | 10.622353 | 73 | 277 |

All896 maturezero cells are retained, separately from1,395 immatureNULL cells. AtD27 zero shares are highest:17/87 O cells (19.540230%),22/87 E/G (25.287356%). The2018-08-26 cohort has15 O and17 E/G zero cells over its31 mature ages.

- **Interpretation:** These counts refer to cohort×age×definition cells, not distinct users or permanent departure. Age-specific denominators are114−age mature cohorts; the full per-age distribution is retained in methodology.
- **Analytical or Business Implication:** Include maturezeros in means and color scales; preserve immature BLANK as unavailable. Never drop zero rows to improve a curve or replace immature values withzero.
- **Limitations:** No qualifying recorded activity is not proof of no actual activity under unknown sample selection; overlapping definitions/cells are not independent populations.
- **Source:** [SQL25](../sql/phase2/25_retention_matrix.sql), [matrix CSV25 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence), [local curve summary CSV25](../data/processed/phase2/25_retention_curve_summary.csv); [Step4 methodology](../notes/phase2_cohort_methodology.md#step-4--daily-retention-matrix-d0d30-2026-12-08).

### F50. Early and late cohorts differ on matched mature horizons

- **Finding:** Descriptive calendar groups within the common mature population have different recorded-return rates.
- **Quantitative Evidence:** Early2018-06-12–2018-07-23:42 cohorts,8,125 IDs, sizes64–949. Late2018-07-24–2018-09-03:42 cohorts,3,657 IDs, sizes50–164. Both groups are fully D30-mature, with fixed membership acrossD1/D7/D30.

| Group/dates | Definition | N | Cohorts | Retained / eligible | Weighted % | Mean cohort % |
| --- | --- | --- | --- | --- | --- | --- |
| early 2018-06-12..2018-07-23 | Observed | 1 | 42 | 1511 / 8125 | 18.596923 | 15.861125 |
| early 2018-06-12..2018-07-23 | Engagement | 1 | 42 | 1140 / 8125 | 14.030769 | 12.811596 |
| early 2018-06-12..2018-07-23 | Gameplay | 1 | 42 | 1137 / 8125 | 13.993846 | 12.766410 |
| early 2018-06-12..2018-07-23 | Observed | 7 | 42 | 801 / 8125 | 9.858462 | 6.439086 |
| early 2018-06-12..2018-07-23 | Engagement | 7 | 42 | 626 / 8125 | 7.704615 | 5.321176 |
| early 2018-06-12..2018-07-23 | Gameplay | 7 | 42 | 625 / 8125 | 7.692308 | 5.309090 |
| early 2018-06-12..2018-07-23 | Observed | 30 | 42 | 281 / 8125 | 3.458462 | 3.008407 |
| early 2018-06-12..2018-07-23 | Engagement | 30 | 42 | 260 / 8125 | 3.200000 | 2.693550 |
| early 2018-06-12..2018-07-23 | Gameplay | 30 | 42 | 260 / 8125 | 3.200000 | 2.693550 |
| late 2018-07-24..2018-09-03 | Observed | 1 | 42 | 513 / 3657 | 14.027892 | 14.253235 |
| late 2018-07-24..2018-09-03 | Engagement | 1 | 42 | 406 / 3657 | 11.101996 | 11.390776 |
| late 2018-07-24..2018-09-03 | Gameplay | 1 | 42 | 399 / 3657 | 10.910582 | 11.198056 |
| late 2018-07-24..2018-09-03 | Observed | 7 | 42 | 154 / 3657 | 4.211102 | 4.323443 |
| late 2018-07-24..2018-09-03 | Engagement | 7 | 42 | 134 / 3657 | 3.664206 | 3.739099 |
| late 2018-07-24..2018-09-03 | Gameplay | 7 | 42 | 133 / 3657 | 3.636861 | 3.716423 |
| late 2018-07-24..2018-09-03 | Observed | 30 | 42 | 59 / 3657 | 1.613344 | 1.715881 |
| late 2018-07-24..2018-09-03 | Engagement | 30 | 42 | 43 / 3657 | 1.175827 | 1.213842 |
| late 2018-07-24..2018-09-03 | Gameplay | 30 | 42 | 43 / 3657 | 1.175827 | 1.213842 |

- **Interpretation:** Early-minus-late weighted O gaps D1/D7/D30 are4.569031/5.647360/1.845117 pp; E2.928773/4.040410/2.024173; G3.083264/4.055447/2.024173. Equal date counts do not equal audience sizes or matched users.
- **Analytical or Business Implication:** Compare identical horizons and publish dates, numerator/denominator and cohort-size distribution. Keep calendar-group results separate from age-curve dynamics.
- **Limitations:** This is a fixed descriptive split, not random assignment or causal comparison. The first early cohort is left-truncated; selection, differing size distributions and calendar/event composition confound interpretation. No claim of true product deterioration/improvement is made.
- **Source:** [SQL25](../sql/phase2/25_retention_matrix.sql), [matrix CSV25 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence), [local curve summary CSV25](../data/processed/phase2/25_retention_curve_summary.csv); [Step4 methodology](../notes/phase2_cohort_methodology.md#step-4--daily-retention-matrix-d0d30-2026-12-08).

### F51. Cohort size associations differ between Pearson and rank correlation

- **Finding:** Positive Pearson size/rate associations do not establish a general monotone larger-cohort/better-return relationship.
- **Quantitative Evidence:** Common84 cohorts/11,782 IDs, equal weight per cohort; size correlated with rate, not returning count:

| Definition | Day | Cohorts / IDs | Pearson size vs rate | Spearman size vs rate |
| --- | --- | --- | --- | --- |
| Observed | 1 | 84 /11782 | 0.360574 | 0.067509 |
| Engagement | 1 | 84 /11782 | 0.194378 | 0.036984 |
| Gameplay | 1 | 84 /11782 | 0.199856 | 0.047917 |
| Observed | 7 | 84 /11782 | 0.550880 | -0.036610 |
| Engagement | 7 | 84 /11782 | 0.451483 | -0.029156 |
| Gameplay | 7 | 84 /11782 | 0.451699 | -0.035243 |
| Observed | 30 | 84 /11782 | 0.260745 | 0.182431 |
| Engagement | 30 | 84 /11782 | 0.358059 | 0.269596 |
| Gameplay | 30 | 84 /11782 | 0.358059 | 0.269596 |

- **Interpretation:** AtD7 Pearson is0.550880 O/0.451483 E/0.451699 G, while Spearman is−0.036610/−0.029156/−0.035243. AtD30 rank correlations are0.182431 O and0.269596 E/G. Tied ranks use averages; Pearson was independently checked with statistics.correlation.
- **Analytical or Business Implication:** Retain both descriptive statistics and size denominators; do not infer causal benefits from larger cohorts or use the association as an acquisition decision rule.
- **Limitations:** Selected/obfuscated cohorts, unequal rate precision, calendar composition, possible outlier influence and left truncation constrain associations. No population p-values, predictive or individual-level interpretation is established. Requires Validation remains; Step5 sensitivity analysis has not started.
- **Source:** [SQL25](../sql/phase2/25_retention_matrix.sql), [matrix CSV25 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence), [local curve summary CSV25](../data/processed/phase2/25_retention_curve_summary.csv); [Step4 methodology](../notes/phase2_cohort_methodology.md#step-4--daily-retention-matrix-d0d30-2026-12-08).

### F52. Native anchor differences change after matching eligible IDs

- **Finding:** Native rate differences combine anchor-date rules with eligible-population composition; common-ID comparisons can shrink or reverse them.
- **Quantitative Evidence — native mature populations:** Each O/E/G cell is numerator/rate, with denominator shown separately. Reported includesA/C only; B has no validated reported-timezone conversion. PrimaryUTC usesJune13–October2, not SQL22's provisional reported-label boundaries.

| Basis | Anchor | N | Mature cohort dates | Eligible IDs | O retained / rate | E retained / rate | G retained / rate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| reported | A | 1 | 108 | 4251 | 915 / 21.524347% | 756 / 17.784051% | 746 / 17.548812% |
| reported | A | 7 | 102 | 3998 | 223 / 5.577789% | 194 / 4.852426% | 192 / 4.802401% |
| reported | A | 30 | 79 | 2963 | 62 / 2.092474% | 45 / 1.518731% | 45 / 1.518731% |
| reported | C | 1 | 113 | 15079 | 2382 / 15.796804% | 1850 / 12.268718% | 1835 / 12.169242% |
| reported | C | 7 | 107 | 14494 | 1072 / 7.396164% | 868 / 5.988685% | 866 / 5.974886% |
| reported | C | 30 | 84 | 11782 | 340 / 2.885758% | 303 / 2.571720% | 303 / 2.571720% |
| UTC | A | 1 | 110 | 4159 | 973 / 23.395047% | 804 / 19.331570% | 799 / 19.211349% |
| UTC | A | 7 | 104 | 3921 | 233 / 5.942362% | 201 / 5.126243% | 199 / 5.075236% |
| UTC | A | 30 | 81 | 2890 | 61 / 2.110727% | 49 / 1.695502% | 49 / 1.695502% |
| UTC | B | 1 | 111 | 5888 | 1265 / 21.484375% | 1034 / 17.561141% | 1028 / 17.459239% |
| UTC | B | 7 | 105 | 5608 | 368 / 6.562054% | 303 / 5.402996% | 299 / 5.331669% |
| UTC | B | 30 | 82 | 4312 | 95 / 2.203154% | 78 / 1.808905% | 78 / 1.808905% |
| UTC | C | 1 | 111 | 14615 | 2418 / 16.544646% | 1891 / 12.938762% | 1881 / 12.870339% |
| UTC | C | 7 | 105 | 14040 | 938 / 6.680912% | 751 / 5.349003% | 749 / 5.334758% |
| UTC | C | 30 | 82 | 11324 | 338 / 2.984811% | 306 / 2.702225% | 305 / 2.693395% |

Pairwise intersections and excluded IDs:

| Basis / pair | N | Common IDs | O retained L/R | E retained L/R | G retained L/R | O native gap pp | O common gap pp | Excluded native L/R |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| reported A-C | 1 | 4251 | 915 / 913 | 756 / 754 | 746 / 744 | 5.727544 | 0.047048 | 0 / 10828 |
| reported A-C | 7 | 3998 | 223 / 224 | 194 / 195 | 192 / 193 | -1.818375 | -0.025013 | 0 / 10496 |
| reported A-C | 30 | 2963 | 62 / 64 | 45 / 47 | 45 / 47 | -0.793284 | -0.067499 | 0 / 8819 |
| UTC A-C | 1 | 4159 | 973 / 971 | 804 / 802 | 799 / 797 | 6.850401 | 0.048088 | 0 / 10456 |
| UTC A-C | 7 | 3921 | 233 / 234 | 201 / 201 | 199 / 199 | -0.738550 | -0.025504 | 0 / 10119 |
| UTC A-C | 30 | 2890 | 61 / 64 | 49 / 52 | 49 / 52 | -0.874084 | -0.103806 | 0 / 8434 |
| UTC A-B | 1 | 4147 | 968 / 967 | 799 / 798 | 794 / 793 | 1.910672 | 0.024114 | 12 / 1741 |
| UTC A-B | 7 | 3909 | 229 / 229 | 197 / 197 | 195 / 195 | -0.619693 | 0.000000 | 12 / 1699 |
| UTC A-B | 30 | 2882 | 61 / 61 | 49 / 49 | 49 / 49 | -0.092427 | 0.000000 | 8 / 1430 |
| UTC B-C | 1 | 5873 | 1265 / 1323 | 1034 / 1075 | 1028 / 1068 | 4.939729 | -0.987570 | 15 / 8742 |
| UTC B-C | 7 | 5521 | 361 / 321 | 299 / 272 | 295 / 270 | -0.118857 | 0.724506 | 87 / 8519 |
| UTC B-C | 30 | 3929 | 78 / 73 | 64 / 61 | 64 / 61 | -0.781657 | 0.127259 | 383 / 7395 |

- **Interpretation:** Reported A−C O D1 gap+5.727544 pp becomes+0.047048 on4,251 common IDs. D7−1.818375 becomes−0.025013; D30−0.793284 becomes−0.067499. UTC B−C D1 changes+4.939729 native to−0.987570 common; D7−0.118857 to+0.724506. The local comparisonCSV retains all O/E/G signed/absolute/relative gaps and numerators/denominators.
- **Analytical or Business Implication:** Report the native and correctly labelled pairwise common populations together. Ordered accounting NL−NR=(NL−CL)+(CL−CR)+(CR−NR) yields reported A−C D1 O+5.727544=0+0.047048+5.680496 pp, andUTC B−C D1 O+4.939729=−0.054872−0.987570+5.982172. Components are arithmetic, not causal effects.
- **Limitations:** Intersections are horizon-specific and not interchangeable with three-way populations. Formal eligibility and sample observation do not establish true install or population-retention semantics. Requires Validation remains.
- **Source:** [SQL26](../sql/phase2/26_retention_sensitivity.sql), [sensitivity CSV26](../data/processed/phase2/26_retention_sensitivity.csv), [local comparisonCSV](../data/processed/phase2/26_retention_sensitivity_comparison.csv); [Step5 methodology](../notes/phase2_cohort_methodology.md#step-5--retention-sensitivity-cohort-anchors-2026-12-08).

### F53. Three-way and matched-date populations establish restricted invariants

- **Finding:** A/B/C differences are small on the restricted three-way UTC intersection, and equal-date paired anchors necessarily produce identical recorded returns.
- **Quantitative Evidence — three-way UTC:**

| UTC anchor | N | Common IDs | O retained / rate | E retained / rate | G retained / rate |
| --- | --- | --- | --- | --- | --- |
| A | 1 | 4147 | 968 / 23.342175% | 799 / 19.266940% | 794 / 19.146371% |
| B | 1 | 4147 | 967 / 23.318061% | 798 / 19.242826% | 793 / 19.122257% |
| C | 1 | 4147 | 969 / 23.366289% | 800 / 19.291054% | 795 / 19.170485% |
| A | 7 | 3909 | 229 / 5.858276% | 197 / 5.039652% | 195 / 4.988488% |
| B | 7 | 3909 | 229 / 5.858276% | 197 / 5.039652% | 195 / 4.988488% |
| C | 7 | 3909 | 229 / 5.858276% | 197 / 5.039652% | 195 / 4.988488% |
| A | 30 | 2882 | 61 / 2.116586% | 49 / 1.700208% | 49 / 1.700208% |
| B | 30 | 2882 | 61 / 2.116586% | 49 / 1.700208% | 49 / 1.700208% |
| C | 30 | 2882 | 61 / 2.116586% | 49 / 1.700208% | 49 / 1.700208% |

Matched pair populations:

| Basis / pair | N | Matched IDs | O retained (each anchor) | E retained (each) | G retained (each) | Rate gaps pp |
| --- | --- | --- | --- | --- | --- | --- |
| reported A-C | 1 | 4239 | 910 | 751 | 741 | 0 /0 /0 |
| reported A-C | 7 | 3986 | 221 | 192 | 190 | 0 /0 /0 |
| reported A-C | 30 | 2955 | 62 | 45 | 45 | 0 /0 /0 |
| UTC A-C | 1 | 4146 | 968 | 799 | 794 | 0 /0 /0 |
| UTC A-C | 7 | 3908 | 229 | 197 | 195 | 0 /0 /0 |
| UTC A-C | 30 | 2881 | 61 | 49 | 49 | 0 /0 /0 |
| UTC A-B | 1 | 4146 | 967 | 798 | 793 | 0 /0 /0 |
| UTC A-B | 7 | 3908 | 229 | 197 | 195 | 0 /0 /0 |
| UTC A-B | 30 | 2882 | 61 | 49 | 49 | 0 /0 /0 |
| UTC B-C | 1 | 4819 | 1130 | 926 | 921 | 0 /0 /0 |
| UTC B-C | 7 | 4560 | 269 | 229 | 227 | 0 /0 /0 |
| UTC B-C | 30 | 3500 | 66 | 54 | 54 | 0 /0 /0 |

- **Interpretation:** Three-way IDs4,147/3,909/2,882 are distinct from pairwise sets. AtD1 O counts968/967/969 differ by at most2; atD7/D30 all O/E/G counts/rates agree across A/B/C. All72 matched-date output rows have identical paired return counts/rates, an expected same-ID/date/definition invariant.
- **Analytical or Business Implication:** Keep pairwise, three-way and matched-date labels in the key/filter context. Matched equality validates counting consistency; it cannot select a true installation anchor.
- **Limitations:** Restricted intersections omit many C-native IDs; no conclusion of universal anchor equivalence is supported. Empty-population rateNULL is synthetic/structural only because all observed populations are nonempty.
- **Source:** [SQL26](../sql/phase2/26_retention_sensitivity.sql), [sensitivity CSV26](../data/processed/phase2/26_retention_sensitivity.csv), [local comparisonCSV](../data/processed/phase2/26_retention_sensitivity_comparison.csv); [Step5 methodology](../notes/phase2_cohort_methodology.md#step-5--retention-sensitivity-cohort-anchors-2026-12-08).

### F54. Calendar and boundary rules matter separately from anchor labels

- **Finding:** Holding IDs fixed still leaves reported-versus-UTC calendar-rule differences; eligibility-window changes add a separate composition contrast.
- **Quantitative Evidence — same-ID calendar controls:**

| Anchor | N | Same IDs | O retained reported/UTC | E retained reported/UTC | G retained reported/UTC | O calendar-rule gap pp |
| --- | --- | --- | --- | --- | --- | --- |
| A | 1 | 4159 | 904 / 973 | 746 / 804 | 736 / 799 | -1.659053 |
| A | 7 | 3921 | 223 / 233 | 194 / 201 | 192 / 199 | -0.255037 |
| A | 30 | 2890 | 61 / 61 | 45 / 49 | 45 / 49 | 0.000000 |
| C | 1 | 14615 | 2219 / 2418 | 1696 / 1891 | 1681 / 1881 | -1.361615 |
| C | 7 | 14040 | 947 / 938 | 743 / 751 | 741 / 749 | 0.064103 |
| C | 30 | 11324 | 314 / 338 | 280 / 306 | 280 / 305 | -0.211939 |

- **Interpretation:** C D1 gives2,219 reported versus2,418 UTC returns on14,615 identical IDs, reported−UTC−1.361615 pp; D7+0.064103, D30−0.211939. Each numerator uses a consistent anchor/activity calendar; CUTC is earliest UTC event date, not conversion of an unknown reported timezone.
- **Analytical or Business Implication:** Primary UTC windowJune13–October2 excludes edge-adjacent days without claiming interior full capture. A separate June12–October3 UTC boundary diagnostic adds A75/58/61, B115/107/114 and C437/415/440 IDs atD1/D7/D30. It is not a primary estimate with proven full-day coverage.
- **Limitations:** Observed UTC spanJune12 07:00:10.908005–October4 07:01:23.482,115 dates, and0/+1-day offsets on3,764,482/1,935,518 events establish recorded timing, not complete days. The conservative extra October3 exclusion is a policy margin, not proof October3 is incomplete. Common-ID calendar contrast is not a pure timezone causal effect.
- **Source:** [SQL26](../sql/phase2/26_retention_sensitivity.sql), [sensitivity CSV26](../data/processed/phase2/26_retention_sensitivity.csv), [local comparisonCSV](../data/processed/phase2/26_retention_sensitivity_comparison.csv); [Step5 methodology](../notes/phase2_cohort_methodology.md#step-5--retention-sensitivity-cohort-anchors-2026-12-08).

### F55. First-touch inversion exclusion materially changes the selected population

- **Finding:** A syntactically valid, consistent first-touch field still contains absolute ordering anomalies, and excluding affected IDs changes B's eligible population substantially.
- **Quantitative Evidence:** Native/common/matched baselines retain anomalies; only explicitly labelled B_quality excludes any per-ID absolute inversion. Source has34,128 inversion events across3,975 IDs, reconciling SQL22. StrictUTC B sensitivity:

| N | Native B eligible | Excluded inversion IDs | Remaining IDs | O retained / rate | E retained / rate | G retained / rate |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 5888 | 3847 | 2041 | 356 / 17.442430% | 288 / 14.110730% | 285 / 13.963743% |
| 7 | 5608 | 3650 | 1958 | 146 / 7.456588% | 113 / 5.771195% | 111 / 5.669050% |
| 30 | 4312 | 2762 | 1550 | 39 / 2.516129% | 34 / 2.193548% | 34 / 2.193548% |

- **Interpretation:** Excluding3,847/3,650/2,762 eligible IDs leaves2,041/1,958/1,550. O rates become17.442430/7.456588/2.516129%, versus native21.484375/6.562054/2.203154. Native-minus-exclusion gaps are+4.041945/−0.894534/−0.312975 pp. This is a declared composition sensitivity, not a corrected ground-truth estimate or causal anomaly effect.
- **Analytical or Business Implication:** Retain **C reported First Observed Activity as baseline**, with labelled A/B/calendar/quality diagnostics. All prior rows remain; out-of-window/formally valid historical dates are diagnosed and excluded from incident retention only by explicit rules, never repaired silently.
- **Limitations:** No A/B anchor is a confirmed installation date. Unknown source selection/obfuscation, partial boundary-day risk, identity/timezone uncertainty and censoring remain; Requires Validation retained. Step6 not started.
- **Source:** [SQL26](../sql/phase2/26_retention_sensitivity.sql), [sensitivity CSV26](../data/processed/phase2/26_retention_sensitivity.csv), [local comparisonCSV](../data/processed/phase2/26_retention_sensitivity_comparison.csv); [Step5 methodology](../notes/phase2_cohort_methodology.md#step-5--retention-sensitivity-cohort-anchors-2026-12-08).

## 9. Funnel Analysis

**Status: Phase2.7 In Progress; Steps1/2A Completed (2026-12-08); Step2B not started. Substantive attempt conversion remains Blocked pending linkage and semantics.**

The [funnel methodology](../notes/phase2_funnel_methodology.md) documents all seven candidates, event semantics, event-specific parameter coverage/types, preliminary sequence/window/censoring rules and the proposed Step2 validation plan. Required event labels alone do not establish feasibility. The statuses below apply to precisely named estimands; none certifies complete or representative product observation.

| Candidate | Preliminary scope | Feasibility |
| --- | --- | --- |
| Acquisition & Activation | first recorded first_open→later explicit gameplay start | Requires Validation for recorded-open proxy; true acquisition/install funnel Blocked |
| Observed Activity to Gameplay | strict O→G or separately defined O→E\G→G | Requires Validation; unordered recorded-presence share is only a descriptive companion |
| Level Progression | Normal recorded start1→complete1→start2 | Requires Validation; true progression/mastery semantics unresolved |
| Normal Gameplay | first-entry ID path with same-level endpoints | Requires Validation user-level; matched-attempt conversion Blocked |
| Quickplay Gameplay | first-entry ID path with same-board-label endpoints | Requires Validation user-level; board not attempt ID |
| Gameplay Attempt Outcomes | uniquely linked starts and exclusive terminal outcomes | Blocked |
| Retry & Recovery | linked failed episode→retry→new start→completion | Blocked attempt-level; weaker recorded ID path Requires Validation |

Existing evidence includes Normal74,417 start/33,986 completion emissions and Quickplay523,430/191,088; exact descriptive emission ratios are reproduced in methodology and must not be called user/attempt conversion. Full board-key coverage does not demonstrate uniqueness; incomplete completion labels and unprofiled joint mapping constrain matching. Proposed window hypotheses, strict timestamp ordering, ambiguous ties, repeated starts and unknown outcomes remain unvalidated. Step2A has now completed joint parameter/conditional level identity checks; the remaining sequence/outcome gates are still open and no sequence reconstruction has begun. [Results](../notes/phase2_level_identity_preparation.md#executed-step2a-results-and-completed-offline-validation):191,866 PASS,0 FAIL,9 NOT VERIFIED,4 NOT APPLICABLE; complete expected/actual registry retained. One historical SQL27 SELECT processed948,401,168/billed948,961,280 bytes; this offline recovery used0 SELECT/0 DryRuns/0 additional bytes. F19 below remains the historical evidence assessment, with its attempt-conversion block preserved.

### F19. Start and completion emissions do not establish attempt conversion

- **Finding:** The event inventory supplies stage candidates but no defensible ordered attempt denominator.
- **Quantitative Evidence:** Standard mode: 74,417 level_start and 33,986 level_complete emissions. Quickplay: 523,430 starts and 191,088 completions. Additional end/fail/retry/reset and milestone emissions exist; 1,272 standard completion rows lack level/value. No explicit level_id or validated session/attempt identity has been established.
- **Interpretation:** Counts describe emitted records, with potentially missing or repeated stages; they do not follow the same eligible attempts through an ordered funnel.
- **Analytical or Business Implication:** Define attempt identity, mode/level mapping, ordering, timeout, retry/reset handling and boundary follow-up before estimating conversion. Keep both modes separate.
- **Limitations:** No funnel conversion, stage-loss rate or bottleneck diagnosis has been calculated. Completion/start emission ratios would not by themselves establish product conversion; milestones must not be counted as extra completions.
- **Source:** [SQL 05](../sql/phase2/05_event_inventory.sql) / [CSV 05 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [SQL 13](../sql/phase2/13_event_parameter_coverage.sql) / [CSV 13 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [SQL 14](../sql/phase2/14_numeric_parameter_quality.sql) / [CSV 14 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [Metric definitions](../notes/phase2_metric_definitions.md); [Data dictionary](../notes/phase2_data_dictionary.md); [Event taxonomy](../notes/phase2_event_taxonomy.md)

### F56. Joint level-name coverage selects a storage-specific subset

- **Finding:** Jointly usable level/name coverage is incomplete and is associated with numeric storage type in the retained event records.
- **Quantitative Evidence:** Across511,802 selected events,510,530 have technically valid numeric level and462,309 have joint key/non-null/technically valid level/name (90.329659%). Core Normal:209,626/232,218 (90.271211%). Presence categories:both462,309,level-only48,221,name-only0,neither1,272. All462,309 joint-valid levels are DOUBLE;48,216 INT64 levels have no recorded name. Five additional DOUBLE level_complete rows have no name. level_complete has32,709 jointly usable rows,5 level-only and1,272 neither.
- **Interpretation:** Equal joint key/non-null/valid counts are an observed snapshot result. The missing-name population is associated with storage; raw/normalized equality within the named subset cannot establish name identity for the excluded INT64 records. No missing-at-random or causal storage explanation is demonstrated.
- **Analytical or Business Implication:** Report numeric-only and joint-valid eligibility separately for later linkage. A mandatory name filter would exclude8,750/74,417 Normal starts. Do not silently impute excluded names or represent the named subset as all selected events.
- **Limitations:** No raw user/version composition, full excluded-level histogram or exact five unnamed DOUBLE completion levels is recoverable. SQL27 checks level/name, not joint level/value. Counts are recorded event observations, not attempts or users; no conversion metric is implied.
- **Source:** [SQL27](../sql/phase2/27_level_identity.sql), [CSV27 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence), [CSV13 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence), [CSV14 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence), [full results and validation](../notes/phase2_level_identity_preparation.md#executed-step2a-results-and-completed-offline-validation).

### F57. Observed level-name dependencies are conditional on joint-valid support

- **Finding:** Both observed level→name and name→level dependencies are one-to-one within the exported joint-valid event/pool/month scopes, with no observed counterpart-set changes across comparable months.
- **Quantitative Evidence:** Core Normal209,626 joint-valid records and selected context462,309 each yield32 raw and32 normalized levels,32 names and32 pairs. Event-specific and monthly summaries also have zero ambiguity in both directions; all132 summaries have zero affected-event shares. Observed labels are exactly level_N for normalized N. All joint-valid raw levels are DOUBLE, so no observed storage-type ambiguity was repaired by normalization. Temporal output:6,020 rows,1,232 first observations,4,788 previous-observed comparisons,0 changed sets. Eight gap rows represent level_fail11/22 August compared with June, in two directions and two representations; July joint-valid mappings are unobserved.
- **Interpretation:** Zero ambiguity on a nonempty named subset differs from an empty INT64 joint-valid subset, where empirical FD is unavailable. Observed set equality neither fills missing calendar months nor proves absence of renaming, stable content or global identity. Context pooling includes mode-unknown events and is not a pure Normal-mode validation.
- **Analytical or Business Implication:** Normalized numeric level may serve as a candidate content attribute in future event-level investigation with explicit mode, time, repeated-event and selection rules. Equality of level/name does not identify a unique play attempt or link an outcome to a start.
- **Limitations:** Joint-valid selection excludes49,493 event rows; do not generalize this map to them. Monthly aggregates do not validate event order, exact change chronology, global level identity, installation, success semantics or attempt boundaries. Substantive interpretation remains Requires Validation and attempt conversion remains Blocked.
- **Source:** [SQL27](../sql/phase2/27_level_identity.sql), [CSV27 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence), [full results and registry](../notes/phase2_level_identity_preparation.md#executed-step2a-results-and-completed-offline-validation), [funnel methodology](../notes/phase2_funnel_methodology.md).

## 10. Ratio Metrics

**Status: Completed for published activity ratios; other ratio metrics remain Planned or Blocked according to their prerequisites.**

### F20. Ratio aggregation changes the question being answered

- **Finding:** Mean daily stickiness and a ratio of sums are different estimands, even on the same dates.
- **Quantitative Evidence:** For O DAU/WAU on the same 108 complete endpoints: mean daily ratio **25.457%**, versus ratio of sums **25.081%**. For O DAU/MAU on the same 85 endpoints: **9.167%** versus **8.938%**. Last-date E/O, G/O and G/E daily shares are 84.091%, 83.058% and 98.771%. SQL 17 gap shares use 5,684,825 / 1,967,596 / 1,862,062 valid gaps for O/E/G, respectively.
- **Interpretation:** The ratio of sums weights each daily ratio by its denominator; the mean daily ratio weights dates equally. Neither denominator sum is the period-distinct audience.
- **Analytical or Business Implication:** Name the estimand and denominator, use identical date eligibility, and recompute ratios from the intended components rather than summing percentages. Treat daily shares, stickiness and gap shares as different measures.
- **Limitations:** Stickiness is not visit frequency, retention or an app-population probability. CSV 15 events-per-observed-user uses all event rows in the numerator but eligible IDs in the denominator; no invalid IDs were found here, yet this differs from the valid-ID-only numerator contract if reused on other data. Purchase-event incidence remains uncomputed. SQL 18 adds explicitly defined session-based ratios (F22–F24), each using its own matching population and full-period denominator.
- **Source:** [SQL 09](../sql/phase2/09_daily_data_quality.sql) / [CSV 09](../data/processed/phase2/09_daily_data_quality.csv); [SQL 15](../sql/phase2/15_daily_product_metrics.sql) / [CSV 15](../data/processed/phase2/15_daily_product_metrics.csv); [SQL 16](../sql/phase2/16_activity_definition_comparison.sql) / [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv); [SQL 17](../sql/phase2/17_event_gap_analysis.sql) / [CSV 17](../data/processed/phase2/17_event_gap_analysis.csv); [Metric definitions](../notes/phase2_metric_definitions.md); [Activity definitions](../notes/phase2_activity_definitions.md); [Analytical checkpoints](../notes/phase2_progress.md)

## 11. Monetization Analysis

**Status: Planned — event and parameter audits complete; revenue, ARPU and ARPPU remain Blocked.**

### F21. Purchase emissions cannot yet support monetary conclusions

- **Finding:** Purchase-related fields exist, but transaction validity and monetary units are unresolved.
- **Quantitative Evidence:** 27 in_app_purchase events across 27 IDs and 23 dates. Currency, price, quantity, product identifiers and value keys appear on all 27; `validated` appears on 16. Raw purchase value spans 990,000–120,000,000 in INT64. No transaction_id was found. event_value_in_usd exists in only 99 of 114 tables. Virtual spend/reward emissions include 9,363 spend_virtual_currency and 1,912 ad_reward records.
- **Interpretation:** Sparse emissions and field names do not prove completed payments, validated payer identity, comparable currency units or recognized revenue.
- **Analytical or Business Implication:** Verify currency/scale, price-versus-value, quantity handling, validation codes, refunds and transaction identity before monetary aggregation. Keep virtual economy, ad rewards and repeated user_ltv snapshots outside unverified cash revenue.
- **Limitations:** No revenue, ARPU, ARPPU, validated payer conversion or financial business effect has been calculated. Do not assume integer micros, sum LTV snapshots or infer cash from virtual currency.
- **Source:** [SQL 05](../sql/phase2/05_event_inventory.sql) / [CSV 05 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [SQL 06](../sql/phase2/06_nested_schema.sql) / [CSV 06](../data/processed/phase2/06_nested_schema.csv); [SQL 08](../sql/phase2/08_schema_consistency.sql) / [CSV 08](../data/processed/phase2/08_schema_consistency.csv); [SQL 13](../sql/phase2/13_event_parameter_coverage.sql) / [CSV 13 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [SQL 14](../sql/phase2/14_numeric_parameter_quality.sql) / [CSV 14 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence); [Metric definitions](../notes/phase2_metric_definitions.md); [Data dictionary](../notes/phase2_data_dictionary.md); [Data quality report](../notes/phase2_data_quality_report.md)

## 12. Business Recommendations

**Status: Evidence-based measurement recommendations; execution is not implied.** No uplift, revenue impact or user-growth forecast is estimated. The current evidence supports improving the measurement basis before choosing product interventions.

| Priority | Recommended action | Evidence and rationale | Decision enabled / acceptance condition |
|---|---|---|---|
| 1 | Resolve source provenance and selection documentation; retain observed-sample labels meanwhile. | [F03](#f03-constant-daily-row-counts-constrain-product-inference): exactly 50,000 rows/day, unknown selection. | Decide whether any population inference is defensible; an unexplained sampling design must remain a published limitation. |
| 2 | Review and version event contracts with product/instrumentation context. | [F02](#f02-automatic-and-screen-emissions-dominate-the-event-inventory), [F11](#f11-the-strict-engagement-proxy-measures-a-selected-form-of-activity), [F14](#f14-activity-definitions-materially-change-audience-and-stickiness): automatic emissions and materially different O/E/G metrics. | Select an explicit KPI proxy while preserving its limits; keep E/G Requires Validation until semantics are verified. |
| 3 | Carry schema-presence, typed-value and missing-key flags into future transformations. | [F05](#f05-schema-drift-affects-field-availability-and-nested-structures), [F08](#f08-parameter-structure-is-consistent-in-the-audited-records)–[F10](#f10-numeric-validity-does-not-establish-usable-duration-or-level-semantics). | Prevent structural omissions, array multiplication and zero/NULL substitution from silently changing eligibility. |
| 4 | Retain 30 minutes as a documented working convention and publish its 15/60 sensitivity. | [F26–F29](#f26-session-counts-move-less-than-span-summaries-across-the-tested-timeouts): counts move by about 6–7%, with larger mean/upper-tail span changes; uncertainty persists. | Keep session metrics Requires Validation; preserve all-session inclusion and timeout labels. Validate event/behavioral semantics before KPI use; do not choose a timeout by proximity to session_start emissions. Any further warehouse work needs separate authorization; the [Final validation and Power BI contract](../notes/phase2_engagement_sessionization_validation.md) confirms arithmetic consistency while preserving semantic gates. |
| 5 | Preserve C-based membership, exact-day definitions and both maturity scenarios; validate measurement semantics before interpretation. | [F44–F46](#f44-exact-day-return-counts-depend-on-the-activity-definition), [F43](#f43-d0-qualifying-activity-is-incomplete-within-shared-observed-cohorts), [F38–F42](#f38-anchor-eligibility-and-calendar-coverage-differ), [F06](#f06-valid-timestamps-still-contain-ordering-and-calendar-anomalies), [F18](#f18-available-cohort-anchors-identify-different-populations-and-dates). | Report only mature, explicitly defined cohorts and matched-method sensitivity; avoid install-retention claims. |
| 6 | Establish ordered attempt linkage and separately verify monetary semantics. | [F19](#f19-start-and-completion-emissions-do-not-establish-attempt-conversion), [F21](#f21-purchase-emissions-cannot-yet-support-monetary-conclusions). | Unlock defensible attempt conversion and cash metrics only when their distinct prerequisite contracts are satisfied. |
| 7 | Design Power BI around explicit calendar attribution, denominators and evidence states. | [F30–F33](#f30-daily-reconstructed-session-counts-vary-within-the-fixed-row-sample), plus F13–F14 and F20: event-day DAU differs from session-start attribution; weighted and unweighted summaries answer different questions. | Label whole-session start-day events/spans; recompute ratios and session-weighted means from components. Do not sum daily users into distinct IDs or average quantiles; preserve NULL and Requires Validation. The [Final validation and Power BI contract](../notes/phase2_engagement_sessionization_validation.md) supplies keys, column types, reviewed DAX templates and arbitrary-date-range limits; no Power BI implementation is implied. |
| 8 | Validate Recorded Engagement Time units, accumulation and overlap while retaining the raw baseline. | [F34–F37](#f34-recorded-engagement-time-has-near-complete-event-key-coverage-but-incomplete-user-day-reporting): incomplete reporting-user coverage, concentrated event-value tail and a retained 86,400.396-second user-day. | Keep Requires Validation; expose valid/missing counts, user-day coverage and tail contribution. Do not clip by diagnostic thresholds or equate the subtotal with active time. Any further warehouse work needs separate authorization. |

These recommendations address observed risks. They do not identify a validated product funnel bottleneck, acquisition opportunity or cause of user behavior.

## 13. Limitations

The following constraints apply across the report; finding-specific consequences are stated beside each conclusion:

- **Selection and representativeness:** the source is an obfuscated demonstration sample with unknown selection and exactly 50,000 rows/day. No random/independent sampling assumption, population scaling or complete-capture claim is justified (F03).
- **Identity:** pseudonymous ID is not a verified person, install or cross-device identity; group audiences overlap (F01–F02, F04).
- **Time:** reported calendar timezone is unknown. UTC date offsets alone are not corruption, but absolute first-touch ordering conflicts remain unresolved (F06).
- **Schema and parameters:** drift, missing keys, mixed storage, unverified values and unknown units remain distinct problems despite passing the audited structural checks (F05, F08–F10, F15).
- **Duplicates and order:** candidate tuples are retained. Sorted timestamp gaps do not validate original delivery order, and zero gaps do not prove duplicate records (F07, F16).
- **Proxy coverage:** the strict E allowlist omits some potential interactions; gameplay outcomes may be emitted automatically. E/G semantic statuses remain Requires Validation (F11, F14).
- **Boundaries and populations:** rolling counts suppress incomplete leading windows; event streams and cohorts are censored at observation boundaries. E/G filtering changes population as well as event frequency (F13–F18).
- **Distribution estimation:** SQL 14, 17, 18, 19, 20 and 21 percentiles are approximate; numeric summaries split by storage type are not pooled by averaging quantiles. Gap statistics weight intervals; session quantiles weight sessions, not people (F10, F16, F23).
- **Sessions:** 30-minute reconstruction is implemented, but its behavioral validity remains Requires Validation. All singleton and potentially boundary-censored sessions are included; first/last flags express uncertainty rather than proven truncation. Spans include internal pauses and differ from recorded session_start events and actual engagement time. The 15/30/60-minute sensitivity is implemented (F26–F29), but it does not identify a true or optimal timeout. Its range is not a confidence interval. Approximate quantiles can vary between executions; exact quantiles were not computed.
- **Daily session attribution:** complete sessions, including following-date events/spans, belong to the first timestamp’s reported date; DAU uses event reported date independently. Unknown timezone persists. Tied first-date conflicts use a deterministic minimum-date rule with diagnostics (none observed). Summed daily users are user-days, daily quantiles cannot recover pooled quantiles, and spans are not calendar-day active time (F30–F33).
- **Recorded Engagement Time:** baseline uses only user_engagement and nonnegative INT64, with prior CSV13/14 typed-slot audit as a dependency; SQL21 does not repeat other-slot conflict checks. /1000 is a conversion convention, not independent unit validation. Missing/invalid time is unknown, genuine zero is valid, and large/duplicate-candidate values remain. User-day counts are not period-distinct IDs; daily user quantiles do not yield a pooled period median. Accumulation/overlap/foreground semantics are unresolved; no session-level allocation or ratio to Gameplay Session Span is supported (F34–F37).
- **Final-validation scope:** Phase 2.5 completion certifies the requested local reconciliation/documentation scope, not measurement validity or representativeness. Arbitrary date filters select whole start-attributed sessions in CSV20 and emissions in CSV21; full-period snapshot facts CSV18/19 cannot be date-sliced. The [Final validation and Power BI contract](../notes/phase2_engagement_sessionization_validation.md) details SQL21 typed-slot dependencies, differing timestamp eligibility and nonadditive users/quantiles.
- **Cohort anchors:** C reconciles to SQL15 but remains a first-observation convention with left truncation. A has restricted coverage and earlier observed activity; B has absolute inversions, extreme prior dates and an unresolved UTC/reported calendar conversion. B maturity is provisional; mixed-calendar offsets do not prove timestamp errors. Calendar maturity does not guarantee complete return capture. F38–F42 validate aggregate anchor diagnostics, not retention readiness.
- **Cohort model:** SQL23 uses one O-based membership for all activity definitions. D0 E/G need not equal cohort_size. CSV23 full-period cohort-grouped user-days/events cannot be sliced into arbitrary activity-date ranges or treated as distinct IDs. Cohort-date filters select entry cohorts; a future return matrix must not multiply cohort denominators across ages/definitions. Daily exact-day numerators/rates are implemented in long CSV25; D0 is coverage, maturezero differs from immatureNULL, and repeated denominators require explicit filter context. No PowerBI artifact is created (F47–F51).
- **Retention inference:** calculated exact-day rates describe qualifying recorded-event returns only. Unknown selection, left truncation and incomplete capture remain. Classic exact-day return is not continuous survival; a mature zero does not establish permanent departure. Horizon-specific scenarios change eligible cohorts, and mean-versus-weighted rates use different estimands (F44–F46).
- **Daily-matrix interpretation:** local rises, calendar-group contrasts and cohort-size correlations are descriptive. No observed exact-day return does not establish actual inactivity or permanent departure. Primary age dynamics use common84-cohort membership. D0 E/G is coverage, not normalized return; row/grand totals spanning ages or definitions repeat members (F47–F51).
- **Anchor-sensitivity scope:** C reported remains baseline. PrimaryUTCJune13–October2 is a conservative eligibility convention, not a guarantee of full-day capture. Native/pairwise/three-way/matched/calendar/quality/boundary populations overlap and cannot be summed. Population/anchor decomposition is an ordered arithmetic identity, not causal attribution. Native first-touch anomalies remain; only B_quality excludes them explicitly (F52–F55).
- **Inference:** no causal effects, product targets, benchmark-based success claims, population retention, funnel conversion or cash performance have been established (F17–F21, F44–F46).

### Evidence register and reproducibility

The cumulative report includes the separately authorized SQL 18–21 warehouse executions; Step 5 used one authorized SQL21 SELECT; the Step 6 close used only the requested local SQL/CSV and methodology/report files, with no warehouse query or Dry Run; no external source retrieval was performed. Earlier local checks reproduced the displayed activity summaries, matched-date comparisons and gap-share denominators, and reconciled parameter totals and daily row counts. The earlier stage logs retain broader checks: 20 for SQL 15, 31 for SQL 16 and 36 for SQL 17. SQL 18 adds 70 local checks, including synthetic boundaries/ties/midnight, SQL 17 reconciliation, denominator formulas, quantile bounds and boundary-union logic. SQL 19 adds 268 local checks (220 structural/aggregate and 48 synthetic), including nine scenario keys, unchanged input, event/ID preservation, SQL 17 counts, all exact 30-minute metrics with FLOAT64 tolerance, separate approximate-quantile comparison, formulas, flags and required within-definition monotonicity. The [methodology](../notes/phase2_sessionization.md) retains complete outputs, comparison formulas and all 12 quantile deviations from SQL 18. Individual sessions were not exported or independently reprocessed; quantiles were not reproduced exactly. SQL 20 adds 5,185 local assertions across 342 daily rows, input/attribution structure, CSV16 DAU, CSV18 period sums, weighted recovery, ratio/NULL/quantile/flag checks and synthetic edge cases. Empty session days were not observed; their handling was checked structurally and synthetically. The [daily methodology](../notes/phase2_sessionization.md#step-4--detailed-daily-session-metrics-2026-12-07) retains reconciliation, formulas, dates of extrema and limits. SQL21 adds 1,974 local assertions across 114 dates, audit controls/DAU, scalar extraction structure, counts/units/denominators/quantiles/threshold nesting, weighted ratio recovery and 15 synthetic assertions. No-valid-day handling was structural/synthetic because all observed dates have valid values. The [Recorded Engagement Time methodology](../notes/phase2_sessionization.md#step-5--recorded-engagement-time-analysis-2026-12-07) retains formulas, all extrema dates, threshold contributions and check limits. Step 6 recomputed the requested cross-query and row/component checks locally: 15,220 assertions, 0 FAIL, including 56 SQL structural reviews and 55 synthetic assertions. The [Final validation and Power BI contract](../notes/phase2_engagement_sessionization_validation.md) retains expected/actual/difference tables, approximate-quantile differences, schema/key/type mappings, proposed DAX and source fingerprints. These counts describe the checks performed, not a blanket accuracy certification.

Phase 2.6 Step1 adds one SQL22 SELECT after mandatory Dry Run; estimate/actual processed 435,089,198 bytes, billed volume 435,159,040 bytes, cap 1 GiB and cache disabled. One initial OAuth/DNS attempt stopped before query submission. Nested DATE export was recovered by reading the same completed job, without another SELECT. The [Cohort methodology](../notes/phase2_cohort_methodology.md) retains the full execution receipt, 409 local assertions (including 47 synthetic), 22 passing existing safety-control tests and reproducible local validation code. All compatible CSV12/15 comparisons pass; no cross-calendar equality was required.

Phase2.6 Step2 adds one real SQL23 SELECT after corrected successful Dry Run (an initial syntax preflight failed before real execution). Estimate/actual processed343,889,198 bytes; billed volume343,932,928 bytes; cap1 GiB and cache disabled. Its3,765 local assertions include27 synthetic cases and45 prior SQL/CSV fingerprint checks; all pass. Full cohort reconciliation and contract are retained in the methodology; F01–F42 remain unchanged.

Step3 adds one successful SQL24 Dry Run and one real SELECT; estimate/processed343,889,198 bytes, billed volume343,932,928 bytes, cap1 GiB and cache disabled. Summary is generated locally from validated cohort CSV, without additional warehouse queries. All9,623 local assertions pass, including14 synthetic and47 prior SQL/CSV fingerprint checks. F01–F43 are retained.

Step4 adds one successful SQL25 Dry Run and one real SELECT; estimate/processed343,889,198 bytes, billed volume343,932,928 bytes, cap1 GiB and cache disabled. Curves and descriptive statistics are local. All101,721 local assertions pass (14 synthetic,50 immutable prior SQL/CSV checks), including1,026 overlapping matrix rows,342 D0 counts and18 prior summary rows; rate tolerance rel1e-12/abs1e-14. F01–F46 remain unchanged.

Step5 adds one successful SQL26 Dry Run and one real SELECT; estimate/processed435,089,198 bytes, billed volume435,159,040 bytes, cap1GiB and cache disabled. Expected/actual sensitivity rows288; local comparison rows117. All4,735 local assertions pass (24 synthetic,53 immutable prior SQL/CSV checks), including reported baseline toCSV24/25, anchor/maturity diagnostics toCSV22 and matched invariants. F01–F51 remain unchanged.

Each finding links directly to its source. The register below preserves the full 01–26 trail, including scope-limited discovery that was refined by later audits.

| Evidence | Scope / role |
|---|---|
| [SQL 01](../sql/phase2/01_table_inventory.sql) / [CSV 01](../data/processed/phase2/01_table_inventory.csv) | Daily table inventory. |
| [SQL 02](../sql/phase2/02_observation_period.sql) / [CSV 02](../data/processed/phase2/02_observation_period.csv) | Observation-period bounds and missing-day checks. |
| [SQL 03](../sql/phase2/03_dataset_schema.sql) / [CSV 03](../data/processed/phase2/03_dataset_schema.csv) | Initial top-level schema; one table only. |
| [SQL 04](../sql/phase2/04_dataset_overview.sql) / [CSV 04](../data/processed/phase2/04_dataset_overview.csv) | Whole-period event/ID/type overview. |
| [SQL 05](../sql/phase2/05_event_inventory.sql) / [CSV 05 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence) | Event inventory and overlapping audience counts. |
| [SQL 06](../sql/phase2/06_nested_schema.sql) / [CSV 06](../data/processed/phase2/06_nested_schema.csv) | Initial nested field paths, including root paths. |
| [SQL 07](../sql/phase2/07_event_parameter_inventory_sample.sql) / [CSV 07 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence) | One-day parameter inventory; later extended by 13. |
| [SQL 08](../sql/phase2/08_schema_consistency.sql) / [CSV 08](../data/processed/phase2/08_schema_consistency.csv) | Cross-table schema variants and intermittent fields. |
| [SQL 09](../sql/phase2/09_daily_data_quality.sql) / [CSV 09](../data/processed/phase2/09_daily_data_quality.csv) | Daily counts and basic identity/date checks. |
| [SQL 10](../sql/phase2/10_timestamp_quality.sql) / [CSV 10](../data/processed/phase2/10_timestamp_quality.csv) | Timestamp validity, absolute ordering and calendar offsets. |
| [SQL 11](../sql/phase2/11_duplicate_candidates.sql) / [CSV 11](../data/processed/phase2/11_duplicate_candidates.csv) | Candidate duplicate tuple groups; no deletion rule. |
| [SQL 12](../sql/phase2/12_cohort_eligibility.sql) / [CSV 12 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence) | Cohort-anchor eligibility and disagreement. |
| [SQL 13](../sql/phase2/13_event_parameter_coverage.sql) / [CSV 13 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence) | Whole-period event-parameter coverage and structure. |
| [SQL 14](../sql/phase2/14_numeric_parameter_quality.sql) / [CSV 14 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence) | Numeric parameter diagnostics; typed approximate quantiles. |
| [SQL 15](../sql/phase2/15_daily_product_metrics.sql) / [CSV 15](../data/processed/phase2/15_daily_product_metrics.csv) | Observed daily/rolling product metrics and O first-seen anchor. |
| [SQL 16](../sql/phase2/16_activity_definition_comparison.sql) / [CSV 16](../data/processed/phase2/16_activity_definition_comparison.csv) | Unchanged O/E/G activity sensitivity and daily shares. |
| [SQL 17](../sql/phase2/17_event_gap_analysis.sql) / [CSV 17](../data/processed/phase2/17_event_gap_analysis.csv) | Event-gap distributions and threshold exceedances; no sessions. |
| [SQL 18](../sql/phase2/18_session_reconstruction.sql) / [CSV 18](../data/processed/phase2/18_session_reconstruction.csv) / [Methodology](../notes/phase2_sessionization.md) | Strict >30-minute O/E/G reconstructed sessions; ties preserved; all-session baseline, potential boundary flags and 70 local checks. One job REDACTED_EXECUTION_ID; dry-run/processed 332,489,198 bytes (0.309655 GiB), billed volume 333,447,168 bytes, cap 1 GiB. Billed bytes do not establish a monetary charge. |
| [SQL 19](../sql/phase2/19_session_timeout_sensitivity.sql) / [CSV 19](../data/processed/phase2/19_session_timeout_sensitivity.csv) | Nine O/E/G × 15/30/60-minute scenarios; unchanged baseline-v1, weighted ties, all-session inclusion; 268 local checks. One job REDACTED_EXECUTION_ID; one Dry Run and processed volume 332,489,198 bytes (0.309654696 GiB), billed volume 333,447,168 bytes (318 MiB), cap 1 GiB; cache disabled. No additional queries; billed bytes do not establish a monetary charge. |
| [SQL 20](../sql/phase2/20_daily_session_metrics.sql) / [CSV 20 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence) | 342 daily rows × 22 columns; reported first-timestamp date attribution, deterministic tie-date fallback, independent DAU, cross-date/ambiguity diagnostics; 5,185 local assertions. One Dry Run and one job REDACTED_EXECUTION_ID; estimate/processed 389,489,198 bytes (0.362740083 GiB); billed volume 390,070,272 bytes (372 MiB); cap 1 GiB, cache disabled. No additional queries; billed bytes do not establish a monetary charge. |
| [SQL 21](../sql/phase2/21_daily_engagement_time.sql) / [CSV 21 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence) | 114 daily rows × 27 columns; user_engagement-only nonnegative INT64; scalar extraction, ID-day before day aggregation, independent DAU, strict event-value diagnostics and negative count; 1,974 local assertions. One Dry Run and one job REDACTED_EXECUTION_ID; estimate/processed 951,545,586 bytes (0.886195885 GiB), billed volume 952,107,008 bytes (908 MiB), cap 1 GiB; cache disabled. No additional queries; billed bytes do not establish a monetary charge. |
| [SQL22](../sql/phase2/22_cohort_anchor_validation.sql) / [CSV22](../data/processed/phase2/22_cohort_anchor_validation.csv) / [Cohort methodology](../notes/phase2_cohort_methodology.md) | Phase2.6 Step1 aggregate-only A/B/C anchor, calendar, pairwise and maturity diagnostics; F38–F42. One job REDACTED_EXECUTION_ID; estimate/processed 435,089,198 bytes, billed 435,159,040 bytes, cap 1 GiB. 409 local assertions and 22 mock safety tests pass; no retention rates; Step2 unstarted. |
| [SQL23](../sql/phase2/23_cohort_construction.sql) / [CSV23](../data/processed/phase2/23_cohort_construction.csv) | Shared C-based daily cohorts and D0 activity, F43;114 rows ×17 columns. One real job REDACTED_EXECUTION_ID; successful Dry Run/processed343,889,198 bytes, billed343,932,928 bytes, cap1 GiB. One earlier failed syntax Dry Run;3,765 local assertions PASS including27 synthetic. No retention rates/matrix or Step3. |
| [SQL24](../sql/phase2/24_cohort_retention.sql) / [CSV24 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence) / [summary CSV24](../data/processed/phase2/24_cohort_retention_summary.csv) | Classic exact-day D1/D7/D30, common O-based membership;1,026 cohort rows,18 local summary rows; F44–F46. One job88392410-d7c7-45d9-bba5-b8ed8016b3e5; Dry Run/processed343,889,198 bytes, billed343,932,928 bytes, cap1 GiB;9,623 assertions PASS. No Step4 matrix or identifiers. |
| [SQL25](../sql/phase2/25_retention_matrix.sql) / [CSV25 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence) / [curve summary](../data/processed/phase2/25_retention_curve_summary.csv) | Long D0–D30 matrix10,602 rows and186 local curve summaries; F47–F51. One job38b1647e-2fdd-4588-b2af-34a1a2b58d91; Dry Run/processed343,889,198 bytes, billed343,932,928 bytes, cap1 GiB.101,721 assertions PASS including14 synthetic; no identifiers, PowerBI files or Step5. |
| [SQL26](../sql/phase2/26_retention_sensitivity.sql) / [CSV26](../data/processed/phase2/26_retention_sensitivity.csv) / [local comparisonCSV](../data/processed/phase2/26_retention_sensitivity_comparison.csv) | Anchor/calendar/population sensitivity;288 aggregate rows,117 local comparisons; F52–F55. One job523d27d7-fb20-482b-a0ad-9e9cb182ae6e; Dry Run/processed435,089,198 bytes, billed435,159,040 bytes, cap1GiB.4,735 assertions PASS including24 synthetic. C reported baseline retained, Requires Validation; no IDs, PowerBI files or Step6. |
| [Final validation and Power BI contract](../notes/phase2_engagement_sessionization_validation.md) | Step 6 local-only close of Phase2.5: 15,220 assertions PASS, 0 FAIL; cross-query checks, 55 synthetic assertions, SQL review, complete Power BI contract and readiness separation. No new analytical finding; F01–F37 retained. 0 BigQuery queries, 0 Dry Runs, 0 processed bytes in this close; SQL/CSV17–21 unchanged. |

Methodological authority: [metric definitions](../notes/phase2_metric_definitions.md) and [activity definitions](../notes/phase2_activity_definitions.md), supplemented by the [data dictionary](../notes/phase2_data_dictionary.md), [event taxonomy](../notes/phase2_event_taxonomy.md), [quality report](../notes/phase2_data_quality_report.md), [BigQuery execution conventions](../notes/phase2_bigquery.md) and [progress checkpoints](../notes/phase2_progress.md). Earlier documents describe their preparation-stage status; the reconciled O-based New Observed Users definition and the latest progress checkpoint govern the current report. The [sessionization methodology](../notes/phase2_sessionization.md) governs SQL 18–20: all singleton and potentially boundary-censored sessions are included, explicitly superseding the earlier proposed exclusion from primary span summaries. Thirty minutes remains a working assumption, not a finalized empirical threshold.

## 14. Power BI Dashboard

**Status: Planned. No Power BI file or dashboard has been created.**

The existing validated aggregate exports can support a future descriptive dashboard; the following is a proposed design contract rather than a delivered capability:

| Proposed area | Existing evidence | Required presentation rule |
|---|---|---|
| Data coverage and quality | CSV 01–14; F01–F10 | Show the 114-day scope, fixed daily row count and unresolved source-selection limitations. Avoid a blanket clean-data label. |
| Activity and stickiness | CSV 15–16; F13–F14, F20 | Expose O/E/G labels, complete-window flags and metric status. Restrict comparisons to identical eligible dates. |
| Engagement and session reconstruction | CSV 17–20; F15–F17, F22–F33 | Keep gap exceedances separate from reconstructed sessions. Label approximate quantiles, span seconds, 30-minute working baseline with 15/60-minute sensitivity, all-session inclusion and Requires Validation status. Daily session totals use reported start date; DAU uses event date independently. Recompute ratios/weighted means and do not pool daily quantiles. |
| Recorded Engagement Time | CSV21; F34–F37 | Keep Requires Validation, event/user-day grain, unknown-vs-zero and coverage visible. Recompute weighted ratios from components; preserve daily quantile scope and overlapping event thresholds. Do not compare the subtotal to Gameplay Session Span or claim exact active time. |
| Daily exact-day retention | CSV25 and local curve summary; F47–F51, prior F44–F46 | Show Requires Validation, D0 coverage, scenario/definition/numeric age and denominators. Preserve mature0 vs immatureBLANK; use guarded weighted DAX, avoid repeated denominators and silent averaging. Matrix/curve/conditional-formatting contract is documented; no PowerBI file is delivered. |
| Funnel and money | Diagnostic evidence only; F19–F21 | Display blocking conditions and leave uncomputed results unavailable. |

**Data contract:** dates are Date, counts are Whole Number, ratios are Decimal Number and completeness flags are Boolean. CSV blank rolling cells mean NULL. DAU/WAU/MAU are nonadditive across dates; summing DAU yields user-days, not period-distinct users. Daily ratios are not additive. Averages and ratios of sums must use the explicitly selected estimand and matched dates. Threshold shares retain their own valid-gap denominators. These rules follow the [metric definitions](../notes/phase2_metric_definitions.md), [activity definitions](../notes/phase2_activity_definitions.md) and the SQL/CSV contracts in F13–F20.

**Maintenance rule:** update this same cumulative report after every completed Phase 2 analytical stage. Reconcile the Executive Summary, affected findings, evidence dates, status labels and relative source links; preserve prior verified evidence unless explicitly superseded. Identify definition changes and unresolved contradictions rather than changing them silently. Planned sections become populated only when confirmed results exist. Report maintenance does not itself authorize new queries or metric calculations.


## Phase2.7 Step2A evidence supplement

[CSV27 — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence):17,109 aggregate rows; [SQL27](../sql/phase2/27_level_identity.sql) unchanged from approved fingerprint. [Preparation/results note](../notes/phase2_level_identity_preparation.md) retains complete SQL, schemas, one-SELECT receipt, checksum and tables; [offline validator](../scripts/validate_phase2_level_identity.py), [lossless full registry — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence), [serialization regression tests](../tests/test_phase2_level_identity_registry.py). Original F01–F55 blocks remain verbatim. New F56/F57 are conditional recorded-evidence findings, not funnel conversion or global level/attempt identity. Step2B/PowerBI/git write operations not performed; awaiting review.

## Phase2.7 Step2B — SQL28A observed evidence and feasibility decision

SQL28A executed exactly once after a matching fresh preflight (US,cache disabled,1GiB cap). Estimated/processed948,401,168 bytes;billed948,961,280 bytes. Job `REDACTED_EXECUTION_ID`. [Execution receipt — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence),[full results/validation tables](../notes/phase2_board_screen_identity_preparation.md#sql28a--observational-execution-and-full-offline-validation-2026-12-08),[aggregate CSV28A — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence),[complete lossless registry — unavailable; public summary](../notes/phase2_public_validation_summary.md#restricted-evidence).

CSV28A has57,272,473 aggregate output rows (15,077,356,851 bytes), derived from5,697,343 source events with intentional scope/representation/direction repetition. CSV SHA256 before/after offline processing: `36dfff6dde1d0dffa9c8fe529e06f98e5ef1ec6f3bfb7716abccf658888b9250`. All17,617 technical checks PASS,0 FAIL; empirical gates2,462 PASS,256 FAIL,283 N/A,2 NOT VERIFIED.111 local tests PASS,24 subtests PASS. Full-file exact predicates/joins were used; no sampling or sum of monthly ID cardinalities. CSV05/13 baseline/record/slot counts match. User-dependent A/D fields remain absent,not zero-filled.

The local export wrapper initially expected STRING for reported_month; the actual type is DATE. This assertion was fixed and regression-tested; results were downloaded from the same completed job. No repeated SELECT or new recovery Dry Run. No source-version/immutable snapshot proof was obtained; observed aggregate reconciliation is not cross-query equivalence.

### F58. Safe screen-ID eligibility is strongly storage- and family-dependent

On the selected34-event population, screen-ID/class keys co-occur on5,569,876 events, but technically valid ID/class joint coverage is5,187,551 of5,697,343 events. All5,186,729 INT64 values remain eligible over their full signed range. Of383,147 DOUBLE values,382,325 exceed the conservative abs(value)<=2^53−1 normalization bound and822 remain eligible. All numeric values are finite and integral; negative IDs are retained and zero was not observed. The excluded DOUBLE values are not thereby proven corrupt source identifiers.

| Population | Source events | ID/class joint-key events | ID/class joint-valid events | Joint-valid/source |
| --- | ---: | ---: | ---: | ---: |
| Normal6 |232,218 |216,568 |70,355 |30.296962% |
| Quickplay6 |1,353,499 |1,268,932 |1,268,932 |93.751972% |
| Mode-unknown22 |4,111,626 |4,084,376 |3,848,264 |93.594700% |

Board/class have STRING-only nonblank observed values, no unexpected slots,duplicate keys,conflicting slots or all-null parameter records; screen IDs have INT64/DOUBLE only. Board valid coverage is100% in the six Quickplay events.84,567 board-valid Quickplay events lack screen-ID/class keys;146,213 Normal and236,112 mode-unknown class-valid events fail screen-ID technical eligibility. Storage/missingness selection cannot be assumed random or generalized to excluded records; no platform cause has been established. Conditional B/C slot gates pass only for this A read. G15 source transfer remains NOT VERIFIED.

Source: CSV28A parameter_quality,numeric_quality,coverage,presence; exact CSV05/13 reconciliation. This finding concerns technical observation/eligibility,not user conversion,session/attempt identity or the full application population.

### F59. Observed screen/class dependency does not provide a complete board lookup

Within event/family joint-valid subsets, screen ID→screen class is functional in raw and normalized representations. Family normalized ID/class cardinalities are17,076/11 Normal,297,508/15 Quickplay,1,686,754/56 mode-unknown. Reverse class→ID is not unique. Raw ID cardinality is17,086 Normal and1,686,815 mode-unknown; normalization collapses typed representations with matching class and preserves exact event mass. These conditional dependencies do not prove global semantic screen identity or uniqueness across users.

On1,268,932 Quickplay board/ID joint-valid events, the three observed raw board labels S,M,L form298,111 pairs with297,508 screen IDs.529 IDs have multiple board counterparts (0.177810% of joint-valid IDs), affecting13,307 events (1.048677% of joint-valid events). Conflicts persist inside event/month contexts; retry alone has no ID→board ambiguity. The board-value distribution of84,567 missing-ID records is not recoverable from A,so three values is not an asserted full-board-population cardinality.

Monthly ID→class counterpart sets have zero changes among20 Normal,192 Quickplay,521 mode-unknown comparisons. ID→board has3 changes among192 comparisons; board→ID12/12. These describe previous-observed-month sets,not renaming or ordered transitions. Sparse recurring-ID comparisons and explicit gap flags do not prove continuity in unobserved months.

The strict G06/G07 all-population equalities fail in relevant contexts, but remain sufficient rather than necessary lookup conditions: all ID-valid events are joint-valid with class,and with board in Quickplay. That one-sided relation eligibility passes; it does not rescue the observed ID→board FD failures. A numeric-only full D lookup is rejected for the evaluated family/event/month designs. A screen/class-only factorization is merely a potential partial component,subject to exact JOIN/user-field/source/cost validation. Full exact pipeline stays BLOCKED / NOT VERIFIED. Alternative exact board/user association design or separately approved consistent private staging requires architectural review; no staging was performed or shown mandatory/feasible by A alone.

Source: CSV28A relation_pair,relation_summary,global_dependency,global_temporal with exact raw/normalized and temporal-set reconstruction. A contains no user-scoped metrics; no claim about boards per user,screen reuse across users,repeated starts per user-board,user-scoped FD,sessions or attempts is made. F01–F57 preserved verbatim. No B/C/D,Step2C,PowerBI,git add/commit/push.


## Phase 2.7 — SQL29 executed recorded activation (2026-12-14)

### F60. Most mature recorded-open identifiers have a later recorded gameplay start

| Horizon | Eligible IDs | Activated IDs | Activation | No recorded activation | Recorded drop-off |
| --- | ---: | ---: | ---: | ---: | ---: |
| 24 hours | 4,159 | 3,435 | 82.591969% | 724 | 17.408031% |
| 7 days | 3,921 | 3,296 | 84.060189% | 625 | 15.939811% |

Entry is earliest recorded first_open across all available source history, then filtered to UTC [2018-06-13,2018-10-03). Follow-up is mature only when entry+W<=upper bound; only entry<t<entry+W starts (Normal or Quickplay) qualify. No repeated-open re-anchoring. Of 12,662 IDs in the selected open/G event population, 8,343 have no open: **12,662−8,343=4,319**, matching accepted SQL05/22. Of these, 101 are outside the entry boundary; 59/297 are immature; 4,159/3,921 are eligible. No invalid open timestamps were observed. The selected ID population is narrower than all 15,175 source IDs and is not an acquisition denominator.

The 7-day rate is +1.468220 percentage points higher but excludes 238 additional recent entries; its lower activated count is compatible with that restriction. No common-population 24-hour count was exported. Do not infer the number activating between day 1 and day 7, or attribute the rate difference to the longer window alone. Technical recorded-data calculation VERIFIED; true acquisition and representative product activation remain unestablished. Recorded drop-off means no qualifying observed start, not actual abandonment.

### F61. Earlier gameplay prevents treating recorded first_open as a clean acquisition anchor

Earlier registered G activity precedes first_open for **1,976/4,159 (47.511421%)** of 24-hour eligible IDs and **1,870/3,921 (47.691915%)** of 7-day eligible IDs. The G definition includes all 16 registered gameplay events, not just starts. Earlier-gameplay users remain in the declared denominator. Three eligible IDs have repeated first_open emissions in each horizon, with three excess emissions; these reconcile to 4,322 opens across 4,319 IDs in accepted SQL22. No repeated earliest-open timestamps, entry-time gameplay-start ties, invalid start timestamps or earliest later starts exactly at the deadline were observed in either eligible population. This is not a claim that no other event ties or boundary events exist. No earlier-gameplay-versus-activation cross-tab was exported, so no clean-anchor activation rate can be derived. Unknown capture and source selection remain.

### F62. Observed activation delays describe only activated IDs in each horizon

| Horizon | Minimum seconds | Mean seconds | Maximum seconds |
| --- | ---: | ---: | ---: |
| 24 hours | Withheld extreme | 975.043167 | Withheld extreme |
| 7 days | Withheld extreme | 6,791.289901 | Withheld extreme |

Means are approximately 16.25 minutes and 1.886 hours, conditional on recorded activation and on each horizon's distinct eligible population. Every observed delay is positive and strictly below its deadline. These are elapsed recorded timestamps, not active time, person-level onboarding speed or a median. No percentile, mode split or common-population delay distribution was exported. Neither a large maximum nor conditional mean identifies a causal onboarding bottleneck.

**Evidence and validation for F60–F62:** [SQL29](../sql/phase2/29_recorded_open_activation.sql), [two-row aggregate CSV](../data/processed/phase2/29_recorded_open_activation.csv), [execution receipt — private/unavailable evidence](../notes/phase2_intermediate_publication.md), [29-check validation ledger — private/unavailable evidence](../notes/phase2_intermediate_publication.md), [offline validator — private/unavailable evidence](../notes/phase2_intermediate_publication.md), [methodology/results](../notes/phase2_recorded_open_activation.md). Five generated-data SQL tests PASS; 29 aggregate/provenance checks PASS. Aggregate checks validate schema, counts, partitions, rates, lag bounds and retained baselines; individual chronology/maturity relies on the approved SQL predicates and synthetic boundary cases, not independent per-ID re-observation. Cross-query marginal agreement is not immutable snapshot proof.

One fresh mandatory Dry Run and exactly one analytical execution: estimate/processed **332,489,198 bytes**, billed volume **333,447,168 bytes**, cap **1,073,741,824 bytes**, US, cache disabled. Job `[execution identifier omitted]`. Billed bytes do not establish monetary cost. No raw identifiers exported; aggregate-only outputs still require public-release review. No additional analytical query or native/stress action occurred. Prior F01–F59 preserved.

Next prioritized task: separately authorize preparation of a minimal aggregate **common 7-day-mature population** comparison, with 24-hour/7-day nested activation counts and earlier-gameplay strata. This would separate population composition from additional recorded starts without attempting the full identity pipeline. No new query is authorized here.


## Phase 2.7 — SQL30 common-population and stratified recorded activation (2026-12-16)

### F63. Extending the observed window adds 67 recorded activations on a fixed population

| Stratum | Eligible IDs | 24h activated | 24h rate | 7d activated | 7d rate | Additional IDs | Absolute gain pp | Relative gain | Conditional late activation |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| All | 3,921 | 3,229 | 82.351441% | 3,296 | 84.060189% | 67 | 1.708748 | 2.074946% | 9.682081% |
| Recorded earlier gameplay | 1,870 | 1,656 | 88.556150% | 1,686 | 90.160428% | 30 | 1.604278 | 1.811594% | 14.018692% |
| No recorded earlier gameplay | 2,051 | 1,573 | 76.694295% | 1,610 | 78.498294% | 37 | 1.803998 | 2.352193% | 7.740586% |

Absolute count gain=A7−A24; absolute rate gain=100×(A7−A24)/N percentage points; relative gain=(A7−A24)/A24; conditional late activation=(A7−A24)/(N−A24). The latter is observed late activation among IDs without a qualifying start by 24h, not among all IDs. Additional starts lie in [24h,168h); a start exactly at 24h qualifies only at 7d, one exactly at 7d does not. No outcome is imputed to an unobserved event.

The 7d population and 3,296 activated/625 nonactivated IDs reconcile exactly to SQL29. SQL29's native 24h result had 4,159 eligible/3,435 activated; SQL30's common population excludes 238 of those eligible IDs and 206 of their observed 24h activations. This is aggregate subset reconciliation, not independent per-ID membership proof. The correct fixed-population gain is +1.708748pp; SQL29's +1.468220pp native-population comparison was composition-confounded and is not superseded as a historical calculation.

### F64. Recorded earlier-gameplay strata have different activation patterns

| Stratum | 24h recorded nonactivation | 24h drop-off | 7d recorded nonactivation | 7d drop-off |
| --- | ---: | ---: | ---: | ---: |
| All | 692 | 17.648559% | 625 | 15.939811% |
| Recorded earlier gameplay | 214 | 11.443850% | 184 | 9.839572% |
| No recorded earlier gameplay | 478 | 23.305705% | 441 | 21.501706% |

Earlier-gameplay activation exceeds no-recorded-earlier-gameplay activation by **11.861854pp at 24h** and **11.662134pp at 7d**. These are descriptive associations, not causal effects or evidence that earlier gameplay improves onboarding. Absence of recorded earlier gameplay does not identify confirmed new users; capture, selection, prior unobserved history and identity limitations persist. Both strata retain SQL29's earliest recorded-open anchor and 16-event G definition. Zero nesting violations; stratum denominators and additive outcomes sum exactly to all. The all row overlaps its two strata and must not be added to them. Recorded drop-off is absence of a qualifying recorded start, not actual abandonment.

### F65. Exact conditional delay quantiles show fast recorded starts with a longer upper tail

All values below are **seconds**, conditional on recorded activation inside the specified horizon:

| Stratum | Horizon | Median | P75 | P90 | P95 |
| --- | --- | ---: | ---: | ---: | ---: |
| All | 24h | 30.120005 | 58.552001 | 101.919008 | 206.272225 |
| All | 7d | 30.966007 | 60.988753 | 118.729071 | 2,499.028007 |
| Recorded earlier gameplay | 24h | 23.832512 | 55.329504 | 107.584013 | 163.556511 |
| Recorded earlier gameplay | 7d | 24.433009 | 57.442513 | 119.224062 | 266.964005 |
| No recorded earlier gameplay | 24h | 36.665009 | 60.953004 | 92.978002 | 587.599013 |
| No recorded earlier gameplay | 7d | 37.626008 | 64.058508 | 115.115213 | 8,693.321155 |

SQL uses exact continuous PERCENTILE_CONT with NULL exclusion and linear interpolation at p×(n−1), not approximate quantiles or nearest ranks. Float arithmetic can round interpolated values, which need not equal an observed delay. Pooled quantiles are calculated directly, not averaged from strata. Each horizon has the same eligible IDs but a different activated delay population. All quantiles are finite, ordered, positive and strictly within the applicable deadline. The 7d pooled median is ~31 seconds, P95 ~41.65 minutes; no-recorded-earlier-G 7d P95 is ~2.415 hours, versus ~4.45 minutes with earlier G. This is not a causal delay difference, active play time, a survival curve or a percentile of every eligible ID. Nonactivated IDs are not assigned zero/deadline values. Small changes in activated membership can change the upper tail; no individual trajectory or statistical significance is inferred.

**Validation and evidence for F63–F65:** [SQL30](../sql/phase2/30_common_population_activation.sql), [aggregate CSV](../data/processed/phase2/30_common_population_activation.csv), [locally derived gains](../data/processed/phase2/30_common_population_activation_derived.csv), [execution receipt — private/unavailable evidence](../notes/phase2_intermediate_publication.md), [31-check ledger — private/unavailable evidence](../notes/phase2_intermediate_publication.md), [offline validator — private/unavailable evidence](../notes/phase2_intermediate_publication.md), [methodology](../notes/phase2_common_population_activation.md). All31 checks PASS; completed five-test preparation evidence reused without rerun. Checks cover schema/hash/cap, SQL29 reconciliation, nested counts, rates/drop-off/gains, additive strata and quantile ordering/window bounds. Individual chronology and exact order statistics cannot be independently recomputed from aggregate exports; reviewed SQL and prior synthetic tests establish method scope. Matching marginals do not establish atomic source snapshot identity.

One fresh mandatory Dry Run and exactly one authorized analytical execution: estimate/processed **332,489,198 bytes**, billed **333,447,168 bytes**, cap **1,073,741,824 bytes**, US, cache disabled. Job `[execution identifier omitted]`. Billed bytes do not establish monetary cost. No raw identifiers exported; privacy/public-release review remains separate. No additional analytical query occurred.

**Readiness:** recorded-open activation is ready to close within this declared recorded-data scope, pending owner review. Broader acquisition, abandonment and attempt-conversion claims remain unsupported. Next priority is separately authorized preparation of a **Normal-mode first-start→later same-numeric-level completion recorded-ID path**, reusing SQL27 evidence and testing direct level extraction, missingness, repeated starts, strict chronology and mature follow-up. Numeric level identifies a content label candidate, not an attempt. Do not execute a new query or infer completion semantics before its own review.
