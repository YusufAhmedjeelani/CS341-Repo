.open chicago-traffic-cameras.db
SELECT 
    strftime('%Y', SpeedViolations.Violation_Date) AS Year, SUM(SpeedViolations.Num_Violations) AS Total_Violations
FROM 
    SpeedViolations 
JOIN 
    SpeedCameras 
    ON SpeedViolations.Camera_ID = SpeedCameras.Camera_ID
WHERE 
    SpeedCameras.Address LIKE '%2928 S HALSTED%'
GROUP BY 
    Year
ORDER BY 
    Total_Violations ASC
LIMIT 5;
