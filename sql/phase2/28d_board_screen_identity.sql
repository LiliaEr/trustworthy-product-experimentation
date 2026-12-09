-- SQL28D: User-scoped Joint Mapping plus deferred user-counter fragments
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
scope_catalog AS (
SELECT family,'event' AS scope,source_event_name AS event_name FROM event_catalog
  UNION ALL SELECT DISTINCT family,'family',CONCAT('__',UPPER(family),'__') FROM event_catalog
),
scoped_events AS (
-- Deliberate scope/period copies start only after per-source-event extraction.
  SELECT e.*,d.scope,d.event_name,p.period_kind,p.reported_month
  FROM parameter_inspection e CROSS JOIN UNNEST([
    STRUCT('event' AS scope,e.source_event_name AS event_name),STRUCT('family',CONCAT('__',UPPER(e.family),'__'))]) d
  CROSS JOIN UNNEST([STRUCT('all_period' AS period_kind,CAST(NULL AS DATE) AS reported_month),STRUCT('month',DATE_TRUNC(e.reported_date,MONTH))]) p
  WHERE p.period_kind='all_period' OR e.reported_date IS NOT NULL
),
coverage_catalog AS (
SELECT c.*,p.period_kind,p.reported_month FROM scope_catalog c CROSS JOIN UNNEST(
    ARRAY_CONCAT([STRUCT('all_period' AS period_kind,CAST(NULL AS DATE) AS reported_month)],
      ARRAY(SELECT AS STRUCT 'month' AS period_kind,d AS reported_month FROM UNNEST(GENERATE_DATE_ARRAY(DATE '2018-06-01',DATE '2018-10-01',INTERVAL 1 MONTH)) d))) p
),
coverage AS (
SELECT c.family,c.scope,c.event_name,c.period_kind,c.reported_month,
    COUNTIF(e.source_event_name IS NOT NULL) AS total_events,
    COUNT(DISTINCT e.user_key) AS identified_users,
    COUNTIF(e.source_event_name IS NOT NULL AND NOT e.valid_user) AS invalid_user_events,
    COUNTIF(e.source_event_name IS NOT NULL AND e.reported_date IS NULL) AS invalid_date_events,
    IF(c.family='quickplay',COUNTIF(board_records>0),NULL) AS board_key_events,
    IF(c.family='quickplay',COUNTIF(board_nonnull>0),NULL) AS board_nonnull_events,
    IF(c.family='quickplay',COUNTIF(valid_board),NULL) AS board_valid_events,
    COUNTIF(screen_id_records>0) AS screen_id_key_events,
    COUNTIF(screen_id_nonnull>0) AS screen_id_nonnull_events,
    COUNTIF(valid_screen_id) AS screen_id_valid_events,
    COUNTIF(screen_class_records>0) AS screen_class_key_events,
    COUNTIF(screen_class_nonnull>0) AS screen_class_nonnull_events,
    COUNTIF(valid_screen_class) AS screen_class_valid_events,
    COUNTIF(screen_id_records>0 AND screen_class_records>0) AS screen_class_joint_key_events,
    COUNTIF(screen_id_nonnull>0 AND screen_class_nonnull>0) AS screen_class_joint_nonnull_events,
    COUNTIF(valid_screen_id AND valid_screen_class) AS screen_class_joint_valid_events,
    IF(c.family='quickplay',COUNTIF(board_records>0 AND screen_id_records>0),NULL) AS board_screen_joint_key_events,
    IF(c.family='quickplay',COUNTIF(board_nonnull>0 AND screen_id_nonnull>0),NULL) AS board_screen_joint_nonnull_events,
    IF(c.family='quickplay',COUNTIF(valid_board AND valid_screen_id),NULL) AS board_screen_joint_valid_events,
    IF(c.family='quickplay',COUNTIF(board_records>0 AND screen_id_records>0 AND screen_class_records>0),NULL) AS triple_joint_key_events,
    IF(c.family='quickplay',COUNTIF(board_nonnull>0 AND screen_id_nonnull>0 AND screen_class_nonnull>0),NULL) AS triple_joint_nonnull_events,
    IF(c.family='quickplay',COUNTIF(valid_board AND valid_screen_id AND valid_screen_class),NULL) AS triple_joint_valid_events
  FROM coverage_catalog c LEFT JOIN scoped_events e ON c.family IS NOT DISTINCT FROM e.family AND c.scope IS NOT DISTINCT FROM e.scope AND c.event_name IS NOT DISTINCT FROM e.event_name AND c.period_kind IS NOT DISTINCT FROM e.period_kind AND c.reported_month IS NOT DISTINCT FROM e.reported_month
  GROUP BY c.family,c.scope,c.event_name,c.period_kind,c.reported_month
),
represented_events AS (
SELECT e.*,r.representation,r.screen_key FROM scoped_events e CROSS JOIN UNNEST([
    STRUCT('raw' AS representation,e.raw_screen_id AS screen_key),STRUCT('normalized',CAST(e.normalized_screen_id AS STRING))]) r
),
relations AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,source_event_name,reported_date,user_key,r.relation,r.left_key,r.right_key
  FROM represented_events CROSS JOIN UNNEST([
    STRUCT('board_screen' AS relation,exact_board AS left_key,screen_key AS right_key,valid_board AND valid_screen_id AND family='quickplay' AS included),
    STRUCT('screen_class',screen_key,exact_screen_class,valid_screen_id AND valid_screen_class)]) r WHERE r.included
),
relation_pairs AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,left_key,right_key,COUNT(*) AS event_count,COUNT(DISTINCT user_key) AS distinct_users,
    COUNTIF(user_key IS NULL) AS unidentified_events,COUNT(DISTINCT reported_date) AS reported_dates
  FROM relations GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,left_key,right_key
),
pair_degrees AS (
SELECT *,COUNT(*) OVER(PARTITION BY family,scope,event_name,period_kind,reported_month,representation,relation,left_key) AS rights_per_left,
    COUNT(*) OVER(PARTITION BY family,scope,event_name,period_kind,reported_month,representation,relation,right_key) AS lefts_per_right FROM relation_pairs
),
relation_summary AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,SUM(event_count) AS joint_valid_events,SUM(unidentified_events) AS unidentified_events,
    COUNT(*) AS distinct_pairs,COUNT(DISTINCT left_key) AS distinct_left,COUNT(DISTINCT right_key) AS distinct_right,
    COUNT(DISTINCT IF(rights_per_left>1,left_key,NULL)) AS ambiguous_left,
    COUNT(DISTINCT IF(lefts_per_right>1,right_key,NULL)) AS ambiguous_right,
    SUM(IF(rights_per_left>1,event_count,0)) AS events_affected_left,
    SUM(IF(lefts_per_right>1,event_count,0)) AS events_affected_right,
    SUM(IF(rights_per_left>1 OR lefts_per_right>1,event_count,0)) AS events_affected_either
  FROM pair_degrees GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation
),
dependency_atoms AS (
SELECT r.*,d.direction,d.determinant,d.counterpart FROM relations r CROSS JOIN UNNEST([
    STRUCT('left_to_right' AS direction,r.left_key AS determinant,r.right_key AS counterpart),
    STRUCT('right_to_left',r.right_key,r.left_key)]) d
),
global_dependencies AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant,COUNT(DISTINCT counterpart) AS counterpart_count,COUNT(*) AS event_count,
    COUNT(DISTINCT user_key) AS distinct_users
  FROM dependency_atoms GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant
),
user_dependencies AS (
-- PRIVATE determinant includes exact user; no identifier or individual set is exported.
  SELECT family,scope,event_name,period_kind,reported_month,representation,relation,direction,user_key,determinant,COUNT(DISTINCT counterpart) AS counterpart_count,COUNT(*) AS event_count
  FROM dependency_atoms WHERE user_key IS NOT NULL GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,direction,user_key,determinant
),
user_dependency_hist AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,direction,counterpart_count,COUNT(*) AS user_determinants,
    COUNT(DISTINCT user_key) AS distinct_users,SUM(event_count) AS eligible_events
  FROM user_dependencies GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,direction,counterpart_count
),
global_sets AS (
SELECT DISTINCT family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant,counterpart FROM dependency_atoms WHERE period_kind='month'
),
global_base AS (
SELECT *,LAG(reported_month) OVER(PARTITION BY family,scope,event_name,representation,relation,direction,determinant ORDER BY reported_month) AS previous_observed_month FROM global_dependencies WHERE period_kind='month'
),
global_differences AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant,SUM(added) AS added_counterparts,SUM(removed) AS removed_counterparts FROM (
    SELECT b.family,b.scope,b.event_name,b.period_kind,b.reported_month,b.representation,b.relation,b.direction,b.determinant,CAST(prev.counterpart IS NULL AS INT64) AS added,0 AS removed FROM global_base b JOIN global_sets cur ON b.family IS NOT DISTINCT FROM cur.family AND b.scope IS NOT DISTINCT FROM cur.scope AND b.event_name IS NOT DISTINCT FROM cur.event_name AND b.representation IS NOT DISTINCT FROM cur.representation AND b.relation IS NOT DISTINCT FROM cur.relation AND b.direction IS NOT DISTINCT FROM cur.direction AND b.determinant IS NOT DISTINCT FROM cur.determinant AND cur.reported_month=b.reported_month LEFT JOIN global_sets prev ON b.family IS NOT DISTINCT FROM prev.family AND b.scope IS NOT DISTINCT FROM prev.scope AND b.event_name IS NOT DISTINCT FROM prev.event_name AND b.representation IS NOT DISTINCT FROM prev.representation AND b.relation IS NOT DISTINCT FROM prev.relation AND b.direction IS NOT DISTINCT FROM prev.direction AND b.determinant IS NOT DISTINCT FROM prev.determinant AND prev.reported_month=b.previous_observed_month AND prev.counterpart=cur.counterpart WHERE b.previous_observed_month IS NOT NULL
    UNION ALL
    SELECT b.family,b.scope,b.event_name,b.period_kind,b.reported_month,b.representation,b.relation,b.direction,b.determinant,0,CAST(cur.counterpart IS NULL AS INT64) FROM global_base b JOIN global_sets prev ON b.family IS NOT DISTINCT FROM prev.family AND b.scope IS NOT DISTINCT FROM prev.scope AND b.event_name IS NOT DISTINCT FROM prev.event_name AND b.representation IS NOT DISTINCT FROM prev.representation AND b.relation IS NOT DISTINCT FROM prev.relation AND b.direction IS NOT DISTINCT FROM prev.direction AND b.determinant IS NOT DISTINCT FROM prev.determinant AND prev.reported_month=b.previous_observed_month LEFT JOIN global_sets cur ON b.family IS NOT DISTINCT FROM cur.family AND b.scope IS NOT DISTINCT FROM cur.scope AND b.event_name IS NOT DISTINCT FROM cur.event_name AND b.representation IS NOT DISTINCT FROM cur.representation AND b.relation IS NOT DISTINCT FROM cur.relation AND b.direction IS NOT DISTINCT FROM cur.direction AND b.determinant IS NOT DISTINCT FROM cur.determinant AND cur.reported_month=b.reported_month AND cur.counterpart=prev.counterpart WHERE b.previous_observed_month IS NOT NULL
  ) GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant
),
global_temporal AS (
SELECT b.*,d.added_counterparts,d.removed_counterparts FROM global_base b LEFT JOIN global_differences d ON b.family IS NOT DISTINCT FROM d.family AND b.scope IS NOT DISTINCT FROM d.scope AND b.event_name IS NOT DISTINCT FROM d.event_name AND b.period_kind IS NOT DISTINCT FROM d.period_kind AND b.reported_month IS NOT DISTINCT FROM d.reported_month AND b.representation IS NOT DISTINCT FROM d.representation AND b.relation IS NOT DISTINCT FROM d.relation AND b.direction IS NOT DISTINCT FROM d.direction AND b.determinant IS NOT DISTINCT FROM d.determinant
),
user_sets AS (
SELECT DISTINCT family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant,user_key,counterpart FROM dependency_atoms WHERE period_kind='month' AND user_key IS NOT NULL
),
user_base AS (
SELECT *,LAG(reported_month) OVER(PARTITION BY family,scope,event_name,representation,relation,direction,determinant,user_key ORDER BY reported_month) AS previous_observed_month FROM user_dependencies WHERE period_kind='month'
),
user_differences AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant,user_key,SUM(added) AS added_counterparts,SUM(removed) AS removed_counterparts FROM (
    SELECT b.family,b.scope,b.event_name,b.period_kind,b.reported_month,b.representation,b.relation,b.direction,b.determinant,b.user_key,CAST(prev.counterpart IS NULL AS INT64) AS added,0 AS removed FROM user_base b JOIN user_sets cur ON b.family IS NOT DISTINCT FROM cur.family AND b.scope IS NOT DISTINCT FROM cur.scope AND b.event_name IS NOT DISTINCT FROM cur.event_name AND b.representation IS NOT DISTINCT FROM cur.representation AND b.relation IS NOT DISTINCT FROM cur.relation AND b.direction IS NOT DISTINCT FROM cur.direction AND b.determinant IS NOT DISTINCT FROM cur.determinant AND b.user_key IS NOT DISTINCT FROM cur.user_key AND cur.reported_month=b.reported_month LEFT JOIN user_sets prev ON b.family IS NOT DISTINCT FROM prev.family AND b.scope IS NOT DISTINCT FROM prev.scope AND b.event_name IS NOT DISTINCT FROM prev.event_name AND b.representation IS NOT DISTINCT FROM prev.representation AND b.relation IS NOT DISTINCT FROM prev.relation AND b.direction IS NOT DISTINCT FROM prev.direction AND b.determinant IS NOT DISTINCT FROM prev.determinant AND b.user_key IS NOT DISTINCT FROM prev.user_key AND prev.reported_month=b.previous_observed_month AND prev.counterpart=cur.counterpart WHERE b.previous_observed_month IS NOT NULL
    UNION ALL
    SELECT b.family,b.scope,b.event_name,b.period_kind,b.reported_month,b.representation,b.relation,b.direction,b.determinant,b.user_key,0,CAST(cur.counterpart IS NULL AS INT64) FROM user_base b JOIN user_sets prev ON b.family IS NOT DISTINCT FROM prev.family AND b.scope IS NOT DISTINCT FROM prev.scope AND b.event_name IS NOT DISTINCT FROM prev.event_name AND b.representation IS NOT DISTINCT FROM prev.representation AND b.relation IS NOT DISTINCT FROM prev.relation AND b.direction IS NOT DISTINCT FROM prev.direction AND b.determinant IS NOT DISTINCT FROM prev.determinant AND b.user_key IS NOT DISTINCT FROM prev.user_key AND prev.reported_month=b.previous_observed_month LEFT JOIN user_sets cur ON b.family IS NOT DISTINCT FROM cur.family AND b.scope IS NOT DISTINCT FROM cur.scope AND b.event_name IS NOT DISTINCT FROM cur.event_name AND b.representation IS NOT DISTINCT FROM cur.representation AND b.relation IS NOT DISTINCT FROM cur.relation AND b.direction IS NOT DISTINCT FROM cur.direction AND b.determinant IS NOT DISTINCT FROM cur.determinant AND b.user_key IS NOT DISTINCT FROM cur.user_key AND cur.reported_month=b.reported_month AND cur.counterpart=prev.counterpart WHERE b.previous_observed_month IS NOT NULL
  ) GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant,user_key
),
user_temporal AS (
SELECT b.*,d.added_counterparts,d.removed_counterparts FROM user_base b LEFT JOIN user_differences d ON b.family IS NOT DISTINCT FROM d.family AND b.scope IS NOT DISTINCT FROM d.scope AND b.event_name IS NOT DISTINCT FROM d.event_name AND b.period_kind IS NOT DISTINCT FROM d.period_kind AND b.reported_month IS NOT DISTINCT FROM d.reported_month AND b.representation IS NOT DISTINCT FROM d.representation AND b.relation IS NOT DISTINCT FROM d.relation AND b.direction IS NOT DISTINCT FROM d.direction AND b.determinant IS NOT DISTINCT FROM d.determinant AND b.user_key IS NOT DISTINCT FROM d.user_key
),
user_temporal_flags AS (
SELECT *,CASE WHEN previous_observed_month IS NULL THEN 0 ELSE
    1+2*CAST(added_counterparts>0 OR removed_counterparts>0 AS INT64)+4*CAST(DATE_DIFF(reported_month,previous_observed_month,MONTH)>1 AS INT64) END AS comparison_state
  FROM user_temporal
),
user_temporal_hist AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,direction,comparison_state,COUNT(*) AS user_determinants,
    COUNT(DISTINCT user_key) AS distinct_users,SUM(event_count) AS eligible_events,
    SUM(added_counterparts) AS added_counterparts,SUM(removed_counterparts) AS removed_counterparts
  FROM user_temporal_flags GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,direction,comparison_state
),
output AS (
SELECT 'coverage' AS row_type,family,scope,event_name,period_kind,reported_month,'not_applicable' AS representation,'not_applicable' AS entity_kind,CAST(NULL AS STRING) AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(STRUCT(STRUCT(identified_users,invalid_user_events) AS counts)) AS metrics_json FROM coverage c
  UNION ALL
  SELECT 'relation_pair' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,relation AS entity_kind,CAST(NULL AS STRING) AS direction,left_key AS entity_key,right_key AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(STRUCT(distinct_users,unidentified_events)) AS metrics_json FROM pair_degrees p
  UNION ALL
  SELECT 'relation_summary' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,relation AS entity_kind,CAST(NULL AS STRING) AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(STRUCT(unidentified_events)) AS metrics_json FROM relation_summary s
  UNION ALL
  SELECT 'global_dependency' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,relation AS entity_kind,direction AS direction,determinant AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(STRUCT(distinct_users)) AS metrics_json FROM global_dependencies d
  UNION ALL
  SELECT 'global_temporal' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,relation AS entity_kind,direction AS direction,determinant AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(STRUCT(distinct_users)) AS metrics_json FROM global_temporal t
  UNION ALL
  SELECT 'user_dependency_hist' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,relation AS entity_kind,direction AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,counterpart_count AS bucket,
    TO_JSON_STRING(STRUCT(user_determinants,distinct_users,eligible_events)) AS metrics_json FROM user_dependency_hist h
  UNION ALL
  SELECT 'user_temporal_hist' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,relation AS entity_kind,direction AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,comparison_state AS bucket,
    TO_JSON_STRING(STRUCT(user_determinants,distinct_users,eligible_events,added_counterparts,removed_counterparts)) AS metrics_json FROM user_temporal_hist h
)
SELECT * FROM output
ORDER BY row_type,family,scope,event_name,period_kind,reported_month,representation,entity_kind,direction,entity_key,counterpart_key,bucket;
