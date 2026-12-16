-- Recorded activation, not acquisition. Aggregate-only, two horizon-specific populations.
-- UTC interior [2018-06-13,2018-10-03); all source history anchors entry first.
-- Microseconds: deadline <= U is mature; successor must be > entry AND < deadline.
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
), horizons AS (
  SELECT 24 AS window_hours UNION ALL SELECT 168 AS window_hours
), classified AS (
  SELECT *, entry_us >= 1528848000000000 AND entry_us < 1538524800000000
    AND invalid_open_events=0 AS in_boundary,
    entry_us + window_hours * 3600000000 AS deadline_us
  FROM users CROSS JOIN horizons
), scored AS (
  SELECT *, COALESCE(in_boundary AND deadline_us <= 1538524800000000,FALSE) AS eligible
  FROM classified
), cells AS (
  SELECT *, eligible AND activation_us < deadline_us AS activated
  FROM scored
), quality AS (
  SELECT COUNT(*) AS selected_source_events,
    COUNTIF(NOT valid_id) AS invalid_id_events,
    COUNTIF(NOT COALESCE(valid_ts,FALSE)) AS invalid_timestamp_events
  FROM cleaned
)
SELECT window_hours,
  COUNT(*) AS selected_identified_users,
  COUNTIF(open_events=0) AS users_without_open,
  COUNTIF(invalid_open_events>0) AS users_with_invalid_open_excluded,
  COUNTIF(open_events>0 AND invalid_open_events=0 AND NOT COALESCE(in_boundary,FALSE)) AS outside_boundary_users,
  COUNTIF(in_boundary AND NOT eligible) AS immature_users,
  COUNTIF(eligible) AS eligible_users,
  COUNTIF(activated) AS activated_users,
  COUNTIF(eligible AND NOT COALESCE(activated,FALSE)) AS no_recorded_activation_users,
  SAFE_DIVIDE(COUNTIF(activated),COUNTIF(eligible)) AS activation_rate,
  SAFE_DIVIDE(COUNTIF(eligible AND NOT COALESCE(activated,FALSE)),COUNTIF(eligible)) AS drop_off_rate,
  COUNTIF(eligible AND tied_starts>0) AS entry_timestamp_tie_users,
  COUNTIF(eligible AND tied_starts>0 AND NOT COALESCE(activated,FALSE)) AS tie_without_later_activation_users,
  COUNTIF(eligible AND earlier_gameplay>0) AS earlier_gameplay_users,
  COUNTIF(eligible AND open_events>1) AS repeated_first_open_users,
  SUM(IF(eligible,open_events-1,0)) AS excess_first_open_events,
  COUNTIF(eligible AND entry_open_events>1) AS repeated_entry_timestamp_open_users,
  COUNTIF(eligible AND invalid_start_events>0) AS eligible_users_with_invalid_start_timestamp,
  COUNTIF(eligible AND activation_us=deadline_us) AS earliest_later_start_at_deadline_users,
  MIN(IF(activated,(activation_us-entry_us)/1000000.0,NULL)) AS activation_seconds_min,
  AVG(IF(activated,(activation_us-entry_us)/1000000.0,NULL)) AS activation_seconds_mean,
  MAX(IF(activated,(activation_us-entry_us)/1000000.0,NULL)) AS activation_seconds_max,
  (SELECT selected_source_events FROM quality) AS selected_source_events,
  (SELECT invalid_id_events FROM quality) AS invalid_id_events,
  (SELECT invalid_timestamp_events FROM quality) AS invalid_timestamp_events
FROM cells GROUP BY window_hours ORDER BY window_hours
