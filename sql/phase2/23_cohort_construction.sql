-- Phase 2.6 Step 2: daily First Observed Activity cohorts; aggregate-only.
-- One common all-event O anchor/membership for O/E/G activity definitions.
-- Reported event_date calendar; timezone unknown. Not installation cohorts.
-- No timestamp requirement, deduplication, retention rates or retention matrix.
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
), aged_user_days AS (
  SELECT *, DATE_DIFF(activity_date, cohort_date, DAY) AS cohort_age
  FROM assigned_user_days
), cohort_members AS (
  -- Exactly one membership row per ID, regardless of E/G activity or its timing.
  SELECT user_pseudo_id, MIN(cohort_date) AS cohort_date,
    COUNT(DISTINCT cohort_date) AS anchor_count,
    COUNTIF(cohort_age = 0 AND is_observed) AS d0_observed_days,
    COUNTIF(cohort_age = 0 AND is_engagement) AS d0_engagement_days,
    COUNTIF(cohort_age = 0 AND is_gameplay) AS d0_gameplay_days,
    COUNTIF(is_observed) AS observed_user_days,
    COUNTIF(is_engagement) AS engagement_user_days,
    COUNTIF(is_gameplay) AS gameplay_user_days,
    COUNTIF(cohort_age < 0) AS negative_age_user_days,
    COUNT(*) - COUNT(DISTINCT activity_date) AS duplicate_user_day_count,
    SUM(user_day_event_count) AS source_event_count
  FROM aged_user_days
  GROUP BY user_pseudo_id
), cohort_sizes AS (
  SELECT cohort_date, COUNT(*) AS cohort_size,
    SUM(d0_observed_days) AS d0_observed_users,
    SUM(d0_engagement_days) AS d0_engagement_users,
    SUM(d0_gameplay_days) AS d0_gameplay_users,
    SUM(observed_user_days) AS observed_user_days,
    SUM(engagement_user_days) AS engagement_user_days,
    SUM(gameplay_user_days) AS gameplay_user_days,
    SUM(negative_age_user_days) AS negative_age_user_days,
    COUNTIF(anchor_count != 1) AS multiple_anchor_ids,
    COUNTIF(d0_observed_days != 1) AS invalid_d0_membership_ids,
    SUM(duplicate_user_day_count) AS duplicate_user_day_count,
    SUM(source_event_count) AS source_event_count
  FROM cohort_members
  GROUP BY cohort_date
)
SELECT cohort_date, cohort_size,
  DATE_DIFF(DATE '2018-10-03', cohort_date, DAY) AS available_followup_days,
  DATE_ADD(cohort_date, INTERVAL 1 DAY) <= DATE '2018-10-03' AS is_d1_mature,
  DATE_ADD(cohort_date, INTERVAL 7 DAY) <= DATE '2018-10-03' AS is_d7_mature,
  DATE_ADD(cohort_date, INTERVAL 30 DAY) <= DATE '2018-10-03' AS is_d30_mature,
  d0_observed_users, d0_engagement_users, d0_gameplay_users,
  observed_user_days, engagement_user_days, gameplay_user_days,
  negative_age_user_days, multiple_anchor_ids, invalid_d0_membership_ids,
  duplicate_user_day_count, source_event_count
FROM cohort_sizes
ORDER BY cohort_date;
