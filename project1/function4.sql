SELECT COUNT(RedCameras.Camera_ID), RedCameras.Intersection_ID, Intersections.Intersection
FROM RedCameras
JOIN Intersections ON INTERSECTIONS.Intersection_ID = RedCameras.Intersection_ID
GROUP BY RedCameras.Intersection_ID
ORDER BY COUNT(RedCameras.Camera_ID) DESC;