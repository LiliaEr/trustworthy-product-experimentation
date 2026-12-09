-- Phase 2.6 Step 5. Single aggregate SELECT; expected 288 unique long rows.
-- Reported A/C: 2018-06-12..2018-10-03; primary UTC: 2018-06-13..2018-10-02.
-- UTC boundary diagnostic uses 2018-06-12..2018-10-03 WITHOUT full-day assurance.
-- Anchors use ALL source history, never re-anchored after window restriction.
-- B anomalies retained in native; explicitly excluded only in B_quality scenario.
-- Common populations are ID intersections at each horizon; no E/G D0 condition.
WITH converted AS (
  SELECT user_pseudo_id, event_name,
    IF(event_timestamp > 0, SAFE.TIMESTAMP_MICROS(event_timestamp), NULL) AS event_ts,
    IF(user_first_touch_timestamp > 0,
      SAFE.TIMESTAMP_MICROS(user_first_touch_timestamp), NULL) AS touch_ts,
    IF(REGEXP_CONTAINS(COALESCE(event_date, ''), r'^[0-9]{8}$'),
      SAFE.PARSE_DATE('%Y%m%d', event_date), NULL) AS reported_date,
    COALESCE(event_name IN (
      'level_start',
      'level_start_quickplay',
      'level_end',
      'level_end_quickplay',
      'level_complete',
      'level_complete_quickplay',
      'level_fail',
      'level_fail_quickplay',
      'level_retry',
      'level_retry_quickplay',
      'level_reset',
      'level_reset_quickplay',
      'post_score',
      'use_extra_steps',
      'level_up',
      'completed_5_levels'
    ), FALSE) AS is_gameplay,
    COALESCE(event_name IN (
      'level_start',
      'level_start_quickplay',
      'level_end',
      'level_end_quickplay',
      'level_complete',
      'level_complete_quickplay',
      'level_fail',
      'level_fail_quickplay',
      'level_retry',
      'level_retry_quickplay',
      'level_reset',
      'level_reset_quickplay',
      'post_score',
      'use_extra_steps',
      'level_up',
      'completed_5_levels',
      'select_content',
      'challenge_a_friend',
      'challenge_accepted'
    ), FALSE) AS is_engagement
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
    AND user_pseudo_id IS NOT NULL AND TRIM(user_pseudo_id) != ''
), tagged AS (
  SELECT *, MIN(IF(event_name = 'first_open', event_ts, NULL))
    OVER (PARTITION BY user_pseudo_id) AS first_open_ts
  FROM converted
), date_cells AS (
  -- Joint calendar cells are compressed once; user-days are then unique per basis.
  SELECT user_pseudo_id, reported_date, DATE(event_ts, 'UTC') AS utc_date,
    LOGICAL_OR(is_gameplay) AS is_gameplay,
    LOGICAL_OR(is_engagement) AS is_engagement,
    COUNT(*) AS events, MIN(event_ts) AS min_event_ts, MAX(event_ts) AS max_event_ts,
    MIN(first_open_ts) AS open_ts,
    MIN(IF(event_name = 'first_open' AND event_ts = first_open_ts,
      reported_date, NULL)) AS a_reported,
    COUNTIF(event_name = 'first_open') AS open_events,
    COUNTIF(event_name = 'first_open' AND event_ts = first_open_ts) AS open_ties,
    MIN(touch_ts) AS min_touch, MAX(touch_ts) AS max_touch,
    COUNTIF(touch_ts > event_ts) AS inversion_events,
    COUNTIF(event_ts IS NULL) AS invalid_event_ts_events,
    COUNTIF(touch_ts IS NULL) AS invalid_touch_ts_events,
    COUNTIF(reported_date IS NULL) AS invalid_reported_date_events
  FROM tagged GROUP BY user_pseudo_id, reported_date, utc_date
), users AS (
  SELECT user_pseudo_id, MIN(a_reported) AS a_reported,
    IF(MIN(a_reported) IS NOT NULL, MIN(DATE(open_ts, 'UTC')), NULL) AS a_utc,
    MIN(reported_date) AS c_reported, MIN(utc_date) AS c_utc,
    DATE(MIN(min_touch), 'UTC') AS b_utc,
    MIN(min_touch) AS min_touch, MAX(max_touch) AS max_touch,
    SUM(open_events) AS open_events, SUM(open_ties) AS open_ties,
    SUM(inversion_events) AS inversion_events,
    MIN(min_event_ts) AS first_event_ts, MIN(open_ts) AS open_ts
  FROM date_cells GROUP BY user_pseudo_id
), user_days AS (
  SELECT user_pseudo_id, d.calendar_basis, d.activity_date,
    LOGICAL_OR(is_engagement) AS is_engagement,
    LOGICAL_OR(is_gameplay) AS is_gameplay
  FROM date_cells CROSS JOIN UNNEST([
    STRUCT('reported' AS calendar_basis, reported_date AS activity_date),
    STRUCT('UTC', utc_date)
  ]) d
  WHERE d.activity_date IS NOT NULL
  GROUP BY user_pseudo_id, calendar_basis, activity_date
), histories AS (
  SELECT user_pseudo_id,
    ARRAY_AGG(STRUCT(calendar_basis, activity_date, is_engagement, is_gameplay)) AS days
  FROM user_days GROUP BY user_pseudo_id
), eligibility AS (
  SELECT u.*, h.days, n AS day_n,
    a_reported BETWEEN DATE '2018-06-12' AND DATE_SUB(DATE '2018-10-03', INTERVAL n DAY) AS rA,
    c_reported BETWEEN DATE '2018-06-12' AND DATE_SUB(DATE '2018-10-03', INTERVAL n DAY) AS rC,
    a_utc BETWEEN DATE '2018-06-13' AND DATE_SUB(DATE '2018-10-02', INTERVAL n DAY) AS uA,
    b_utc BETWEEN DATE '2018-06-13' AND DATE_SUB(DATE '2018-10-02', INTERVAL n DAY) AS uB,
    c_utc BETWEEN DATE '2018-06-13' AND DATE_SUB(DATE '2018-10-02', INTERVAL n DAY) AS uC,
    a_utc BETWEEN DATE '2018-06-12' AND DATE_SUB(DATE '2018-10-03', INTERVAL n DAY) AS wA,
    b_utc BETWEEN DATE '2018-06-12' AND DATE_SUB(DATE '2018-10-03', INTERVAL n DAY) AS wB,
    c_utc BETWEEN DATE '2018-06-12' AND DATE_SUB(DATE '2018-10-03', INTERVAL n DAY) AS wC
  FROM users u LEFT JOIN histories h USING (user_pseudo_id)
  CROSS JOIN UNNEST([1, 7, 30]) n
), memberships AS (
  SELECT e.day_n, e.days, e.inversion_events, p.*
  FROM eligibility e CROSS JOIN UNNEST([
    STRUCT('reported' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'A' AS anchor_definition, a_reported AS anchor_date, (rA) AS included),
    STRUCT('reported' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'C' AS anchor_definition, c_reported AS anchor_date, (rC) AS included),
    STRUCT('reported' AS calendar_basis, 'pairwise_common' AS population_scenario, 'A-C' AS comparison_group, 'A' AS anchor_definition, a_reported AS anchor_date, (rA AND rC) AS included),
    STRUCT('reported' AS calendar_basis, 'pairwise_common' AS population_scenario, 'A-C' AS comparison_group, 'C' AS anchor_definition, c_reported AS anchor_date, (rA AND rC) AS included),
    STRUCT('reported' AS calendar_basis, 'matched_dates' AS population_scenario, 'A-C' AS comparison_group, 'A' AS anchor_definition, a_reported AS anchor_date, (rA AND rC AND a_reported = c_reported) AS included),
    STRUCT('reported' AS calendar_basis, 'matched_dates' AS population_scenario, 'A-C' AS comparison_group, 'C' AS anchor_definition, c_reported AS anchor_date, (rA AND rC AND a_reported = c_reported) AS included),
    STRUCT('UTC' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'A' AS anchor_definition, a_utc AS anchor_date, (uA) AS included),
    STRUCT('UTC' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'B' AS anchor_definition, b_utc AS anchor_date, (uB) AS included),
    STRUCT('UTC' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'C' AS anchor_definition, c_utc AS anchor_date, (uC) AS included),
    STRUCT('UTC' AS calendar_basis, 'pairwise_common' AS population_scenario, 'A-C' AS comparison_group, 'A' AS anchor_definition, a_utc AS anchor_date, (uA AND uC) AS included),
    STRUCT('UTC' AS calendar_basis, 'pairwise_common' AS population_scenario, 'A-C' AS comparison_group, 'C' AS anchor_definition, c_utc AS anchor_date, (uA AND uC) AS included),
    STRUCT('UTC' AS calendar_basis, 'matched_dates' AS population_scenario, 'A-C' AS comparison_group, 'A' AS anchor_definition, a_utc AS anchor_date, (uA AND uC AND a_utc = c_utc) AS included),
    STRUCT('UTC' AS calendar_basis, 'matched_dates' AS population_scenario, 'A-C' AS comparison_group, 'C' AS anchor_definition, c_utc AS anchor_date, (uA AND uC AND a_utc = c_utc) AS included),
    STRUCT('UTC' AS calendar_basis, 'pairwise_common' AS population_scenario, 'A-B' AS comparison_group, 'A' AS anchor_definition, a_utc AS anchor_date, (uA AND uB) AS included),
    STRUCT('UTC' AS calendar_basis, 'pairwise_common' AS population_scenario, 'A-B' AS comparison_group, 'B' AS anchor_definition, b_utc AS anchor_date, (uA AND uB) AS included),
    STRUCT('UTC' AS calendar_basis, 'matched_dates' AS population_scenario, 'A-B' AS comparison_group, 'A' AS anchor_definition, a_utc AS anchor_date, (uA AND uB AND a_utc = b_utc) AS included),
    STRUCT('UTC' AS calendar_basis, 'matched_dates' AS population_scenario, 'A-B' AS comparison_group, 'B' AS anchor_definition, b_utc AS anchor_date, (uA AND uB AND a_utc = b_utc) AS included),
    STRUCT('UTC' AS calendar_basis, 'pairwise_common' AS population_scenario, 'B-C' AS comparison_group, 'B' AS anchor_definition, b_utc AS anchor_date, (uB AND uC) AS included),
    STRUCT('UTC' AS calendar_basis, 'pairwise_common' AS population_scenario, 'B-C' AS comparison_group, 'C' AS anchor_definition, c_utc AS anchor_date, (uB AND uC) AS included),
    STRUCT('UTC' AS calendar_basis, 'matched_dates' AS population_scenario, 'B-C' AS comparison_group, 'B' AS anchor_definition, b_utc AS anchor_date, (uB AND uC AND b_utc = c_utc) AS included),
    STRUCT('UTC' AS calendar_basis, 'matched_dates' AS population_scenario, 'B-C' AS comparison_group, 'C' AS anchor_definition, c_utc AS anchor_date, (uB AND uC AND b_utc = c_utc) AS included),
    STRUCT('UTC' AS calendar_basis, 'three_way_common' AS population_scenario, 'A-B-C' AS comparison_group, 'A' AS anchor_definition, a_utc AS anchor_date, (uA AND uB AND uC) AS included),
    STRUCT('UTC' AS calendar_basis, 'three_way_common' AS population_scenario, 'A-B-C' AS comparison_group, 'B' AS anchor_definition, b_utc AS anchor_date, (uA AND uB AND uC) AS included),
    STRUCT('UTC' AS calendar_basis, 'three_way_common' AS population_scenario, 'A-B-C' AS comparison_group, 'C' AS anchor_definition, c_utc AS anchor_date, (uA AND uB AND uC) AS included),
    STRUCT('reported' AS calendar_basis, 'calendar_common' AS population_scenario, 'A_calendar' AS comparison_group, 'A' AS anchor_definition, a_reported AS anchor_date, (rA AND uA) AS included),
    STRUCT('UTC' AS calendar_basis, 'calendar_common' AS population_scenario, 'A_calendar' AS comparison_group, 'A' AS anchor_definition, a_utc AS anchor_date, (rA AND uA) AS included),
    STRUCT('reported' AS calendar_basis, 'calendar_common' AS population_scenario, 'C_calendar' AS comparison_group, 'C' AS anchor_definition, c_reported AS anchor_date, (rC AND uC) AS included),
    STRUCT('UTC' AS calendar_basis, 'calendar_common' AS population_scenario, 'C_calendar' AS comparison_group, 'C' AS anchor_definition, c_utc AS anchor_date, (rC AND uC) AS included),
    STRUCT('UTC' AS calendar_basis, 'no_touch_inversion' AS population_scenario, 'B_quality' AS comparison_group, 'B' AS anchor_definition, b_utc AS anchor_date, (uB AND inversion_events = 0) AS included),
    STRUCT('UTC_boundary_diagnostic' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'A' AS anchor_definition, a_utc AS anchor_date, (wA) AS included),
    STRUCT('UTC_boundary_diagnostic' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'B' AS anchor_definition, b_utc AS anchor_date, (wB) AS included),
    STRUCT('UTC_boundary_diagnostic' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'C' AS anchor_definition, c_utc AS anchor_date, (wC) AS included)
  ]) p
  WHERE p.included IS TRUE
), counts AS (
  SELECT calendar_basis, population_scenario, comparison_group, anchor_definition,
    activity_definition, day_n,
    COUNT(DISTINCT anchor_date) AS mature_cohort_count,
    COUNT(*) AS eligible_users,
    COUNTIF(EXISTS(
      SELECT 1 FROM UNNEST(days) d
      WHERE d.calendar_basis = IF(m.calendar_basis = 'reported', 'reported', 'UTC')
        AND d.activity_date = DATE_ADD(anchor_date, INTERVAL day_n DAY)
        AND CASE activity_definition WHEN 'Observed' THEN TRUE
          WHEN 'Engagement' THEN d.is_engagement ELSE d.is_gameplay END
    )) AS retained_users,
    COUNTIF(inversion_events > 0) AS eligible_touch_inversion_ids
  FROM memberships m
  CROSS JOIN UNNEST(['Observed', 'Engagement', 'Gameplay']) activity_definition
  GROUP BY calendar_basis, population_scenario, comparison_group,
    anchor_definition, activity_definition, day_n
), slots AS (
    SELECT 'reported' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'A' AS anchor_definition UNION ALL
    SELECT 'reported' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'C' AS anchor_definition UNION ALL
    SELECT 'reported' AS calendar_basis, 'pairwise_common' AS population_scenario, 'A-C' AS comparison_group, 'A' AS anchor_definition UNION ALL
    SELECT 'reported' AS calendar_basis, 'pairwise_common' AS population_scenario, 'A-C' AS comparison_group, 'C' AS anchor_definition UNION ALL
    SELECT 'reported' AS calendar_basis, 'matched_dates' AS population_scenario, 'A-C' AS comparison_group, 'A' AS anchor_definition UNION ALL
    SELECT 'reported' AS calendar_basis, 'matched_dates' AS population_scenario, 'A-C' AS comparison_group, 'C' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'A' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'B' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'C' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'pairwise_common' AS population_scenario, 'A-C' AS comparison_group, 'A' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'pairwise_common' AS population_scenario, 'A-C' AS comparison_group, 'C' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'matched_dates' AS population_scenario, 'A-C' AS comparison_group, 'A' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'matched_dates' AS population_scenario, 'A-C' AS comparison_group, 'C' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'pairwise_common' AS population_scenario, 'A-B' AS comparison_group, 'A' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'pairwise_common' AS population_scenario, 'A-B' AS comparison_group, 'B' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'matched_dates' AS population_scenario, 'A-B' AS comparison_group, 'A' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'matched_dates' AS population_scenario, 'A-B' AS comparison_group, 'B' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'pairwise_common' AS population_scenario, 'B-C' AS comparison_group, 'B' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'pairwise_common' AS population_scenario, 'B-C' AS comparison_group, 'C' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'matched_dates' AS population_scenario, 'B-C' AS comparison_group, 'B' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'matched_dates' AS population_scenario, 'B-C' AS comparison_group, 'C' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'three_way_common' AS population_scenario, 'A-B-C' AS comparison_group, 'A' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'three_way_common' AS population_scenario, 'A-B-C' AS comparison_group, 'B' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'three_way_common' AS population_scenario, 'A-B-C' AS comparison_group, 'C' AS anchor_definition UNION ALL
    SELECT 'reported' AS calendar_basis, 'calendar_common' AS population_scenario, 'A_calendar' AS comparison_group, 'A' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'calendar_common' AS population_scenario, 'A_calendar' AS comparison_group, 'A' AS anchor_definition UNION ALL
    SELECT 'reported' AS calendar_basis, 'calendar_common' AS population_scenario, 'C_calendar' AS comparison_group, 'C' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'calendar_common' AS population_scenario, 'C_calendar' AS comparison_group, 'C' AS anchor_definition UNION ALL
    SELECT 'UTC' AS calendar_basis, 'no_touch_inversion' AS population_scenario, 'B_quality' AS comparison_group, 'B' AS anchor_definition UNION ALL
    SELECT 'UTC_boundary_diagnostic' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'A' AS anchor_definition UNION ALL
    SELECT 'UTC_boundary_diagnostic' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'B' AS anchor_definition UNION ALL
    SELECT 'UTC_boundary_diagnostic' AS calendar_basis, 'native' AS population_scenario, 'native' AS comparison_group, 'C' AS anchor_definition
), full_grid AS (
  SELECT * FROM slots CROSS JOIN UNNEST([1, 7, 30]) day_n
  CROSS JOIN UNNEST(['Observed', 'Engagement', 'Gameplay']) activity_definition
), utc_daily AS (
  SELECT utc_date, SUM(events) AS event_count,
    MIN(min_event_ts) AS min_timestamp, MAX(max_event_ts) AS max_timestamp
  FROM date_cells GROUP BY utc_date
), anchor_diagnostics AS (
  SELECT x.anchor_definition, x.calendar_basis, COUNT(x.anchor_date) AS eligible_ids,
    COUNTIF(x.anchor_date IS NULL) AS missing_ids,
    COUNTIF(x.anchor_date < DATE '2018-06-12') AS before_reported_window,
    COUNTIF(x.anchor_date BETWEEN DATE '2018-06-12' AND DATE '2018-10-03') AS within_reported_window,
    COUNTIF(x.anchor_date > DATE '2018-10-03') AS after_reported_window,
    COUNTIF(x.anchor_date < DATE '2018-06-13') AS before_strict_utc_window,
    COUNTIF(x.anchor_date BETWEEN DATE '2018-06-13' AND DATE '2018-10-02') AS within_strict_utc_window,
    COUNTIF(x.anchor_date > DATE '2018-10-02') AS after_strict_utc_window
  FROM users CROSS JOIN UNNEST([
    STRUCT('A' AS anchor_definition, 'reported' AS calendar_basis, a_reported AS anchor_date),
    STRUCT('C', 'reported', c_reported), STRUCT('A', 'UTC', a_utc),
    STRUCT('B', 'UTC', b_utc), STRUCT('C', 'UTC', c_utc)
  ]) x GROUP BY anchor_definition, calendar_basis
), diagnostics AS (
  SELECT TO_JSON_STRING(STRUCT(
    (SELECT AS STRUCT COUNT(*) AS total_ids,
      COUNTIF(open_events > 0) AS ids_with_first_open,
      COUNTIF(open_events > 1) AS ids_with_repeated_first_open,
      COUNTIF(open_ties > 1) AS ids_with_earliest_first_open_ties,
      COUNTIF(min_touch IS NULL) AS ids_missing_valid_first_touch,
      COUNTIF(min_touch != max_touch) AS ids_inconsistent_first_touch,
      COUNTIF(inversion_events > 0) AS inversion_ids,
      SUM(inversion_events) AS inversion_events,
      COUNTIF(first_event_ts < open_ts) AS ids_activity_before_open_timestamp
     FROM users) AS users,
    (SELECT AS STRUCT SUM(events) AS total_events,
      MIN(min_event_ts) AS min_event_timestamp, MAX(max_event_ts) AS max_event_timestamp,
      SUM(invalid_event_ts_events) AS invalid_event_timestamp_events,
      SUM(invalid_touch_ts_events) AS invalid_touch_timestamp_events,
      SUM(invalid_reported_date_events) AS invalid_reported_date_events
     FROM date_cells) AS source,
    ARRAY(SELECT AS STRUCT * FROM utc_daily ORDER BY utc_date) AS utc_daily,
    ARRAY(SELECT AS STRUCT DATE_DIFF(utc_date, reported_date, DAY) AS utc_minus_reported_days,
      SUM(events) AS events FROM date_cells GROUP BY utc_minus_reported_days
      ORDER BY utc_minus_reported_days) AS calendar_offsets,
    ARRAY(SELECT AS STRUCT * FROM anchor_diagnostics
      ORDER BY calendar_basis, anchor_definition) AS anchors
  )) AS diagnostics_json
)
SELECT g.calendar_basis, g.population_scenario, g.comparison_group,
  g.anchor_definition, g.activity_definition, g.day_n,
  COALESCE(c.mature_cohort_count, 0) AS mature_cohort_count,
  COALESCE(c.eligible_users, 0) AS eligible_users,
  COALESCE(c.retained_users, 0) AS retained_users,
  SAFE_DIVIDE(c.retained_users, c.eligible_users) AS weighted_retention,
  COALESCE(c.eligible_touch_inversion_ids, 0) AS eligible_touch_inversion_ids,
  IF(ROW_NUMBER() OVER (ORDER BY g.calendar_basis, g.population_scenario,
    g.comparison_group, g.anchor_definition, g.activity_definition, g.day_n) = 1,
    d.diagnostics_json, NULL) AS diagnostics_json
FROM full_grid g LEFT JOIN counts c USING (
  calendar_basis, population_scenario, comparison_group,
  anchor_definition, activity_definition, day_n)
CROSS JOIN diagnostics d
ORDER BY calendar_basis, population_scenario, comparison_group,
  anchor_definition, activity_definition, day_n;
