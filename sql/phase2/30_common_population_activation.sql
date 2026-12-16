-- SQL30: SQL29 common 7-day-mature population; exact continuous delay quantiles.
-- One aggregate SELECT; no identifiers exported. Dates/deadlines unchanged.
WITH source AS (
  SELECT user_pseudo_id, event_name, event_timestamp
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
    AND event_name IN ('first_open','level_start','level_start_quickplay',
      'level_end','level_end_quickplay','level_complete','level_complete_quickplay',
      'level_fail','level_fail_quickplay','level_reset','level_reset_quickplay',
      'level_retry','level_retry_quickplay','post_score','use_extra_steps',
      'level_up','completed_5_levels')
), cleaned AS (
  SELECT *, user_pseudo_id IS NOT NULL AND TRIM(user_pseudo_id) != '' AS valid_id,
    event_timestamp BETWEEN 1 AND 253402300799999999 AS valid_ts
  FROM source
), anchored AS (
  SELECT *, MIN(IF(event_name='first_open' AND valid_ts,event_timestamp,NULL))
    OVER (PARTITION BY user_pseudo_id) AS entry_us
  FROM cleaned WHERE valid_id
), users AS (
  SELECT user_pseudo_id, MIN(entry_us) AS entry_us,
    COUNTIF(event_name='first_open') AS open_events,
    COUNTIF(event_name='first_open' AND NOT COALESCE(valid_ts,FALSE)) AS invalid_open_events,
    COUNTIF(event_name IN ('level_start','level_start_quickplay') AND NOT COALESCE(valid_ts,FALSE)) AS invalid_start_events,
    COUNTIF(event_name!='first_open' AND valid_ts AND event_timestamp < entry_us) AS earlier_gameplay,
    COUNTIF(event_name IN ('level_start','level_start_quickplay') AND valid_ts AND event_timestamp = entry_us) AS tied_starts,
    COUNTIF(event_name='first_open' AND valid_ts AND event_timestamp = entry_us) AS entry_open_events,
    MIN(IF(event_name IN ('level_start','level_start_quickplay') AND valid_ts AND event_timestamp > entry_us,
      event_timestamp,NULL)) AS activation_us
  FROM anchored GROUP BY user_pseudo_id
)
, eligible AS (
  SELECT *, (activation_us-entry_us)/1000000.0 AS delay_seconds,
    activation_us < entry_us + 86400000000 AS activated_24h,
    activation_us < entry_us + 604800000000 AS activated_7d
  FROM users
  WHERE invalid_open_events=0
    AND entry_us >= 1528848000000000 AND entry_us < 1538524800000000
    AND entry_us + 604800000000 <= 1538524800000000
), expanded AS (
  SELECT *, 'all' AS stratum FROM eligible
  UNION ALL
  SELECT *, IF(earlier_gameplay>0,'recorded_earlier_gameplay','no_recorded_earlier_gameplay') AS stratum
  FROM eligible
), strata AS (
  SELECT 'all' AS stratum UNION ALL SELECT 'recorded_earlier_gameplay'
  UNION ALL SELECT 'no_recorded_earlier_gameplay'
), cells AS (
  SELECT g.stratum, e.user_pseudo_id, COALESCE(e.activated_24h,FALSE) AS activated_24h,
    COALESCE(e.activated_7d,FALSE) AS activated_7d,
    IF(e.activated_24h,e.delay_seconds,NULL) AS delay_24h,
    IF(e.activated_7d,e.delay_seconds,NULL) AS delay_7d
  FROM strata g LEFT JOIN expanded e ON g.stratum=e.stratum
), quantiles AS (
  SELECT *,
    PERCENTILE_CONT(delay_24h, 0.5) OVER (PARTITION BY stratum) AS delay_24h_median_seconds,
    PERCENTILE_CONT(delay_24h, 0.75) OVER (PARTITION BY stratum) AS delay_24h_p75_seconds,
    PERCENTILE_CONT(delay_24h, 0.9) OVER (PARTITION BY stratum) AS delay_24h_p90_seconds,
    PERCENTILE_CONT(delay_24h, 0.95) OVER (PARTITION BY stratum) AS delay_24h_p95_seconds,
    PERCENTILE_CONT(delay_7d, 0.5) OVER (PARTITION BY stratum) AS delay_7d_median_seconds,
    PERCENTILE_CONT(delay_7d, 0.75) OVER (PARTITION BY stratum) AS delay_7d_p75_seconds,
    PERCENTILE_CONT(delay_7d, 0.9) OVER (PARTITION BY stratum) AS delay_7d_p90_seconds,
    PERCENTILE_CONT(delay_7d, 0.95) OVER (PARTITION BY stratum) AS delay_7d_p95_seconds
  FROM cells
)
SELECT stratum, COUNT(user_pseudo_id) AS eligible_users,
  COUNTIF(activated_24h) AS activated_24h_users,
  COUNTIF(activated_7d) AS activated_7d_users,
  COUNTIF(activated_7d AND NOT COALESCE(activated_24h,FALSE)) AS incremental_24h_to_7d_users,
  COUNTIF(activated_24h AND NOT COALESCE(activated_7d,FALSE)) AS nesting_violation_users,
  COUNT(user_pseudo_id)-COUNTIF(activated_24h) AS no_activation_24h_users,
  COUNT(user_pseudo_id)-COUNTIF(activated_7d) AS no_activation_7d_users,
  SAFE_DIVIDE(COUNTIF(activated_24h),COUNT(user_pseudo_id)) AS activation_24h_rate,
  SAFE_DIVIDE(COUNTIF(activated_7d),COUNT(user_pseudo_id)) AS activation_7d_rate,
  100*SAFE_DIVIDE(COUNTIF(activated_7d)-COUNTIF(activated_24h),COUNT(user_pseudo_id)) AS activation_gain_percentage_points,
  SAFE_DIVIDE(COUNT(user_pseudo_id)-COUNTIF(activated_24h),COUNT(user_pseudo_id)) AS drop_off_24h_rate,
  SAFE_DIVIDE(COUNT(user_pseudo_id)-COUNTIF(activated_7d),COUNT(user_pseudo_id)) AS drop_off_7d_rate,
  MAX(delay_24h_median_seconds) AS delay_24h_median_seconds,
  MAX(delay_24h_p75_seconds) AS delay_24h_p75_seconds,
  MAX(delay_24h_p90_seconds) AS delay_24h_p90_seconds,
  MAX(delay_24h_p95_seconds) AS delay_24h_p95_seconds,
  MAX(delay_7d_median_seconds) AS delay_7d_median_seconds,
  MAX(delay_7d_p75_seconds) AS delay_7d_p75_seconds,
  MAX(delay_7d_p90_seconds) AS delay_7d_p90_seconds,
  MAX(delay_7d_p95_seconds) AS delay_7d_p95_seconds
FROM quantiles GROUP BY stratum ORDER BY stratum
