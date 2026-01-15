# Yusuf Ahmedjeelani
# UIC CS341 Spring 2025 
# Professor Kidane
# Project 1 - Chicago Traffic Camera Analysis
# Description: Use SQL queries to pull data about Red Light and Speed Cameras and the violations 
# they record based on date and location data given as input by user.

import sqlite3
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

##################################################################  
#
# print_stats
#
# Given a connection to the database, executes various
# SQL queries to retrieve and output basic stats.
#
def print_stats(dbConn):
    dbCursor = dbConn.cursor()
    
    print("General Statistics:")
    
    dbCursor.execute("SELECT COUNT(*) FROM RedCameras;")
    row = dbCursor.fetchone()
    print("  Number of Red Light Cameras:", f"{row[0]:,}")

    dbCursor.execute("SELECT COUNT(*) FROM SpeedCameras;")
    row = dbCursor.fetchone()
    print("  Number of Speed Cameras:", f"{row[0]:,}")

    dbCursor.execute("SELECT COUNT(*) FROM RedViolations;")
    row = dbCursor.fetchone()
    print("  Number of Red Light Camera Violation Entries:", f"{row[0]:,}")

    dbCursor.execute("SELECT COUNT(*) FROM SpeedViolations;")
    row = dbCursor.fetchone()
    print("  Number of Speed Camera Violation Entries:", f"{row[0]:,}")

    dbCursor.execute("SELECT MIN(Violation_Date), MAX(Violation_Date) FROM RedViolations;")
    row = dbCursor.fetchall()
    print("  Range of Dates in the Database:", row[0][0], "-", row[0][1])

    dbCursor.execute("SELECT SUM(Num_Violations) FROM RedViolations;")
    row = dbCursor.fetchone()
    print("  Total Number of Red Light Camera Violations:", f"{row[0]:,}")

    dbCursor.execute("SELECT SUM(Num_Violations) FROM SpeedViolations;")
    row = dbCursor.fetchone()
    print("  Total Number of Speed Camera Violations:", f"{row[0]:,}")

    
##################################################################  
#Helper function 1 for Option 1 (Find an intersection by name)
def find_intersection(dbConn, intersection):
    dbCursor = dbConn.cursor()
    dbCursor.execute(f"""SELECT Intersection_ID, Intersection 
                     FROM Intersections 
                     WHERE Intersection LIKE '{intersection}' 
                     GROUP BY Intersection;""")
    rows = dbCursor.fetchall()
    if len(rows) == 0:
        print("No intersections matching that name were found.")
        return
    for row in rows:
        print(f"{row[0]} : {row[1]}")
    print()
##################################################################  
#Helper functions for Option 2 (Find all Red Light cameras at an intersection)
def find_RedCameras(dbConn, intersection):
    dbCursor = dbConn.cursor()
    dbCursor.execute(f"""SELECT RedCameras.Camera_ID ,RedCameras.Address 
                     FROM RedCameras 
                     JOIN Intersections ON RedCameras.Intersection_ID = Intersections.Intersection_ID 
                     WHERE Intersections.Intersection = '{intersection}';""")
    rows = dbCursor.fetchall()
    if len(rows) == 0:
        print("No red light cameras found at that intersection.")
        return
    else:
        print("Red Light Cameras:")
        for row in rows:
            print(f"   {row[0]} : {row[1]}")
##################################################################  
#Helper function for Option 2 (Find all Speed cameras at an intersection)
def find_SpeedCameras(dbConn, intersection):
    dbCursor = dbConn.cursor()
    dbCursor.execute(f"""SELECT SpeedCameras.Camera_ID ,SpeedCameras.Address 
                     FROM SpeedCameras 
                     JOIN Intersections ON SpeedCameras.Intersection_ID = Intersections.Intersection_ID 
                     WHERE Intersections.Intersection = '{intersection}';""")
    rows = dbCursor.fetchall()
    if len(rows) == 0:
        print("No speed cameras found at that intersection.")
        return
    else:
        print("Speed Cameras:")
        for row in rows:
            print(f"   {row[0]} : {row[1]}")
##################################################################  
#Helper function for Option 3 (Find Violations for a specific date)
def violations_at_date(dbconn, date):
    dbCursor = dbConn.cursor()
    #First check number of Red Light Violations on date 
    dbCursor.execute(f"""SELECT SUM(RedViolations.Num_Violations) AS DateViolRed 
                     FROM RedViolations 
                     WHERE RedViolations.Violation_Date = '{date}';""")
    totalRedViolations = dbCursor.fetchone()

    #Next check number of Speed Violations on date
    dbCursor.execute(f"""SELECT SUM(SpeedViolations.Num_Violations) AS DateViolSpeed 
                     FROM SpeedViolations
                     WHERE SpeedViolations.Violation_Date = '{date}';""")
    totalSpeedViolations = dbCursor.fetchone()

    if totalRedViolations[0] == None and totalSpeedViolations[0] == None:
        print("No violations on record for that date.")
    #There is either Red light or Speed violations on date 
    else:
        totalDateViolations = totalRedViolations[0] + totalSpeedViolations[0]
        Rlpercent = (totalRedViolations[0] / (totalDateViolations)) * 100
        SpPercent = (totalSpeedViolations[0] / (totalDateViolations)) * 100
        

        print("Number of Red Light Violations:", f"{totalRedViolations[0]:,} ({Rlpercent:.3f}%)")
        print("Number of Speed Violations:", f"{totalSpeedViolations[0]:,} ({SpPercent:.3f}%)")
        print("Total Number of Violations:", f"{totalRedViolations[0] + totalSpeedViolations[0]:,}")

##################################################################  
#Helper function for Option 4 (Number of cameras at each intersection)
def num_cameras_at_intersections(dbConn):
    dbCursor = dbConn.cursor()
    #First check number of Red Light Cameras at each intersection
    dbCursor.execute("""SELECT RedCameras.INTERSECTION_ID, Intersections.Intersection, COUNT(RedCameras.Camera_ID) AS Num_Cameras
                    FROM RedCameras
                    JOIN Intersections
                    ON RedCameras.INTERSECTION_ID = Intersections.INTERSECTION_ID
                    GROUP BY RedCameras.INTERSECTION_ID
                    ORDER BY Num_Cameras DESC;
                     """)
    RCrows = dbCursor.fetchall()


    dbCursor = dbConn.cursor()
    #Next check number of Speed Cameras at each intersection
    dbCursor.execute("""SELECT SpeedCameras.INTERSECTION_ID, Intersections.Intersection, COUNT(SpeedCameras.Camera_ID) AS Num_Cameras
                    FROM SpeedCameras
                    JOIN Intersections
                    ON SpeedCameras.INTERSECTION_ID = Intersections.INTERSECTION_ID
                    GROUP BY SpeedCameras.INTERSECTION_ID
                    ORDER BY Num_Cameras DESC;""")
    SCrows = dbCursor.fetchall()

    #Get the max camera ID for each type of camera
    dbCursor = dbConn.cursor()
    dbCursor.execute("""SELECT RedCameras.Camera_ID 
                     FROM RedCameras
                    ORDER BY RedCameras.Camera_ID DESC;""")
    
    maxRedCamera = dbCursor.fetchall()

    dbCursor = dbConn.cursor()
    dbCursor.execute("""SELECT SpeedCameras.Camera_ID 
                     FROM SpeedCameras
                    ORDER BY SpeedCameras.Camera_ID DESC;""")
    maxSpeedCamera = dbCursor.fetchall()

    print("Number of Red Light Cameras at Each Intersection")
    #Find percentage by # cameras at intersection / max # of cameras
    for row in RCrows:
        Rlpercent = (row[2] / len(maxRedCamera)) * 100
        print(f"  {row[1]} ({row[0]}) : {row[2]} ({Rlpercent:.3f}%)")
    
    print()

    print("Number of Speed Cameras at Each Intersection")
    for row in SCrows:
        SpPercent = (row[2] / len(maxSpeedCamera)) * 100
        print(f"  {row[1]} ({row[0]}) : {row[2]} ({SpPercent:.3f}%)")
  
##################################################################  
#Helper function for Option 5 (Given a year print the red and speed violations at intersection and their % out of the total)
def num_violations_at_intersections_date(dbConn, year):
     
    dbCursor = dbConn.cursor()
    #Find Intersections, Intersection_ID and Num of violations for the year
    dbCursor.execute(f"""SELECT Intersections.Intersection_ID, Intersections.Intersection, SUM(RedViolations.Num_Violations) AS Num_Violations
                        FROM RedCameras
                        JOIN RedViolations ON RedCameras.Camera_ID = RedViolations.Camera_ID
                        JOIN Intersections ON RedCameras.Intersection_ID = Intersections.Intersection_ID
                        WHERE strftime('%Y', RedViolations.Violation_Date) = '{year}'
                        GROUP BY Intersections.Intersection_ID
                        ORDER BY Num_Violations DESC;""")

    RVrows = dbCursor.fetchall()
    #Find total Red Violations in the year
    dbCursor = dbConn.cursor()
    dbCursor.execute(f"""SELECT SUM(RedViolations.Num_Violations)
                        FROM RedViolations
                        WHERE strftime('%Y', RedViolations.Violation_Date) = '{year}';""")
    totalRedViolations = dbCursor.fetchone()

    print("Number of Red Light Violations at Each Intersection for", year)
    #Check if there violations to print
    if totalRedViolations[0] == None:
        print("No red light Violations on record for that year.\n")
    else:
        for row in RVrows:
        
            print(f"  {row[1]} ({row[0]}) : {row[2]:,} ({(row[2] / totalRedViolations[0]) * 100:.3f}%)")
        print("Total Red Light Violations in",year,":", f"{totalRedViolations[0]:,}")

        print()

    #Find Intersections, Intersection_ID and Num of violations for the year
    dbCursor = dbConn.cursor()
    dbCursor.execute(f"""SELECT Intersections.Intersection_ID, Intersections.Intersection, SUM(SpeedViolations.Num_Violations) AS Num_Violations
                        FROM SpeedCameras
                        JOIN SpeedViolations ON SpeedCameras.Camera_ID = SpeedViolations.Camera_ID
                        JOIN Intersections ON SpeedCameras.Intersection_ID = Intersections.Intersection_ID
                        WHERE strftime('%Y', SpeedViolations.Violation_Date) = '{year}'
                        GROUP BY Intersections.Intersection_ID
                        ORDER BY Num_Violations DESC;""")
    
    SVrows = dbCursor.fetchall()
    #Find total Red Violations in the year

    dbCursor = dbConn.cursor()
    dbCursor.execute(f"""SELECT SUM(SpeedViolations.Num_Violations)
                        FROM SpeedViolations
                        WHERE strftime('%Y', SpeedViolations.Violation_Date) = '{year}';""")
    totalSpeedViolations = dbCursor.fetchone()

    print("Number of Speed Violations at Each Intersection for", year)
    #Check if there violations to print
    if totalSpeedViolations[0] == None:
        print("No Speed Violations on record for that year.\n")
    else:   
        for row in SVrows:
            print(f"  {row[1]} ({row[0]}) : {row[2]:,} ({(row[2] / totalSpeedViolations[0]) * 100:.3f}%)")

        print("Total Speed Violations in",year,":", f"{totalSpeedViolations[0]:,}")
        print()

##################################################################  
#Helper function for Option 6 (Given a camera ID, check if it's valid and then print the num of violations recorded in a year)
    
def num_violations_by_CAMid(dbConn):

    camera_id = input("Enter a camera ID: ")
    #Check if the Camera_id is found in Red or Speed Violations
    dbCursor = dbConn.cursor()
    dbCursor.execute(f"""SELECT COUNT(*)
                        FROM RedViolations
                        WHERE Camera_ID = '{camera_id}';""")
    totalRedViolations = dbCursor.fetchone()   

    dbCursor.execute(f"""SELECT COUNT(*)
                        FROM SpeedViolations
                        WHERE Camera_ID = '{camera_id}';""")
    totalSpeedViolations = dbCursor.fetchone()

    if totalRedViolations[0] == 0 and totalSpeedViolations[0] == 0:
        print("No cameras matching that ID were found in the database.\n")
    #There is a valid ID  
    else:
        #Red Violations are 0 and we print the Speed Violations
        if totalRedViolations[0] == 0:
            dbCursor.execute(f"""SELECT strftime('%Y', SpeedViolations.Violation_Date) AS Year, SUM(SpeedViolations.Num_Violations) AS Num_Violations
                                FROM SpeedViolations
                                JOIN SpeedCameras ON SpeedViolations.Camera_ID = SpeedCameras.Camera_ID
                                WHERE SpeedViolations.Camera_ID = '{camera_id}'
                                GROUP BY Year
                                ORDER BY Year ASC;""")
            rows = dbCursor.fetchall()
        #Speed Violations are 0 and we print Red Violations
        else:
            dbCursor.execute(f"""SELECT strftime('%Y', RedViolations.Violation_Date) AS Year, SUM(RedViolations.Num_Violations) AS Num_Violations
                                FROM RedViolations
                                JOIN RedCameras ON RedViolations.Camera_ID = RedCameras.Camera_ID
                                WHERE RedViolations.Camera_ID = '{camera_id}'
                                GROUP BY Year
                                ORDER BY Year ASC;""")
            rows = dbCursor.fetchall()

        print("Yearly Violations for Camera", camera_id)
        for row in rows:
            print(f"{row[0]} : {row[1]:,}")
        
        print()
        plot_val = input("\nPlot? (y/n) ")
        print()
                             
        if plot_val == 'y':
            #Plot a simple graph with data retrieved 
            x = [row[0] for row in rows]
            y = [row[1] for row in rows]
            plt.plot(x, y)
            plt.xlabel('Year')
            plt.ylabel('Number of Violations')
            plt.title(f'Yearly Violations for Camera {camera_id}')
            plt.show()

##################################################################  
#Helper function for Option 7 (Given a camera ID, check if valid and print the monthly num of violations given a year)
def handle_option7(dbConn):
    camara_id = input("Enter a camera ID: ")

    #Find total Violations tied to Camera ID
    dbCursor = dbConn.cursor()
    dbCursor.execute(f"""SELECT COUNT(*)
                        FROM RedCameras
                        WHERE Camera_ID = '{camara_id}';""")
    totalRedViolations = dbCursor.fetchone()    

    dbCursor.execute(f"""SELECT COUNT(*)
                        FROM SpeedCameras
                        WHERE Camera_ID = '{camara_id}';""")
    totalSpeedViolations = dbCursor.fetchone()
    #Check if Camera_ID is valid
    if totalRedViolations[0] == 0 and totalSpeedViolations[0] == 0:
        print("No cameras matching that ID were found in the database.\n")
        return
    
    year = input("Enter a year: ")
    #Camera_ID is tied to a Red camera
    if totalRedViolations[0] != 0:
        dbCursor.execute(f"""SELECT strftime('%m/%Y', RedViolations.Violation_Date) AS Month_Year, SUM(RedViolations.Num_Violations) AS Total_Violations
                        FROM RedViolations 
                        JOIN RedCameras ON RedViolations.Camera_ID = RedCameras.Camera_ID
                        WHERE RedCameras.Camera_ID = '{camara_id}' AND strftime('%Y', RedViolations.Violation_Date) = '{year}'
                        GROUP BY Month_Year
                        ORDER BY Month_Year ASC;""")
        rows = dbCursor.fetchall()
        print("Monthly Violations for Camera", camara_id, "in", year)
        for row in rows:
            print(f"{row[0]} : {row[1]:,}")

    #Camera_ID is tied to a Speed camera
    else:
        dbCursor.execute(f"""SELECT strftime('%m/%Y', SpeedViolations.Violation_Date) AS Month_Year, SUM(SpeedViolations.Num_Violations) AS Total_Violations
                            FROM SpeedViolations 
                            JOIN SpeedCameras ON SpeedViolations.Camera_ID = SpeedCameras.Camera_ID
                            WHERE SpeedCameras.Camera_ID = '{camara_id}' AND strftime('%Y', SpeedViolations.Violation_Date) = '{year}'
                            GROUP BY Month_Year
                            ORDER BY Month_Year ASC;""")
        rows = dbCursor.fetchall()
        print("Monthly Violations for Camera", camara_id, "in", year)
        for row in rows:
            print(f"{row[0]} : {row[1]:,}")

    plot_val = input("\nPlot? (y/n) ")
    if plot_val == 'y':
        x = [row[0][:2] for row in rows]
        y = [row[1] for row in rows]
        plt.plot(x, y)
        plt.xlabel('Month')
        plt.ylabel('Number of Violations')
        plt.title(f'Monthly Violations for Camera {camara_id} in {year}')
        plt.show()

##################################################################  
#Handle Option 8 (Given a year, print the first and last 5 day of violations)
def handle_option8(dbConn):
    year = input("Enter a year: ")
    #Get and print Red Violations first
    dbCursor = dbConn.cursor()
    dbCursor.execute(f"""SELECT strftime('%Y-%m-%d', RedViolations.Violation_Date) AS Date, SUM(RedViolations.Num_Violations) AS Total_Violations
                        FROM RedViolations
                        WHERE strftime('%Y', RedViolations.Violation_Date) = '{year}'
                        GROUP BY Date
                        ORDER BY Date ASC;""")
    RedSpeedrows = dbCursor.fetchall()
    print("Red Light Violations:")
    #Check if there are more tha 10 days of info in year to print
    if(len(RedSpeedrows) > 10):
        for row in RedSpeedrows[:5]: #Print first five days
            print(f"{row[0]} {row[1]}")

        for row in RedSpeedrows[-5:]: #Print last five days
            print(f"{row[0]} {row[1]}")
    #Print all days is total # is less than 10
    else:
        for row in RedSpeedrows:
            print(f"{row[0]} {row[1]}")

    print("Speed Violations:")
    dbCursor.execute(f"""SELECT strftime('%Y-%m-%d', SpeedViolations.Violation_Date) AS Date, SUM(SpeedViolations.Num_Violations) AS Total_Violations
                        FROM SpeedViolations
                        WHERE strftime('%Y', SpeedViolations.Violation_Date) = '{year}'
                        GROUP BY Date
                        ORDER BY Date ASC;""")
    SpeedViolrows = dbCursor.fetchall()
    #Check if there are more tha 10 days of info in year to print
    if(len(SpeedViolrows) > 10):
        for row in SpeedViolrows[:5]:
            print(f"{row[0]} {row[1]}")

        for row in SpeedViolrows[-5:]:
            print(f"{row[0]} {row[1]}")
    else:
        for row in SpeedViolrows:
            print(f"{row[0]} {row[1]}")

    plot_val = input("\nPlot? (y/n) ")
    #Check if user wants to plot values
    if plot_val == 'y':

        rl_dates = [datetime.strptime(row[0], '%Y-%m-%d') for row in RedSpeedrows] #Convert sql data to datetime object in Python
        rl_violations = [row[1] for row in RedSpeedrows] #Column of red total violations 

        sp_dates = [datetime.strptime(row[0], '%Y-%m-%d') for row in SpeedViolrows]#Convert sql data to datetime object in Python
        Sp_violations = [row[1] for row in SpeedViolrows] #Column of speed total violations 

        start_date = datetime.strptime(f"{year}-01-01", "%Y-%m-%d") #Create start date from given year as date object
        end_date = datetime.strptime(f"{year}-12-31", "%Y-%m-%d") #Create end date from given year as date object

        #Generates all possible dates within the year
        #Non leap year 1-365 days
        #Leap Year 1-366 days
        all_dates = [start_date + timedelta(days=x) for x in range((end_date - start_date).days + 1)]

        #Create lists for violations for each day of the year and intialize to 0
        rl_day_violations = [0] * len(all_dates)
        sc_day_violations = [0] * len(all_dates)

        #Loop through all the dates in the dates list
        for i, date in enumerate(all_dates):
            # Red light violations
            if date in rl_dates: #The current date has red light violations recorded
                rl_day_violations[i] = rl_violations[rl_dates.index(date)]
            
            # Speed camera violations
            if date in sp_dates: #The current date has speed violations recorded
                sc_day_violations[i] = Sp_violations[sp_dates.index(date)]

        #Plotting
        fig, ax = plt.subplots(figsize=(12, 6))

        #Plot the violations data
        ax.plot(range(len(all_dates)), rl_day_violations, color='red', label='Red Light Violations')
        ax.plot(range(len(all_dates)), sc_day_violations, color='orange', label='Speed Violations')
        ax.set_title(f'Violations Each Day of {year}')
        ax.set_xlabel('Day of the Year')
        ax.set_ylabel('Number of Violations')
        ax.set_xticks(range(0, len(all_dates), 50))
        ax.set_xticklabels([str(i) for i in range(0, 366, 50)], rotation=45) 
        ax.legend()
        plt.tight_layout()
        plt.show()
    
##################################################################  
#handle Option 9 (Give a street name and get the cameras on the street)
def handle_option_9(dbConn):
    street_name = input("Enter a street name: ")

    #Check if the streetname is valid
    dbCursor = dbConn.cursor()
    dbCursor.execute(f"""SELECT RedCameras.Camera_ID, RedCameras.Address, RedCameras.Latitude, RedCameras.Longitude
                        FROM RedCameras
                        WHERE RedCameras.Address LIKE '%{street_name}%'
                        ORDER BY RedCameras.Camera_ID ASC;""")
    Redrows = dbCursor.fetchall()

    dbCursor.execute(f"""SELECT SpeedCameras.Camera_ID, SpeedCameras.Address, SpeedCameras.Latitude, SpeedCameras.Longitude
                        FROM SpeedCameras
                        WHERE SpeedCameras.Address LIKE '%{street_name}%'
                        ORDER BY SpeedCameras.Camera_ID ASC;""")
    Speedrows = dbCursor.fetchall()

    #Street name is not valid
    if len(Redrows) == 0 and len(Speedrows) == 0:
        print("There are no cameras located on that street.")
        return
    
    else:
        print("\nList of Cameras Located on Street: ", street_name)
        print("  Red Light Cameras:")
        for row in Redrows:
            print(f"     {row[0]} : {row[1]} ({row[2]}, {row[3]})")
      
        print("   Speed Cameras:")
        for row in Speedrows:
            print(f"     {row[0]} : {row[1]} ({row[2]}, {row[3]})")

    plot_val = input("\nPlot? (y/n) ")
    #Plot values
    if plot_val == 'y':
        #Grab the Longutude and Latitude of the Cameras and keep in list to help plot (x,y)
        x_red = [row[3] for row in Redrows]  #Longitude Red Cams
        y_red = [row[2] for row in Redrows]  # Latitude Red Cams

        x_speed = [row[3] for row in Speedrows]  # Longitude Speed Cams
        y_speed = [row[2] for row in Speedrows]  # Latitude Speed Cams

        # Load the map image
        image = plt.imread("chicago.png")
        xydims = [-87.9277, -87.5569, 41.7012, 42.0868]  #Area covered by the map
        plt.imshow(image, extent=xydims)
        plt.title("Traffic Cameras on Street")

        #Plot red light cameras as red dots and connect in a red line
        plt.scatter(x_red, y_red, color='red', label='Red Light Cameras')
        plt.plot(x_red, y_red, color='red', alpha=0.6)

        #Plot speed cameras as orange dots and connect in a orange line
        plt.scatter(x_speed, y_speed, color='orange', label='Speed Cameras')
        plt.plot(x_speed, y_speed, color='orange', alpha=0.6)

        #Mark each point on map with the camera ID on map
        for i, txt in enumerate([row[0] for row in Redrows]):
            plt.annotate(txt, (x_red[i], y_red[i]), fontsize=8)
        for i, txt in enumerate([row[0] for row in Speedrows]):
            plt.annotate(txt, (x_speed[i], y_speed[i]), fontsize=8)
        plt.show()
        

#    
# main
#
dbConn = sqlite3.connect('chicago-traffic-cameras.db')

print("Project 1: Chicago Traffic Camera Analysis")
print("CS 341, Spring 2025")
print()
print("This application allows you to analyze various")
print("aspects of the Chicago traffic camera database.")
print()
print_stats(dbConn)
print()

print("Select a menu option: ")
print("  1. Find an intersection by name")
print("  2. Find all cameras at an intersection")
print("  3. Percentage of violations for a specific date")
print("  4. Number of cameras at each intersection")
print("  5. Number of violations at each intersection, given a year")
print("  6. Number of violations by year, given a camera ID")
print("  7. Number of violations by month, given a camera ID and year")
print("  8. Compare the number of red light and speed violations, given a year")
print("  9. Find cameras located on a street")
print("or x to exit the program.")

#print("Your choice --> ")
#option = input()
option = input("Your choice --> ")

while(option != 'x'):
    if option == '1':
        print()
        intersection = input("Enter the name of the intersection to find (wildcards _ and % allowed): ")
        find_intersection(dbConn, intersection)
    elif option == '2':
        print()
        intersection = input("Enter the name of the intersection (no wildcards allowed): ")
        print()
        find_RedCameras(dbConn, intersection)
        print()
        find_SpeedCameras(dbConn, intersection)
        print()
    elif option == '3':
        print() #Create whitespace between function and menu
        date = input("Enter the date that you would like to look at (format should be YYYY-MM-DD): ")
        violations_at_date(dbConn, date)
        print()
    elif option == '4':
        print()
        num_cameras_at_intersections(dbConn)
        print()
    elif option == '5':
        print()
        year = input("Enter the year that you would like to analyze: ")
        print()
        num_violations_at_intersections_date(dbConn, year)
        print()
    elif option == '6':
        print()
        num_violations_by_CAMid(dbConn)
    elif option == '7':
        print()
        handle_option7(dbConn)
        print()
    elif option == '8':
        print()
        handle_option8(dbConn)
        print()
    elif option == '9':
        print()
        handle_option_9(dbConn)
        print()
    #Error Handling
    else:
        print("Error, unknown command, try again...")

    print("Select a menu option: ")
    print("  1. Find an intersection by name")
    print("  2. Find all cameras at an intersection")
    print("  3. Percentage of violations for a specific date")
    print("  4. Number of cameras at each intersection")
    print("  5. Number of violations at each intersection, given a year")
    print("  6. Number of violations by year, given a camera ID")
    print("  7. Number of violations by month, given a camera ID and year")
    print("  8. Compare the number of red light and speed violations, given a year")
    print("  9. Find cameras located on a street")
    print("or x to exit the program.")
    option = input("Your choice --> ")


print("Exiting program.")
#
# done
#
