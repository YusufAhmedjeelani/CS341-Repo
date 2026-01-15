.open chicago-traffic-cameras.db
SELECT Intersections.Intersection_ID, Intersections.Intersection, COUNT(SpeedCameras.Camera_ID) AS Num_Cameras

FROM 
    SpeedCameras 
JOIN 
    Intersections 
    ON SpeedCameras.Intersection_ID = Intersections.Intersection_ID
GROUP BY 
    Intersections.Intersection_ID, 
    Intersections.Intersection
ORDER BY 
    Num_Cameras DESC;
