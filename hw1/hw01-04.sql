.open chicago-red-light-cameras.db
SELECT SUM(Num_Violations) AS NUmber_Violations_2020
FROM Violations
WHERE Camera_ID IN (
    SELECT Camera_ID
    FROM Cameras
    WHERE Intersection LIKE '%Roosevelt and Halsted%'
)
AND Violation_Date LIKE '%2020%';

SELECT SUM(Num_Violations) AS NUmber_Violations2023
FROM Violations
WHERE Camera_ID IN (
    SELECT Camera_ID
    FROM Cameras
    WHERE Intersection LIKE '%Roosevelt and Halsted%'
)

AND Violation_Date LIKE '%2023%';

