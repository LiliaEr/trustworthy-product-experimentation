# Phase 2 Data Dictionary

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


Prepared 2026-12-06 from retained aggregate results 01–14 and `phase2_progress.md` only. No new queries or metric calculations were performed for this documentation. Source: `firebase-public-project.analytics_153293282.events_*`, 2018-06-12–2018-10-03.

This is an obfuscated demonstration sample. Every daily table contains exactly 50,000 rows; the selection mechanism is unknown. Completeness, randomness and representativeness are not established. Results describe recorded rows and pseudonymous identifiers, not the full application or known people. The source limitation was verified in the prior audit against [Google's dataset documentation](https://developers.google.com/analytics/bigquery/app-gaming-demo-dataset); this phase made no external requests.

## Grain and evidence rules

One source row is one recorded event observation in a daily table, not a guaranteed unique event, session, attempt, purchase or person. The tuple (event_date, user_pseudo_id, event_timestamp, event_name) has 207 repeated groups and is not a primary key. Keep all original rows in the baseline. A future ingestion row locator (table plus ingestion row position/surrogate) may distinguish physical rows but cannot prove semantic uniqueness.

Parameter grain is one element inside one row's event_params ARRAY. User properties are a separate ARRAY; unnesting both together would multiply records. Count source events before expansion or group keys within each source row. Missing key, NULL slot, empty string, zero, schema-absent field and invalid value are distinct states. Exact aggregate coverage is conditional on event_name, not all events.

**Evidence labels:** type/presence/counts below are observed; descriptions marked candidate are semantic hypotheses. Ready means usable for an explicitly observed count in this sample. Requires Validation means semantics or mapping remain unresolved. Blocked means the proposed substantive interpretation is unsupported.

## All 20 top-level columns

Types include full nested definitions in the schema-variant appendix below. Table presence is not non-NULL value coverage. Nullable is a schema declaration, not measured completeness. All present columns are nullable YES except event_params/user_properties (NO). Ordinal stability was not audited.

| Column | Observed type family; tables | Semantic hypothesis | Normalization rule | Analytical suitability / evidence limitation |
|---|---|---|---|---|
| `app_info` | STRUCT; 114 tables | Application metadata candidate | Use named subfields; preserve raw versions/IDs; do not infer install provenance from field presence. | Descriptive segmentation requires value/placeholder checks. |
| `device` | STRUCT; 12 tables; 25 tables; 77 tables | Device/environment metadata candidate | Project named fields across three STRUCT variants; absent fields become typed NULL with schema-presence flag. | Segment only after consistency checks; three variants, not a chronological migration history. |
| `event_bundle_sequence_id` | INT64; 94 tables | Bundle ordering candidate | Preserve nullable INT64; do not treat as global event ID. | Ordering/deduplication Requires Validation; present in 94 tables. |
| `event_date` | STRING; 114 tables | Reported event calendar date | Strict YYYYMMDD plus SAFE.PARSE_DATE; retain original string and table suffix. | Ready for observed calendar counts; timezone unknown; zero invalid dates/mismatches in audit. |
| `event_dimensions` | STRUCT; 37 tables | Additional event context candidate | Named projection of hostname; preserve schema-missing versus value-NULL. | Only 37 tables; hostname semantics/values unvalidated. |
| `event_name` | STRING; 114 tables | Recorded event label | Retain exact case/string; flag NULL/blank rather than silently merging labels. | 37 labels; zero NULL/blank; taxonomy is provisional. |
| `event_params` | ARRAY; 114 tables | Event-specific key/value attributes | Normalize inside each original row by exact key; preserve type slots, missing/conflict/repeated-key flags. | All rows have nonempty arrays; no repeated keys or slot conflicts detected. |
| `event_previous_timestamp` | INT64; 114 tables | Previous-event time candidate | Keep raw INT64; safe microsecond conversion only after unit/order validation. | Not audited for ordering or completeness; not a session ID. |
| `event_server_timestamp_offset` | INT64; 94 tables | Client/server timing offset candidate | Keep signed INT64; unit and sign convention unvalidated. | 94 tables; do not automatically correct event time. |
| `event_timestamp` | INT64; 114 tables | Event time in microseconds under audited conversion | Require positive value and safe TIMESTAMP_MICROS; preserve UTC and event_date separately. | No NULL/nonpositive/out-of-range values; date mismatch can reflect timezone. |
| `event_value_in_usd` | FLOAT64; 99 tables | USD-valued event amount candidate by name | Preserve nullable FLOAT64; distinguish missing column from missing amount; validate currency/scaling. | 99 tables; Blocked for monetary metrics until reconciliation. |
| `geo` | STRUCT; 37 tables; 77 tables | Geographic metadata candidate | Named projection across two STRUCT variants; missing subfields stay NULL. | Segmentation Requires Validation; obfuscated values may be placeholders. |
| `platform` | STRING; 114 tables | Platform label candidate | Preserve categories; validate allowed values before mapping. | Observed schema only; category population not profiled. |
| `stream_id` | STRING; 114 tables | Stream identifier candidate | Keep STRING without numeric conversion; do not equate streams and people. | Values/cardinality not profiled. |
| `traffic_source` | STRUCT; 114 tables | Attribution metadata candidate | Preserve name/medium/source independently; validate placeholders. | Acquisition segmentation Requires Validation; no causal attribution claim. |
| `user_first_touch_timestamp` | INT64; 114 tables | First-touch cohort anchor candidate | Positive safe TIMESTAMP_MICROS; preserve raw and per-ID consistency flags. | No NULL/invalid; 34,128 event rows have first-touch after event time; anchor requires validation. |
| `user_id` | STRING; 114 tables | Alternative user identifier candidate | Keep opaque STRING; never fill user_pseudo_id from it without an identity contract. | Completeness/linkage unprofiled; do not export individual values. |
| `user_ltv` | STRUCT; 114 tables | Lifetime-value metadata candidate | Preserve revenue and currency separately; do not sum a possible cumulative attribute across events. | Schema known; value semantics/units not validated, monetary use Blocked. |
| `user_properties` | ARRAY; 114 tables | User attribute key/value array candidate | Normalize separately from event_params; retain set_timestamp_micros; avoid cross-unnest Cartesian products. | Nested schema known; values/keys/coverage not profiled. |
| `user_pseudo_id` | STRING; 114 tables | Pseudonymous analytical entity | Keep exact opaque STRING; flag NULL/blank with TRIM but do not trim/merge nonblank IDs. | 15,175 distinct IDs, no NULL/blank; cross-device stability/person identity not proven. |

### Exact observed schema variants

[SQL 08](../sql/phase2/08_schema_consistency.sql) / [CSV 08](../data/processed/phase2/08_schema_consistency.csv); initial-table order: [SQL 03](../sql/phase2/03_dataset_schema.sql) / [CSV 03](../data/processed/phase2/03_dataset_schema.csv); nested paths: [SQL 06](../sql/phase2/06_nested_schema.sql) / [CSV 06](../data/processed/phase2/06_nested_schema.csv).

| Column | Full data_type | Nullable | Tables |
|---|---|---|---:|
| `app_info` | `STRUCT<id STRING, version STRING, install_store STRING, firebase_app_id STRING, install_source STRING>` | YES | 114 |
| `device` | `STRUCT<category STRING, mobile_brand_name STRING, mobile_model_name STRING, mobile_marketing_name STRING, mobile_os_hardware_model STRING, operating_system STRING, operating_system_version STRING, vendor_id STRING, advertising_id STRING, language STRING, is_limited_ad_tracking STRING, time_zone_offset_seconds INT64, browser STRING, browser_version STRING, web_info STRUCT<browser STRING, browser_version STRING, hostname STRING>>` | YES | 12 |
| `device` | `STRUCT<category STRING, mobile_brand_name STRING, mobile_model_name STRING, mobile_marketing_name STRING, mobile_os_hardware_model STRING, operating_system STRING, operating_system_version STRING, vendor_id STRING, advertising_id STRING, language STRING, is_limited_ad_tracking STRING, time_zone_offset_seconds INT64, browser STRING, browser_version STRING>` | YES | 25 |
| `device` | `STRUCT<category STRING, mobile_brand_name STRING, mobile_model_name STRING, mobile_marketing_name STRING, mobile_os_hardware_model STRING, operating_system STRING, operating_system_version STRING, vendor_id STRING, advertising_id STRING, language STRING, is_limited_ad_tracking STRING, time_zone_offset_seconds INT64>` | YES | 77 |
| `event_bundle_sequence_id` | `INT64` | YES | 94 |
| `event_date` | `STRING` | YES | 114 |
| `event_dimensions` | `STRUCT<hostname STRING>` | YES | 37 |
| `event_name` | `STRING` | YES | 114 |
| `event_params` | `ARRAY<STRUCT<key STRING, value STRUCT<string_value STRING, int_value INT64, float_value FLOAT64, double_value FLOAT64>>>` | NO | 114 |
| `event_previous_timestamp` | `INT64` | YES | 114 |
| `event_server_timestamp_offset` | `INT64` | YES | 94 |
| `event_timestamp` | `INT64` | YES | 114 |
| `event_value_in_usd` | `FLOAT64` | YES | 99 |
| `geo` | `STRUCT<continent STRING, country STRING, region STRING, city STRING, sub_continent STRING, metro STRING>` | YES | 37 |
| `geo` | `STRUCT<continent STRING, country STRING, region STRING, city STRING>` | YES | 77 |
| `platform` | `STRING` | YES | 114 |
| `stream_id` | `STRING` | YES | 114 |
| `traffic_source` | `STRUCT<name STRING, medium STRING, source STRING>` | YES | 114 |
| `user_first_touch_timestamp` | `INT64` | YES | 114 |
| `user_id` | `STRING` | YES | 114 |
| `user_ltv` | `STRUCT<revenue FLOAT64, currency STRING>` | YES | 114 |
| `user_properties` | `ARRAY<STRUCT<key STRING, value STRUCT<string_value STRING, int_value INT64, float_value FLOAT64, double_value FLOAT64, set_timestamp_micros INT64>>>` | NO | 114 |
| `user_pseudo_id` | `STRING` | YES | 114 |

## All 52 observed event parameter keys

Evidence: [SQL 13](../sql/phase2/13_event_parameter_coverage.sql) / [CSV 13 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence). Each table below lists every observed event/key pair, with the original-event numerator/denominator and the recorded event_coverage fraction (0..1). Typed counts count populated storage slots. STRING=S, INT64=I, float_value=F, double_value=D; F and D are FLOAT64 schema fields. No populated F slots were found. No key repetitions, all-NULL values or multiple populated slots were found across the audited period; these observations are not a permanent schema guarantee.

Absent keys stay absent/NULL: do not fill them with zeros. Extraction should flag future repeated/conflicting slots rather than silently use ANY_VALUE, the first value, or COALESCE. Exact numeric normalization must retain precision, units and event_name; quantities and opaque identifiers need separate contracts. Values and placeholders were not exhaustively audited. Key absence means no observed parameter record, not proof that the application cannot emit it.

### `ad_event_id`

**Semantic hypothesis:** Advertising-event identifier candidate; not a session or transaction identifier.

**Normalization / suitability:** Treat as opaque identifier; preserve original numeric slot and exactness, not a measurement; do not use FLOAT64 for general identifier normalization. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `ad_reward` | 1316 / 1912 | 0.6882845188284519 | 0 | 1316 | 0 | 0 |

### `ad_unit_code`

**Semantic hypothesis:** Ad-unit label candidate; inventory does not establish placement semantics.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `ad_reward` | 1912 / 1912 | 1.0 | 1912 | 0 | 0 | 0 |

### `board`

**Semantic hypothesis:** Board descriptor candidate for Quickplay and challenges; uniqueness, encoding and level identity unverified.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `challenge_a_friend` | 524 / 524 | 1.0 | 524 | 0 | 0 | 0 |
| `challenge_accepted` | 5 / 5 | 1.0 | 5 | 0 | 0 | 0 |
| `level_complete_quickplay` | 191088 / 191088 | 1.0 | 191088 | 0 | 0 | 0 |
| `level_end_quickplay` | 349729 / 349729 | 1.0 | 349729 | 0 | 0 | 0 |
| `level_fail_quickplay` | 137035 / 137035 | 1.0 | 137035 | 0 | 0 | 0 |
| `level_reset_quickplay` | 122278 / 122278 | 1.0 | 122278 | 0 | 0 | 0 |
| `level_retry_quickplay` | 29939 / 29939 | 1.0 | 29939 | 0 | 0 | 0 |
| `level_start_quickplay` | 523430 / 523430 | 1.0 | 523430 | 0 | 0 | 0 |

### `campaign`

**Semantic hypothesis:** Campaign attribution label candidate, not proof of acquisition causality.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `dynamic_link_app_open` | 19 / 19 | 1.0 | 19 | 0 | 0 | 0 |
| `dynamic_link_first_open` | 16 / 16 | 1.0 | 16 | 0 | 0 | 0 |
| `firebase_campaign` | 33 / 5411 | 0.006098687858066901 | 33 | 0 | 0 | 0 |

### `click_timestamp`

**Semantic hypothesis:** Click-time candidate; unit and chronology not audited.

**Normalization / suitability:** Keep raw typed value; do not apply event_timestamp units/timezone without validation. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `firebase_campaign` | 2663 / 5411 | 0.4921456292737017 | 0 | 2663 | 0 | 0 |

### `content`

**Semantic hypothesis:** Campaign-content descriptor candidate.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `firebase_campaign` | 2 / 5411 | 0.00036961744594344855 | 2 | 0 | 0 | 0 |

### `content_type`

**Semantic hypothesis:** Selected-content category candidate; categories uninspected.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `select_content` | 105139 / 105139 | 1.0 | 105139 | 0 | 0 | 0 |

### `currency`

**Semantic hypothesis:** Purchase currency label candidate; actual labels and monetary scaling uninspected.

**Normalization / suitability:** Preserve event/key/type and missingness; no currency conversion, scaling, or validation-flag filtering until verified. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `in_app_purchase` | 27 / 27 | 1.0 | 27 | 0 | 0 | 0 |

### `dynamic_link_accept_time`

**Semantic hypothesis:** Dynamic-link timing candidate; unit/clock unverified.

**Normalization / suitability:** Keep raw typed value; do not apply event_timestamp units/timezone without validation. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `dynamic_link_app_open` | 19 / 19 | 1.0 | 0 | 19 | 0 | 0 |
| `dynamic_link_first_open` | 16 / 16 | 1.0 | 0 | 16 | 0 | 0 |

### `dynamic_link_link_id`

**Semantic hypothesis:** Dynamic-link identifier candidate; not a person/session ID.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `dynamic_link_app_open` | 19 / 19 | 1.0 | 19 | 0 | 0 | 0 |
| `dynamic_link_first_open` | 16 / 16 | 1.0 | 16 | 0 | 0 | 0 |

### `dynamic_link_link_name`

**Semantic hypothesis:** Dynamic-link display-name candidate.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `dynamic_link_app_open` | 15 / 19 | 0.7894736842105263 | 15 | 0 | 0 | 0 |
| `dynamic_link_first_open` | 16 / 16 | 1.0 | 16 | 0 | 0 | 0 |

### `engagement_time_msec`

**Semantic hypothesis:** Recorded engagement-duration candidate; name suggests milliseconds, accumulation/overlap semantics unvalidated.

**Normalization / suitability:** Keep original slot; accept one finite numeric slot only; integer-valued DOUBLE may map to INT64 only after exact range/integrality check. Retain zero and outlier flags; never auto-delete. See the numeric-quality evidence below; substantive metric use Requires Validation (time-as-duration is Blocked).

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `user_engagement` | 1358951 / 1358958 | 0.9999948489945973 | 0 | 1358951 | 0 | 0 |

### `error_value`

**Semantic hypothesis:** Error-context descriptor candidate; do not infer specific errors without values.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `error` | 1714 / 1714 | 1.0 | 1714 | 0 | 0 | 0 |

### `fatal`

**Semantic hypothesis:** Exception-severity flag candidate; integer encoding unverified.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `app_exception` | 5156 / 5156 | 1.0 | 0 | 5156 | 0 | 0 |

### `firebase_conversion`

**Semantic hypothesis:** Conversion-marker candidate; integer values not inspected; not a validated business outcome.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `completed_5_levels` | 1864 / 1867 | 0.998393144081414 | 0 | 1864 | 0 | 0 |
| `first_open` | 4322 / 4322 | 1.0 | 0 | 4322 | 0 | 0 |
| `in_app_purchase` | 16 / 27 | 0.5925925925925926 | 0 | 16 | 0 | 0 |
| `level_complete` | 33867 / 33986 | 0.9964985582298593 | 0 | 33867 | 0 | 0 |
| `session_start` | 74011 / 74353 | 0.9954003200946835 | 0 | 74011 | 0 | 0 |

### `firebase_error`

**Semantic hypothesis:** Error-code candidate; code dictionary unverified.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `error` | 1714 / 1714 | 1.0 | 0 | 1714 | 0 | 0 |

### `firebase_event_origin`

**Semantic hypothesis:** Event-origin label candidate; field does not prove foreground action.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `ad_reward` | 1912 / 1912 | 1.0 | 1912 | 0 | 0 | 0 |
| `app_clear_data` | 17 / 17 | 1.0 | 17 | 0 | 0 | 0 |
| `app_exception` | 5156 / 5156 | 1.0 | 5156 | 0 | 0 | 0 |
| `app_remove` | 2639 / 2639 | 1.0 | 2639 | 0 | 0 | 0 |
| `app_update` | 2473 / 2473 | 1.0 | 2473 | 0 | 0 | 0 |
| `challenge_a_friend` | 524 / 524 | 1.0 | 524 | 0 | 0 | 0 |
| `challenge_accepted` | 5 / 5 | 1.0 | 5 | 0 | 0 | 0 |
| `completed_5_levels` | 1867 / 1867 | 1.0 | 1867 | 0 | 0 | 0 |
| `dynamic_link_app_open` | 19 / 19 | 1.0 | 19 | 0 | 0 | 0 |
| `dynamic_link_first_open` | 16 / 16 | 1.0 | 16 | 0 | 0 | 0 |
| `error` | 1714 / 1714 | 1.0 | 1714 | 0 | 0 | 0 |
| `firebase_campaign` | 5411 / 5411 | 1.0 | 5411 | 0 | 0 | 0 |
| `first_open` | 4322 / 4322 | 1.0 | 4322 | 0 | 0 | 0 |
| `in_app_purchase` | 27 / 27 | 1.0 | 27 | 0 | 0 | 0 |
| `level_complete` | 33986 / 33986 | 1.0 | 33986 | 0 | 0 | 0 |
| `level_complete_quickplay` | 191088 / 191088 | 1.0 | 191088 | 0 | 0 | 0 |
| `level_end` | 54582 / 54582 | 1.0 | 54582 | 0 | 0 | 0 |
| `level_end_quickplay` | 349729 / 349729 | 1.0 | 349729 | 0 | 0 | 0 |
| `level_fail` | 17353 / 17353 | 1.0 | 17353 | 0 | 0 | 0 |
| `level_fail_quickplay` | 137035 / 137035 | 1.0 | 137035 | 0 | 0 | 0 |
| `level_reset` | 8535 / 8535 | 1.0 | 8535 | 0 | 0 | 0 |
| `level_reset_quickplay` | 122278 / 122278 | 1.0 | 122278 | 0 | 0 | 0 |
| `level_retry` | 43345 / 43345 | 1.0 | 43345 | 0 | 0 | 0 |
| `level_retry_quickplay` | 29939 / 29939 | 1.0 | 29939 | 0 | 0 | 0 |
| `level_start` | 74417 / 74417 | 1.0 | 74417 | 0 | 0 | 0 |
| `level_start_quickplay` | 523430 / 523430 | 1.0 | 523430 | 0 | 0 | 0 |
| `level_up` | 35666 / 35666 | 1.0 | 35666 | 0 | 0 | 0 |
| `no_more_extra_steps` | 2792 / 2792 | 1.0 | 2792 | 0 | 0 | 0 |
| `notification_foreground` | 1 / 1 | 1.0 | 1 | 0 | 0 | 0 |
| `os_update` | 3290 / 3290 | 1.0 | 3290 | 0 | 0 | 0 |
| `post_score` | 242051 / 242051 | 1.0 | 242051 | 0 | 0 | 0 |
| `screen_view` | 2247623 / 2247623 | 1.0 | 2247623 | 0 | 0 | 0 |
| `select_content` | 105139 / 105139 | 1.0 | 105139 | 0 | 0 | 0 |
| `session_start` | 74353 / 74353 | 1.0 | 74353 | 0 | 0 | 0 |
| `spend_virtual_currency` | 9363 / 9363 | 1.0 | 9363 | 0 | 0 | 0 |
| `use_extra_steps` | 8945 / 8945 | 1.0 | 8945 | 0 | 0 | 0 |
| `user_engagement` | 1358958 / 1358958 | 1.0 | 1358958 | 0 | 0 | 0 |

### `firebase_previous_class`

**Semantic hypothesis:** Previous-screen class candidate.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `screen_view` | 2162863 / 2247623 | 0.9622890493645954 | 2162863 | 0 | 0 | 0 |

### `firebase_previous_id`

**Semantic hypothesis:** Previous-screen identifier candidate; not a session key.

**Normalization / suitability:** Treat as opaque identifier; preserve original numeric slot and exactness, not a measurement; do not use FLOAT64 for general identifier normalization. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `screen_view` | 2162863 / 2247623 | 0.9622890493645954 | 0 | 2162863 | 0 | 0 |

### `firebase_previous_screen`

**Semantic hypothesis:** Previous-screen name candidate.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `screen_view` | 49263 / 2247623 | 0.021917821627559425 | 49263 | 0 | 0 | 0 |

### `firebase_screen`

**Semantic hypothesis:** Screen-name candidate; presence does not prove active interaction.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `ad_reward` | 589 / 1912 | 0.3080543933054393 | 589 | 0 | 0 | 0 |
| `error` | 1028 / 1714 | 0.5997666277712952 | 1028 | 0 | 0 | 0 |
| `first_open` | 5 / 4322 | 0.0011568718186024988 | 5 | 0 | 0 | 0 |
| `screen_view` | 50998 / 2247623 | 0.022689748236247805 | 50998 | 0 | 0 | 0 |
| `session_start` | 781 / 74353 | 0.010503947386117575 | 781 | 0 | 0 | 0 |
| `user_engagement` | 52336 / 1358958 | 0.038511859822010684 | 52336 | 0 | 0 | 0 |

### `firebase_screen_class`

**Semantic hypothesis:** Screen-class candidate; automatic screen activity remains possible.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `ad_reward` | 1901 / 1912 | 0.9942468619246861 | 1901 | 0 | 0 | 0 |
| `app_exception` | 4176 / 5156 | 0.8099301784328937 | 4176 | 0 | 0 | 0 |
| `app_update` | 2144 / 2473 | 0.8669632025879499 | 2144 | 0 | 0 | 0 |
| `challenge_a_friend` | 355 / 524 | 0.6774809160305344 | 355 | 0 | 0 | 0 |
| `challenge_accepted` | 4 / 5 | 0.8 | 4 | 0 | 0 | 0 |
| `completed_5_levels` | 1848 / 1867 | 0.9898232458489555 | 1848 | 0 | 0 | 0 |
| `dynamic_link_app_open` | 18 / 19 | 0.9473684210526315 | 18 | 0 | 0 | 0 |
| `dynamic_link_first_open` | 16 / 16 | 1.0 | 16 | 0 | 0 | 0 |
| `error` | 1677 / 1714 | 0.9784130688448075 | 1677 | 0 | 0 | 0 |
| `firebase_campaign` | 4711 / 5411 | 0.8706338939197931 | 4711 | 0 | 0 | 0 |
| `first_open` | 581 / 4322 | 0.13442850532161035 | 581 | 0 | 0 | 0 |
| `in_app_purchase` | 1 / 27 | 0.037037037037037035 | 1 | 0 | 0 | 0 |
| `level_complete` | 33500 / 33986 | 0.9856999941152239 | 33500 | 0 | 0 | 0 |
| `level_complete_quickplay` | 187186 / 191088 | 0.9795800887549192 | 187186 | 0 | 0 | 0 |
| `level_end` | 48166 / 54582 | 0.8824520904327434 | 48166 | 0 | 0 | 0 |
| `level_end_quickplay` | 314684 / 349729 | 0.8997938403735464 | 314684 | 0 | 0 | 0 |
| `level_fail` | 10304 / 17353 | 0.5937878176684147 | 10304 | 0 | 0 | 0 |
| `level_fail_quickplay` | 102866 / 137035 | 0.7506549421680593 | 102866 | 0 | 0 | 0 |
| `level_reset` | 8492 / 8535 | 0.9949619214997071 | 8492 | 0 | 0 | 0 |
| `level_reset_quickplay` | 121392 / 122278 | 0.9927542158033333 | 121392 | 0 | 0 | 0 |
| `level_retry` | 42452 / 43345 | 0.979397854423809 | 42452 | 0 | 0 | 0 |
| `level_retry_quickplay` | 29045 / 29939 | 0.9701392832091921 | 29045 | 0 | 0 | 0 |
| `level_start` | 73654 / 74417 | 0.9897469664189634 | 73654 | 0 | 0 | 0 |
| `level_start_quickplay` | 513759 / 523430 | 0.9815237949678085 | 513759 | 0 | 0 | 0 |
| `level_up` | 35284 / 35666 | 0.9892895194302698 | 35284 | 0 | 0 | 0 |
| `no_more_extra_steps` | 2771 / 2792 | 0.9924785100286533 | 2771 | 0 | 0 | 0 |
| `os_update` | 2249 / 3290 | 0.6835866261398176 | 2249 | 0 | 0 | 0 |
| `post_score` | 230825 / 242051 | 0.9536213442621596 | 230825 | 0 | 0 | 0 |
| `screen_view` | 2247623 / 2247623 | 1.0 | 2247623 | 0 | 0 | 0 |
| `select_content` | 101749 / 105139 | 0.9677569693453428 | 101749 | 0 | 0 | 0 |
| `session_start` | 74082 / 74353 | 0.9963552244025123 | 74082 | 0 | 0 | 0 |
| `spend_virtual_currency` | 9291 / 9363 | 0.9923101570009613 | 9291 | 0 | 0 | 0 |
| `use_extra_steps` | 8874 / 8945 | 0.9920626048071548 | 8874 | 0 | 0 | 0 |
| `user_engagement` | 1354196 / 1358958 | 0.9964958446103559 | 1354196 | 0 | 0 | 0 |

### `firebase_screen_id`

**Semantic hypothesis:** Screen identifier candidate; mixed numeric storage, not a validated session ID.

**Normalization / suitability:** Treat as opaque identifier; preserve original numeric slot and exactness, not a measurement; do not use FLOAT64 for general identifier normalization. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `ad_reward` | 1901 / 1912 | 0.9942468619246861 | 0 | 1901 | 0 | 0 |
| `app_exception` | 4176 / 5156 | 0.8099301784328937 | 0 | 4176 | 0 | 0 |
| `app_update` | 2144 / 2473 | 0.8669632025879499 | 0 | 2144 | 0 | 0 |
| `challenge_a_friend` | 355 / 524 | 0.6774809160305344 | 0 | 355 | 0 | 0 |
| `challenge_accepted` | 4 / 5 | 0.8 | 0 | 4 | 0 | 0 |
| `completed_5_levels` | 1848 / 1867 | 0.9898232458489555 | 0 | 40 | 0 | 1808 |
| `dynamic_link_app_open` | 18 / 19 | 0.9473684210526315 | 0 | 18 | 0 | 0 |
| `dynamic_link_first_open` | 16 / 16 | 1.0 | 0 | 16 | 0 | 0 |
| `error` | 1677 / 1714 | 0.9784130688448075 | 0 | 1677 | 0 | 0 |
| `firebase_campaign` | 4711 / 5411 | 0.8706338939197931 | 0 | 4711 | 0 | 0 |
| `first_open` | 581 / 4322 | 0.13442850532161035 | 0 | 581 | 0 | 0 |
| `in_app_purchase` | 1 / 27 | 0.037037037037037035 | 0 | 1 | 0 | 0 |
| `level_complete` | 33500 / 33986 | 0.9856999941152239 | 0 | 1796 | 0 | 31704 |
| `level_complete_quickplay` | 187186 / 191088 | 0.9795800887549192 | 0 | 187186 | 0 | 0 |
| `level_end` | 48166 / 54582 | 0.8824520904327434 | 0 | 13687 | 0 | 34479 |
| `level_end_quickplay` | 314684 / 349729 | 0.8997938403735464 | 0 | 314684 | 0 | 0 |
| `level_fail` | 10304 / 17353 | 0.5937878176684147 | 0 | 7528 | 0 | 2776 |
| `level_fail_quickplay` | 102866 / 137035 | 0.7506549421680593 | 0 | 102866 | 0 | 0 |
| `level_reset` | 8492 / 8535 | 0.9949619214997071 | 0 | 1206 | 0 | 7286 |
| `level_reset_quickplay` | 121392 / 122278 | 0.9927542158033333 | 0 | 121392 | 0 | 0 |
| `level_retry` | 42452 / 43345 | 0.979397854423809 | 0 | 3542 | 0 | 38910 |
| `level_retry_quickplay` | 29045 / 29939 | 0.9701392832091921 | 0 | 29045 | 0 | 0 |
| `level_start` | 73654 / 74417 | 0.9897469664189634 | 0 | 42192 | 0 | 31462 |
| `level_start_quickplay` | 513759 / 523430 | 0.9815237949678085 | 0 | 513759 | 0 | 0 |
| `level_up` | 35284 / 35666 | 0.9892895194302698 | 0 | 3580 | 0 | 31704 |
| `no_more_extra_steps` | 2771 / 2792 | 0.9924785100286533 | 0 | 2771 | 0 | 0 |
| `os_update` | 2249 / 3290 | 0.6835866261398176 | 0 | 2249 | 0 | 0 |
| `post_score` | 230825 / 242051 | 0.9536213442621596 | 0 | 30411 | 0 | 200414 |
| `screen_view` | 2247623 / 2247623 | 1.0 | 0 | 2247623 | 0 | 0 |
| `select_content` | 101749 / 105139 | 0.9677569693453428 | 0 | 101749 | 0 | 0 |
| `session_start` | 74082 / 74353 | 0.9963552244025123 | 0 | 74082 | 0 | 0 |
| `spend_virtual_currency` | 9291 / 9363 | 0.9923101570009613 | 0 | 9291 | 0 | 0 |
| `use_extra_steps` | 8874 / 8945 | 0.9920626048071548 | 0 | 6270 | 0 | 2604 |
| `user_engagement` | 1354196 / 1358958 | 0.9964958446103559 | 0 | 1354196 | 0 | 0 |

### `gclid`

**Semantic hypothesis:** Advertising-click identifier candidate; no attribution validity or identity join established.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `firebase_campaign` | 2022 / 5411 | 0.37368323784882645 | 2022 | 0 | 0 | 0 |

### `item_id`

**Semantic hypothesis:** Selected-content identifier candidate on select_content; not necessarily a purchased SKU.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `select_content` | 105139 / 105139 | 1.0 | 105139 | 0 | 0 | 0 |

### `item_name`

**Semantic hypothesis:** Virtual-economy item descriptor candidate.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `spend_virtual_currency` | 9363 / 9363 | 1.0 | 9363 | 0 | 0 | 0 |
| `use_extra_steps` | 8945 / 8945 | 1.0 | 8945 | 0 | 0 | 0 |

### `level`

**Semantic hypothesis:** Level index candidate; zeros and maximum 31 require interpretation before matching attempts.

**Normalization / suitability:** Keep original slot; accept one finite numeric slot only; integer-valued DOUBLE may map to INT64 only after exact range/integrality check. Retain zero and outlier flags; never auto-delete. See the numeric-quality evidence below; substantive metric use Requires Validation (time-as-duration is Blocked).

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `completed_5_levels` | 1867 / 1867 | 1.0 | 0 | 0 | 0 | 1867 |
| `level_complete` | 32714 / 33986 | 0.9625728241040429 | 0 | 0 | 0 | 32714 |
| `level_end` | 54582 / 54582 | 1.0 | 0 | 6511 | 0 | 48071 |
| `level_fail` | 17353 / 17353 | 1.0 | 0 | 1989 | 0 | 15364 |
| `level_reset` | 8535 / 8535 | 1.0 | 0 | 1059 | 0 | 7476 |
| `level_retry` | 43345 / 43345 | 1.0 | 0 | 3006 | 0 | 40339 |
| `level_start` | 74417 / 74417 | 1.0 | 0 | 8750 | 0 | 65667 |
| `level_up` | 35666 / 35666 | 1.0 | 0 | 2957 | 0 | 32709 |
| `post_score` | 242051 / 242051 | 1.0 | 0 | 23944 | 0 | 218107 |

### `level_name`

**Semantic hypothesis:** Level label candidate; not a proven one-to-one mapping to level.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `completed_5_levels` | 1867 / 1867 | 1.0 | 1867 | 0 | 0 | 0 |
| `level_complete` | 32709 / 33986 | 0.9624257047019361 | 32709 | 0 | 0 | 0 |
| `level_end` | 48071 / 54582 | 0.8807115899014327 | 48071 | 0 | 0 | 0 |
| `level_fail` | 15364 / 17353 | 0.8853800495591541 | 15364 | 0 | 0 | 0 |
| `level_reset` | 7476 / 8535 | 0.8759226713532513 | 7476 | 0 | 0 | 0 |
| `level_retry` | 40339 / 43345 | 0.9306494405352405 | 40339 | 0 | 0 | 0 |
| `level_start` | 65667 / 74417 | 0.8824193396670116 | 65667 | 0 | 0 | 0 |
| `level_up` | 32709 / 35666 | 0.9170919082599674 | 32709 | 0 | 0 | 0 |
| `post_score` | 218107 / 242051 | 0.9010786982908561 | 218107 | 0 | 0 | 0 |

### `medium`

**Semantic hypothesis:** Attribution-medium label candidate.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `dynamic_link_app_open` | 19 / 19 | 1.0 | 19 | 0 | 0 | 0 |
| `dynamic_link_first_open` | 16 / 16 | 1.0 | 16 | 0 | 0 | 0 |
| `firebase_campaign` | 3389 / 5411 | 0.6263167621511735 | 3389 | 0 | 0 | 0 |

### `message_device_time`

**Semantic hypothesis:** Notification device-time descriptor candidate; stored STRING, do not assume numeric timestamp.

**Normalization / suitability:** Keep raw typed value; do not apply event_timestamp units/timezone without validation. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `notification_foreground` | 1 / 1 | 1.0 | 1 | 0 | 0 | 0 |

### `message_id`

**Semantic hypothesis:** Notification-message identifier candidate; not session ID.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `notification_foreground` | 1 / 1 | 1.0 | 1 | 0 | 0 | 0 |

### `message_name`

**Semantic hypothesis:** Notification-message name candidate.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `notification_foreground` | 1 / 1 | 1.0 | 1 | 0 | 0 | 0 |

### `message_time`

**Semantic hypothesis:** Notification-time candidate; unit/clock unverified.

**Normalization / suitability:** Keep raw typed value; do not apply event_timestamp units/timezone without validation. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `notification_foreground` | 1 / 1 | 1.0 | 0 | 1 | 0 | 0 |

### `previous_app_version`

**Semantic hypothesis:** Previous application-version descriptor candidate.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `app_update` | 2473 / 2473 | 1.0 | 2473 | 0 | 0 | 0 |

### `previous_first_open_count`

**Semantic hypothesis:** Historical first-open counter candidate; encoding and relationship to observed first_open unverified.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `first_open` | 4317 / 4322 | 0.9988431281813975 | 0 | 4317 | 0 | 0 |

### `previous_os_version`

**Semantic hypothesis:** Previous OS-version descriptor candidate.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `os_update` | 3290 / 3290 | 1.0 | 3290 | 0 | 0 | 0 |

### `price`

**Semantic hypothesis:** Purchase price candidate; integer scale, currency and gross/net semantics unverified.

**Normalization / suitability:** Preserve event/key/type and missingness; no currency conversion, scaling, or validation-flag filtering until verified. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `in_app_purchase` | 27 / 27 | 1.0 | 0 | 27 | 0 | 0 |

### `product_id`

**Semantic hypothesis:** Purchase product identifier candidate; values not exported or interpreted.

**Normalization / suitability:** Preserve event/key/type and missingness; no currency conversion, scaling, or validation-flag filtering until verified. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `in_app_purchase` | 27 / 27 | 1.0 | 27 | 0 | 0 | 0 |

### `product_name`

**Semantic hypothesis:** Purchase product descriptor candidate.

**Normalization / suitability:** Preserve event/key/type and missingness; no currency conversion, scaling, or validation-flag filtering until verified. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `in_app_purchase` | 27 / 27 | 1.0 | 27 | 0 | 0 | 0 |

### `quantity`

**Semantic hypothesis:** Purchase quantity candidate; integer encoding/validity not audited numerically.

**Normalization / suitability:** Preserve event/key/type and missingness; no currency conversion, scaling, or validation-flag filtering until verified. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `in_app_purchase` | 27 / 27 | 1.0 | 0 | 27 | 0 | 0 |

### `score`

**Semantic hypothesis:** Post-score value candidate; 0..21 observed, business meaning unverified.

**Normalization / suitability:** Keep original slot; accept one finite numeric slot only; integer-valued DOUBLE may map to INT64 only after exact range/integrality check. Retain zero and outlier flags; never auto-delete. See the numeric-quality evidence below; substantive metric use Requires Validation (time-as-duration is Blocked).

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `post_score` | 242051 / 242051 | 1.0 | 0 | 23944 | 0 | 218107 |

### `source`

**Semantic hypothesis:** Attribution-source label candidate.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `dynamic_link_app_open` | 19 / 19 | 1.0 | 19 | 0 | 0 | 0 |
| `dynamic_link_first_open` | 16 / 16 | 1.0 | 16 | 0 | 0 | 0 |
| `firebase_campaign` | 3389 / 5411 | 0.6263167621511735 | 3389 | 0 | 0 | 0 |

### `system_app`

**Semantic hypothesis:** System-application flag candidate; integer encoding unverified.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `first_open` | 2915 / 4322 | 0.6744562702452568 | 0 | 2915 | 0 | 0 |

### `system_app_update`

**Semantic hypothesis:** System-update flag candidate; integer encoding unverified.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `first_open` | 2915 / 4322 | 0.6744562702452568 | 0 | 2915 | 0 | 0 |

### `term`

**Semantic hypothesis:** Campaign-term descriptor candidate.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `firebase_campaign` | 35 / 5411 | 0.00646830530401035 | 35 | 0 | 0 | 0 |

### `time`

**Semantic hypothesis:** Time candidate on post_score; all observed numeric values zero, unusable as duration.

**Normalization / suitability:** Preserve as diagnostic; do not fill missing with zero or use as duration. See the numeric-quality evidence below; substantive metric use Requires Validation (time-as-duration is Blocked).

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `post_score` | 144753 / 242051 | 0.5980268621075724 | 0 | 2207 | 0 | 142546 |

### `timestamp`

**Semantic hypothesis:** Exception-time candidate; unit/clock not covered by the event_timestamp audit.

**Normalization / suitability:** Keep raw typed value; do not apply event_timestamp units/timezone without validation. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `app_exception` | 5156 / 5156 | 1.0 | 0 | 5156 | 0 | 0 |

### `type`

**Semantic hypothesis:** Ad-reward type descriptor candidate; categories uninspected.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `ad_reward` | 1912 / 1912 | 1.0 | 1912 | 0 | 0 | 0 |

### `update_with_analytics`

**Semantic hypothesis:** Analytics/update flag candidate; encoding unverified.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `first_open` | 4317 / 4322 | 0.9988431281813975 | 0 | 4317 | 0 | 0 |

### `validated`

**Semantic hypothesis:** Purchase-validation flag candidate; only present on 16/27 purchases, truth encoding not inspected.

**Normalization / suitability:** Preserve event/key/type and missingness; no currency conversion, scaling, or validation-flag filtering until verified. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `in_app_purchase` | 16 / 27 | 0.5925925925925926 | 0 | 16 | 0 | 0 |

### `value`

**Semantic hypothesis:** Event-specific numeric payload; never a shared metric across events, monetary or otherwise.

**Normalization / suitability:** Keep original slot; accept one finite numeric slot only; integer-valued DOUBLE may map to INT64 only after exact range/integrality check. Retain zero and outlier flags; never auto-delete. See the numeric-quality evidence below; substantive metric use Requires Validation (time-as-duration is Blocked).

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `ad_reward` | 1912 / 1912 | 1.0 | 0 | 1912 | 0 | 0 |
| `completed_5_levels` | 1867 / 1867 | 1.0 | 0 | 0 | 0 | 1867 |
| `in_app_purchase` | 27 / 27 | 1.0 | 0 | 27 | 0 | 0 |
| `level_complete` | 32714 / 33986 | 0.9625728241040429 | 0 | 0 | 0 | 32714 |
| `level_complete_quickplay` | 191088 / 191088 | 1.0 | 0 | 191088 | 0 | 0 |
| `level_up` | 35666 / 35666 | 1.0 | 0 | 2957 | 0 | 32709 |
| `no_more_extra_steps` | 2792 / 2792 | 1.0 | 0 | 2792 | 0 | 0 |
| `spend_virtual_currency` | 9363 / 9363 | 1.0 | 0 | 9363 | 0 | 0 |
| `use_extra_steps` | 8945 / 8945 | 1.0 | 0 | 0 | 0 | 8945 |

### `virtual_currency_name`

**Semantic hypothesis:** Virtual-currency label candidate; not real-money currency by default.

**Normalization / suitability:** Preserve exact typed value and event scope; flag blank/placeholder strings separately from NULL; do not infer flags, categories or identity mappings. Semantic use Requires Validation; observed presence/type diagnostics are Ready.

| Event | Events with key / source events | Coverage fraction | S | I | F | D |
|---|---:|---:|---:|---:|---:|---:|
| `spend_virtual_currency` | 9363 / 9363 | 1.0 | 9363 | 0 | 0 | 0 |
| `use_extra_steps` | 8945 / 8945 | 1.0 | 8945 | 0 | 0 | 0 |

## Numeric-quality evidence and normalization gates

[SQL 14](../sql/phase2/14_numeric_parameter_quality.sql) / [CSV 14 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence). Numerical distributions are split by event, key and storage slot. Approximate quantiles are not pooled across rows or types. INT64 was converted to FLOAT64 in this diagnostic only; all observed investigated integer ranges are below 2^53. This is not permission to normalize arbitrary IDs that way.

- engagement_time_msec: seven missing keys and seven recorded zero values are different states. Maximum 5,243,585; approximate median 3,609, P95 110,509, P99 211,061. Accumulation, overlap, units and foreground semantics require validation.
- post_score.time: 144,753 present numeric values, all zero; absent on the remaining events. No duration inference.
- level/score/value can mix INT64 and DOUBLE across records; no fractional/negative/NaN/Infinity values were found in investigated slots. Retain numerical zeros: their semantics are not validated.
- post_score.level contains 206,387 zeros; level_retry.level reaches 31 while level_start.level reaches 30. Flag these observations; no automatic removal or remapping.
- Purchase value ranges from 990,000 to 120,000,000 in INT64. Do not divide by an assumed factor or multiply price, quantity and value without a verified monetary contract.
- No session ID key was found among the 52 names. Screen/message/ad/link IDs are not validated substitutes. No transaction_id or level_id was observed.

## Cross-document use

Use the [event taxonomy](phase2_event_taxonomy.md) for proposed activity allowlists, [metric definitions](phase2_metric_definitions.md) for statuses and denominators, and [quality report](phase2_data_quality_report.md) for risks and evidence. No analytic layer or metric was implemented in this phase.
