# Phase 2.7 Step 2A — Joint Parameter Coverage & Level Identity: Preparation

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


2026-12-08. **Step2A executed and offline validation Completed;191,866 PASS,0 FAIL,9 NOT VERIFIED,4 NOT APPLICABLE. Step2B not started.** One historical authorized SELECT is complete; this serialization recovery used zero BigQuery calls. Earlier preparation sections below retain their original scope. Historical research checkpoint. No git add/commit/push performed: future commits belong to the user in VS Code Terminal.

## Scope and evidence review

[SQL27](../sql/phase2/27_level_identity.sql) reads `firebase-public-project.analytics_153293282.events_*`, constant suffix bounds20180612–20181003 inclusive. Main family: level_start, level_end, level_complete, level_fail, level_retry, level_reset. Additional level_up/completed_5_levels progression context and post_score scoring context have level/name keys, but their mode has not been validated; they remain separate events. `core_normal_pool` combines only the six named core events; `selected_context_pool` deliberately combines all nine for mapping diagnostics and is **not** a pure Normal-mode population. No Quickplay/board identity or Step2B work.

Reviewed existing evidence: [SQL06/CSV06](../data/processed/phase2/06_nested_schema.csv) nested typed slots on initial table; [SQL07/CSV07 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) initial-day inventory; [SQL08/CSV08](../data/processed/phase2/08_schema_consistency.csv) whole-period variants; [SQL09](../sql/phase2/09_daily_data_quality.sql)/[CSV09](../data/processed/phase2/09_daily_data_quality.csv) ID/date/name diagnostics; [SQL10](../sql/phase2/10_timestamp_quality.sql)/[CSV10](../data/processed/phase2/10_timestamp_quality.csv); [SQL11](../sql/phase2/11_duplicate_candidates.sql)/[CSV11](../data/processed/phase2/11_duplicate_candidates.csv); [CSV12 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [SQL13](../sql/phase2/13_event_parameter_coverage.sql)/[CSV13 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [SQL14](../sql/phase2/14_numeric_parameter_quality.sql)/[CSV14 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence), [event taxonomy](phase2_event_taxonomy.md), [data dictionary](phase2_data_dictionary.md), [funnel methodology](phase2_funnel_methodology.md), [metric definitions](phase2_metric_definitions.md), [BigQuery controls](phase2_bigquery.md), existing `src/floodit_bigquery.py`. Parameter coverage authority is whole-period CSV13, not the initial-day SQL07 sample. Phase1 not reread.

Existing CSV13 reports one populated slot/key, no repeated keys/conflicting/all-NULL payloads; these are snapshot diagnostics, not assumptions baked into SQL27. The query rechecks invalid cases without deleting them. Existing level/name coverage does not reveal joint missingness. No assertion about newly observed mappings or blankness is made before execution.

## Extraction and normalization contract

1. `source_events` contains one row per selected original recorded event. No ID or timestamp filter is added: SQL13/14 scan those events without such eligibility restrictions. No user identifiers or timestamp columns are selected. Identical event records remain separate input observations; no ROW_NUMBER dedup, unique-event surrogate, GROUP BY event tuple or parameter join is used in the per-event path.
2. Correlated arrays collect **all** level and level_name records independently inside the source row. Missing key gives empty array; duplicate keys give length>1. A key with all slots NULL is present, but not non-null. Unexpected STRING level or numeric level_name stays visible in quality counts. Non-null event coverage means at least one populated slot in any record of that key, including technical-invalid/conflicting records; it is deliberately different from usable coverage.
3. Technical level validity: exactly one key record, exactly one populated slot, expected numeric slot, finite/integral/representable value. INT64 retained exactly across its whole signed range. FLOAT/DOUBLE accepted only if finite, integral, abs(value)≤2^53−1 and SAFE_CAST to INT64 succeeds. This conservative safe-integer guard rejects some exactly representable larger floating values because their source precision cannot be established. It does not repair values already rounded upstream.
4. Negative integers, zero and31 are technically valid values and are **retained**, with separate counts. Their gameplay meaning remains unresolved. Numeric strings are not parsed. Conflicting slots are not merged, even if they contain numerically equal values. Duplicate keys are not resolved by first/last/ANY_VALUE. `SAFE_OFFSET(0)` only inspects a candidate; exactly-one-key and exactly-one-slot guards prevent its use for invalid rows.
5. Technical name validity: exactly one key record; exactly one STRING populated and no numeric slot; TRIM(name) is nonempty. Empty string and nonempty whitespace-only strings have separate quality counters. Whitespace/case are never modified in the stored exact name. TRIM and LOWER appear only in diagnostics and validity predicates, not name normalization or primary mapping.
6. **Raw mapping** uses a typed JSON level key (slot label plus exact typed numeric fields) and the original nonblank name on the joint technically valid subset. It is an aggregate mapping of source slot values, not a byte-for-byte reconstruction of the original event serialization. **Normalized mapping** uses the explicitly validated INT64 level and the same exact name on the identical subset. Thus a raw INT64/DOUBLE distinction can collapse without changing event mass; raw apparent many-to-one relationships may be type artifacts.
7. Coverage/parameter/numeric diagnostics retain invalid/missing rows. Only the mapping branch requires both parameters technically valid. Ratios divide by **all selected original events of the named event type**, not only key-bearing rows. Zero denominator→JSON null through SAFE_DIVIDE. SQL uses COALESCE solely to safely parse missing event_date strings; it never coalesces numeric slots for normalization. IFNULL only zero-fills absent aggregate counters in the output grid.

## CTE explanation

| CTE | Role / grain |
| --- | --- |
| event_catalog | Nine declared event labels; core-family flag; ensures zero-event coverage rows are representable |
| source_events | One selected original row; valid parsed reported_date or NULL, original event_params; fixed source bounds |
| extracted | One row per source row; correlated level/name arrays preserve key multiplicity |
| inspected | One row per source row; key-record counts, any-nonnull and any-nonblank records; guarded candidate structs |
| technical | Per-row independent valid_level/valid_name predicates; no semantic level-range filter |
| normalized | Per-row INT64, typed raw key, exact name and exclusive presence category; raw arrays remain internal |
| coverage | One row/event_name including zero-event catalog entries; counts and date/level diagnostics |
| presence | One row/event×presence category, complete9×4 grid; mutually exclusive categories |
| raw_parameters | Deliberate independent parameter-record expansion **after extraction** for SQL13/14 reconciliation; never feeds event-grain coverage/mapping |
| parameter_counts | Event×key raw records/slot counts, all-null/conflict/unexpected/blank/padding/case counters |
| numeric_slots | Every populated numeric level slot, including conflicts/duplicates; SQL14-compatible diagnostic INT64→FLOAT64 projection only |
| numeric_quality | Event×populated storage type counts, finite/negative/zero/31/fraction/NaN/Inf/unsafe-float and min/max |
| mapping_rows | Joint-valid events expanded into explicitly labelled scopes, all-period/month and raw/normalized representations |
| pair_counts | Unique scope×event×period×representation×level/name pair, weighted event frequency and date diagnostics |
| annotated_pairs | Pair rows with cardinality of both functional-dependency directions, using windows over unique pairs |
| mapping_summary | Distinct levels/names/pairs; ambiguous key counts; affected events in each direction and OR-union without double counting; hypothetical name-normalization diagnostics |
| dependency_sets | One determinant per direction: level→name or name→level; counterpart count/set and all affected event mass |
| temporal_dependencies | Month-specific dependency rows; compare sorted counterpart set with previous **observed** month, flag gaps; no fabricated absent-month observation |
| output | UNION ALL of eight aggregate row types in a common11-column schema; final SELECT orders rows, no source records exported |

## Expected output schemas and keys

No result CSV has been created. The future export is a single aggregate long table. `metrics_json` contains only aggregate counters/sets, never user IDs or event-level payload arrays. Parameter labels appear as grouped mapping keys, not individual event records.

| Common column | BigQuery type | Meaning / NULL rules |
| --- | --- | --- |
| row_type | STRING | coverage, presence, parameter_quality, numeric_quality, pair_frequency, mapping_summary, mapping_dependency, temporal_dependency |
| scope | STRING | event, core_normal_pool, selected_context_pool |
| event_name | STRING | actual event label for event scope; reserved `__CORE_NORMAL_POOL__` / `__SELECTED_CONTEXT_POOL__` for pools |
| period_kind | STRING | all_period or month; avoids NULL-month collision between different period scopes |
| reported_month | DATE, nullable | first date of reported month; NULL for all_period |
| representation | STRING | raw, normalized, not_applicable |
| direction | STRING, nullable | presence category or parameter key for diagnostics; level_to_name/name_to_level for dependencies; NULL where not applicable |
| level_key | STRING, nullable | raw typed-level JSON token or normalized integer rendered as string; NULL where not applicable |
| level_name | STRING, nullable | exact unmodified nonblank name where applicable |
| storage_type | STRING, nullable | INT64/FLOAT/DOUBLE for numeric_quality; NULL elsewhere |
| metrics_json | STRING | JSON object; parse explicitly; numbers are counts/fractions/finite extrema, Boolean flags and ISO date strings; null stays missing, not0 |

The full composite key is the first10 columns interpreted with their documented N/A NULLs. A checker should compare key tuples with NULL-aware equality, not concatenate values with an unsafe separator. Row-type-specific keys below are simpler. A zero denominator is not a0% observation. Empty mapping populations yield **no mapping rows**, not a fabricated functional-dependency PASS; coverage.joint_valid_events=0 explains absence.

| Row type | Grain / primary key beyond row_type | Expected metric JSON schema |
| --- | --- | --- |
| coverage | event_name;9 rows | `counts` object: event_name STRING, is_core_normal BOOL,17 INT64 counts listed below; ten SAFE_DIVIDE coverage FLOAT64/null fields |
| presence | event_name×direction(category);36 rows | event_count INT64; both/level_only/name_only/neither |
| parameter_quality | event_name×direction(key);18 rows | total_events, source_events_with_key, source_events_with_repeated_key, parameter_record_count, four non_null_*_count, all_null_value_count, multiple_type_value_count, unexpected_type_records, empty_string_records, whitespace_only_records, trim_would_change_records, lower_would_change_records: INT64 |
| numeric_quality | event_name×storage_type;0..27 rows, populated slots only | event_name/storage_type STRING; numeric_value_count, finite_value_count, negative_finite_count, zero_finite_count, level31_finite_count, fractional_finite_count, nan_count, infinity_count, unsafe_float_integer_range_count INT64; min/max_finite_value FLOAT64/null |
| pair_frequency | scope×event_name×period_kind×reported_month×representation×level_key×level_name | event_count, contributing_event_types, reported_dates, names_for_level, levels_for_name INT64; first/last_reported_date DATE serialized ISO/null |
| mapping_summary | scope×event_name×period_kind×reported_month×representation | dimension fields + joint_valid_events, distinct_levels, distinct_names, distinct_pairs, ambiguous_levels, ambiguous_names, events_affected_level_to_name, events_affected_name_to_level, events_affected_either, diagnostic_distinct_trimmed_names, diagnostic_distinct_lower_trimmed_names, trim_would_change_events, lower_would_change_events INT64 |
| mapping_dependency | previous dimensions×direction×determinant (level_key OR level_name) | counterpart_count, affected_events INT64; is_ambiguous BOOL; counterpart_set STRING containing JSON array of counterpart labels/typed keys |
| temporal_dependency | scope×event_name×reported_month×representation×direction×determinant | counterpart_count, affected_events INT64; counterpart_set STRING(JSON array); previous_observed_month DATE/null; previous_counterpart_set STRING/null; changed_since_previous_observed_month, has_unobserved_month_gap BOOL/null for first observed month |

Coverage count fields: total_events; level_key_events; name_key_events; joint_key_events; level_nonnull_events; name_nonnull_events; joint_nonnull_events; valid_level_events; nonblank_name_events; valid_name_events; joint_valid_events; duplicate_level_key_events; duplicate_name_key_events; invalid_reported_date_events; valid_negative_level_events; valid_zero_level_events; valid_level31_events. Coverage fraction fields: level_key_coverage, name_key_coverage, joint_key_coverage, level_nonnull_coverage, name_nonnull_coverage, joint_nonnull_coverage, valid_level_coverage, nonblank_name_coverage, valid_name_coverage, joint_valid_coverage. All fractions use total_events; `nonblank_name_events` is any nonblank raw STRING record, while `valid_name_events` additionally requires exactly one key and no conflicting/unexpected slot.

Counterpart arrays are already aggregate label sets and are serialized inside metrics_json as strings: parse the outer JSON then the nested counterpart_set if needed. No approximate quantiles are newly calculated; min/max and exact raw-slot counts enable SQL14 reconciliation without asserting identical approximate medians from different estimators/execution paths.

## Mapping and temporal interpretation

Primary names remain exact in both representations. TRIM/LOWER diagnostic distinct-name counts show how a hypothetical policy could collapse labels but do not authorize that policy. Different numeric slot types are distinct in raw keys; normalized comparisons merge types only under the technical contract. Dependencies are evaluated separately by event, pooled six-core events, and pooled nine-event context. A conflict only in the all-selected pool can reflect unsupported cross-mode/context pooling; it is not automatically a core Normal identity defect.

Temporal unit is **reported calendar month**, derived from safely parsed event_date; source bounds cover partial June and October and full July–September. Month-level dependency cardinality detects conflicting names within a month; all-period dependencies detect conflicts across months, and temporal rows compare sets in successive observed months. Month aggregation limits sparse-day noise and does not imply exact effective dates or causal “renaming”. A set change can reflect observation/population mix; an unchanged set cannot prove stable per-user content. First month flags are NULL; gaps are disclosed. Invalid reported dates contribute to all-period coverage/mapping but are excluded only from monthly mapping, with their count disclosed. Existing CSV09 expects no invalid dates; this is not used as a filter assumption.

Observed one-to-one/functional dependency, if later found, means only consistency among retained technically valid rows within the named scope/period. It does not prove global game-level identity, stable mapping across unobserved data/versions/users, success semantics, ordered gameplay progression or attempt identity. Monthly consistency cannot validate event order or attempt boundaries. No funnel conversion or sequence reconstruction is calculated.

## Offline synthetic validation

[tests/test_phase2_level_identity.py](../tests/test_phase2_level_identity.py) implements independent local bag-of-events and dependency reference models; it does not execute GoogleSQL against synthetic rows. Server-side syntax/types were checked by Dry Run; empirical results and full SQL execution behavior remain pending.

Command used:

```sh
.venv/bin/python -B -m pytest -q -p no:cacheprovider tests/test_phase2_level_identity.py tests/test_floodit_bigquery.py
```

**28 new synthetic tests PASS;11 parameter subtests PASS;22 existing offline safety-control tests PASS.** Pytest reports50 passed,11 subtests passed. Do not treat subtests, reference assertions and source properties as independent empirical samples.

| Synthetic group | Expected behavior | Actual |
| --- | --- | --- |
| Four missing-key combinations | presence categories partition all4 original events | PASS |
| Present all-NULL keys | present=True; nonnull=False; not joint-valid | PASS |
| Duplicate level/name keys, including identical values and NULL+later valid | preserved raw multiplicity, invalid for primary mapping | PASS |
| Mixed numeric storage across records | three raw keys; one normalized pair; mass3 retained | PASS |
| Conflicting numeric/name slots | any-nonnull remains true; technically invalid, never COALESCE | PASS |
| Unexpected numeric string / numeric name | no implicit parsing or stringification | PASS |
| Fractional, NaN, Inf and unsafe floating integers | rejected technically; exact INT64 above2^53 retained | PASS |
| Empty/whitespace names | present/non-null but invalid name | PASS |
| Case/padding variants | exact labels preserved, ambiguity remains | PASS |
| Level0,31,negative | technically retained and counted | PASS |
| One-to-one, one-to-many, many-to-one | correct determinant cardinalities and all affected events | PASS |
| Ambiguity in both directions | affected-either uses OR; not sum of overlapping affected counts | PASS |
| Raw-type artifact | raw many-to-one collapses after explicit numeric normalization; mass unchanged | PASS |
| Cross-event conflict | individual mappings can each pass while pooled mapping conflicts | PASS |
| Between-month / within-month changes | global/monthly ambiguity detected; no invented sequence | PASS |
| Empty denominator / empty mapping | NULL fraction; no fabricated mapping rows | PASS |
| Identical source records / irrelevant parameters | original event multiplicity3 retained; unrelated keys do not multiply source rows | PASS |
| Monthly vs all-period mass | valid-date monthly counts sum to all-period on fixture | PASS |

Python whitespace/float models cover the specified fixture cases, not every Unicode TRIM edge or every server numerical implementation. No claim is made that tests independently evaluate BigQuery on actual source events.

## Reconciliation plan — expected from existing evidence, not SQL27 results

| Event | CSV05 total | CSV13 level-key rows | CSV13 name-key rows |
| --- | ---: | ---: | ---: |
| level_start | 74417 | 74417 | 65667 |
| level_end | 54582 | 54582 | 48071 |
| level_complete | 33986 | 32714 | 32709 |
| level_fail | 17353 | 17353 | 15364 |
| level_retry | 43345 | 43345 | 40339 |
| level_reset | 8535 | 8535 | 7476 |
| level_up | 35666 | 35666 | 32709 |
| completed_5_levels | 1867 | 1867 | 1867 |
| post_score | 242051 | 242051 | 218107 |

Expected selected total **511,802** events; six-core total **232,218**. Existing marginal level/name key counts total510,530/462,309. These are comparison baselines only: joint counts, usable-name counts, mapping identities and ambiguities are **not known** before SELECT.

1. **CSV05 / SQL13 counts:** each coverage.total_events equals the matching event inventory and SQL13 total_source_events exactly. Sum across nine coverage rows=511,802. No valid-ID, timestamp or technical-parameter filter may reduce this denominator. All36 presence event counts sum per event to total_events, and “both” equals joint_key_events; joint key count lies between max(0,L+N−T) and min(L,N).
2. **SQL13 parameter parity:** each parameter_quality row matches source_events_with_key, parameter_record_count, each non_null_*_count, repeated-key-event counts, all_null_value_count and multiple_type_value_count. Those counters include duplicated/conflicting raw parameter records; technical mapping exclusions cannot reduce them. Their slot-count sum need not equal source events when invalid/conflicting data exist. Key absent vs present-all-NULL remain distinct.
3. **SQL14 raw-slot parity:** numeric_quality level counts by event×storage type must exactly match numeric_value_count, finite/negative/zero/fractional/NaN/Inf counts. Min/max compare using rel1e-12/abs1e-14 (undefined extrema NULL). No approximate quantile equality is required. Missing SQL14/27 slot rows mean no populated numeric slots, not a measured zero-valued level. SQL14 has no level31 count, so that new diagnostic cannot be independently inferred from a maximum31 alone.
4. **Coverage invariants:** joint_valid≤valid_level≤level_key≤total; joint_valid≤valid_name≤nonblank_name≤name_key≤total; joint_nonnull≤joint_key and individual nonnull counts. All fractions exactly recompute from integer counts under float tolerance. duplicate/conflict counters are not mutually exclusive and must not be added as disjoint exclusions.
5. **Mapping conservation:** for each event all-period raw and normalized pair frequencies sum to its coverage.joint_valid_events; the two representations have equal event mass even when distinct-pair counts differ. Summed all-period mapping mass of six core events equals the core pool; all nine equal selected_context_pool. Never sum event and pooled scopes together or raw and normalized together as independent populations.
6. **Dependency conservation:** each pair contributes once per chosen direction. Summed affected_events over level determinants, or over name determinants, equals pair mass separately. counterpart_count equals exact counterpart cardinality. Affected counts select every event attached to an ambiguous determinant, not just “extra” labels. OR-union≤total mass and≤sum directional affected counts.
7. **Temporal conservation:** month pair counts sum to all-period for valid reported-date rows; if invalid dates occur, reconcile the difference before interpreting mapping. Existing CSV09 expects0. First/last dates and monthly membership must agree; set changes compare previous observed month and flag missing intervening months. Across-month ambiguity can exist despite individually one-to-one monthly mappings. Do not add distinct-name/level/date counts across months.
8. **Keys/types/output safety:** common schema has11 columns; coverage9, presence36, parameter_quality18; remaining counts depend on data. All determinant/pair keys unique within their row type/scope/period/representation; NULL is N/A in keys, not a value0. JSON decodes and contains only declared aggregates and grouped parameter labels. No user IDs or event-level export. Empty mapping produces no FD success assertion.

For level_complete, existing marginals L=32,714, N=32,709, T=33,986 imply joint-key bounds **31,437..32,709**, not a known joint count. level/value equal marginal coverage from SQL13 does not establish row-level missingness overlap, and value is intentionally outside this level/name-only query. No claim that SQL27 validates level/value joint coverage is permitted.

## Preparation-stage Dry Run receipt and safety (historical)

Used unchanged `src.floodit_bigquery.create_client()` and `dry_run()` in US with cache disabled and maximum_bytes_billed=1,073,741,824. Only dry_run was imported/called; execute_query/export_results were not called. Log stored outside repository at `PUBLIC_LOCAL_ARTIFACTS/phase27_step2a_dry_run.jsonl`; receipt copied below for durable review. No billing/IAM/API/dependency settings changed.

**Estimated bytes: 948,401,168; estimated GiB: 0.883267417550087; cap:1 GiB; within limit.** This estimate is for the exact SQL fingerprint below. No safe decomposition is needed for this estimate. A future actual run remains subject to unchanged preflight/cap and separate explicit authorization; a changed SQL/source estimate must be revalidated. Dry Run does not process SELECT results or establish result row counts.

```json
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "27_level_identity.sql", "estimated_bytes": 948401168, "actual_bytes_processed": null, "actual_bytes_billed": null, "job_id": null, "status": "dry_run_succeeded"}
```

The infrastructure log has actual_bytes_processed/billed/job_id **null**, because no actual job was executed. Real SELECT executions=0; actual query processing attributable to execution=0 bytes; result CSVs=0. Estimated bytes are not billed/processed volume.

SQL27 SHA256: `fd08dacc08f5467872538e3148365da886e5503ca0929848f3895ec0e616f109`.

## Preparation-stage limits, decision and files (historical)

Technical validity≠semantic validity; one-to-one mapping in a selected recorded subset≠global level identity. Mixed-mode context pooling, missing/blank label selection, obfuscation, unknown50,000-events/day sampling, incomplete capture, identity and unobserved history constrain future interpretation. Level0/31 remain data; no level/name remapping, trimming/case normalization, deduplication, attempt reconstruction or semantic outcome classification has been performed. Unknown output cardinality, name values, joint counts, functional dependencies and monthly changes cannot be established by a byte estimate or local synthetic cases.

Created SQL27, offline synthetic tests and this preparation note. Updated funnel methodology/progress to distinguish prepared SQL/Dry Run from pending empirical validation. Existing SQL/CSV, infrastructure/dependencies/cloud/billing and Phase1 unchanged. No PowerBI files, fake CSV, new finding, git add/commit/push or Step2B. **Stop pending user authorization for actual SELECT.**

## Executed Step2A results and completed offline validation

**Current acceptance:** Joint Parameter Coverage & Level Identity Step2A completed for the executed aggregate scope. Level/game semantics and future linkage remain Requires Validation; attempt conversion remains Blocked. Step2B not started. The sections above preserve the preparation checkpoint; this section supersedes their pending-execution/result status. Immutable SQL27 retains its original PREPARATION ONLY comment, which is not the current execution status.

### Serialization failure, repair and regression evidence

Root cause: the validator completed its calculations but attempted `json.dumps(result)` with tuple-key dictionaries inside expected/actual. JSON object keys cannot carry Python composite-key structure. No BigQuery or CSV fault was involved.

The local validator now encodes non-string-key mappings as structured `entries` with separate key/value nodes. Tuples, floats and dates have explicit type tags; ordinary lists and string-key dictionaries remain distinct. Float hex preserves exact values/types/signed zero; finite/nonfinite serialization is valid JSON. Tag-like ordinary dictionaries are escaped through the mapping representation, preventing collisions. Unknown types fail explicitly. No skipkeys, separator-joined keys, repr-based key recovery, evidence removal or weakened assertions is used. Importing the validator no longer triggers validation: execution is under `main()`.

`write_registry` serializes every record, decodes the complete payload and compares its typed encoding to the original before writing; `read_registry` also validates the record count. The failure path preserves every prior record plus the FAIL record. Tests exercise tuple keys, nested dictionaries, component types (STRING/INT/FLOAT/BOOL/NULL/date/nested tuple/large INT), separator collisions, tuple/list distinction, reserved-tag collisions, exact float/signed-zero/nonfinite round trips, all four statuses, duplicate records, plain/gzip files, corrupt counts, unsupported types and fail-fast evidence preservation.

**12 new regression tests PASS;28 existing parameter/mapping synthetic tests PASS;22 mock infrastructure tests PASS;11 parameter subtests PASS.** Pytest reports62 passed,11 subtests passed. These offline tests are separate from data assertions; fixtures are not empirical findings.

### Full validation registry and reproducibility

[Full registry: expected, actual, status, source — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence), compressed JSON with codec `phase2.lossless.v1`. Compression changes storage size only; no validation records are dropped. **191,879 records:191,866 PASS;0 FAIL;9 NOT VERIFIED;4 NOT APPLICABLE.** The many repeated per-row assertions are not independent source properties or a statistical accuracy percentage.

Reproduce using unchanged CSVs and existing .venv, without cloud clients:

```sh
.venv/bin/python -B -m pytest -q -p no:cacheprovider tests/test_phase2_level_identity_registry.py tests/test_phase2_level_identity.py tests/test_floodit_bigquery.py
.venv/bin/python -B scripts/validate_phase2_level_identity.py
```

[Offline validator](../scripts/validate_phase2_level_identity.py) writes a complete plain JSON copy to `PUBLIC_LOCAL_ARTIFACTS/phase27_step2a_validation.json` and the durable compressed registry above. Restore typed expected/actual with:

```python
from scripts.validate_phase2_level_identity import read_registry
r = read_registry('unavailable:phase2_level_identity_validation_registry.json.gz')
print(r['status_counts'], len(r['checks']))
# r['checks'][i] retains record_id, group, expected, actual, status and source.
# Composite dictionaries have their original tuple keys after decoding.
```

CSV27 checksum before and after **identical**:
`75e926f93aa2d58eaf89a20bc53a0d1aeba9a82431db365b9e6c09dbdcf9ba05`.

Registry SHA256: `54e51c680e7f2523df1b4d73ab111ecff5d708c5e56bfb8672ebbad689952181`.

### Reconciliation / conservation result

| Check | Expected | Actual | Result |
| --- | --- | --- | --- |
| CSV27 output schema |11 columns, aggregate-only |11; no raw identifiers/event rows | PASS schema/construction; raw-grain independence limited below |
| Output records |data-dependent; unique first10-column composite keys |17,109 unique rows | PASS |
| Coverage / presence / parameter-quality grids |9 /36 /18 |9 /36 /18 | PASS |
| CSV05/13 selected baseline |511,802; core232,218 |511,802; core232,218 | PASS exact |
| SQL13 parity |18 event/key populations;180 raw-counter comparisons |all exact; individual coverage and records/slots preserved | PASS |
| SQL14 parity |16 populated event/type cells;112 count comparisons,32 extrema comparisons |all exact counts; extrema within rel1e-12/abs1e-14 | PASS |
| Numeric slot conservation |27 event/type combinations |all reconcile, including absent FLOAT slots | PASS |
| Presence categories |four disjoint categories sum to each event total |all nine conserve | PASS |
| Mapping pair mass |joint-valid coverage, raw=normalized |all18 event/representation comparisons exact | PASS |
| Event→pool pair mass |sum matching constituent event pairs |all24 scope/period/representation comparisons exact | PASS |
| Monthly→all-period pair mass |same pairs and counts with valid dates |all22 comparisons exact; invalid dates0 | PASS |
| Summary reconstruction |132 mapping summaries from3,626 pair rows |all1,716 summary-field comparisons exact | PASS |
| Dependencies |7,252 rows reconstructed from pair sets |cardinality, counterpart sets and affected masses agree | PASS |
| Temporal |6,020 monthly dependency rows |previous-observed sets/dates, change and gap flags independently agree | PASS |
| Numeric-to-valid anomaly counts |0/31/negative counts per event |all27 comparisons exact | PASS |
| CSV checksum |identical before/after offline processing |identical SHA256 | PASS |

Observed output row counts: coverage9, presence36, parameter_quality18, numeric_quality16, pair_frequency3,626, mapping_summary132, mapping_dependency7,252, temporal_dependency6,020. Integer counts require exact equality; floating comparisons use rel1e-12/abs1e-14. No approximate quantiles were added or silently compared.

### Individual and joint coverage

Each coverage denominator is the original selected event count. In this snapshot individual key/non-null/technical-valid counts coincide for numeric level; name key/non-null/nonblank/technical-valid also coincide. Joint key/non-null/technical-valid counts coincide as an **observed result**, not as interchangeable definitions: technical-invalid values would break those equalities.

| Event | Total | Level key/non-null/valid | Name key/non-null/nonblank/valid | Joint keys | Joint non-null | Joint valid | Level coverage % | Joint valid % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| level_start | 74417 | 74417 | 65667 | 65667 | 65667 | 65667 | 100.000000 | 88.241934 |
| level_end | 54582 | 54582 | 48071 | 48071 | 48071 | 48071 | 100.000000 | 88.071159 |
| level_complete | 33986 | 32714 | 32709 | 32709 | 32709 | 32709 | 96.257282 | 96.242570 |
| level_fail | 17353 | 17353 | 15364 | 15364 | 15364 | 15364 | 100.000000 | 88.538005 |
| level_retry | 43345 | 43345 | 40339 | 40339 | 40339 | 40339 | 100.000000 | 93.064944 |
| level_reset | 8535 | 8535 | 7476 | 7476 | 7476 | 7476 | 100.000000 | 87.592267 |
| level_up | 35666 | 35666 | 32709 | 32709 | 32709 | 32709 | 100.000000 | 91.709191 |
| completed_5_levels | 1867 | 1867 | 1867 | 1867 | 1867 | 1867 | 100.000000 | 100.000000 |
| post_score | 242051 | 242051 | 218107 | 218107 | 218107 | 218107 | 100.000000 | 90.107870 |

Individual name coverage equals the final column in this observed dataset; all individual non-null and valid rates reproduce from the shown counts. Selected pool: level-key/non-null/valid510,530/511,802=99.751466%; name and joint key/non-null/valid462,309/511,802=90.329659%. Core pool: level230,946/232,218=99.452239%; name/joint209,626/232,218=90.271211%. A pooled coverage rate here is locally recomputed from disjoint event-row counts; it is not a user share.

| Event | Both | Level only | Name only | Neither | Not joint-valid |
| --- | ---: | ---: | ---: | ---: | ---: |
| level_start | 65667 | 8750 | 0 | 0 | 8750 |
| level_end | 48071 | 6511 | 0 | 0 | 6511 |
| level_complete | 32709 | 5 | 0 | 1272 | 1277 |
| level_fail | 15364 | 1989 | 0 | 0 | 1989 |
| level_retry | 40339 | 3006 | 0 | 0 | 3006 |
| level_reset | 7476 | 1059 | 0 | 0 | 1059 |
| level_up | 32709 | 2957 | 0 | 0 | 2957 |
| completed_5_levels | 1867 | 0 | 0 | 0 | 0 |
| post_score | 218107 | 23944 | 0 | 0 | 23944 |

Totals: both462,309; level-only48,221; name-only0; neither1,272. Not joint-valid49,493 (9.670341%) overall;22,592 (9.728789%) core. For level_complete the joint result is now32,709:5 rows have level without name and1,272 have neither level nor name. This resolves level/name joint missingness only; SQL27 never selected `value`, so it does not prove the same rows also lack value or validate historical level/value joint shorthand in F19.

### Technical diagnostics and storage-related selection

Across972,839 extracted target parameter records: duplicate keys0, all-NULL values0, conflicting slots0, unexpected storage types0, empty names0, whitespace-only names0, trimming/case-change counts0. Numeric level slots:INT64 48,216;DOUBLE462,314;FLOAT0. All510,530 present numeric levels are finite, integral and technically valid; negative/fractional/NaN/Inf/unsafe-float counts0. These zeros describe inspected keys/records in this snapshot, not general source cleanliness.

| Event | Source INT64 level | Source DOUBLE level | Joint-valid INT64 | Joint-valid DOUBLE | DOUBLE with missing name |
| --- | ---: | ---: | ---: | ---: | ---: |
| level_start | 8750 | 65667 | 0 | 65667 | 0 |
| level_end | 6511 | 48071 | 0 | 48071 | 0 |
| level_complete | 0 | 32714 | 0 | 32709 | 5 |
| level_fail | 1989 | 15364 | 0 | 15364 | 0 |
| level_retry | 3006 | 40339 | 0 | 40339 | 0 |
| level_reset | 1059 | 7476 | 0 | 7476 | 0 |
| level_up | 2957 | 32709 | 0 | 32709 | 0 |
| completed_5_levels | 0 | 1867 | 0 | 1867 | 0 |
| post_score | 23944 | 218107 | 0 | 218107 | 0 |

**All462,309 joint-valid records have DOUBLE level.** No INT64 level has a joint-valid name. All present names are technically valid, so combining raw-pair storage support with source counts establishes an exact observed association:48,216 INT64-level records lack level_name; five additional DOUBLE-level records lack a name;1,272 records lack level entirely and also lack name. The five DOUBLE cases are level_complete rows. DOUBLE joint-valid coverage=462,309/462,314=99.998918%; INT64 joint-valid coverage=0/48,216=0% is a measured coverage result. The INT64 **functional-dependency denominator**, however, is0 and its ambiguity share is NOT APPLICABLE, not0%.

This storage association does not establish a causal mechanism or missing-at-random process. No row-level user/version history or full numeric-level histogram on unnamed rows is available. The exact numeric levels of the five unnamed DOUBLE completion rows cannot be recovered. Neither nearest-event inference nor global name filling is performed. Because no joint-valid INT64 row is present, the observed equal raw/normalized cardinalities do not empirically test mixed-type linkage; mixed-type behavior is covered only by synthetic cases.

| Diagnostic value | Event | All technically valid level rows | Joint-valid named rows | Meaning |
| --- | --- | ---: | ---: | --- |
|0 | level_end |143 |142 | one unnamed numeric observation; value retained |
|0 | level_fail |143 |142 | same counts do not prove the same play episode |
|0 | post_score |206,387 |185,400 | do not infer mode or success from0 |
|31 | level_retry |185 |184 | one unnamed observation; do not infer unlock/new attempt |

Zero/31 values are retained. The joint-valid core pool spans0..31; event-specific support differs. For example, joint-valid level_fail has30 levels including0 but no21. This says nothing about whether an unnamed level_fail21 occurred.

### Raw / normalized cardinality and both dependency directions

All rows below refer to **joint-valid records only**, use all-period scope, and have positive denominators. Raw and normalized have the same counts because all those records use DOUBLE, not because normalization repaired an observed conflict. Counts in event-specific, core and context scopes overlap by design and cannot be summed.

| Scope / event | Joint-valid rows | Raw levels/names/pairs | Normalized levels/names/pairs | Ambiguous level→name / name→level | Affected shares L→N / N→L |
| --- | ---: | --- | --- | --- | --- |
| event: level_start | 65667 | 30/30/30 | 30/30/30 | 0 / 0 | 0.000000% / 0.000000% |
| event: level_end | 48071 | 31/31/31 | 31/31/31 | 0 / 0 | 0.000000% / 0.000000% |
| event: level_complete | 32709 | 30/30/30 | 30/30/30 | 0 / 0 | 0.000000% / 0.000000% |
| event: level_fail | 15364 | 30/30/30 | 30/30/30 | 0 / 0 | 0.000000% / 0.000000% |
| event: level_retry | 40339 | 31/31/31 | 31/31/31 | 0 / 0 | 0.000000% / 0.000000% |
| event: level_reset | 7476 | 30/30/30 | 30/30/30 | 0 / 0 | 0.000000% / 0.000000% |
| event: level_up | 32709 | 30/30/30 | 30/30/30 | 0 / 0 | 0.000000% / 0.000000% |
| event: completed_5_levels | 1867 | 1/1/1 | 1/1/1 | 0 / 0 | 0.000000% / 0.000000% |
| event: post_score | 218107 | 31/31/31 | 31/31/31 | 0 / 0 | 0.000000% / 0.000000% |
| core_normal_pool: __CORE_NORMAL_POOL__ | 209626 | 32/32/32 | 32/32/32 | 0 / 0 | 0.000000% / 0.000000% |
| selected_context_pool: __SELECTED_CONTEXT_POOL__ | 462309 | 32/32/32 | 32/32/32 | 0 / 0 | 0.000000% / 0.000000% |

Every observed normalized pair has exact label `level_N` for its numeric N. Both directions are one-to-one within every exported event/pool/all-period/month scope; all132 mapping summaries have zero ambiguous determinant counts and zero affected-event shares. Thus core affected shares=0/209,626 in each direction; context0/462,309. No name/case/whitespace change was required. Functional consistency is not global identity or attempt identity, and context pooling does not confirm the real mode of level_up/milestone/post_score.

All nine event types have nonempty all-period joint-valid populations. This distinguishes their measured zero ambiguity from empty-subset cases. For an absent month/determinant or INT64 joint-valid subset, no mapping row/FD success claim is created. Do not copy the core/context map onto49,493 excluded records as empirically verified truth.

### Temporal mapping diagnostics

| Reported month | Core joint-valid rows | Core levels/names/pairs | Context joint-valid rows | Context levels/names/pairs | Ambiguous directions / observed set changes |
| --- | ---: | --- | ---: | --- | --- |
| 2018-06 | 34344 | 32/32/32 | 73511 | 32/32/32 | 0 / 0 |
| 2018-07 | 61579 | 32/32/32 | 127220 | 32/32/32 | 0 / 0 |
| 2018-08 | 61935 | 32/32/32 | 137975 | 32/32/32 | 0 / 0 |
| 2018-09 | 48392 | 32/32/32 | 113543 | 32/32/32 | 0 / 0 |
| 2018-10 | 3376 | 32/32/32 | 10060 | 32/32/32 | 0 / 0 |

The raw/normalized temporal export has6,020 rows:1,232 first observed determinant-months with NULL previous/change/gap fields;4,788 comparable observations;0 changed observed counterpart sets. These counts repeat directions and representations and are not independent events or rename tests. All reported months have nonempty event-level populations, but individual determinant-months can be absent.

**Eight gap-flag rows** correspond to level_fail levels11 and22: August2018 compares with the previous **observed** month June2018, not July. The same issue is represented in both directions and both raw/normalized forms. July has no joint-valid level_fail mapping for those determinants; its actual counterpart sets and unnamed event distribution remain NOT VERIFIED. August frequencies are3 named level11 events and1 named level22 event, counted once by the normalized level→name view, not eight separate changes. Core/context pools show32 pairs each month, which cannot fill the missing event-specific observations.

Zero set changes mean no differences among observed comparisons. They do not prove absence of renaming, stable per-user content, complete capture or unchanged unobserved calendar-month mappings. Month-level aggregates do not reveal exact chronology or event sequences.

### NOT VERIFIED and NOT APPLICABLE register entries

| Status | Property | Why unavailable / inapplicable |
| --- | --- | --- |
| NOT VERIFIED | independent source-event grain preservation | SQL construction and aggregate conservation only; no local raw source rows |
| NOT VERIFIED | level identity on missing-name records | no name exists on excluded records; joint-valid mapping cannot supply missing identity |
| NOT VERIFIED | within-INT64 level-by-name mapping | no such pairs in CSV27; numeric marginal coverage does not establish missing names |
| NOT VERIFIED | full excluded-level distribution | only marginal counts, extrema, selected anomaly counts and joint-valid pairs exist; full histogram and five unnamed DOUBLE completion levels unavailable |
| NOT VERIFIED | within-month exact mapping chronology | monthly aggregates have no event sequence or exact change chronology |
| NOT VERIFIED | unobserved calendar-month counterpart sets | previous-observed-month comparison does not populate missing calendar months |
| NOT VERIFIED | global level or attempt identity | conditional recorded mapping only; no attempt identifiers or semantic ground truth |
| NOT VERIFIED | capture representativeness and missingness mechanism | unknown sampling/obfuscation; storage association does not establish cause |
| NOT VERIFIED | user/version composition of mapping coverage | these dimensions are absent from aggregate SQL27 export |
| NOT APPLICABLE | empirical empty whole-event joint-valid population | all nine event types have nonempty joint-valid all-period populations; empty handling remains synthetic |
| NOT APPLICABLE | empirical INT64 joint-valid functional dependency | INT64 joint-valid population is empty; no empirical FD percentage or zero-ambiguity assertion applies |
| NOT APPLICABLE | counterpart change on first observed month | no previous observation; change flag must be NULL, not a measured unchanged set |
| NOT APPLICABLE | approximate quantile reconciliation | SQL27 exports no approximate numeric quantiles; counts and extrema are reconciled |

Structural/conservation PASS is distinct from an independent raw-event reconstruction. Raw user identities, event order, user/version composition, full excluded-level distributions, source representativeness, global content identity and attempts are not independently validated by these aggregates.

### Preliminary linkage decision

**Normalized numeric level is a technically usable candidate content attribute for future event-level investigation, with Requires Validation interpretation.** Normal start level coverage is74,417/74,417; requiring a joint-valid name would select65,667 and exclude8,750 starts (11.758066%). Future linkage design should disclose numeric-only versus joint-valid eligibility and sensitivity, rather than silently treating named records as representative.

Use mode/context, normalized level, recorded order, episode boundaries, repeats and ambiguity rules together only after their separate validation. Same level can recur across many starts/outcomes; level/name equality cannot identify a unique attempt or assign an outcome to one start. No map-based imputation, attempt reconstruction or Step2B has been performed. Existing funnel user paths remain Requires Validation; substantive attempt conversion remains Blocked.

### Historical execution and this offline recovery

The already authorized execution performed exactly one SELECT after mandatory preflight, US/cache disabled/cap1GiB. Historical execution log (no additional calls during recovery):

```json
[
  {
    "timestamp_utc": "2026-12-08",
    "request_id": "REDACTED_EXECUTION_ID",
    "sql_file": "27_level_identity.sql",
    "estimated_bytes": 948401168,
    "actual_bytes_processed": null,
    "actual_bytes_billed": null,
    "job_id": null,
    "status": "dry_run_succeeded"
  },
  {
    "timestamp_utc": "2026-12-08",
    "request_id": "REDACTED_EXECUTION_ID",
    "sql_file": "27_level_identity.sql",
    "estimated_bytes": 948401168,
    "actual_bytes_processed": null,
    "actual_bytes_billed": null,
    "job_id": null,
    "status": "execution_submitting"
  },
  {
    "timestamp_utc": "2026-12-08",
    "request_id": "REDACTED_EXECUTION_ID",
    "sql_file": "27_level_identity.sql",
    "estimated_bytes": 948401168,
    "actual_bytes_processed": 948401168,
    "actual_bytes_billed": 948961280,
    "job_id": "REDACTED_EXECUTION_ID",
    "status": "execution_succeeded"
  }
]
```

Historical estimate/processed948,401,168 bytes (0.883267417550087GiB); billed948,961,280 bytes. Billed bytes are recorded volume, not a monetary charge estimate. Job `REDACTED_EXECUTION_ID`. SQL fingerprint and CSV fingerprint match the original execution receipt. Only local serialization/reporting failed; no replacement export was made.

**This recovery: BigQuery SELECT0; Dry Run0; additional processed bytes0; exports0.** Existing SQL27/all prior SQL/CSV, infrastructure/dependencies and Phase1 unchanged; no PowerBI, Step2B, attempts or git add/commit/push. Completed documents and F56/F57 are conditional evidence findings; F01–F55 remain verbatim. Stop awaiting user review; git commit belongs to the user.

## Complete reviewed SQL27

```sql
-- Phase 2.7 Step 2A PREPARATION ONLY: joint level/name coverage and identity.
-- Source-event grain preserved through normalized: no ID/timestamp deduplication.
-- Core Normal family has six unsuffixed events. Three mode-unknown context
-- events are separate; selected_context_pool is NOT a pure Normal population.
-- Names remain exact. TRIM/LOWER are diagnostic only. Levels 0/31/negative
-- remain if technically valid; technical validity is not semantic validity.
-- Aggregate-only long output; JSON contains aggregate metrics, never user IDs.
WITH event_catalog AS (
  SELECT event_name, event_name IN (
    'level_start','level_end','level_complete','level_fail','level_retry','level_reset'
  ) AS is_core_normal
  FROM UNNEST(['level_start','level_end','level_complete','level_fail',
    'level_retry','level_reset','level_up','completed_5_levels','post_score']) event_name
), source_events AS (
  SELECT event_name,
    IF(REGEXP_CONTAINS(COALESCE(event_date, ''), r'^[0-9]{8}$'),
      SAFE.PARSE_DATE('%Y%m%d', event_date), NULL) AS reported_date,
    event_params
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
    AND event_name IN ('level_start','level_end','level_complete','level_fail',
      'level_retry','level_reset','level_up','completed_5_levels','post_score')
), extracted AS (
  -- Correlated arrays preserve every original row, including empty/duplicate keys.
  SELECT event_name, reported_date,
    ARRAY(SELECT AS STRUCT p.value.* FROM UNNEST(event_params) p
      WHERE p.key = 'level') AS levels,
    ARRAY(SELECT AS STRUCT p.value.* FROM UNNEST(event_params) p
      WHERE p.key = 'level_name') AS names
  FROM source_events
), inspected AS (
  SELECT *, ARRAY_LENGTH(levels) AS level_key_records,
    ARRAY_LENGTH(names) AS name_key_records,
    (SELECT COUNTIF(v.string_value IS NOT NULL OR v.int_value IS NOT NULL
      OR v.float_value IS NOT NULL OR v.double_value IS NOT NULL)
      FROM UNNEST(levels) v) AS level_nonnull_records,
    (SELECT COUNTIF(v.string_value IS NOT NULL OR v.int_value IS NOT NULL
      OR v.float_value IS NOT NULL OR v.double_value IS NOT NULL)
      FROM UNNEST(names) v) AS name_nonnull_records,
    (SELECT COUNTIF(v.string_value IS NOT NULL AND TRIM(v.string_value) != '')
      FROM UNNEST(names) v) AS name_nonblank_records,
    levels[SAFE_OFFSET(0)] AS l, names[SAFE_OFFSET(0)] AS n
  FROM extracted
), technical AS (
  SELECT *,
    level_key_records = 1 AND
    (CAST(l.string_value IS NOT NULL AS INT64) + CAST(l.int_value IS NOT NULL AS INT64)
      + CAST(l.float_value IS NOT NULL AS INT64) + CAST(l.double_value IS NOT NULL AS INT64)) = 1
    AND l.string_value IS NULL AND (
      l.int_value IS NOT NULL OR
      (l.float_value IS NOT NULL AND NOT IS_NAN(l.float_value) AND NOT IS_INF(l.float_value)
        AND l.float_value = TRUNC(l.float_value)
        AND ABS(l.float_value) <= 9007199254740991
        AND SAFE_CAST(l.float_value AS INT64) IS NOT NULL) OR
      (l.double_value IS NOT NULL AND NOT IS_NAN(l.double_value) AND NOT IS_INF(l.double_value)
        AND l.double_value = TRUNC(l.double_value)
        AND ABS(l.double_value) <= 9007199254740991
        AND SAFE_CAST(l.double_value AS INT64) IS NOT NULL)
    ) AS valid_level,
    name_key_records = 1 AND n.string_value IS NOT NULL
      AND n.int_value IS NULL AND n.float_value IS NULL AND n.double_value IS NULL
      AND TRIM(n.string_value) != '' AS valid_name
  FROM inspected
), normalized AS (
  SELECT *,
    CASE WHEN valid_level THEN CASE
      WHEN l.int_value IS NOT NULL THEN l.int_value
      WHEN l.float_value IS NOT NULL THEN SAFE_CAST(l.float_value AS INT64)
      WHEN l.double_value IS NOT NULL THEN SAFE_CAST(l.double_value AS INT64)
    END END AS normalized_level,
    IF(valid_name, n.string_value, NULL) AS exact_level_name,
    CASE WHEN valid_level THEN TO_JSON_STRING(STRUCT(
      CASE WHEN l.int_value IS NOT NULL THEN 'INT64'
        WHEN l.float_value IS NOT NULL THEN 'FLOAT' ELSE 'DOUBLE' END AS storage_type,
      l.int_value AS int_value, l.float_value AS float_value,
      l.double_value AS double_value)) END AS raw_level_key,
    CASE WHEN level_key_records > 0 AND name_key_records > 0 THEN 'both'
      WHEN level_key_records > 0 THEN 'level_only'
      WHEN name_key_records > 0 THEN 'name_only' ELSE 'neither' END AS presence_category
  FROM technical
), coverage AS (
  SELECT c.event_name, c.is_core_normal,
    COUNTIF(p.event_name IS NOT NULL) AS total_events,
    COUNTIF(level_key_records > 0) AS level_key_events,
    COUNTIF(name_key_records > 0) AS name_key_events,
    COUNTIF(level_key_records > 0 AND name_key_records > 0) AS joint_key_events,
    COUNTIF(level_nonnull_records > 0) AS level_nonnull_events,
    COUNTIF(name_nonnull_records > 0) AS name_nonnull_events,
    COUNTIF(level_nonnull_records > 0 AND name_nonnull_records > 0) AS joint_nonnull_events,
    COUNTIF(valid_level) AS valid_level_events,
    COUNTIF(name_nonblank_records > 0) AS nonblank_name_events,
    COUNTIF(valid_name) AS valid_name_events,
    COUNTIF(valid_level AND valid_name) AS joint_valid_events,
    COUNTIF(level_key_records > 1) AS duplicate_level_key_events,
    COUNTIF(name_key_records > 1) AS duplicate_name_key_events,
    COUNTIF(p.event_name IS NOT NULL AND reported_date IS NULL) AS invalid_reported_date_events,
    COUNTIF(normalized_level < 0) AS valid_negative_level_events,
    COUNTIF(normalized_level = 0) AS valid_zero_level_events,
    COUNTIF(normalized_level = 31) AS valid_level31_events
  FROM event_catalog c LEFT JOIN normalized p USING (event_name)
  GROUP BY c.event_name, c.is_core_normal
), presence AS (
  SELECT c.event_name, category,
    COUNTIF(p.event_name IS NOT NULL) AS event_count
  FROM event_catalog c CROSS JOIN UNNEST(['both','level_only','name_only','neither']) category
  LEFT JOIN normalized p ON p.event_name = c.event_name AND p.presence_category = category
  GROUP BY c.event_name, category
), raw_parameters AS (
  -- Expansion is confined to the independent SQL13/14 reconciliation branch.
  SELECT event_name, 'level' AS parameter_key, v.*
  FROM extracted CROSS JOIN UNNEST(levels) v
  UNION ALL
  SELECT event_name, 'level_name' AS parameter_key, v.*
  FROM extracted CROSS JOIN UNNEST(names) v
), parameter_counts AS (
  SELECT event_name, parameter_key, COUNT(*) AS parameter_record_count,
    COUNTIF(string_value IS NOT NULL) AS string_values,
    COUNTIF(int_value IS NOT NULL) AS int_values,
    COUNTIF(float_value IS NOT NULL) AS float_values,
    COUNTIF(double_value IS NOT NULL) AS double_values,
    COUNTIF(string_value IS NULL AND int_value IS NULL
      AND float_value IS NULL AND double_value IS NULL) AS all_null_records,
    COUNTIF(CAST(string_value IS NOT NULL AS INT64) + CAST(int_value IS NOT NULL AS INT64)
      + CAST(float_value IS NOT NULL AS INT64) + CAST(double_value IS NOT NULL AS INT64) > 1)
      AS conflicting_slot_records,
    COUNTIF((parameter_key = 'level' AND string_value IS NOT NULL) OR
      (parameter_key = 'level_name' AND (int_value IS NOT NULL
        OR float_value IS NOT NULL OR double_value IS NOT NULL))) AS unexpected_type_records,
    COUNTIF(string_value = '') AS empty_string_records,
    COUNTIF(string_value != '' AND TRIM(string_value) = '') AS whitespace_only_records,
    COUNTIF(string_value IS NOT NULL AND string_value != TRIM(string_value)) AS trim_would_change_records,
    COUNTIF(string_value IS NOT NULL AND string_value != LOWER(string_value)) AS lower_would_change_records
  FROM raw_parameters GROUP BY event_name, parameter_key
), numeric_slots AS (
  -- EXACT SQL14 slot population, including duplicate keys and conflicting slots.
  -- INT64 -> FLOAT64 is diagnostic only; normalization above preserves INT64.
  SELECT event_name, slot.storage_type, slot.x
  FROM raw_parameters p CROSS JOIN UNNEST([
    STRUCT('INT64' AS storage_type, CAST(int_value AS FLOAT64) AS x),
    STRUCT('FLOAT', float_value), STRUCT('DOUBLE', double_value)
  ]) slot WHERE parameter_key = 'level' AND slot.x IS NOT NULL
), numeric_quality AS (
  SELECT event_name, storage_type, COUNT(*) AS numeric_value_count,
    COUNTIF(NOT IS_NAN(x) AND NOT IS_INF(x)) AS finite_value_count,
    COUNTIF(NOT IS_NAN(x) AND NOT IS_INF(x) AND x < 0) AS negative_finite_count,
    COUNTIF(NOT IS_NAN(x) AND NOT IS_INF(x) AND x = 0) AS zero_finite_count,
    COUNTIF(NOT IS_NAN(x) AND NOT IS_INF(x) AND x = 31) AS level31_finite_count,
    COUNTIF(NOT IS_NAN(x) AND NOT IS_INF(x) AND x != TRUNC(x)) AS fractional_finite_count,
    COUNTIF(IS_NAN(x)) AS nan_count, COUNTIF(IS_INF(x)) AS infinity_count,
    COUNTIF(storage_type != 'INT64' AND NOT IS_NAN(x) AND NOT IS_INF(x)
      AND ABS(x) > 9007199254740991) AS unsafe_float_integer_range_count,
    MIN(IF(NOT IS_NAN(x) AND NOT IS_INF(x), x, NULL)) AS min_finite_value,
    MAX(IF(NOT IS_NAN(x) AND NOT IS_INF(x), x, NULL)) AS max_finite_value
  FROM numeric_slots GROUP BY event_name, storage_type
), mapping_rows AS (
  -- Only now expand scopes/periods/representations, after per-event validity.
  SELECT e.event_name AS source_event_name, e.reported_date,
    d.scope, d.scope_event_name AS event_name, period.period_kind, period.reported_month,
    rep.representation, rep.level_key, e.exact_level_name AS level_name
  FROM normalized e JOIN event_catalog c USING (event_name)
  CROSS JOIN UNNEST([
    STRUCT('event' AS scope, e.event_name AS scope_event_name, TRUE AS included),
    STRUCT('core_normal_pool', '__CORE_NORMAL_POOL__', c.is_core_normal),
    STRUCT('selected_context_pool', '__SELECTED_CONTEXT_POOL__', TRUE)
  ]) d
  CROSS JOIN UNNEST([
    STRUCT('all_period' AS period_kind, CAST(NULL AS DATE) AS reported_month),
    STRUCT('month', DATE_TRUNC(e.reported_date, MONTH))
  ]) period
  CROSS JOIN UNNEST([
    STRUCT('raw' AS representation, e.raw_level_key AS level_key),
    STRUCT('normalized', CAST(e.normalized_level AS STRING))
  ]) rep
  WHERE e.valid_level AND e.valid_name AND d.included
    AND (period.period_kind = 'all_period' OR e.reported_date IS NOT NULL)
), pair_counts AS (
  SELECT scope, event_name, period_kind, reported_month, representation, level_key, level_name,
    COUNT(*) AS event_count, COUNT(DISTINCT source_event_name) AS contributing_event_types,
    COUNT(DISTINCT reported_date) AS reported_dates,
    MIN(reported_date) AS first_reported_date, MAX(reported_date) AS last_reported_date
  FROM mapping_rows GROUP BY scope, event_name, period_kind, reported_month,
    representation, level_key, level_name
), annotated_pairs AS (
  SELECT *,
    COUNT(*) OVER (PARTITION BY scope, event_name, period_kind, reported_month,
      representation, level_key) AS names_for_level,
    COUNT(*) OVER (PARTITION BY scope, event_name, period_kind, reported_month,
      representation, level_name) AS levels_for_name
  FROM pair_counts
), mapping_summary AS (
  SELECT scope, event_name, period_kind, reported_month, representation,
    SUM(event_count) AS joint_valid_events,
    COUNT(DISTINCT level_key) AS distinct_levels,
    COUNT(DISTINCT level_name) AS distinct_names, COUNT(*) AS distinct_pairs,
    COUNT(DISTINCT IF(names_for_level > 1, level_key, NULL)) AS ambiguous_levels,
    COUNT(DISTINCT IF(levels_for_name > 1, level_name, NULL)) AS ambiguous_names,
    SUM(IF(names_for_level > 1, event_count, 0)) AS events_affected_level_to_name,
    SUM(IF(levels_for_name > 1, event_count, 0)) AS events_affected_name_to_level,
    SUM(IF(names_for_level > 1 OR levels_for_name > 1, event_count, 0)) AS events_affected_either,
    COUNT(DISTINCT TRIM(level_name)) AS diagnostic_distinct_trimmed_names,
    COUNT(DISTINCT LOWER(TRIM(level_name))) AS diagnostic_distinct_lower_trimmed_names,
    SUM(IF(level_name != TRIM(level_name), event_count, 0)) AS trim_would_change_events,
    SUM(IF(level_name != LOWER(level_name), event_count, 0)) AS lower_would_change_events
  FROM annotated_pairs GROUP BY scope, event_name, period_kind, reported_month, representation
), dependency_sets AS (
  SELECT scope, event_name, period_kind, reported_month, representation,
    'level_to_name' AS direction, level_key, CAST(NULL AS STRING) AS level_name,
    COUNT(*) AS counterpart_count, SUM(event_count) AS affected_events,
    TO_JSON_STRING(ARRAY_AGG(level_name ORDER BY level_name)) AS counterpart_set
  FROM pair_counts GROUP BY scope, event_name, period_kind, reported_month, representation, level_key
  UNION ALL
  SELECT scope, event_name, period_kind, reported_month, representation,
    'name_to_level', CAST(NULL AS STRING), level_name,
    COUNT(*), SUM(event_count), TO_JSON_STRING(ARRAY_AGG(level_key ORDER BY level_key))
  FROM pair_counts GROUP BY scope, event_name, period_kind, reported_month, representation, level_name
), temporal_dependencies AS (
  SELECT *, LAG(reported_month) OVER w AS previous_observed_month,
    LAG(counterpart_set) OVER w AS previous_counterpart_set
  FROM dependency_sets WHERE period_kind = 'month'
  WINDOW w AS (PARTITION BY scope, event_name, representation, direction, level_key, level_name
    ORDER BY reported_month)
), output AS (
  SELECT 'coverage' AS row_type, 'event' AS scope, event_name,
    'all_period' AS period_kind, CAST(NULL AS DATE) AS reported_month,
    'not_applicable' AS representation, CAST(NULL AS STRING) AS direction,
    CAST(NULL AS STRING) AS level_key, CAST(NULL AS STRING) AS level_name,
    CAST(NULL AS STRING) AS storage_type,
    TO_JSON_STRING(STRUCT(c AS counts,
      SAFE_DIVIDE(level_key_events,total_events) AS level_key_coverage,
      SAFE_DIVIDE(name_key_events,total_events) AS name_key_coverage,
      SAFE_DIVIDE(joint_key_events,total_events) AS joint_key_coverage,
      SAFE_DIVIDE(level_nonnull_events,total_events) AS level_nonnull_coverage,
      SAFE_DIVIDE(name_nonnull_events,total_events) AS name_nonnull_coverage,
      SAFE_DIVIDE(joint_nonnull_events,total_events) AS joint_nonnull_coverage,
      SAFE_DIVIDE(valid_level_events,total_events) AS valid_level_coverage,
      SAFE_DIVIDE(nonblank_name_events,total_events) AS nonblank_name_coverage,
      SAFE_DIVIDE(valid_name_events,total_events) AS valid_name_coverage,
      SAFE_DIVIDE(joint_valid_events,total_events) AS joint_valid_coverage)) AS metrics_json
  FROM coverage c
  UNION ALL
  SELECT 'presence','event',event_name,'all_period',NULL,'not_applicable',category,NULL,NULL,NULL,
    TO_JSON_STRING(STRUCT(event_count)) FROM presence
  UNION ALL
  SELECT 'parameter_quality','event',c.event_name,'all_period',NULL,'not_applicable',k,NULL,NULL,NULL,
    TO_JSON_STRING(STRUCT(
      c.total_events,
      IF(k='level',c.level_key_events,c.name_key_events) AS source_events_with_key,
      IF(k='level',c.duplicate_level_key_events,c.duplicate_name_key_events) AS source_events_with_repeated_key,
      IFNULL(p.parameter_record_count,0) AS parameter_record_count,
      IFNULL(p.string_values,0) AS non_null_string_count,
      IFNULL(p.int_values,0) AS non_null_int_count,
      IFNULL(p.float_values,0) AS non_null_float_count,
      IFNULL(p.double_values,0) AS non_null_double_count,
      IFNULL(p.all_null_records,0) AS all_null_value_count,
      IFNULL(p.conflicting_slot_records,0) AS multiple_type_value_count,
      IFNULL(p.unexpected_type_records,0) AS unexpected_type_records,
      IFNULL(p.empty_string_records,0) AS empty_string_records,
      IFNULL(p.whitespace_only_records,0) AS whitespace_only_records,
      IFNULL(p.trim_would_change_records,0) AS trim_would_change_records,
      IFNULL(p.lower_would_change_records,0) AS lower_would_change_records))
  FROM coverage c CROSS JOIN UNNEST(['level','level_name']) k
  LEFT JOIN parameter_counts p ON p.event_name=c.event_name AND p.parameter_key=k
  UNION ALL
  SELECT 'numeric_quality','event',event_name,'all_period',NULL,'not_applicable','level',NULL,NULL,
    storage_type, TO_JSON_STRING(n) FROM numeric_quality n
  UNION ALL
  SELECT 'pair_frequency',scope,event_name,period_kind,reported_month,representation,NULL,
    level_key,level_name,NULL,TO_JSON_STRING(STRUCT(event_count,contributing_event_types,
      reported_dates,first_reported_date,last_reported_date,names_for_level,levels_for_name))
  FROM annotated_pairs
  UNION ALL
  SELECT 'mapping_summary',scope,event_name,period_kind,reported_month,representation,NULL,NULL,NULL,NULL,
    TO_JSON_STRING(m) FROM mapping_summary m
  UNION ALL
  SELECT 'mapping_dependency',scope,event_name,period_kind,reported_month,representation,direction,
    level_key,level_name,NULL,TO_JSON_STRING(STRUCT(counterpart_count,affected_events,
      counterpart_count>1 AS is_ambiguous,counterpart_set)) FROM dependency_sets
  UNION ALL
  SELECT 'temporal_dependency',scope,event_name,period_kind,reported_month,representation,direction,
    level_key,level_name,NULL,TO_JSON_STRING(STRUCT(counterpart_count,affected_events,counterpart_set,
      previous_observed_month,previous_counterpart_set,
      IF(previous_observed_month IS NULL,NULL,
        counterpart_set!=previous_counterpart_set) AS changed_since_previous_observed_month,
      IF(previous_observed_month IS NULL,NULL,
        DATE_DIFF(reported_month,previous_observed_month,MONTH)>1) AS has_unobserved_month_gap))
  FROM temporal_dependencies
)
SELECT * FROM output
ORDER BY row_type,scope,event_name,period_kind,reported_month,representation,
  direction,level_key,level_name,storage_type;
```
