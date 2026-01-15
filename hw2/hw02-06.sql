.open chicago-traffic-cameras.db
SELECT SpeedCameras.Camera_ID, SpeedCameras.Address, SUM(SpeedViolations.Num_Violations) AS Total_Violations
FROM 
    SpeedViolations 
JOIN 
    SpeedCameras ON SpeedViolations.Camera_ID = SpeedCameras.Camera_ID
JOIN 
    Intersections ON SpeedCameras.Intersection_ID = Intersections.Intersection_ID
WHERE 
    Intersections.Intersection LIKE '%PULASKI RD AND 55TH ST%'
GROUP BY 
    SpeedCameras.Camera_ID
ORDER BY 
    Total_Violations DESC
LIMIT 1;
