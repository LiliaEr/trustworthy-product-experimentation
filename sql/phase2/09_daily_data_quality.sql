SELECT
  _TABLE_SUFFIX AS table_suffix,
  COUNT(*) AS event_count,
  COUNT(DISTINCT user_pseudo_id) AS unique_non_null_users,
  COUNTIF(user_pseudo_id IS NULL) AS null_user_id_count,
  COUNTIF(user_pseudo_id IS NOT NULL AND TRIM(user_pseudo_id) = '')
    AS blank_user_id_count,
  COUNTIF(event_name IS NULL OR TRIM(event_name) = '')
    AS null_or_blank_event_name_count,
  COUNTIF(event_timestamp IS NULL) AS null_event_timestamp_count,
  COUNTIF(
    SAFE.PARSE_DATE('%Y%m%d', event_date) IS NULL
    OR NOT REGEXP_CONTAINS(COALESCE(event_date, ''), r'^[0-9]{8}$')
  ) AS invalid_event_date_count,
  COUNTIF(event_date IS DISTINCT FROM _TABLE_SUFFIX)
    AS event_date_suffix_mismatch_count
FROM `firebase-public-project.analytics_153293282.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
GROUP BY table_suffix
ORDER BY table_suffix;
