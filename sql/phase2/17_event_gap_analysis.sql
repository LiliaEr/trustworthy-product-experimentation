-- Phase 2.5 step 1: gaps only, no session reconstruction.
-- Source table period: 2018-06-12 through 2018-10-03 inclusive.
-- Baseline-v1 E/G allowlists copied unchanged from SQL 16.
-- Preserve duplicate candidates and timestamp ties. No daily partition/reset.
-- Valid gaps are non-NULL, nonnegative microsecond differences (zero included).
-- Quantiles are approximate: APPROX_QUANTILES with 100 intervals.
WITH events AS (
  SELECT user_pseudo_id, event_timestamp,
    event_name IN (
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
    ) AS is_gameplay,
    event_name IN (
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
    ) AS is_engagement
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
    AND user_pseudo_id IS NOT NULL AND TRIM(user_pseudo_id) != ''
    AND event_timestamp > 0
    AND SAFE.TIMESTAMP_MICROS(event_timestamp) IS NOT NULL
), observed_gaps AS (
  SELECT 'Observed' AS activity_definition, user_pseudo_id,
    event_timestamp - LAG(event_timestamp) OVER (
      PARTITION BY user_pseudo_id ORDER BY event_timestamp
    ) AS gap_micros
  FROM events
), engagement_gaps AS (
  SELECT 'Engagement' AS activity_definition, user_pseudo_id,
    event_timestamp - LAG(event_timestamp) OVER (
      PARTITION BY user_pseudo_id ORDER BY event_timestamp
    ) AS gap_micros
  FROM events
  WHERE is_engagement
), gameplay_gaps AS (
  SELECT 'Gameplay' AS activity_definition, user_pseudo_id,
    event_timestamp - LAG(event_timestamp) OVER (
      PARTITION BY user_pseudo_id ORDER BY event_timestamp
    ) AS gap_micros
  FROM events
  WHERE is_gameplay
), all_gaps AS (
  SELECT * FROM observed_gaps
  UNION ALL
  SELECT * FROM engagement_gaps
  UNION ALL
  SELECT * FROM gameplay_gaps
), summary AS (
  SELECT
    activity_definition,
    COUNT(*) AS total_events,
    COUNT(DISTINCT user_pseudo_id) AS unique_users,
    COUNTIF(gap_micros IS NULL) AS first_events,
    COUNTIF(gap_micros >= 0) AS valid_gaps,
    COUNTIF(gap_micros = 0) AS zero_gaps,
    COUNTIF(gap_micros < 0) AS negative_gaps,
    AVG(IF(gap_micros >= 0, gap_micros, NULL)) / 1000000.0 AS mean_gap_seconds,
    APPROX_QUANTILES(IF(gap_micros >= 0, gap_micros, NULL), 100) AS gap_quantiles,
    MAX(IF(gap_micros >= 0, gap_micros, NULL)) / 1000000.0 AS max_gap_seconds,
    COUNTIF(gap_micros > 900000000) AS gaps_over_15_min,
    COUNTIF(gap_micros > 1800000000) AS gaps_over_30_min,
    COUNTIF(gap_micros > 3600000000) AS gaps_over_60_min
  FROM all_gaps
  GROUP BY activity_definition
)
SELECT
  activity_definition, total_events, unique_users, first_events,
  valid_gaps, zero_gaps, negative_gaps, mean_gap_seconds,
  gap_quantiles[SAFE_OFFSET(50)] / 1000000.0 AS median_gap_seconds,
  gap_quantiles[SAFE_OFFSET(90)] / 1000000.0 AS p90_gap_seconds,
  gap_quantiles[SAFE_OFFSET(95)] / 1000000.0 AS p95_gap_seconds,
  gap_quantiles[SAFE_OFFSET(99)] / 1000000.0 AS p99_gap_seconds,
  max_gap_seconds, gaps_over_15_min, gaps_over_30_min, gaps_over_60_min,
  SAFE_DIVIDE(gaps_over_15_min, valid_gaps) AS share_gaps_over_15_min,
  SAFE_DIVIDE(gaps_over_30_min, valid_gaps) AS share_gaps_over_30_min,
  SAFE_DIVIDE(gaps_over_60_min, valid_gaps) AS share_gaps_over_60_min
FROM summary
ORDER BY CASE activity_definition WHEN 'Observed' THEN 1 WHEN 'Engagement' THEN 2 ELSE 3 END;
