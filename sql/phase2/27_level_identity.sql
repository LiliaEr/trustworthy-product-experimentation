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
