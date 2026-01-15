SELECT Intersection_ID, Intersection
FROM Intersections
WHERE Intersection LIKE "%55TH___"
GROUP BY Intersection;