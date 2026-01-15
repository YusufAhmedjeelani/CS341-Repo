--- Your SQL query for Exercise 01 goes here!
--- Create similar files for each exercise.
.open chicago-traffic-cameras.db

SELECT RedCameras.Camera_ID, RedCameras.Address, SUM(RedViolations.Num_Violations) AS Total_Violations
FROM 
    RedCameras 
JOIN 
    RedViolations 
    ON RedViolations.Camera_ID = RedCameras.Camera_ID
GROUP BY 
    RedCameras.Camera_ID
ORDER BY 
    Total_Violations DESC
LIMIT 10;
