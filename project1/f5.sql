SELECT strftime('%m/%Y', sv.Violation_Date) AS Month_Year, SUM(sv.Num_Violations) AS Total_Violations
FROM SpeedViolations sv
JOIN SpeedCameras sc ON sv.Camera_ID = sc.Camera_ID
WHERE sc.Camera_ID = '2121' AND strftime('%Y', sv.Violation_Date) = '2018'
GROUP BY Month_Year
ORDER BY Month_Year ASC;

