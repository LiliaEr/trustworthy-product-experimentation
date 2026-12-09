-- SQL28B: Board & User Diagnostics
-- Exact full-history metrics; user keys remain private. Module fragments require documented merge.
WITH event_catalog AS (
SELECT * FROM UNNEST([
    STRUCT('level_complete' AS source_event_name, 'normal' AS family),
    STRUCT('level_end' AS source_event_name, 'normal' AS family),
    STRUCT('level_fail' AS source_event_name, 'normal' AS family),
    STRUCT('level_reset' AS source_event_name, 'normal' AS family),
    STRUCT('level_retry' AS source_event_name, 'normal' AS family),
    STRUCT('level_start' AS source_event_name, 'normal' AS family),
    STRUCT('level_complete_quickplay' AS source_event_name, 'quickplay' AS family),
    STRUCT('level_end_quickplay' AS source_event_name, 'quickplay' AS family),
    STRUCT('level_fail_quickplay' AS source_event_name, 'quickplay' AS family),
    STRUCT('level_reset_quickplay' AS source_event_name, 'quickplay' AS family),
    STRUCT('level_retry_quickplay' AS source_event_name, 'quickplay' AS family),
    STRUCT('level_start_quickplay' AS source_event_name, 'quickplay' AS family),
    STRUCT('ad_reward' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('app_exception' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('app_update' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('challenge_a_friend' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('challenge_accepted' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('completed_5_levels' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('dynamic_link_app_open' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('dynamic_link_first_open' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('error' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('firebase_campaign' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('first_open' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('in_app_purchase' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('level_up' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('no_more_extra_steps' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('os_update' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('post_score' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('screen_view' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('select_content' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('session_start' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('spend_virtual_currency' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('use_extra_steps' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('user_engagement' AS source_event_name, 'mode_unknown' AS family)
  ])
),
source_events AS (
SELECT c.family,e.event_name AS source_event_name,e.user_pseudo_id,
    e.user_pseudo_id IS NOT NULL AND TRIM(e.user_pseudo_id)!='' AS valid_user,
    IF(REGEXP_CONTAINS(COALESCE(e.event_date,''),r'^[0-9]{8}$'),
      SAFE.PARSE_DATE('%Y%m%d',e.event_date),NULL) AS reported_date,
    ARRAY(SELECT AS STRUCT p.value.string_value AS string_value,p.value.int_value AS int_value,p.value.float_value AS float_value,p.value.double_value AS double_value FROM UNNEST(e.event_params) p WHERE p.key='board' AND c.family='quickplay') AS board_values,
    ARRAY(SELECT AS STRUCT p.value.string_value AS string_value,p.value.int_value AS int_value,p.value.float_value AS float_value,p.value.double_value AS double_value FROM UNNEST(e.event_params) p WHERE p.key='firebase_screen_id') AS screen_id_values,
    ARRAY(SELECT AS STRUCT p.value.string_value AS string_value,p.value.int_value AS int_value,p.value.float_value AS float_value,p.value.double_value AS double_value FROM UNNEST(e.event_params) p WHERE p.key='firebase_screen_class') AS screen_class_values
  FROM `firebase-public-project.analytics_153293282.events_*` e
  JOIN event_catalog c ON c.source_event_name=e.event_name
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'

    AND c.family='quickplay'
),
extracted AS (
SELECT * FROM source_events
),
inspected AS (
SELECT *,
    ARRAY_LENGTH(board_values) AS board_records,
    board_values[SAFE_OFFSET(0)] AS board_v,
    (SELECT COUNTIF(v.string_value IS NOT NULL OR v.int_value IS NOT NULL OR v.float_value IS NOT NULL OR v.double_value IS NOT NULL) FROM UNNEST(board_values) v) AS board_nonnull,
    ARRAY_LENGTH(screen_id_values) AS screen_id_records,
    screen_id_values[SAFE_OFFSET(0)] AS screen_id_v,
    (SELECT COUNTIF(v.string_value IS NOT NULL OR v.int_value IS NOT NULL OR v.float_value IS NOT NULL OR v.double_value IS NOT NULL) FROM UNNEST(screen_id_values) v) AS screen_id_nonnull,
    ARRAY_LENGTH(screen_class_values) AS screen_class_records,
    screen_class_values[SAFE_OFFSET(0)] AS screen_class_v,
    (SELECT COUNTIF(v.string_value IS NOT NULL OR v.int_value IS NOT NULL OR v.float_value IS NOT NULL OR v.double_value IS NOT NULL) FROM UNNEST(screen_class_values) v) AS screen_class_nonnull
  FROM extracted
),
technical AS (
SELECT *,
    board_records=1 AND board_v.string_value IS NOT NULL AND board_v.int_value IS NULL AND board_v.float_value IS NULL AND board_v.double_value IS NULL AND TRIM(board_v.string_value)!='' AS valid_board,
    screen_class_records=1 AND screen_class_v.string_value IS NOT NULL AND screen_class_v.int_value IS NULL AND screen_class_v.float_value IS NULL AND screen_class_v.double_value IS NULL AND TRIM(screen_class_v.string_value)!='' AS valid_screen_class,
    screen_id_records=1 AND screen_id_v.string_value IS NULL AND
      (CAST(screen_id_v.int_value IS NOT NULL AS INT64)+CAST(screen_id_v.float_value IS NOT NULL AS INT64)+CAST(screen_id_v.double_value IS NOT NULL AS INT64))=1 AND (
      screen_id_v.int_value IS NOT NULL OR
      (screen_id_v.float_value IS NOT NULL AND NOT IS_NAN(screen_id_v.float_value) AND NOT IS_INF(screen_id_v.float_value)
        AND screen_id_v.float_value=TRUNC(screen_id_v.float_value) AND ABS(screen_id_v.float_value)<=9007199254740991 AND SAFE_CAST(screen_id_v.float_value AS INT64) IS NOT NULL) OR
      (screen_id_v.double_value IS NOT NULL AND NOT IS_NAN(screen_id_v.double_value) AND NOT IS_INF(screen_id_v.double_value)
        AND screen_id_v.double_value=TRUNC(screen_id_v.double_value) AND ABS(screen_id_v.double_value)<=9007199254740991 AND SAFE_CAST(screen_id_v.double_value AS INT64) IS NOT NULL)
    ) AS valid_screen_id
  FROM inspected
),
normalized AS (
SELECT *,IF(valid_user,user_pseudo_id,NULL) AS user_key,
    IF(valid_board,board_v.string_value,NULL) AS exact_board,
    IF(valid_screen_class,screen_class_v.string_value,NULL) AS exact_screen_class,
    CASE WHEN valid_screen_id THEN CASE WHEN screen_id_v.int_value IS NOT NULL THEN screen_id_v.int_value
      WHEN screen_id_v.float_value IS NOT NULL THEN SAFE_CAST(screen_id_v.float_value AS INT64)
      WHEN screen_id_v.double_value IS NOT NULL THEN SAFE_CAST(screen_id_v.double_value AS INT64) END END AS normalized_screen_id,
    CASE WHEN valid_screen_id THEN TO_JSON_STRING(STRUCT(
      CASE WHEN screen_id_v.int_value IS NOT NULL THEN 'INT64' WHEN screen_id_v.float_value IS NOT NULL THEN 'FLOAT' ELSE 'DOUBLE' END AS storage_type,
      screen_id_v.int_value AS int_value,screen_id_v.float_value AS float_value,screen_id_v.double_value AS double_value)) END AS raw_screen_id
  FROM technical
),
parameter_inspection AS (
SELECT *,ARRAY(SELECT AS STRUCT k.parameter_key,ARRAY_LENGTH(k.vals) AS parameter_records,
    (SELECT COUNTIF(v.string_value IS NOT NULL OR v.int_value IS NOT NULL OR v.float_value IS NOT NULL OR v.double_value IS NOT NULL) FROM UNNEST(k.vals) v) AS nonnull_records,
    (SELECT COUNTIF(v.string_value IS NOT NULL) FROM UNNEST(k.vals) v) AS string_values,
    (SELECT COUNTIF(v.int_value IS NOT NULL) FROM UNNEST(k.vals) v) AS int_values,
    (SELECT COUNTIF(v.float_value IS NOT NULL) FROM UNNEST(k.vals) v) AS float_values,
    (SELECT COUNTIF(v.double_value IS NOT NULL) FROM UNNEST(k.vals) v) AS double_values,
    (SELECT COUNTIF(v.string_value IS NULL AND v.int_value IS NULL AND v.float_value IS NULL AND v.double_value IS NULL) FROM UNNEST(k.vals) v) AS all_null_records,
    (SELECT COUNTIF(CAST(v.string_value IS NOT NULL AS INT64)+CAST(v.int_value IS NOT NULL AS INT64)+CAST(v.float_value IS NOT NULL AS INT64)+CAST(v.double_value IS NOT NULL AS INT64)>1) FROM UNNEST(k.vals) v) AS conflicting_records,
    (SELECT COUNTIF(IF(k.parameter_key='firebase_screen_id',v.string_value IS NOT NULL,v.int_value IS NOT NULL OR v.float_value IS NOT NULL OR v.double_value IS NOT NULL)) FROM UNNEST(k.vals) v) AS unexpected_type_records,
    (SELECT COUNTIF(v.string_value='') FROM UNNEST(k.vals) v) AS empty_string_records,
    (SELECT COUNTIF(v.string_value!='' AND TRIM(v.string_value)='') FROM UNNEST(k.vals) v) AS whitespace_only_records,
    (SELECT COUNTIF(v.string_value!=TRIM(v.string_value)) FROM UNNEST(k.vals) v) AS trim_would_change_records,
    (SELECT COUNTIF(v.string_value!=LOWER(v.string_value)) FROM UNNEST(k.vals) v) AS lower_would_change_records,k.technically_valid
    FROM UNNEST([
    STRUCT('board' AS parameter_key,board_values AS vals,valid_board AS technically_valid),
    STRUCT('firebase_screen_id' AS parameter_key,screen_id_values AS vals,valid_screen_id AS technically_valid),
    STRUCT('firebase_screen_class' AS parameter_key,screen_class_values AS vals,valid_screen_class AS technically_valid)
    ]) k WHERE k.parameter_key!='board' OR family='quickplay') AS parameter_stats
  FROM normalized
),
scoped_events AS (
-- Deliberate scope/period copies start only after per-source-event extraction.
  SELECT e.*,d.scope,d.event_name,p.period_kind,p.reported_month
  FROM parameter_inspection e CROSS JOIN UNNEST([
    STRUCT('event' AS scope,e.source_event_name AS event_name),STRUCT('family',CONCAT('__',UPPER(e.family),'__'))]) d
  CROSS JOIN UNNEST([STRUCT('all_period' AS period_kind,CAST(NULL AS DATE) AS reported_month),STRUCT('month',DATE_TRUNC(e.reported_date,MONTH))]) p
  WHERE p.period_kind='all_period' OR e.reported_date IS NOT NULL
),
represented_events AS (
SELECT e.*,r.representation,r.screen_key FROM scoped_events e CROSS JOIN UNNEST([
    STRUCT('raw' AS representation,e.raw_screen_id AS screen_key),STRUCT('normalized',CAST(e.normalized_screen_id AS STRING))]) r
),
entity_occurrences AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,source_event_name,reported_date,user_key,v.entity_kind,v.entity_key,
    source_event_name IN ('level_start_quickplay','level_start') AS is_start
  FROM represented_events CROSS JOIN UNNEST([
    STRUCT('board' AS entity_kind,exact_board AS entity_key,valid_board AND family='quickplay' AS included),
    STRUCT('screen_id',screen_key,valid_screen_id)]) v WHERE v.included AND v.entity_kind='board'
),
entity_user_counts AS (
-- PRIVATE: never exported; NULL user bucket is excluded from user-scoped metrics.
  SELECT family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key,user_key,COUNT(*) AS event_count,COUNTIF(is_start) AS start_emissions,
    COUNT(DISTINCT reported_date) AS reported_dates,COUNT(DISTINCT DATE_TRUNC(reported_date,MONTH)) AS reported_months
  FROM entity_occurrences GROUP BY family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key,user_key
),
entity_reuse AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key,
    COUNTIF(user_key IS NOT NULL AND event_count>1) AS within_user_reuse_users,
    COUNTIF(user_key IS NOT NULL AND start_emissions>1) AS repeated_start_users,
    SUM(IF(user_key IS NOT NULL,GREATEST(start_emissions-1,0),0)) AS repeated_start_excess_emissions,
    COUNTIF(user_key IS NOT NULL AND reported_dates>1) AS multi_reported_date_users,
    COUNTIF(user_key IS NOT NULL AND reported_months>1) AS multi_reported_month_users
  FROM entity_user_counts GROUP BY family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key
),
entity_values AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key,COUNT(*) AS event_count,COUNT(DISTINCT user_key) AS distinct_users,
    COUNTIF(user_key IS NULL) AS unidentified_events,COUNTIF(is_start) AS start_emissions,
    COUNT(DISTINCT source_event_name) AS observed_event_types,
    TO_JSON_STRING(ARRAY_AGG(DISTINCT source_event_name ORDER BY source_event_name)) AS event_type_set,
    COUNT(DISTINCT reported_date) AS reported_dates,COUNT(DISTINCT DATE_TRUNC(reported_date,MONTH)) AS reported_months,MIN(reported_date) AS first_reported_date,MAX(reported_date) AS last_reported_date
  FROM entity_occurrences GROUP BY family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key
),
entity_diagnostics AS (
SELECT v.*,r.* EXCEPT(family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key) FROM entity_values v JOIN entity_reuse r ON v.family IS NOT DISTINCT FROM r.family AND v.scope IS NOT DISTINCT FROM r.scope AND v.event_name IS NOT DISTINCT FROM r.event_name AND v.period_kind IS NOT DISTINCT FROM r.period_kind AND v.reported_month IS NOT DISTINCT FROM r.reported_month AND v.representation IS NOT DISTINCT FROM r.representation AND v.entity_kind IS NOT DISTINCT FROM r.entity_kind AND v.entity_key IS NOT DISTINCT FROM r.entity_key
),
entity_summary AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,entity_kind,COUNT(*) AS distinct_values,SUM(event_count) AS eligible_events,
    SUM(unidentified_events) AS unidentified_events,SUM(distinct_users) AS identified_user_value_pairs,
    SUM(multi_reported_month_users) AS multi_month_user_value_pairs,COUNTIF(reported_months>1) AS multi_month_values,
    COUNTIF(distinct_users>1) AS cross_user_values,SUM(IF(distinct_users>1,event_count,0)) AS events_on_cross_user_values,
    SUM(within_user_reuse_users) AS reused_user_value_pairs,SUM(repeated_start_users) AS repeated_start_user_value_pairs,
    SUM(repeated_start_excess_emissions) AS repeated_start_excess_emissions,
    COUNTIF(reported_dates>1) AS multi_date_values,COUNTIF(observed_event_types>1) AS cross_event_type_values
  FROM entity_diagnostics GROUP BY family,scope,event_name,period_kind,reported_month,representation,entity_kind
),
per_user_entity_counts AS (
-- PRIVATE: only histogram of values-per-user is exported.
  SELECT family,scope,event_name,period_kind,reported_month,representation,entity_kind,user_key,COUNT(*) AS values_per_user,SUM(event_count) AS eligible_events
  FROM entity_user_counts WHERE user_key IS NOT NULL GROUP BY family,scope,event_name,period_kind,reported_month,representation,entity_kind,user_key
),
user_entity_hist AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,entity_kind,values_per_user,COUNT(*) AS user_count,SUM(eligible_events) AS eligible_events
  FROM per_user_entity_counts GROUP BY family,scope,event_name,period_kind,reported_month,representation,entity_kind,values_per_user
),
output AS (
  SELECT 'entity_value' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,entity_kind AS entity_kind,CAST(NULL AS STRING) AS direction,entity_key AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(STRUCT(event_count,distinct_users,unidentified_events,start_emissions,observed_event_types,event_type_set,reported_dates,reported_months,first_reported_date,last_reported_date,within_user_reuse_users,repeated_start_users,repeated_start_excess_emissions,multi_reported_date_users,multi_reported_month_users)) AS metrics_json FROM entity_diagnostics d
  UNION ALL
  SELECT 'entity_summary' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,entity_kind AS entity_kind,CAST(NULL AS STRING) AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(s) AS metrics_json FROM entity_summary s
  UNION ALL
  SELECT 'user_entity_hist' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,entity_kind AS entity_kind,CAST(NULL AS STRING) AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,values_per_user AS bucket,
    TO_JSON_STRING(STRUCT(user_count,eligible_events)) AS metrics_json FROM user_entity_hist h
)
SELECT * FROM output
ORDER BY row_type,family,scope,event_name,period_kind,reported_month,representation,entity_kind,direction,entity_key,counterpart_key,bucket;
