-- Observed activity includes every recorded event type.
-- New means first observed in this retained sample, not a new installation.
WITH calendar AS (
  SELECT activity_date
  FROM UNNEST(GENERATE_DATE_ARRAY(DATE '2018-06-12', DATE '2018-10-03'))
    AS activity_date
), user_days AS (
  SELECT
    user_pseudo_id,
    SAFE.PARSE_DATE('%Y%m%d', event_date) AS activity_date,
    COUNT(*) AS user_day_event_count
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
  GROUP BY user_pseudo_id, activity_date
), tagged_user_days AS (
  SELECT *,
    user_pseudo_id IS NOT NULL AND TRIM(user_pseudo_id) != '' AS valid_user_id,
    MIN(activity_date) OVER (PARTITION BY user_pseudo_id) AS first_observed_date
  FROM user_days
), daily AS (
  SELECT
    activity_date,
    SUM(user_day_event_count) AS event_count,
    COUNTIF(valid_user_id) AS observed_dau,
    COUNTIF(valid_user_id AND activity_date = first_observed_date)
      AS new_observed_users,
    COUNTIF(valid_user_id AND activity_date > first_observed_date)
      AS returning_observed_users
  FROM tagged_user_days
  GROUP BY activity_date
), rolling AS (
  SELECT
    c.activity_date,
    COUNT(DISTINCT IF(u.valid_user_id AND
      u.activity_date >= DATE_SUB(c.activity_date, INTERVAL 6 DAY),
      u.user_pseudo_id, NULL)) AS raw_wau,
    COUNT(DISTINCT IF(u.valid_user_id, u.user_pseudo_id, NULL)) AS raw_mau,
    COUNT(DISTINCT IF(
      u.activity_date >= DATE_SUB(c.activity_date, INTERVAL 6 DAY),
      u.activity_date, NULL)) = 7 AS is_complete_wau_window,
    COUNT(DISTINCT u.activity_date) = 30 AS is_complete_mau_window
  FROM calendar AS c
  LEFT JOIN tagged_user_days AS u
    ON u.activity_date BETWEEN DATE_SUB(c.activity_date, INTERVAL 29 DAY)
      AND c.activity_date
  GROUP BY c.activity_date
), complete_metrics AS (
  SELECT
    c.activity_date,
    COALESCE(d.event_count, 0) AS event_count,
    COALESCE(d.observed_dau, 0) AS observed_dau,
    IF(r.is_complete_wau_window, r.raw_wau, NULL) AS observed_wau,
    IF(r.is_complete_mau_window, r.raw_mau, NULL) AS observed_mau,
    COALESCE(d.new_observed_users, 0) AS new_observed_users,
    COALESCE(d.returning_observed_users, 0) AS returning_observed_users,
    r.is_complete_wau_window,
    r.is_complete_mau_window
  FROM calendar AS c
  LEFT JOIN daily AS d USING (activity_date)
  LEFT JOIN rolling AS r USING (activity_date)
)
SELECT
  activity_date,
  event_count,
  observed_dau,
  observed_wau,
  observed_mau,
  SAFE_DIVIDE(observed_dau, observed_wau) AS dau_wau_ratio,
  SAFE_DIVIDE(observed_dau, observed_mau) AS dau_mau_ratio,
  new_observed_users,
  returning_observed_users,
  SAFE_DIVIDE(event_count, observed_dau) AS events_per_observed_user,
  is_complete_wau_window,
  is_complete_mau_window
FROM complete_metrics
ORDER BY activity_date;
