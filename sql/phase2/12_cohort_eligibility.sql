WITH converted AS (
  SELECT
    user_pseudo_id,
    event_name,
    IF(event_timestamp > 0, SAFE.TIMESTAMP_MICROS(event_timestamp), NULL)
      AS event_ts,
    IF(user_first_touch_timestamp > 0,
      SAFE.TIMESTAMP_MICROS(user_first_touch_timestamp), NULL) AS first_touch_ts,
    SAFE.PARSE_DATE('%Y%m%d', event_date) AS reported_date
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
    AND user_pseudo_id IS NOT NULL AND TRIM(user_pseudo_id) != ''
), per_user AS (
  SELECT
    user_pseudo_id,
    COUNTIF(event_name = 'first_open') AS first_open_count,
    COUNT(DISTINCT first_touch_ts) AS distinct_first_touch_count,
    MIN(first_touch_ts) AS earliest_first_touch_ts,
    MIN(event_ts) AS earliest_activity_ts,
    ARRAY_AGG(
      IF(event_name = 'first_open' AND event_ts IS NOT NULL,
        STRUCT(event_ts AS ts, reported_date AS reported_date), NULL)
      IGNORE NULLS ORDER BY event_ts LIMIT 1
    )[SAFE_OFFSET(0)] AS first_open
  FROM converted
  GROUP BY user_pseudo_id
), classified AS (
  SELECT *,
    CASE
      WHEN earliest_first_touch_ts IS NULL THEN 'no_valid_first_touch'
      WHEN DATE(earliest_first_touch_ts, 'UTC') < DATE '2018-06-12'
        THEN 'before_observation_utc'
      WHEN DATE(earliest_first_touch_ts, 'UTC') > DATE '2018-10-03'
        THEN 'after_observation_utc'
      ELSE 'within_observation_utc'
    END AS first_touch_period,
    CASE
      WHEN first_open_count = 0 THEN 'no_first_open'
      WHEN first_open.ts IS NULL THEN 'no_valid_first_open_timestamp'
      WHEN earliest_first_touch_ts IS NULL THEN 'no_valid_first_touch'
      ELSE CAST(DATE_DIFF(DATE(first_open.ts, 'UTC'),
        DATE(earliest_first_touch_ts, 'UTC'), DAY) AS STRING)
    END AS first_open_minus_first_touch_utc_days,
    CASE
      WHEN first_open_count = 0 THEN 'no_first_open'
      WHEN first_open.reported_date IS NULL THEN 'no_valid_first_open_date'
      WHEN earliest_first_touch_ts IS NULL THEN 'no_valid_first_touch'
      ELSE CAST(DATE_DIFF(first_open.reported_date,
        DATE(earliest_first_touch_ts, 'UTC'), DAY) AS STRING)
    END AS reported_first_open_minus_first_touch_utc_days
  FROM per_user
)
SELECT
  COUNT(*) AS total_identifiers,
  COUNTIF(first_open_count > 0) AS identifiers_with_first_open,
  COUNTIF(first_open_count > 1) AS identifiers_with_multiple_first_open,
  COUNTIF(first_open_count = 0) AS identifiers_without_first_open,
  COUNTIF(distinct_first_touch_count = 0) AS identifiers_without_valid_first_touch,
  COUNTIF(distinct_first_touch_count > 1) AS identifiers_with_multiple_first_touch,
  COUNTIF(earliest_activity_ts < first_open.ts)
    AS identifiers_with_activity_before_first_open,
  COUNTIF(earliest_activity_ts < first_open.ts AND
    DATE(earliest_activity_ts, 'UTC') = DATE(first_open.ts, 'UTC'))
    AS activity_before_first_open_same_utc_day,
  ARRAY(SELECT AS STRUCT first_touch_period, COUNT(*) AS identifier_count
    FROM classified GROUP BY first_touch_period ORDER BY first_touch_period)
    AS first_touch_period_distribution,
  ARRAY(SELECT AS STRUCT first_open_minus_first_touch_utc_days AS day_difference,
      COUNT(*) AS identifier_count
    FROM classified GROUP BY day_difference ORDER BY day_difference)
    AS first_open_utc_date_difference_distribution,
  ARRAY(SELECT AS STRUCT reported_first_open_minus_first_touch_utc_days
      AS day_difference, COUNT(*) AS identifier_count
    FROM classified GROUP BY day_difference ORDER BY day_difference)
    AS first_open_reported_date_difference_distribution
FROM classified;
