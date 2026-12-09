-- Phase 2.4: descriptive sensitivity, reported event_date calendar (timezone unknown).
-- Source coverage is the 114 continuous daily tables confirmed in Phase 2.1.
-- This fixed coverage contract is independent of qualifying E/G activity.
WITH source_calendar AS (
  SELECT activity_date
  FROM UNNEST(GENERATE_DATE_ARRAY(DATE '2018-06-12', DATE '2018-10-03')) AS activity_date
), user_days AS (
  SELECT
    user_pseudo_id,
    SAFE.PARSE_DATE('%Y%m%d', event_date) AS activity_date,
    LOGICAL_OR(event_name IN (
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
    )) AS is_gameplay,
    LOGICAL_OR(event_name IN (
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
    )) AS is_engagement
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
  GROUP BY user_pseudo_id, activity_date
), eligible_user_days AS (
  SELECT * FROM user_days
  WHERE user_pseudo_id IS NOT NULL AND TRIM(user_pseudo_id) != ''
    AND activity_date BETWEEN DATE '2018-06-12' AND DATE '2018-10-03'
), coverage AS (
  SELECT
    c.activity_date,
    COUNTIF(s.activity_date >= DATE_SUB(c.activity_date, INTERVAL 6 DAY)) = 7
      AS is_complete_wau_window,
    COUNT(s.activity_date) = 30 AS is_complete_mau_window
  FROM source_calendar AS c
  LEFT JOIN source_calendar AS s
    ON s.activity_date BETWEEN DATE_SUB(c.activity_date, INTERVAL 29 DAY) AND c.activity_date
  GROUP BY c.activity_date
), counts AS (
  SELECT
    c.activity_date,
    COUNT(DISTINCT IF(u.activity_date = c.activity_date, u.user_pseudo_id, NULL)) AS observed_dau,
    COUNT(DISTINCT IF(u.activity_date = c.activity_date AND u.is_engagement, u.user_pseudo_id, NULL)) AS engagement_dau,
    COUNT(DISTINCT IF(u.activity_date = c.activity_date AND u.is_gameplay, u.user_pseudo_id, NULL)) AS gameplay_dau,
    COUNT(DISTINCT IF(u.activity_date >= DATE_SUB(c.activity_date, INTERVAL 6 DAY) AND u.is_engagement, u.user_pseudo_id, NULL)) AS raw_engagement_wau,
    COUNT(DISTINCT IF(u.activity_date >= DATE_SUB(c.activity_date, INTERVAL 6 DAY) AND u.is_gameplay, u.user_pseudo_id, NULL)) AS raw_gameplay_wau,
    COUNT(DISTINCT IF(u.is_engagement, u.user_pseudo_id, NULL)) AS raw_engagement_mau,
    COUNT(DISTINCT IF(u.is_gameplay, u.user_pseudo_id, NULL)) AS raw_gameplay_mau
  FROM source_calendar AS c
  LEFT JOIN eligible_user_days AS u
    ON u.activity_date BETWEEN DATE_SUB(c.activity_date, INTERVAL 29 DAY) AND c.activity_date
  GROUP BY c.activity_date
), metrics AS (
  SELECT
    activity_date, observed_dau, engagement_dau, gameplay_dau,
    IF(is_complete_wau_window, raw_engagement_wau, NULL) AS engagement_wau,
    IF(is_complete_wau_window, raw_gameplay_wau, NULL) AS gameplay_wau,
    IF(is_complete_mau_window, raw_engagement_mau, NULL) AS engagement_mau,
    IF(is_complete_mau_window, raw_gameplay_mau, NULL) AS gameplay_mau,
    is_complete_wau_window, is_complete_mau_window
  FROM counts JOIN coverage USING (activity_date)
)
SELECT
  activity_date, observed_dau, engagement_dau, gameplay_dau,
  engagement_wau, gameplay_wau, engagement_mau, gameplay_mau,
  SAFE_DIVIDE(engagement_dau, engagement_wau) AS engagement_dau_wau_ratio,
  SAFE_DIVIDE(engagement_dau, engagement_mau) AS engagement_dau_mau_ratio,
  SAFE_DIVIDE(gameplay_dau, gameplay_wau) AS gameplay_dau_wau_ratio,
  SAFE_DIVIDE(gameplay_dau, gameplay_mau) AS gameplay_dau_mau_ratio,
  SAFE_DIVIDE(engagement_dau, observed_dau) AS engagement_share_of_observed_dau,
  SAFE_DIVIDE(gameplay_dau, observed_dau) AS gameplay_share_of_observed_dau,
  SAFE_DIVIDE(gameplay_dau, engagement_dau) AS gameplay_share_of_engagement_dau,
  is_complete_wau_window, is_complete_mau_window
FROM metrics
ORDER BY activity_date;
