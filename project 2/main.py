# Yusuf Ahmedjeelani
# UIC CS341 Spring 2025 
# Professor Kidane
# Project 02 - Movie Database App
#
# main.py
#
import sqlite3
import objecttier

#################################################################
def command_1():
    # Call object tier functions with dbconn to get # of movies and reviews
    num_movies = objecttier.num_movies(dbConn)
    num_reviews = objecttier.num_reviews(dbConn)
    print("General Statistics:")
    print(" Number of Movies:", f"{num_movies:,}") # Print num movies
    print(" Number of Reviews:", f"{num_reviews:,}") #Print num reviews
    
def command_2():
    # Get Movie name
    pattern = input("Enter the name of the movie to find (wildcards _ and % allowed): ")
    #Grabs list of Movie objects
    movies = objecttier.get_movies(dbConn, pattern)
    print()
    #Check if there are Movies in list
    if len(movies) <= 0:
        print("Number of Movies Found: 0")
    #Less than 100 movies found 
    elif (0 < len(movies) <= 100):
        print("Number of Movies Found:", len(movies))
        print()
        for movie in movies:
            #Print data members from Movie object
            print(f"{movie.Movie_ID} : {movie.Title} ({movie.Release_Year})")
    #More than 100 movies found
    else:
        print("Number of Movies Found:", len(movies))
        print()
        print("There are too many movies to display (more than 100). Please narrow your search and try again.")

def command_3():
    Movie_ID = input("Enter a movie ID: ")
    #Get movie_detail object returned
    movie_details = objecttier.get_movie_details(dbConn, Movie_ID)
    #No movie found
    if movie_details is None:
        print()
        print("No movie matching that ID was found in the database.")
    #Movie found
    else:
        print()
        print(f"{movie_details.Movie_ID} : {movie_details.Title}") #Print ID and Title
        print(f"  Release date: {movie_details.Release_Date}") # Print Release Date
        print(f"  Runtime: {movie_details.Runtime} (minutes)") # Print runtime in minutes
        print(f"  Original language: {movie_details.Original_Language}") # Print Orignal Language
        print(f"  Budget: ${movie_details.Budget:,} (USD)") # Print budget in USD
        print(f"  Revenue: ${movie_details.Revenue:,} (USD)") # Print revenue in USD
        print(f"  Number of reviews: {movie_details.Num_Reviews}") # Print num of reviews
        print(f"  Average rating: {movie_details.Avg_Rating:.2f} (0-10)") #Print average rating to 2 decimals
        #Check if there multiple items in genre list
        if(len(movie_details.Genres) > 0):
            print(f"  Genres: {', '.join(movie_details.Genres)}, ") #Concatenate all list items with , 
        # No items in genre list
        else:
            print("   Genres: ")
        #Check if there multiple items in Production Companies list
        if(len(movie_details.Production_Companies) > 0):
            print(f"  Production companies: {', '.join(movie_details.Production_Companies)}, ") #Concatenate all list items with , 
          # No items in list
        else:
            print("  Production companies: ")
        print(f"  Tagline: {movie_details.Tagline}") #Print tagline
    
def command_4():
    #Convert str input to int
    n_val = int(input("Enter a value for N: "))
    #Make sure input is positive
    if n_val <= 0:
        print("Please enter a positive value for N.")
        return
    #Convert str input to int
    min_reviews = int(input("Enter a value for the minimum number of reviews: "))
    #Make sure input is positive
    if min_reviews <= 0:
        print("Please enter a positive value for the minimum number of reviews.")
        return
    #Grab list of movie rating objects
    top_movies = objecttier.get_top_N_movies(dbConn, n_val, min_reviews)
    #List is empty
    if not top_movies:  
        print()
        print("No movies were found that fit the criteria.")
        return
    #List is not empty
    print()
    for movie in top_movies:
        #Print all the datamembers in each movie rating object
        print(f"{movie.Movie_ID} : {movie.Title} ({movie.Release_Year}), "
              f"Average rating = {movie.Avg_Rating:.2f} ({movie.Num_Reviews} reviews)")

def command_5():
    #Convert str input to int
    new_rating = int(input("Enter a value for the new rating (0-10): "))
    #Make sure the rating is between 0 and 10 inclusive
    if new_rating < 0 or new_rating > 10:
        print("Invalid rating. Please enter a value between 0 and 10 (inclusive).")
        return

    movie_id = int(input("Enter a movie ID: "))  

    #Returns 1 or 0 if the review is successfully added or not
    added_status = objecttier.add_review(dbConn, movie_id, new_rating)

    #Review was added
    if added_status == 1:
        print()
        print("Rating was successfully inserted into the database.")
    #Review was not added
    else:
        print()
        print("No movie matching that ID was found in the database.")


        
def command_6():
    tagline = input("Enter a tagline: ")
    #Convert str input to int
    movie_id = int(input("Enter a movie ID: "))  

    #Returns 1 or 0 if the tagline is successfully set or not
    added_status = objecttier.set_tagline(dbConn, movie_id, tagline)

    # Tagline was set
    if added_status == 1:
        print()
        print("Tagline was successfully set in the database.")
    # Tagline was not set
    else:
        print()
        print("No movie matching that ID was found in the database.")


##################################################################  
#
# main
#
print("Project 2: Movie Database App (N-Tier)")
print("CS 341, Spring 2025")
print()
print("This application allows you to analyze various")
print("aspects of the MovieLens database.")
print()
dbName = input("Enter the name of the database you would like to use: ")
dbConn = sqlite3.connect(dbName)


print()
print("Successfully connected to the database!")

print()
print("Select a menu option: ")
print("  1. Print general statistics about the database")
print("  2. Find movies matching a pattern for the name")
print("  3. Find details of a movie by movie ID")
print("  4. Top N movies by average rating, with a minimum number of reviews")
print("  5. Add a new review for a movie")
print("  6. Set the tagline of a movie")
print("or x to exit the program.")
# Grab command
cmd = input("Your choice --> ")
print()
# Accept inputs until x is put in
while(cmd != 'x'):
    if(cmd == '1'):
        command_1() # Handle command 1
    elif(cmd == '2'):
       command_2() # Handle command 2
    elif(cmd == '3'):
       command_3() # Handle command 3
    elif(cmd == '4'):
        command_4() # Handle command 4
    elif(cmd == '5'):
        command_5() # Handle command 5
    elif(cmd == '6'):
        command_6() # Handle command 6
    # Invalid Command
    else:
        print('Error, unknown command, try again')
    
    print()
    print("Select a menu option: ")
    print("  1. Print general statistics about the database")
    print("  2. Find movies matching a pattern for the name")
    print("  3. Find details of a movie by movie ID")
    print("  4. Top N movies by average rating, with a minimum number of reviews")
    print("  5. Add a new review for a movie")
    print("  6. Set the tagline of a movie")
    print("or x to exit the program.")
    cmd = input("Your choice --> ")
    print()


print("Exiting program.")