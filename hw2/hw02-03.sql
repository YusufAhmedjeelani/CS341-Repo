.open chicago-traffic-cameras.db
SELECT RedCameras.Camera_ID , RedCameras.Address

FROM 
    RedCameras
JOIN 
    Intersections
ON RedCameras.Intersection_ID = Intersections.Intersection_ID

WHERE 
    Intersections.Intersection LIKE '%Damen Ave and Diversey Pkwy%';