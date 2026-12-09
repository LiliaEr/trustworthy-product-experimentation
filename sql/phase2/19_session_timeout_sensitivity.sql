-- Phase 2.5 step 3: session timeout sensitivity; baseline-v1 allowlists unchanged.
-- Source table period: 2018-06-12 through 2018-10-03 inclusive.
-- Strict gap > timeout_minutes * 60 * 1000000 microseconds; no midnight reset.
-- LAG computed before expanding to 15/30/60-minute scenarios.
-- Timestamp groups retain event_count: no duplicate-candidate deletion.
-- All baseline metrics INCLUDE singletons and potentially boundary-censored sessions.
-- First/last flags express potential observation-boundary censoring, not proven incompleteness.
-- Span is last minus first retained timestamp, not actual engagement time.
-- Approximate percentiles; aggregate-only export. Status: Requires Validation.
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

), activity_events AS (
  SELECT 'Observed' AS activity_definition, user_pseudo_id, event_timestamp FROM events
  UNION ALL
  SELECT 'Engagement', user_pseudo_id, event_timestamp FROM events WHERE is_engagement
  UNION ALL
  SELECT 'Gameplay', user_pseudo_id, event_timestamp FROM events WHERE is_gameplay
), timestamp_groups AS (
  SELECT activity_definition, user_pseudo_id, event_timestamp, COUNT(*) AS event_count
  FROM activity_events
  GROUP BY activity_definition, user_pseudo_id, event_timestamp
), previous_timestamps AS (
  SELECT *, LAG(event_timestamp) OVER (
    PARTITION BY activity_definition, user_pseudo_id ORDER BY event_timestamp
  ) AS previous_timestamp
  FROM timestamp_groups
), session_boundaries AS (
  SELECT *, CASE
    WHEN previous_timestamp IS NULL OR event_timestamp - previous_timestamp > timeout_minutes * 60 * 1000000
    THEN 1 ELSE 0 END AS is_new_session
  FROM previous_timestamps
  CROSS JOIN UNNEST([15, 30, 60]) AS timeout_minutes
), numbered_events AS (
  SELECT *, SUM(is_new_session) OVER (
    PARTITION BY activity_definition, timeout_minutes, user_pseudo_id ORDER BY event_timestamp
    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
  ) AS session_number
  FROM session_boundaries
), sessions AS (
  SELECT activity_definition, timeout_minutes, user_pseudo_id, session_number,
    MIN(event_timestamp) AS session_start_timestamp,
    MAX(event_timestamp) AS session_end_timestamp,
    SUM(event_count) AS events_in_session,
    (MAX(event_timestamp) - MIN(event_timestamp)) / 1000000.0 AS session_span_seconds,
    SUM(event_count) = 1 AS is_single_event_session
  FROM numbered_events
  GROUP BY activity_definition, timeout_minutes, user_pseudo_id, session_number
), flagged_sessions AS (
  SELECT *, session_number = 1 AS is_first_observed_session,
    session_number = MAX(session_number) OVER (
      PARTITION BY activity_definition, timeout_minutes, user_pseudo_id
    ) AS is_last_observed_session
  FROM sessions
), summary AS (
  SELECT activity_definition, timeout_minutes,
    COUNT(DISTINCT user_pseudo_id) AS unique_users,
    SUM(events_in_session) AS total_events,
    COUNT(*) AS total_sessions,
    COUNTIF(is_single_event_session) AS single_event_sessions,
    COUNTIF(session_span_seconds = 0) AS zero_span_sessions,
    SUM(session_span_seconds) AS total_session_span_seconds,
    AVG(session_span_seconds) AS mean_session_span_seconds,
    APPROX_QUANTILES(session_span_seconds, 100) AS span_quantiles,
    MAX(session_span_seconds) AS max_session_span_seconds,
    COUNTIF(is_first_observed_session) AS first_observed_sessions,
    COUNTIF(is_last_observed_session) AS last_observed_sessions,
    COUNTIF(is_first_observed_session OR is_last_observed_session)
      AS potentially_boundary_censored_sessions
  FROM flagged_sessions
  GROUP BY activity_definition, timeout_minutes
)
SELECT activity_definition, timeout_minutes, unique_users, total_events, total_sessions,
  SAFE_DIVIDE(total_sessions, unique_users) AS sessions_per_user_over_period,
  SAFE_DIVIDE(total_events, total_sessions) AS events_per_session,
  single_event_sessions,
  SAFE_DIVIDE(single_event_sessions, total_sessions) AS single_event_session_share,
  zero_span_sessions, total_session_span_seconds, mean_session_span_seconds,
  span_quantiles[SAFE_OFFSET(50)] AS median_session_span_seconds,
  span_quantiles[SAFE_OFFSET(90)] AS p90_session_span_seconds,
  span_quantiles[SAFE_OFFSET(95)] AS p95_session_span_seconds,
  span_quantiles[SAFE_OFFSET(99)] AS p99_session_span_seconds,
  max_session_span_seconds, first_observed_sessions, last_observed_sessions,
  potentially_boundary_censored_sessions
FROM summary
ORDER BY CASE activity_definition WHEN 'Observed' THEN 1 WHEN 'Engagement' THEN 2 ELSE 3 END, timeout_minutes;
