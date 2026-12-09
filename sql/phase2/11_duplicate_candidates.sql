WITH candidate_groups AS (
  SELECT
    event_date,
    user_pseudo_id,
    event_timestamp,
    event_name,
    COUNT(*) AS group_size
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
  GROUP BY event_date, user_pseudo_id, event_timestamp, event_name
)
SELECT
  COUNTIF(group_size > 1) AS repeated_group_count,
  COALESCE(SUM(IF(group_size > 1, group_size, 0)), 0) AS rows_in_repeated_groups,
  COALESCE(SUM(group_size - 1), 0) AS excess_rows,
  COALESCE(MAX(group_size), 0) AS max_group_size,
  COALESCE(SUM(group_size), 0) AS total_events
FROM candidate_groups;
