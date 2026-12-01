SELECT term,COUNT(*) AS tested,SUM(ref=out) AS correct FROM terms GROUP BY term ORDER BY term;
