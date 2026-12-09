-- Phase 2.5 step 5: Recorded Engagement Time. Status: Requires Validation.
-- Reported event dates 2018-06-12 through 2018-10-03; observed valid IDs.
-- Baseline: user_engagement only; one matching key with nonnegative INT64.
-- CSV13/14 confirm INT64-only, no repeated keys or conflicting typed slots.
-- This query reads key/int_value; it does not repeat the other-slot audit.
-- Missing/invalid values stay NULL; genuine zero and large values retained.
-- No deduplication, clipping, session attribution or claim of exact active time.
-- Diagnostic thresholds apply strictly to EVENT values, before ID-day summation.
WITH source_events AS (
  SELECT PARSE_DATE('%Y%m%d', event_date) AS activity_date,
    user_pseudo_id, event_name,
    IF(event_name = 'user_engagement', (
      SELECT AS STRUCT
        COUNT(*) AS parameter_count,
        MIN(p.value.int_value) AS int_value,
        COUNTIF(p.value.int_value < 0) AS negative_slots
      FROM UNNEST(event_params) AS p
      WHERE p.key = 'engagement_time_msec'
    ), NULL) AS engagement_parameter
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
    AND user_pseudo_id IS NOT NULL AND TRIM(user_pseudo_id) != ''
), classified_events AS (
  SELECT *,
    IF(event_name = 'user_engagement'
      AND engagement_parameter.parameter_count = 1
      AND engagement_parameter.int_value >= 0,
      engagement_parameter.int_value, NULL) AS valid_engagement_msec
  FROM source_events
), user_days AS (
  SELECT activity_date, user_pseudo_id,
    COUNTIF(event_name = 'user_engagement') AS user_engagement_events,
    COUNT(valid_engagement_msec) AS valid_engagement_events,
    COUNTIF(event_name = 'user_engagement' AND engagement_parameter.parameter_count = 0)
      AS missing_engagement_parameter_events,
    COUNTIF(event_name = 'user_engagement' AND engagement_parameter.parameter_count > 0
      AND valid_engagement_msec IS NULL) AS invalid_engagement_parameter_events,
    COUNTIF(event_name = 'user_engagement' AND engagement_parameter.negative_slots > 0)
      AS negative_engagement_parameter_events,
    COUNTIF(valid_engagement_msec = 0) AS zero_engagement_events,
    COUNTIF(valid_engagement_msec > 0) AS positive_engagement_events,
    SUM(valid_engagement_msec) AS recorded_engagement_time_msec,
    COUNTIF(valid_engagement_msec > 60 * 1000) AS valid_engagement_events_over_60_seconds,
    COUNTIF(valid_engagement_msec > 300 * 1000) AS valid_engagement_events_over_300_seconds,
    COUNTIF(valid_engagement_msec > 1800 * 1000) AS valid_engagement_events_over_1800_seconds,
    SUM(IF(valid_engagement_msec > 60 * 1000, valid_engagement_msec, 0))
      AS recorded_engagement_time_msec_over_60_seconds,
    SUM(IF(valid_engagement_msec > 300 * 1000, valid_engagement_msec, 0))
      AS recorded_engagement_time_msec_over_300_seconds,
    SUM(IF(valid_engagement_msec > 1800 * 1000, valid_engagement_msec, 0))
      AS recorded_engagement_time_msec_over_1800_seconds
  FROM classified_events
  GROUP BY activity_date, user_pseudo_id
), daily AS (
  SELECT activity_date, COUNT(*) AS observed_dau,
    SUM(user_engagement_events) AS user_engagement_events,
    SUM(valid_engagement_events) AS valid_engagement_events,
    SUM(missing_engagement_parameter_events) AS missing_engagement_parameter_events,
    SUM(invalid_engagement_parameter_events) AS invalid_engagement_parameter_events,
    SUM(negative_engagement_parameter_events) AS negative_engagement_parameter_events,
    SUM(zero_engagement_events) AS zero_engagement_events,
    SUM(positive_engagement_events) AS positive_engagement_events,
    COUNTIF(valid_engagement_events > 0) AS engagement_reporting_users,
    COUNTIF(positive_engagement_events > 0) AS positive_engagement_users,
    SUM(recorded_engagement_time_msec) AS total_recorded_engagement_time_msec,
    APPROX_QUANTILES(SAFE_DIVIDE(recorded_engagement_time_msec, 1000), 100)
      AS reporting_user_seconds_quantiles,
    MAX(SAFE_DIVIDE(recorded_engagement_time_msec, 1000))
      AS max_daily_recorded_engagement_seconds_per_reporting_user,
    SUM(valid_engagement_events_over_60_seconds) AS valid_engagement_events_over_60_seconds,
    SUM(valid_engagement_events_over_300_seconds) AS valid_engagement_events_over_300_seconds,
    SUM(valid_engagement_events_over_1800_seconds) AS valid_engagement_events_over_1800_seconds,
    SUM(recorded_engagement_time_msec_over_60_seconds)
      AS recorded_engagement_time_msec_over_60_seconds,
    SUM(recorded_engagement_time_msec_over_300_seconds)
      AS recorded_engagement_time_msec_over_300_seconds,
    SUM(recorded_engagement_time_msec_over_1800_seconds)
      AS recorded_engagement_time_msec_over_1800_seconds
  FROM user_days
  GROUP BY activity_date
), calendar AS (
  SELECT activity_date
  FROM UNNEST(GENERATE_DATE_ARRAY(DATE '2018-06-12', DATE '2018-10-03')) AS activity_date
), filled AS (
  SELECT c.activity_date,
    COALESCE(d.observed_dau, 0) AS observed_dau,
    COALESCE(d.user_engagement_events, 0) AS user_engagement_events,
    COALESCE(d.valid_engagement_events, 0) AS valid_engagement_events,
    COALESCE(d.missing_engagement_parameter_events, 0) AS missing_engagement_parameter_events,
    COALESCE(d.invalid_engagement_parameter_events, 0) AS invalid_engagement_parameter_events,
    COALESCE(d.negative_engagement_parameter_events, 0) AS negative_engagement_parameter_events,
    COALESCE(d.zero_engagement_events, 0) AS zero_engagement_events,
    COALESCE(d.positive_engagement_events, 0) AS positive_engagement_events,
    COALESCE(d.engagement_reporting_users, 0) AS engagement_reporting_users,
    COALESCE(d.positive_engagement_users, 0) AS positive_engagement_users,
    d.total_recorded_engagement_time_msec, d.reporting_user_seconds_quantiles,
    d.max_daily_recorded_engagement_seconds_per_reporting_user,
    COALESCE(d.valid_engagement_events_over_60_seconds, 0) AS valid_engagement_events_over_60_seconds,
    COALESCE(d.valid_engagement_events_over_300_seconds, 0) AS valid_engagement_events_over_300_seconds,
    COALESCE(d.valid_engagement_events_over_1800_seconds, 0) AS valid_engagement_events_over_1800_seconds,
    IF(COALESCE(d.valid_engagement_events, 0) > 0,
      d.recorded_engagement_time_msec_over_60_seconds, NULL)
      AS recorded_engagement_time_msec_over_60_seconds,
    IF(COALESCE(d.valid_engagement_events, 0) > 0,
      d.recorded_engagement_time_msec_over_300_seconds, NULL)
      AS recorded_engagement_time_msec_over_300_seconds,
    IF(COALESCE(d.valid_engagement_events, 0) > 0,
      d.recorded_engagement_time_msec_over_1800_seconds, NULL)
      AS recorded_engagement_time_msec_over_1800_seconds
  FROM calendar AS c
  LEFT JOIN daily AS d USING (activity_date)
)
SELECT activity_date, observed_dau, user_engagement_events, valid_engagement_events,
  missing_engagement_parameter_events, invalid_engagement_parameter_events,
  zero_engagement_events, positive_engagement_events,
  engagement_reporting_users, positive_engagement_users,
  SAFE_DIVIDE(engagement_reporting_users, observed_dau) AS reporting_user_coverage,
  total_recorded_engagement_time_msec,
  SAFE_DIVIDE(total_recorded_engagement_time_msec, 1000) AS total_recorded_engagement_time_seconds,
  SAFE_DIVIDE(total_recorded_engagement_time_msec, 1000 * observed_dau)
    AS recorded_engagement_seconds_per_dau,
  SAFE_DIVIDE(total_recorded_engagement_time_msec, 1000 * engagement_reporting_users)
    AS recorded_engagement_seconds_per_reporting_user,
  SAFE_DIVIDE(total_recorded_engagement_time_msec, 1000 * valid_engagement_events)
    AS recorded_engagement_seconds_per_valid_event,
  reporting_user_seconds_quantiles[SAFE_OFFSET(50)]
    AS median_daily_recorded_engagement_seconds_per_reporting_user,
  reporting_user_seconds_quantiles[SAFE_OFFSET(90)]
    AS p90_daily_recorded_engagement_seconds_per_reporting_user,
  reporting_user_seconds_quantiles[SAFE_OFFSET(95)]
    AS p95_daily_recorded_engagement_seconds_per_reporting_user,
  max_daily_recorded_engagement_seconds_per_reporting_user,
  valid_engagement_events_over_60_seconds,
  valid_engagement_events_over_300_seconds,
  valid_engagement_events_over_1800_seconds,
  recorded_engagement_time_msec_over_60_seconds,
  recorded_engagement_time_msec_over_300_seconds,
  recorded_engagement_time_msec_over_1800_seconds,
  negative_engagement_parameter_events
FROM filled
ORDER BY activity_date;
