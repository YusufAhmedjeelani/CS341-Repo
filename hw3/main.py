#
# This program looks at intersections and cameras from the 
# Chicago Traffic Camera database. It is a simplified version 
# of Project 01.
#
# Original author: Ellen Kidane
#
import sqlite3
import objecttier

##################################################################  
# 
# find_intersections
#
def find_intersections(dbConn):
    print()
    name = input("Enter the name of the intersection to find (wildcards _ and % allowed): ")

    intersections = objecttier.get_intersections(dbConn, name)

    if intersections is None:  # error
        print("INTERNAL ERROR (get_stations)")
    elif len(intersections) == 0:
        print("No intersections matching that name were found.")
    else:
        for i in intersections:
            print(i.Intersection_ID, ":", 
                  i.Intersection_Name,
                  "[Number of Red Light Cameras:", 
                  f"{i.Num_Red_Cameras:,}", 
                  ", Number of Speed Cameras:", 
                  f"{i.Num_Speed_Cameras:,}]")

##################################################################  
# 
# find_cameras
#
def find_cameras(dbConn):
    print()
    intersectionName = input("Enter the name of the intersection (no wildcards allowed): ")

    cameras = objecttier.get_cameras(dbConn, intersectionName)

    if cameras is None:  # error
        print("INTERNAL ERROR (get_cameras)")
    elif len(cameras) == 0:
        print("No cameras were found at that intersection.")
    else:
        for c in cameras:
           print(c.Camera_ID, f"({c.Type})", ":", c.Address)
           print("  Location:", f"{c.Latitude, c.Longitude}")
           print("  Number of Violations Recorded:", f"{c.Num_Violations:,}",)

##################################################################  
#
# main
#
print("Homework 3: (Simplified) Chicago Traffic Camera Analysis")
print("CS 341, Spring 2025")
print()

dbConn = sqlite3.connect('chicago-traffic-cameras.db')

print("Select a menu option: ")
print("  1. Find an intersection by name")
print("  2. Find all cameras at an intersection")
print("or x to exit the program.")

cmd = input("Your choice --> ")

while cmd != "x":
    if cmd == "1":
        find_intersections(dbConn)
    elif cmd == "2":
        find_cameras(dbConn)
    else:
        print("Error, unknown command, try again...")

    print()
    print("Select a menu option: ")
    print("  1. Find an intersection by name")
    print("  2. Find all cameras at an intersection")
    print("or x to exit the program.")
    cmd = input("Your choice --> ")

dbConn.close()
print("Exiting program.")
#
# done
#
