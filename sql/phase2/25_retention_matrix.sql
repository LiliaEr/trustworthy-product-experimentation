-- Phase 2.6 Step 4: daily exact-day D0-D30 retention matrix, aggregate-only.
-- D0 is Day-zero Activity Coverage; E/G D0 are not normalized to 100%.
-- SQL23 events, filters, user-day flags and assignment preserved verbatim.
-- Common O-based membership; no E/G activity requirement on D0.
-- Reported calendar, 2018-06-12..2018-10-03; not installation retention.
WITH events AS (
  SELECT user_pseudo_id, event_name,
    IF(REGEXP_CONTAINS(COALESCE(event_date, ''), r'^[0-9]{8}$'),
      SAFE.PARSE_DATE('%Y%m%d', event_date), NULL) AS activity_date
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
    AND user_pseudo_id IS NOT NULL AND TRIM(user_pseudo_id) != ''
), user_days AS (
  -- Collapse all emissions to one ID x reported date BEFORE assigning cohorts.
  SELECT user_pseudo_id, activity_date,
    LOGICAL_OR(TRUE) AS is_observed,
    LOGICAL_OR(COALESCE(event_name IN (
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
    ), FALSE)) AS is_gameplay,
    LOGICAL_OR(COALESCE(event_name IN (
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
    ), FALSE)) AS is_engagement,
    COUNT(*) AS user_day_event_count
  FROM events
  WHERE activity_date BETWEEN DATE '2018-06-12' AND DATE '2018-10-03'
  GROUP BY user_pseudo_id, activity_date
), assigned_user_days AS (
  SELECT *, MIN(activity_date) OVER (PARTITION BY user_pseudo_id) AS cohort_date
  FROM user_days
), cohort_members AS (
  SELECT user_pseudo_id, MIN(cohort_date) AS cohort_date
  FROM assigned_user_days
  GROUP BY user_pseudo_id
), cohort_sizes AS (
  SELECT cohort_date, COUNT(*) AS cohort_size
  FROM cohort_members
  GROUP BY cohort_date
), exact_returns AS (
  -- ID-day uniqueness means each ID contributes at most once per horizon.
  SELECT cohort_date, DATE_DIFF(activity_date, cohort_date, DAY) AS day_n,
    COUNTIF(is_observed) AS observed_users,
    COUNTIF(is_engagement) AS engagement_users,
    COUNTIF(is_gameplay) AS gameplay_users
  FROM assigned_user_days
  WHERE DATE_DIFF(activity_date, cohort_date, DAY) BETWEEN 0 AND 30
  GROUP BY cohort_date, day_n
), cohort_grid AS (
  SELECT c.cohort_date, h AS day_n,
    DATE_ADD(c.cohort_date, INTERVAL h DAY) AS target_date,
    a AS activity_definition, c.cohort_size,
    DATE_ADD(c.cohort_date, INTERVAL h DAY) <= DATE '2018-10-03' AS is_mature
  FROM cohort_sizes c
  CROSS JOIN UNNEST(GENERATE_ARRAY(0, 30)) h
  CROSS JOIN UNNEST(['Observed', 'Engagement', 'Gameplay']) a
), retained AS (
  SELECT g.*,
    IF(g.is_mature, COALESCE(CASE g.activity_definition
      WHEN 'Observed' THEN r.observed_users
      WHEN 'Engagement' THEN r.engagement_users
      WHEN 'Gameplay' THEN r.gameplay_users END, 0), NULL) AS retained_users
  FROM cohort_grid g
  LEFT JOIN exact_returns r USING (cohort_date, day_n)
)
SELECT cohort_date, day_n, target_date, activity_definition, cohort_size,
  is_mature, retained_users,
  IF(is_mature, SAFE_DIVIDE(retained_users, cohort_size), NULL) AS retention_rate
FROM retained
ORDER BY cohort_date, day_n,
  CASE activity_definition WHEN 'Observed' THEN 1 WHEN 'Engagement' THEN 2 ELSE 3 END;
