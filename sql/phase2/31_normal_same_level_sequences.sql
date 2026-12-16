-- SQL31 bounded optimization revision: explicit slots/presence-only string; first-start window annotations.
-- Same source leaves are required; scan-byte reduction is NOT assumed.
-- SQL31: Normal recorded-ID first-start same-numeric-level paths, not attempts.
-- UTC interior [2018-06-13,2018-10-03); strict successors before deadline.
WITH extracted AS (
  SELECT user_pseudo_id, event_name, event_timestamp,
    ARRAY(SELECT AS STRUCT
      IF(p.value.string_value IS NULL,NULL,'present') AS string_value,
      p.value.int_value AS int_value, p.value.float_value AS float_value,
      p.value.double_value AS double_value
      FROM UNNEST(event_params) p WHERE p.key='level') AS levels
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
    AND event_name IN ('level_start','level_complete','level_fail','level_end','level_retry','level_reset')
), inspected AS (
  SELECT user_pseudo_id,event_name,event_timestamp,
    ARRAY_LENGTH(levels) AS level_key_records, levels[SAFE_OFFSET(0)] AS l
  FROM extracted
), technical AS (
  SELECT *, user_pseudo_id IS NOT NULL AND TRIM(user_pseudo_id)!='' AS valid_id,
    COALESCE(event_timestamp BETWEEN 1 AND 253402300799999999,FALSE) AS valid_ts,
    COALESCE(level_key_records=1 AND
      (CAST(l.string_value IS NOT NULL AS INT64)+CAST(l.int_value IS NOT NULL AS INT64)
       +CAST(l.float_value IS NOT NULL AS INT64)+CAST(l.double_value IS NOT NULL AS INT64))=1
      AND l.string_value IS NULL AND (l.int_value IS NOT NULL OR
       (l.float_value IS NOT NULL AND NOT IS_NAN(l.float_value) AND NOT IS_INF(l.float_value)
        AND l.float_value=TRUNC(l.float_value) AND ABS(l.float_value)<=9007199254740991
        AND SAFE_CAST(l.float_value AS INT64) IS NOT NULL) OR
       (l.double_value IS NOT NULL AND NOT IS_NAN(l.double_value) AND NOT IS_INF(l.double_value)
        AND l.double_value=TRUNC(l.double_value) AND ABS(l.double_value)<=9007199254740991
        AND SAFE_CAST(l.double_value AS INT64) IS NOT NULL)),FALSE) AS valid_level
  FROM inspected
), normalized AS (
  SELECT *, CASE WHEN valid_level THEN CASE WHEN l.int_value IS NOT NULL THEN l.int_value
    WHEN l.float_value IS NOT NULL THEN SAFE_CAST(l.float_value AS INT64)
    ELSE SAFE_CAST(l.double_value AS INT64) END END AS normalized_level
  FROM technical
), catalog AS (
  SELECT 'level_start' AS event_name UNION ALL SELECT 'level_complete' UNION ALL SELECT 'level_fail'
  UNION ALL SELECT 'level_end' UNION ALL SELECT 'level_retry' UNION ALL SELECT 'level_reset'
), start_rows AS (
  -- Replace the normalized-source rejoin with window annotations on original starts.
  SELECT *, MIN(IF(valid_ts,event_timestamp,NULL)) OVER (PARTITION BY user_pseudo_id) AS entry_us,
    COUNTIF(NOT valid_ts) OVER (PARTITION BY user_pseudo_id) AS invalid_start_ts
  FROM normalized WHERE valid_id AND event_name='level_start'
), entry_status AS (
  SELECT user_pseudo_id,entry_us,invalid_start_ts,
    COUNT(DISTINCT IF(valid_ts AND event_timestamp=entry_us AND valid_level,normalized_level,NULL)) AS entry_levels,
    MIN(IF(valid_ts AND event_timestamp=entry_us AND valid_level,normalized_level,NULL)) AS entry_level,
    COUNTIF(valid_ts AND event_timestamp=entry_us AND NOT valid_level) AS invalid_entry_levels,
    COUNTIF(valid_ts AND event_timestamp=entry_us) AS entry_start_emissions
  FROM start_rows GROUP BY user_pseudo_id,entry_us,invalid_start_ts
), admitted AS (
  SELECT * FROM entry_status WHERE invalid_start_ts=0 AND entry_levels=1 AND invalid_entry_levels=0
), bundles AS (
  SELECT user_pseudo_id,normalized_level,event_timestamp,
    COUNTIF(event_name='level_start') AS n_start, COUNTIF(event_name='level_complete') AS n_complete,
    COUNTIF(event_name='level_fail') AS n_fail, COUNTIF(event_name='level_end') AS n_end,
    COUNTIF(event_name='level_retry') AS n_retry, COUNTIF(event_name='level_reset') AS n_reset
  FROM normalized WHERE valid_id AND valid_ts AND valid_level
  GROUP BY user_pseudo_id,normalized_level,event_timestamp
), history AS (
  SELECT *, COALESCE(SUM(n_start) OVER (PARTITION BY user_pseudo_id,normalized_level
    ORDER BY event_timestamp ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING),0) AS strictly_prior_starts
  FROM bundles
), horizons AS (
  SELECT CAST(30 AS INT64) AS window_minutes UNION ALL SELECT 120 UNION ALL SELECT 1440
), eligible AS (
  SELECT a.*,h.window_minutes,a.entry_us+h.window_minutes*60000000 AS deadline_us
  FROM admitted a CROSS JOIN horizons h
  WHERE a.entry_us>=1528848000000000 AND a.entry_us<1538524800000000
    AND a.entry_us+h.window_minutes*60000000<=1538524800000000
), paths AS (
  SELECT e.user_pseudo_id,e.entry_us,e.entry_start_emissions,e.window_minutes,
    MIN(IF(b.event_timestamp>e.entry_us AND b.n_complete>0,b.event_timestamp,NULL)) AS complete_us,
    MIN(IF(b.event_timestamp>e.entry_us AND b.n_fail>0,b.event_timestamp,NULL)) AS fail_us,
    MIN(IF(b.event_timestamp>e.entry_us AND b.n_end>0,b.event_timestamp,NULL)) AS end_us,
    MIN(IF(b.event_timestamp>e.entry_us AND b.n_retry>0,b.event_timestamp,NULL)) AS retry_us,
    MIN(IF(b.event_timestamp>e.entry_us AND b.n_reset>0,b.event_timestamp,NULL)) AS reset_us,
    SUM(IF(b.event_timestamp>e.entry_us,b.n_start,0)) AS later_start_emissions,
    COUNTIF(b.event_timestamp=e.entry_us AND b.n_complete+b.n_fail+b.n_end>0) AS entry_outcome_tie,
    COUNTIF(b.event_timestamp>e.entry_us AND
      CAST(b.n_complete>0 AS INT64)+CAST(b.n_fail>0 AS INT64)+CAST(b.n_end>0 AS INT64)>1) AS coemission_bundles,
    COUNTIF(b.event_timestamp>e.entry_us AND b.n_start>0 AND b.n_complete+b.n_fail+b.n_end>0) AS later_start_outcome_ties
  FROM eligible e LEFT JOIN bundles b ON e.user_pseudo_id=b.user_pseudo_id
    AND e.entry_level=b.normalized_level AND b.event_timestamp>=e.entry_us AND b.event_timestamp<e.deadline_us
  GROUP BY e.user_pseudo_id,e.entry_us,e.entry_start_emissions,e.window_minutes
), linkage AS (
  SELECT p.*,
    COUNTIF(b.n_start>0 AND b.event_timestamp<p.complete_us) AS intervening_start_bundles,
    COUNTIF(b.n_start>0 AND b.event_timestamp=p.complete_us) AS completion_start_ties
  FROM paths p JOIN eligible e ON p.user_pseudo_id=e.user_pseudo_id AND p.window_minutes=e.window_minutes
  LEFT JOIN bundles b ON b.user_pseudo_id=p.user_pseudo_id AND b.normalized_level=e.entry_level
    AND b.event_timestamp>p.entry_us AND b.event_timestamp<=p.complete_us
  GROUP BY ALL
)

SELECT 'coverage' AS row_type, c.event_name AS scope, 0 AS window_minutes,
  TO_JSON_STRING(JSON_OBJECT(
    'source_events', COUNT(n.event_name),
    'missing_level_events', COUNTIF(n.level_key_records=0),
    'duplicate_level_key_events', COUNTIF(n.level_key_records>1),
    'invalid_present_level_events', COUNTIF(n.level_key_records>0 AND NOT n.valid_level),
    'valid_level_events', COUNTIF(n.valid_level),
    'invalid_id_events', COUNTIF(n.event_name IS NOT NULL AND NOT n.valid_id),
    'invalid_timestamp_events', COUNTIF(n.event_name IS NOT NULL AND NOT n.valid_ts),
    'analyzable_events', COUNTIF(n.valid_id AND n.valid_ts AND n.valid_level))) AS metrics_json
FROM catalog c LEFT JOIN normalized n USING(event_name) GROUP BY c.event_name
UNION ALL
SELECT 'entry_diagnostics' AS row_type, 'normal_first_start' AS scope, 0 AS window_minutes,
  TO_JSON_STRING(JSON_OBJECT(
    'start_ids', COUNT(*),
    'invalid_start_timestamp_ids', COUNTIF(invalid_start_ts>0),
    'unusable_first_start_level_ids', COUNTIF(invalid_start_ts=0 AND (entry_levels!=1 OR invalid_entry_levels>0)),
    'ambiguous_multiple_first_levels_ids', COUNTIF(invalid_start_ts=0 AND entry_levels>1),
    'admitted_ids', COUNTIF(invalid_start_ts=0 AND entry_levels=1 AND invalid_entry_levels=0),
    'admitted_repeated_entry_start_ids', COUNTIF(invalid_start_ts=0 AND entry_levels=1 AND invalid_entry_levels=0 AND entry_start_emissions>1))) AS metrics_json
FROM entry_status
UNION ALL
SELECT 'eligibility' AS row_type, 'normal_first_start' AS scope, h.window_minutes AS window_minutes,
  TO_JSON_STRING(JSON_OBJECT(
    'admitted_ids', COUNT(a.user_pseudo_id),
    'outside_entry_boundary_ids', COUNTIF(a.entry_us<1528848000000000 OR a.entry_us>=1538524800000000),
    'immature_ids', COUNTIF(a.entry_us>=1528848000000000 AND a.entry_us<1538524800000000 AND a.entry_us+h.window_minutes*60000000>1538524800000000),
    'eligible_ids', COUNTIF(a.entry_us>=1528848000000000 AND a.entry_us<1538524800000000 AND a.entry_us+h.window_minutes*60000000<=1538524800000000))) AS metrics_json
FROM horizons h LEFT JOIN admitted a ON TRUE GROUP BY h.window_minutes
UNION ALL
SELECT 'paths' AS row_type, 'normal_first_start' AS scope, h.window_minutes AS window_minutes,
  TO_JSON_STRING(JSON_OBJECT(
    'eligible_ids', COUNT(p.user_pseudo_id),
    'complete_path_ids', COUNTIF(p.complete_us IS NOT NULL),
    'fail_path_ids', COUNTIF(p.fail_us IS NOT NULL),
    'end_path_ids', COUNTIF(p.end_us IS NOT NULL),
    'retry_path_ids', COUNTIF(p.retry_us IS NOT NULL),
    'reset_path_ids', COUNTIF(p.reset_us IS NOT NULL),
    'complete_path_share', SAFE_DIVIDE(COUNTIF(p.complete_us IS NOT NULL),COUNT(p.user_pseudo_id)),
    'no_recorded_completion_ids', COUNTIF(p.user_pseudo_id IS NOT NULL AND p.complete_us IS NULL),
    'entry_outcome_tie_ids', COUNTIF(p.entry_outcome_tie>0),
    'repeated_start_ids', COUNTIF(p.entry_start_emissions>1 OR p.later_start_emissions>0),
    'intervening_start_before_completion_ids', COUNTIF(p.intervening_start_bundles>0),
    'completion_with_ambiguous_starts_ids', COUNTIF(p.complete_us IS NOT NULL AND (p.entry_start_emissions>1 OR p.intervening_start_bundles>0 OR p.completion_start_ties>0)),
    'outcome_coemission_ids', COUNTIF(p.coemission_bundles>0),
    'later_start_outcome_tie_ids', COUNTIF(p.later_start_outcome_ties>0),
    'complete_and_fail_path_ids', COUNTIF(p.complete_us IS NOT NULL AND p.fail_us IS NOT NULL),
    'fail_then_later_complete_ids', COUNTIF(p.fail_us<p.complete_us),
    'complete_then_later_fail_ids', COUNTIF(p.complete_us<p.fail_us),
    'first_fail_complete_tie_ids', COUNTIF(p.fail_us=p.complete_us))) AS metrics_json
FROM horizons h LEFT JOIN linkage p ON h.window_minutes=p.window_minutes GROUP BY h.window_minutes
UNION ALL
SELECT 'unmatched_outcomes' AS row_type, c.event_name AS scope, 0 AS window_minutes,
  TO_JSON_STRING(JSON_OBJECT(
    'analyzable_outcome_emissions', COALESCE(SUM(CASE c.event_name WHEN 'level_complete' THEN b.n_complete WHEN 'level_fail' THEN b.n_fail ELSE b.n_end END),0),
    'without_strictly_prior_start_emissions', COALESCE(SUM(IF(b.strictly_prior_starts=0,CASE c.event_name WHEN 'level_complete' THEN b.n_complete WHEN 'level_fail' THEN b.n_fail ELSE b.n_end END,0)),0),
    'unmatched_with_same_timestamp_start_emissions', COALESCE(SUM(IF(b.strictly_prior_starts=0 AND b.n_start>0,CASE c.event_name WHEN 'level_complete' THEN b.n_complete WHEN 'level_fail' THEN b.n_fail ELSE b.n_end END,0)),0))) AS metrics_json
FROM catalog c LEFT JOIN history b ON TRUE WHERE c.event_name IN ('level_complete','level_fail','level_end') GROUP BY c.event_name
ORDER BY row_type, scope, window_minutes
