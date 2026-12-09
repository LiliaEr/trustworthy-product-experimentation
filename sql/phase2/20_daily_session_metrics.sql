-- Phase 2.5 step 4: daily 30-minute sessions; baseline-v1 / SQL18 retained.
-- Source table period: 2018-06-12 through 2018-10-03 inclusive.
-- Strict gap >1800000000 microseconds, across midnight; ties/duplicates weighted.
-- Session attribution: reported date at first timestamp; earliest reported date
-- breaks conflicting tied dates deterministically, with an ambiguity diagnostic.
-- Full sessions (including next-date events/spans) belong to their start date.
-- DAU is independently computed by reported event date, not session start date.
-- All singletons and potentially boundary-censored sessions included.
-- Approximate span quantiles; aggregate-only export. Requires Validation.
WITH events AS (
  SELECT user_pseudo_id, event_timestamp,
    PARSE_DATE('%Y%m%d', event_date) AS reported_event_date,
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
  SELECT 'Observed' AS activity_definition, user_pseudo_id, event_timestamp, reported_event_date FROM events
  UNION ALL
  SELECT 'Engagement', user_pseudo_id, event_timestamp, reported_event_date FROM events WHERE is_engagement
  UNION ALL
  SELECT 'Gameplay', user_pseudo_id, event_timestamp, reported_event_date FROM events WHERE is_gameplay
), daily_activity AS (
  SELECT reported_event_date AS activity_date, activity_definition,
    COUNT(DISTINCT user_pseudo_id) AS daily_active_users
  FROM activity_events
  GROUP BY activity_date, activity_definition
), timestamp_groups AS (
  SELECT activity_definition, user_pseudo_id, event_timestamp,
    COUNT(*) AS event_count,
    MIN(reported_event_date) AS min_reported_date,
    MAX(reported_event_date) AS max_reported_date,
    COUNT(DISTINCT reported_event_date) AS reported_date_count
  FROM activity_events
  GROUP BY activity_definition, user_pseudo_id, event_timestamp
), previous_timestamps AS (
  SELECT *, LAG(event_timestamp) OVER (
    PARTITION BY activity_definition, user_pseudo_id ORDER BY event_timestamp
  ) AS previous_timestamp
  FROM timestamp_groups
), session_boundaries AS (
  SELECT *, CASE
    WHEN previous_timestamp IS NULL OR event_timestamp - previous_timestamp > 1800000000
    THEN 1 ELSE 0 END AS is_new_session
  FROM previous_timestamps
), numbered_events AS (
  SELECT *, SUM(is_new_session) OVER (
    PARTITION BY activity_definition, user_pseudo_id ORDER BY event_timestamp
    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
  ) AS session_number
  FROM session_boundaries
), sessions AS (
  SELECT activity_definition, user_pseudo_id, session_number,
    ARRAY_AGG(
      STRUCT(min_reported_date AS reported_date, reported_date_count > 1 AS is_ambiguous)
      ORDER BY event_timestamp LIMIT 1
    )[SAFE_OFFSET(0)] AS first_timestamp,
    SUM(event_count) AS events_in_session,
    (MAX(event_timestamp) - MIN(event_timestamp)) / 1000000.0 AS session_span_seconds,
    SUM(event_count) = 1 AS is_single_event_session,
    MIN(min_reported_date) != MAX(max_reported_date) AS is_cross_reported_date_session
  FROM numbered_events
  GROUP BY activity_definition, user_pseudo_id, session_number
), flagged_sessions AS (
  SELECT *, first_timestamp.reported_date AS session_start_date,
    first_timestamp.is_ambiguous AS is_ambiguous_start_date,
    session_number = 1 AS is_first_observed_session,
    session_number = MAX(session_number) OVER (
      PARTITION BY activity_definition, user_pseudo_id
    ) AS is_last_observed_session
  FROM sessions
), daily_sessions AS (
  SELECT session_start_date AS activity_date, activity_definition,
    COUNT(*) AS daily_sessions_started,
    COUNT(DISTINCT user_pseudo_id) AS daily_session_start_users,
    SUM(events_in_session) AS events_in_started_sessions,
    SUM(session_span_seconds) AS total_started_session_span_seconds,
    AVG(session_span_seconds) AS mean_session_span_seconds,
    APPROX_QUANTILES(session_span_seconds, 100) AS span_quantiles,
    COUNTIF(is_single_event_session) AS single_event_sessions,
    COUNTIF(session_span_seconds = 0) AS zero_span_sessions,
    COUNTIF(is_first_observed_session OR is_last_observed_session)
      AS potentially_boundary_censored_sessions,
    COUNTIF(is_cross_reported_date_session) AS cross_reported_date_sessions,
    COUNTIF(is_ambiguous_start_date) AS ambiguous_start_date_sessions
  FROM flagged_sessions
  GROUP BY activity_date, activity_definition
), calendar AS (
  SELECT activity_date, activity_definition
  FROM UNNEST(GENERATE_DATE_ARRAY(DATE '2018-06-12', DATE '2018-10-03')) AS activity_date
  CROSS JOIN UNNEST(['Observed', 'Engagement', 'Gameplay']) AS activity_definition
), daily_metrics AS (
  SELECT c.activity_date, c.activity_definition,
    COALESCE(a.daily_active_users, 0) AS daily_active_users,
    COALESCE(s.daily_sessions_started, 0) AS daily_sessions_started,
    COALESCE(s.daily_session_start_users, 0) AS daily_session_start_users,
    COALESCE(s.events_in_started_sessions, 0) AS events_in_started_sessions,
    COALESCE(s.total_started_session_span_seconds, 0.0) AS total_started_session_span_seconds,
    s.mean_session_span_seconds, s.span_quantiles,
    COALESCE(s.single_event_sessions, 0) AS single_event_sessions,
    COALESCE(s.zero_span_sessions, 0) AS zero_span_sessions,
    COALESCE(s.potentially_boundary_censored_sessions, 0) AS potentially_boundary_censored_sessions,
    COALESCE(s.cross_reported_date_sessions, 0) AS cross_reported_date_sessions,
    COALESCE(s.ambiguous_start_date_sessions, 0) AS ambiguous_start_date_sessions
  FROM calendar AS c
  LEFT JOIN daily_activity AS a USING (activity_date, activity_definition)
  LEFT JOIN daily_sessions AS s USING (activity_date, activity_definition)
)
SELECT activity_date, activity_definition, 30 AS timeout_minutes,
  daily_active_users, daily_sessions_started, daily_session_start_users,
  SAFE_DIVIDE(daily_sessions_started, daily_active_users) AS sessions_started_per_dau,
  SAFE_DIVIDE(daily_sessions_started, daily_session_start_users) AS sessions_per_session_start_user,
  events_in_started_sessions,
  SAFE_DIVIDE(events_in_started_sessions, daily_sessions_started) AS events_per_started_session,
  total_started_session_span_seconds, mean_session_span_seconds,
  span_quantiles[SAFE_OFFSET(50)] AS median_session_span_seconds,
  span_quantiles[SAFE_OFFSET(90)] AS p90_session_span_seconds,
  span_quantiles[SAFE_OFFSET(95)] AS p95_session_span_seconds,
  single_event_sessions,
  SAFE_DIVIDE(single_event_sessions, daily_sessions_started) AS single_event_session_share,
  zero_span_sessions, potentially_boundary_censored_sessions,
  SAFE_DIVIDE(potentially_boundary_censored_sessions, daily_sessions_started)
    AS potentially_boundary_censored_share,
  cross_reported_date_sessions, ambiguous_start_date_sessions
FROM daily_metrics
ORDER BY activity_date,
  CASE activity_definition WHEN 'Observed' THEN 1 WHEN 'Engagement' THEN 2 ELSE 3 END;
