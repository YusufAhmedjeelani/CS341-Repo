.open chicago-red-light-cameras.db
SELECT Camera_ID, SUM(Num_Violations) AS Highest_Violations
FROM Violations GROUP BY Camera_ID
ORDER BY Highest_Violations DESC 
LIMIT 1;
