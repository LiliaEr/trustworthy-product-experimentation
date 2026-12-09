WITH converted AS (
  SELECT
    event_timestamp,
    user_first_touch_timestamp,
    SAFE.TIMESTAMP_MICROS(event_timestamp) AS event_ts,
    SAFE.TIMESTAMP_MICROS(user_first_touch_timestamp) AS first_touch_ts,
    SAFE.PARSE_DATE('%Y%m%d', event_date) AS reported_date
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
), summary AS (
  SELECT
    COUNT(*) AS total_events,
    MIN(event_timestamp) AS min_event_timestamp_micros,
    MAX(event_timestamp) AS max_event_timestamp_micros,
    MIN(IF(event_timestamp > 0, event_ts, NULL)) AS min_valid_event_timestamp_utc,
    MAX(IF(event_timestamp > 0, event_ts, NULL)) AS max_valid_event_timestamp_utc,
    COUNTIF(event_timestamp IS NULL) AS null_event_timestamp_count,
    COUNTIF(event_timestamp <= 0) AS nonpositive_event_timestamp_count,
    COUNTIF(event_timestamp IS NOT NULL AND event_ts IS NULL)
      AS out_of_range_event_timestamp_count,
    COUNTIF(user_first_touch_timestamp IS NULL) AS null_first_touch_count,
    COUNTIF(user_first_touch_timestamp IS NOT NULL AND
      (user_first_touch_timestamp <= 0 OR first_touch_ts IS NULL))
      AS invalid_first_touch_count,
    COUNTIF(event_timestamp > 0 AND user_first_touch_timestamp > 0
      AND event_ts IS NOT NULL AND first_touch_ts IS NOT NULL
      AND first_touch_ts > event_ts) AS first_touch_after_event_count
  FROM converted
), date_differences AS (
  SELECT
    CASE
      WHEN event_timestamp IS NULL OR event_timestamp <= 0 OR event_ts IS NULL
        THEN 'invalid_event_timestamp'
      WHEN reported_date IS NULL THEN 'invalid_event_date'
      ELSE CAST(DATE_DIFF(DATE(event_ts, 'UTC'), reported_date, DAY) AS STRING)
    END AS utc_minus_event_date_days,
    COUNT(*) AS event_count
  FROM converted
  GROUP BY utc_minus_event_date_days
)
SELECT summary.*,
  ARRAY(SELECT AS STRUCT utc_minus_event_date_days, event_count
        FROM date_differences ORDER BY utc_minus_event_date_days)
    AS utc_date_difference_distribution
FROM summary;
