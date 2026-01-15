SELECT RedCameras.Camera_ID ,RedCameras.Address 
FROM RedCameras 
JOIN Intersections ON RedCameras.Intersection_ID = Intersections.Intersection_ID 
WHERE Intersections.Intersection = 'DAMEN AVE AND ELSTON AVE';