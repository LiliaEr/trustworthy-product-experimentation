-- Выполнить для cookie_cats, зарегистрированной из исходного CSV без фильтрации.
SELECT count(*) AS rows, count(DISTINCT userid) AS unique_users,
 count(*) - count(DISTINCT userid) AS duplicate_or_null_user_rows,
 count(*) FILTER (WHERE userid IS NULL OR version IS NULL OR sum_gamerounds IS NULL
   OR retention_1 IS NULL OR retention_7 IS NULL) AS rows_with_nulls,
 count(*) FILTER (WHERE version NOT IN ('gate_30', 'gate_40')) AS invalid_versions,
 count(*) FILTER (WHERE sum_gamerounds < 0 OR sum_gamerounds != floor(sum_gamerounds)) AS invalid_rounds
FROM cookie_cats;
SELECT version, count(*) AS players, avg(retention_1::INTEGER) AS retention_d1,
 avg(retention_7::INTEGER) AS retention_d7, avg(sum_gamerounds) AS mean_rounds,
 median(sum_gamerounds) AS median_rounds, max(sum_gamerounds) AS max_rounds
FROM cookie_cats GROUP BY version ORDER BY version;
