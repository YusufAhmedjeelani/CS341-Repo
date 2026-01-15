camara_id = input("Enter a camera ID: ")

    dbCursor = dbConn.cursor()

    dbCursor.execute(f"""SELECT COUNT(*)
                        FROM RedCameras
                        WHERE Camera_ID = '{camara_id}';""")
    
    totalRedViolations = dbCursor.fetchone()    

    dbCursor.execute(f"""SELECT COUNT(*)
                        FROM SpeedCameras
                        WHERE Camera_ID = '{camara_id}';""")
    
    totalSpeedViolations = dbCursor.fetchone()
    print("total red violations", totalRedViolations[0])   
    print("total speed violations", totalSpeedViolations[0])

    if totalRedViolations[0] == '0' and totalSpeedViolations[0] == '0':
        print("No cameras matching that ID were found in the database.\n")
        return

    
    year = input("Enter a year: ")
        #Red Violations are 0 and we print the Speed Violations
    if totalRedViolations[0] != None:
        dbCursor.execute(f"""SELECT strftime('%m/%Y', RedViolations.Violation_Date) AS Month_Year, SUM(RedViolations.Num_Violations) AS Total_Violations
                                FROM RedViolations 
                                WHERE RedViolations.Camera_ID = {camara_id} AND strftime('%Y', RedViolations.Violation_Date) = {year}
                                GROUP BY Month_Year
                                ORDER BY Month_Year ASC;""")
        rows = dbCursor.fetchall()
        for row in rows:
            print(f"{row[0]}/{year} : {row[1]:,}")
        #Speed Violations are 0 and we print the Red Violations
    
    else:
        dbConn.execute(f"""SELECT strftime('%m/%Y', SpeedViolations.Violation_Date) AS Month_Year, SUM(SpeedViolations.Num_Violations) AS Total_Violations
                                FROM SpeedViolations 
                                WHERE SpeedViolations.Camera_ID = {camara_id} AND strftime('%Y', SpeedViolations.Violation_Date) = {year}
                                GROUP BY Month_Year
                                ORDER BY Month_Year ASC;""")

        rows = dbCursor.fetchall()
        for row in rows:
            print(f"{row[0]}/{year} : {row[1]:,}")

        print("Monthly Violations for Camera", camara_id, "in", year)

        #for row in rows:
         #   print(f"{row[0]}/{year} : {row[1]:,}")

        plot_val = input("\nPlot? (y/n) ")

        if plot_val == 'y':
            x = [row[0] for row in rows]
            y = [row[1] for row in rows]
            plt.plot(x, y)
            plt.xlabel('Month')
            plt.ylabel('Number of Violations')
            plt.title(f'Monthly Violations for Camera {camara_id} in ({year})')
            plt.show()
            


 #Grab the Longutude and Latitude of the Cameras and keep in list to help plot (x,y)
        x_red = [row[3] for row in Redrows]  #Longitude Red Cams
        y_red = [row[2] for row in Redrows]  #Latitude  Red Cams

        x_speed = [row[3] for row in Speedrows] #Longitude Speed Cams
        y_speed = [row[2] for row in Speedrows]  #Latitude Speed Cams

        #Grab map image
        image = plt.imread("chicago.png")
        xyvals = [-87.9277, -87.5569, 41.7012, 42.0868]  #Area covered by the map
        plt.imshow(image, extent=xyvals)
        plt.title("Traffic Cameras on Street")
        
        #Plot red light cameras as red dots
        plt.scatter(x_red, y_red, color='red', label='Red Light Cameras')
        plt.plot(x_red, y_red, color='red', alpha=0.6)

        #Plot speed cameras as orange dots
        plt.scatter(x_speed, y_speed, color='orange', label='Speed Cameras')
        plt.plot(x_speed, y_speed, color='orange', alpha=0.6)

        #Mark each point on map with the camera ID on map
        for txt, x, y in zip([row[0] for row in Redrows], x_red, y_red):
            plt.annotate(txt, (x, y), fontsize=8)
        for txt, x, y in zip([row[0] for row in Speedrows], x_speed, y_speed):
            plt.annotate(txt, (x, y), fontsize=8)
        plt.show()