# Yusuf Ahmedjeelani
# UIC CS341 Spring 2025 
# Professor Kidane
# Project 02 - Movie Database App
# objecttier.py
#
# Builds Movie-related objects from data retrieved through the data tier.
#
# Original author: Ellen Kidane and Prof. Joe Hummel
#
import datatier

##################################################################
#
# Movie class:
#
# Constructor(...)
# Properties:
#   Movie_ID: int
#   Title: string
#   Release_Year: string
#
class Movie:
   #Constructor for the class
   def __init__(self, Movie_ID: int, Title: str, Release_Year: str):
      self._Movie_ID = Movie_ID
      self._Title = Title
      self._Release_Year = Release_Year
   #READ ONLY Property Members
   @property
   def Movie_ID(self):
      return self._Movie_ID

   @property
   def Title(self):
      return self._Title

   @property
   def Release_Year(self):
      return self._Release_Year

##################################################################
#
# MovieRating class:
#
# Constructor(...)
# Properties:
#   Movie_ID: int
#   Title: string
#   Release_Year: string
#   Num_Reviews: int
#   Avg_Rating: float
#
class MovieRating:
   #Constructor for the class
   def __init__(self, Movie_ID: int, Title: str, Release_Year: str, Num_Reviews: int, Avg_Rating: float):
      self._Movie_ID = Movie_ID
      self._Title = Title
      self._Release_Year = Release_Year
      self._Num_Reviews = Num_Reviews
      self._Avg_Rating = Avg_Rating
   #READ ONLY Property Members
   @property
   def Movie_ID(self):
      return self._Movie_ID

   @property
   def Title(self):
      return self._Title

   @property
   def Release_Year(self):
      return self._Release_Year

   @property
   def Num_Reviews(self):
      return self._Num_Reviews

   @property
   def Avg_Rating(self):
      return self._Avg_Rating


##################################################################
#
# MovieDetails class:
#
# Constructor(...)
# Properties:
#   Movie_ID: int
#   Title: string
#   Release_Date: string
#   Runtime: int (minutes)
#   Original_Language: string
#   Budget: int (USD)
#   Revenue: int (USD)
#   Num_Reviews: int
#   Avg_Rating: float
#   Tagline: string
#   Genres: list
#   Production_Companies: list
#
class MovieDetails:
   #Constructor for the class
   def __init__(self, Movie_ID: int, Title: str, Release_Year: str, Num_Reviews: int, Avg_Rating: float, Release_Date: str, Runtime: int, Original_Language: str, Budget: int, Revenue: int, Tagline: str, Genres: list, Production_Companies: list):
      self._Movie_ID = Movie_ID
      self._Title = Title
      self._Release_Year = Release_Year
      self._Num_Reviews = Num_Reviews
      self._Avg_Rating = Avg_Rating
      self._Release_Date = Release_Date
      self._Runtime = Runtime
      self._Original_Language = Original_Language
      self._Budget = Budget
      self._Revenue = Revenue
      self._Tagline = Tagline
      self._Genres = Genres
      self._Production_Companies = Production_Companies
   #READ ONLY Property Members
   @property
   def Movie_ID(self):
      return self._Movie_ID

   @property
   def Title(self):
      return self._Title

   @property
   def Release_Year(self):
      return self._Release_Year

   @property
   def Num_Reviews(self):
      return self._Num_Reviews

   @property
   def Avg_Rating(self):
      return self._Avg_Rating

   @property
   def Release_Date(self):
      return self._Release_Date

   @property
   def Runtime(self):
      return self._Runtime

   @property
   def Original_Language(self):
      return self._Original_Language

   @property
   def Budget(self):
      return self._Budget

   @property
   def Revenue(self):
      return self._Revenue

   @property
   def Tagline(self):
      return self._Tagline

   @property
   def Genres(self):
      return self._Genres

   @property
   def Production_Companies(self):
      return self._Production_Companies

##################################################################
# 
# num_movies:
#
# Returns: the number of movies in the database, or
#          -1 if an error occurs
# 
def num_movies(dbConn):
   sql = "SELECT COUNT(*) FROM Movies;"
   #Grab single row from datatier function
   row = datatier.select_one_row(dbConn, sql)
   #Check if there is a value to return
   if row:
      return row[0] #Return # movies
   
   else:
      return -1 

##################################################################
# 
# num_reviews:
#
# Returns: the number of reviews in the database, or
#          -1 if an error occurs
#
def num_reviews(dbConn):
   sql = "SELECT COUNT(*) FROM Ratings;"  
   #Grab single row from datatier function
   row = datatier.select_one_row(dbConn, sql)
   #Check if there is a value to return
   if row:
      return row[0] #Return # reviews
   
   else:
      return -1

##################################################################
#
# get_movies:
#
# Finds and returns all movies whose name are "like"
# the pattern. Patterns are based on SQL, which allow
# the _ and % wildcards. Pass "%" to get all movies.
#
# Returns: list of movies in ascending order by ID, or
#          an empty list, which means that the query did 
#          not retrieve any data
#          (or an internal error occurred, in which case 
#          an error message is already output).
#
def get_movies(dbConn, pattern):
   #SQL Querry to grab Movie_ID, Title and Year in ASC order
   sql = """SELECT Movie_ID, Title, strftime('%Y', Release_Date) AS Release_Year
            FROM Movies
            WHERE Title LIKE ?
            ORDER BY Movie_ID ASC; """
   #Execute querry with datatier function
   rows = datatier.select_n_rows(dbConn, sql, [pattern])
   #No data retrieved
   if rows is None:
        return []
   #Data retrieved
   else:
      movies = [] 
      for row in rows:
         movies.append(Movie(row[0], row[1], row[2])) #Add each movie to the list
      return movies #Return list

##################################################################
#
# get_movie_details:
#
# Finds and returns details about the given movie.
# The movie ID is passed as a parameter (originally from the user)
# and the function returns a MovieDetails object.
# If no movie was found matching that ID, the function returns
# None.
#
# Returns: a MovieDetails object if the search was successful, or
#          None if the search did not find a matching movie
#          (or an internal error occurred, in which case 
#          an error message is already output).
#
def get_movie_details(dbConn, movie_id):
   #SQL Querry to get Movie_ID, Title, Year, Release Date, Runtime, Original Language, Budget and Revenue from Movies Table
   sql_movie = """SELECT Movies.Movie_ID, Movies.Title, strftime('%Y', Movies.Release_Date) AS Release_Year,
                    strftime('%Y-%m-%d', Movies.Release_Date) AS Release_Date, Movies.Runtime, Movies.Original_Language, 
                    Movies.Budget, Movies.Revenue
                  FROM Movies 
                  WHERE Movies.Movie_ID = ?;"""
   
   #SQL Querry to get # of Ratings, and average of Ratings from Ratings Table
   sql_reviews = """SELECT COUNT(Rating), AVG(Rating) FROM Ratings WHERE Movie_ID = ?;"""
    
   #SQL Querry to get Tagline from Tagline Table
   sql_tagline = """SELECT Tagline FROM Movie_Taglines WHERE Movie_ID = ?;"""

   #SQL Querry to get Genres from Genres Table
   sql_genres = """SELECT Genres.Genre_Name FROM Genres 
                  JOIN Movie_Genres ON Genres.Genre_ID = Movie_Genres.Genre_ID
                  WHERE Movie_Genres.Movie_ID = ?
                  ORDER BY Genres.Genre_Name ASC;"""
   #SQL Querry to get Production Companies from Companies Table
   sql_companies = """SELECT Companies.Company_Name FROM Companies 
                     JOIN Movie_Production_Companies ON Companies.Company_ID = Movie_Production_Companies.Company_ID
                     WHERE Movie_Production_Companies.Movie_ID = ?
                     ORDER BY Companies.Company_Name ASC;"""
   
   #Check if the movie exitsts
   movie_row = datatier.select_one_row(dbConn, sql_movie, [movie_id])

   # Movie does not exist
   if not movie_row:
      return None
   
   #Movie exists
   else:
      #Get data from review querry
      review_data = datatier.select_one_row(dbConn, sql_reviews, [movie_id])
      
      # Set the number of reviews if there are reviews 
      num_reviews = review_data[0] if review_data and len(review_data) > 0 else 0
      # Round the average review # to 2 decimal places if the average review exists
      avg_rating = round(review_data[1], 2) if review_data and len(review_data) > 1 and review_data[1] is not None else 0.0

      #Get data from tagline querry
      tagline_row = datatier.select_one_row(dbConn, sql_tagline, [movie_id])
      #Set the tagline if there is a tagline retrieved
      tagline = tagline_row[0] if tagline_row and len(tagline_row) > 0 else ""

      #Get Data from the genre querry
      genres_rows = datatier.select_n_rows(dbConn, sql_genres, [movie_id])
      #If there is data, append all the data to a list otherwise empty list
      genres = [row[0] for row in genres_rows] if genres_rows else []

      #Get data from Company querry
      companies_rows = datatier.select_n_rows(dbConn, sql_companies, [movie_id])
      #If there is data, append all the data to a list otherwise empty list
      production_companies = [row[0] for row in companies_rows] if companies_rows else []

      #Create Movie details constructor and set all the datamembers to the data we retrieved
      movie_details = MovieDetails(
         movie_row[0], #ID
         movie_row[1], #Title
         movie_row[2], #Release Year
         num_reviews,  # Num Reviews
         avg_rating,   # Avg Rating
         movie_row[3], # Release Date
         movie_row[4], # Runtime
         movie_row[5], # Language
         movie_row[6], # Budget
         movie_row[7], # Revenue
         tagline,      # Tagline
         genres,       # List of Genres
         production_companies # List of Production Companies
      )
      #Return object
      return movie_details

##################################################################
#
# get_top_N_movies:
#
# Finds and returns the top N movies based on their average 
# rating, where each movie has at least the specified number of
# reviews.
# Example: get_top_N_movies(10, 100) will return the top 10 movies
#          with at least 100 reviews.
#
# Returns: a list of 0 or more MovieRating objects
#          note that if the list is empty, it may be because the 
#          minimum number of reviews was too high
#          (or an internal error occurred, in which case 
#          an error message is already output).
#
def get_top_N_movies(dbConn, N, min_num_reviews):
   #SQL Querry to get Movie_ID, Title, Year, # Reviews, Avg Rating with the # Reviews being a minimum var amount
   sql_top_movies = """SELECT Movies.Movie_ID, Movies.Title, 
                              strftime('%Y', Movies.Release_Date) AS Release_Year,
                              COUNT(Ratings.Rating) AS Num_Reviews, 
                              AVG(Ratings.Rating) AS Avg_Rating
                        FROM Movies
                        JOIN Ratings ON Movies.Movie_ID = Ratings.Movie_ID
                        GROUP BY Movies.Movie_ID
                        HAVING Num_Reviews >= ?
                        ORDER BY Avg_Rating DESC, Movies.Title ASC
                        LIMIT ?;"""

   #Retrieve data from datatier function
   rows = datatier.select_n_rows(dbConn, sql_top_movies, [min_num_reviews, N])

   # No data retrieved
   if rows is None:
      return []  # Return empty list
   
   #Append a data from each row into a list and round avg rating to 2 decimal places
   movie_ratings = [MovieRating(row[0], row[1], row[2], row[3], round(row[4], 2)) for row in rows]

   return movie_ratings #Return List

##################################################################
#
# add_review:
#
# Inserts the given review (a rating value between 0 and 10) into
# the database for the given movie.
# It is considered an error if the movie does not exist, and 
# the review is not inserted.
#
# Returns: 1 if the review was successfully added, or
#          0 if not (e.g. if the movie does not exist, or
#                    if an internal error occurred).
#
def add_review(dbConn, movie_id, rating):
   
   sql_check_movie = """SELECT Movie_ID FROM Movies WHERE Movie_ID = ?;"""

   #Retrieve data from datatier function
   movie_exists =  datatier.select_one_row(dbConn, sql_check_movie, [movie_id])
   #Check if Movie exists
   if not movie_exists:
      return 0 
   
   #Movie exists and add rating
   else:
      sql_insert = """INSERT INTO Ratings (Movie_ID, Rating) VALUES (?, ?);"""
      #Check the number of rows modified returned from Insert action
      added_status = datatier.perform_action(dbConn, sql_insert, [movie_id, rating])

      #If there are rows modified return 1, else 0
      return 1 if added_status else 0

##################################################################
#
# set_tagline:
#
# Sets the tagline, i.e. summary, for the given movie.
# If the movie already has a tagline, it will be replaced by
# this new value. Passing a tagline of "" effectively 
# deletes the existing tagline.
# It is considered an error if the movie does not exist, and 
# the tagline is not set.
#
# Returns: 1 if the tagline was successfully set, or
#          0 if not (e.g. if the movie does not exist, or
#                    if an internal error occurred).
#
def set_tagline(dbConn, movie_id, tagline):
   sql_check_movie = """SELECT Movie_ID FROM Movies WHERE Movie_ID = ?;"""

   #Retrieve data from datatier function
   movie_exists =  datatier.select_one_row(dbConn, sql_check_movie, [movie_id])

   #Movie does not exist
   if not movie_exists:
      return 0 
   
   #Movie Exists
   else: 
      sql_check_tagline = """SELECT 1 FROM Movie_Taglines WHERE Movie_ID = ?;"""
      #Check if tagline exists in Table
      tagline_exists = datatier.select_one_row(dbConn, sql_check_tagline, [movie_id])

      #Tagline exists we update the current value
      if tagline_exists:
         sql_update_tagline = """UPDATE Movie_Taglines SET Tagline = ? WHERE Movie_ID = ?;"""
         added_status = datatier.perform_action(dbConn, sql_update_tagline, [tagline, movie_id])
      #Tagline does not exist and we insert new value
      else:
         sql_insert_tagline = """INSERT INTO Movie_Taglines (Movie_ID, Tagline) VALUES (?, ?);"""
         added_status = datatier.perform_action(dbConn, sql_insert_tagline, [movie_id, tagline])

      #Check the added_status to see if it is # rows modified, return 1 else 0
      return 1 if added_status else 0



