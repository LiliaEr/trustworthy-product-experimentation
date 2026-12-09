SELECT
  COUNT(*) AS total_events,
  COUNT(DISTINCT user_pseudo_id) AS unique_users,
  COUNTIF(user_pseudo_id IS NULL) AS missing_user_ids,
  COUNT(DISTINCT event_name) AS unique_event_types,
  COUNT(DISTINCT event_date) AS observed_days,
  MIN(event_date) AS first_event_date,
  MAX(event_date) AS last_event_date
FROM `firebase-public-project.analytics_153293282.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003';
