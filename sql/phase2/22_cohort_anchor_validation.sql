-- Phase 2.6 Step 1. Aggregate-only anchor validation; no retention rates.
-- Observation tables and reported-calendar boundary: 2018-06-12..2018-10-03.
-- Positive, representable timestamps; reported dates require exact YYYYMMDD.
-- A: earliest valid first_open timestamp, then valid reported date ascending
-- (NULL last). Indistinguishable rows yield the same anchor, without row removal.
-- B: earliest valid first-touch timestamp, with consistency diagnostics.
-- C: minimum valid reported date over ALL event types (SQL15 New Observed Users).
-- B/report comparisons are MIXED calendars, not evidence of timestamp errors.
WITH converted AS (
  SELECT user_pseudo_id, event_name,
    IF(event_timestamp > 0, SAFE.TIMESTAMP_MICROS(event_timestamp), NULL) AS event_ts,
    IF(user_first_touch_timestamp > 0,
      SAFE.TIMESTAMP_MICROS(user_first_touch_timestamp), NULL) AS touch_ts,
    IF(REGEXP_CONTAINS(COALESCE(event_date, ''), r'^[0-9]{8}$'),
      SAFE.PARSE_DATE('%Y%m%d', event_date), NULL) AS reported_date,
    event_timestamp, user_first_touch_timestamp
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
    AND user_pseudo_id IS NOT NULL AND TRIM(user_pseudo_id) != ''
), tagged AS (
  SELECT *, MIN(IF(event_name = 'first_open', event_ts, NULL))
    OVER (PARTITION BY user_pseudo_id) AS first_open_ts
  FROM converted
), users AS (
  SELECT user_pseudo_id,
    COUNT(*) AS events,
    COUNTIF(event_name = 'first_open') AS first_open_events,
    COUNTIF(event_name = 'first_open' AND event_ts IS NULL) AS invalid_open_ts_events,
    MIN(first_open_ts) AS open_ts,
    MIN(IF(event_name = 'first_open' AND event_ts = first_open_ts,
      reported_date, NULL)) AS a_date,
    COUNTIF(event_name = 'first_open' AND event_ts = first_open_ts) AS open_tie_rows,
    COUNT(DISTINCT IF(event_name = 'first_open' AND event_ts = first_open_ts,
      COALESCE(CAST(reported_date AS STRING), 'NULL'), NULL)) AS open_tie_date_values,
    MIN(touch_ts) AS touch_ts,
    COUNT(DISTINCT touch_ts) AS touch_values,
    MIN(event_ts) AS first_event_ts,
    MIN(reported_date) AS c_date,
    MIN(DATE(event_ts, 'UTC')) AS c_utc_date,
    ARRAY_AGG(DISTINCT reported_date IGNORE NULLS) AS reported_dates,
    ARRAY_AGG(DISTINCT DATE(event_ts, 'UTC') IGNORE NULLS) AS utc_dates,
    COUNTIF(touch_ts > event_ts) AS absolute_inversion_events,
    COUNTIF(DATE(touch_ts, 'UTC') > DATE(event_ts, 'UTC')) AS touch_after_event_utc_date_events,
    COUNTIF(DATE(touch_ts, 'UTC') > reported_date) AS touch_after_event_reported_mixed_events,
    COUNTIF(DATE(touch_ts, 'UTC') != reported_date) AS touch_different_reported_mixed_events,
    COUNTIF(event_ts IS NULL) AS invalid_event_ts_events,
    COUNTIF(touch_ts IS NULL) AS invalid_touch_ts_events,
    COUNTIF(reported_date IS NULL) AS invalid_reported_date_events
  FROM tagged GROUP BY user_pseudo_id
), anchors AS (
  SELECT u.*, a.*,
    EXISTS(SELECT 1 FROM UNNEST(reported_dates) d WHERE d < a.anchor_date)
      AS reported_activity_before,
    EXISTS(SELECT 1 FROM UNNEST(reported_dates) d WHERE d = a.anchor_date)
      AS reported_activity_on,
    EXISTS(SELECT 1 FROM UNNEST(utc_dates) d WHERE d < a.utc_anchor_date)
      AS utc_activity_before,
    EXISTS(SELECT 1 FROM UNNEST(utc_dates) d WHERE d = a.utc_anchor_date)
      AS utc_activity_on
  FROM users u CROSS JOIN UNNEST([
    STRUCT('A' AS anchor, 'reported' AS calendar_basis, a_date AS anchor_date,
      IF(a_date IS NOT NULL, DATE(open_ts, 'UTC'), NULL) AS utc_anchor_date),
    STRUCT('B', 'UTC; reported-activity comparisons mixed; maturity provisional',
      DATE(touch_ts, 'UTC'), DATE(touch_ts, 'UTC')),
    STRUCT('C', 'reported', c_date, c_utc_date)
  ]) a
), anchor_summary AS (
  SELECT anchor, calendar_basis, COUNT(*) AS total_ids,
    COUNT(anchor_date) AS eligible_ids, COUNTIF(anchor_date IS NULL) AS missing_ids,
    COUNTIF(anchor_date < DATE '2018-06-12') AS before_period_ids,
    COUNTIF(anchor_date BETWEEN DATE '2018-06-12' AND DATE '2018-10-03') AS within_period_ids,
    COUNTIF(anchor_date > DATE '2018-10-03') AS after_period_ids,
    COUNT(DISTINCT anchor_date) AS distinct_cohort_dates,
    COUNTIF(reported_activity_before) AS ids_with_reported_events_before_anchor,
    COUNTIF(reported_activity_on) AS ids_with_reported_activity_on_anchor,
    COUNTIF(anchor_date IS NOT NULL AND utc_activity_before) AS ids_with_utc_events_before_utc_anchor,
    COUNTIF(anchor_date IS NOT NULL AND utc_activity_on) AS ids_with_utc_activity_on_utc_anchor
  FROM anchors GROUP BY anchor, calendar_basis
), cohorts AS (
  SELECT anchor, calendar_basis, anchor_date, COUNT(*) AS cohort_ids
  FROM anchors WHERE anchor_date IS NOT NULL
  GROUP BY anchor, calendar_basis, anchor_date
), cohort_distribution AS (
  SELECT anchor, COUNT(*) AS cohort_dates, MIN(cohort_ids) AS min_cohort_ids,
    MAX(cohort_ids) AS max_cohort_ids, AVG(cohort_ids) AS mean_cohort_ids,
    APPROX_QUANTILES(cohort_ids, 100) AS approx_size_percentiles
  FROM cohorts GROUP BY anchor
), maturity AS (
  SELECT anchor, n AS day_n,
    COUNTIF(anchor_date BETWEEN DATE '2018-06-12' AND DATE '2018-10-03'
      AND DATE_ADD(anchor_date, INTERVAL n DAY) <= DATE '2018-10-03') AS mature_ids,
    COUNT(DISTINCT IF(anchor_date BETWEEN DATE '2018-06-12' AND DATE '2018-10-03'
      AND DATE_ADD(anchor_date, INTERVAL n DAY) <= DATE '2018-10-03',
      anchor_date, NULL)) AS mature_cohort_dates
  FROM anchors CROSS JOIN UNNEST([1, 7, 30]) n GROUP BY anchor, n
), pair_values AS (
  -- Signed difference is LEFT minus RIGHT: negative means LEFT is earlier.
  -- UTC C sensitivity uses earliest UTC event date, not conversion of reported C.
  SELECT p.pair, p.basis, DATE_DIFF(p.left_date, p.right_date, DAY) AS signed_days
  FROM users CROSS JOIN UNNEST([
    STRUCT('A-B' AS pair, 'mixed: A reported minus B UTC' AS basis,
      a_date AS left_date, DATE(touch_ts, 'UTC') AS right_date),
    STRUCT('A-C', 'reported', a_date, c_date),
    STRUCT('B-C', 'mixed: B UTC minus C reported', DATE(touch_ts, 'UTC'), c_date),
    STRUCT('A-B', 'UTC sensitivity', IF(a_date IS NOT NULL, DATE(open_ts, 'UTC'), NULL), DATE(touch_ts, 'UTC')),
    STRUCT('B-C', 'UTC sensitivity: C earliest UTC event date', DATE(touch_ts, 'UTC'),
      IF(c_date IS NOT NULL, c_utc_date, NULL))
  ]) p WHERE p.left_date IS NOT NULL AND p.right_date IS NOT NULL
), pair_ranked AS (
  SELECT *, PERCENTILE_CONT(ABS(signed_days), 0.5)
    OVER (PARTITION BY pair, basis) AS exact_median_abs_days
  FROM pair_values
), pair_summary AS (
  SELECT pair, basis, COUNT(*) AS common_eligible_ids,
    COUNTIF(signed_days = 0) AS equal_dates,
    COUNTIF(signed_days < 0) AS left_earlier_dates,
    COUNTIF(signed_days > 0) AS left_later_dates,
    MIN(signed_days) AS min_signed_days, MAX(signed_days) AS max_signed_days,
    MAX(exact_median_abs_days) AS exact_median_abs_days,
    APPROX_QUANTILES(ABS(signed_days), 100) AS approx_abs_percentiles
  FROM pair_ranked GROUP BY pair, basis
), pair_distribution AS (
  SELECT pair, basis, signed_days, COUNT(*) AS ids
  FROM pair_values GROUP BY pair, basis, signed_days
)
SELECT
  (SELECT AS STRUCT COUNT(*) AS total_ids, SUM(events) AS total_events,
    COUNTIF(first_open_events > 0) AS ids_with_first_open,
    COUNTIF(first_open_events > 1) AS ids_with_repeated_first_open,
    SUM(first_open_events) AS first_open_events,
    COUNTIF(open_tie_rows > 1) AS ids_with_earliest_first_open_ties,
    COUNTIF(open_tie_date_values > 1) AS ids_with_ambiguous_first_open_tie_dates,
    SUM(invalid_open_ts_events) AS invalid_first_open_timestamp_events,
    COUNTIF(touch_values = 0) AS ids_missing_valid_first_touch,
    COUNTIF(touch_values > 1) AS ids_with_inconsistent_first_touch,
    MAX(touch_values) AS max_distinct_first_touch_values,
    COUNTIF(first_event_ts < open_ts) AS ids_activity_before_first_open_timestamp,
    COUNTIF(first_event_ts < open_ts AND DATE(first_event_ts, 'UTC') = DATE(open_ts, 'UTC'))
      AS ids_activity_before_first_open_same_utc_day,
    SUM(absolute_inversion_events) AS first_touch_absolute_inversion_events,
    COUNTIF(absolute_inversion_events > 0) AS first_touch_absolute_inversion_ids,
    SUM(touch_after_event_utc_date_events) AS touch_after_event_utc_date_events,
    SUM(touch_after_event_reported_mixed_events) AS touch_after_event_reported_mixed_events,
    SUM(touch_different_reported_mixed_events) AS touch_different_reported_mixed_events,
    SUM(invalid_event_ts_events) AS invalid_event_timestamp_events,
    SUM(invalid_touch_ts_events) AS invalid_touch_timestamp_events,
    SUM(invalid_reported_date_events) AS invalid_reported_date_events
   FROM users) AS diagnostics,
  ARRAY(SELECT AS STRUCT * FROM anchor_summary ORDER BY anchor) AS anchor_summary,
  ARRAY(SELECT AS STRUCT * FROM cohorts ORDER BY anchor, anchor_date) AS cohorts,
  ARRAY(SELECT AS STRUCT * FROM cohort_distribution ORDER BY anchor) AS cohort_size_distribution,
  ARRAY(SELECT AS STRUCT * FROM maturity ORDER BY anchor, day_n) AS maturity,
  ARRAY(SELECT AS STRUCT * FROM pair_summary ORDER BY pair, basis) AS pair_summary,
  ARRAY(SELECT AS STRUCT * FROM pair_distribution ORDER BY pair, basis, signed_days) AS pair_signed_distribution;
