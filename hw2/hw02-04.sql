.open chicago-traffic-cameras.db
SELECT 
    strftime('%Y', RedViolations.Violation_Date) AS Year, SUM(RedViolations.Num_Violations) AS Total_Violations
FROM 
    RedViolations 
JOIN 
    RedCameras  
    ON RedViolations.Camera_ID = RedCameras.Camera_ID
JOIN 
    Intersections 
    ON RedCameras.Intersection_ID = Intersections.Intersection_ID
WHERE 
    Intersections.Intersection = 'CICERO AVE AND I55'
GROUP BY 
    Year
ORDER BY 
    Year ASC;
