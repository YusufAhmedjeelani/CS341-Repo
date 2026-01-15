#
# objecttier.py
# Builds Movie-related objects from data retrieved through 
# the data tier.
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
   def __init__(self, Movie_ID: int, Title: str, Release_Year: str):
      self._Movie_ID = Movie_ID
      self._Title = Title
      self._Release_Year = Release_Year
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
   def __init__(self, Movie_ID: int, Title: str, Release_Year: str, Num_Reviews: int, Avg_Rating: float):
      self._Movie_ID = Movie_ID
      self._Title = Title
      self._Release_Year = Release_Year
      self._Num_Reviews = Num_Reviews
      self._Avg_Rating = Avg_Rating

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
#
class MovieDetails:
   def __init__(self, Movie_ID: int, Title: str, Release_Year: str, Num_Reviews: int, Avg_Rating: float, Release_Date: str, Runtime: int, Original_Language: str, Budget: int, Revenue: int, Tagline: str):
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

##################################################################
# 
# num_movies:
#
# Returns: the number of movies in the database, or
#          -1 if an error occurs
# 
def num_movies(dbConn):

   dbCursor = dbConn.cursor()
   sql = "SELECT COUNT(*) FROM Movies;"

   row = datatier.select_one_row(dbConn, sql)

   if row:
      return row[0]
   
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
   dbCursor = dbConn.cursor()
   sql = "SELECT COUNT(*) FROM Ratings;"  
  
   row = datatier.select_one_row(dbConn, sql)

   if row:
      return row[0]
   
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
# Returns: list of movies in ascending order by name, or
#          an empty list, which means that the query did 
#          not retrieve any data
#          (or an internal error occurred, in which case 
#          an error message is already output).
#
def get_movies(dbConn, pattern):
   dbCursor = dbConn.cursor()
   sql = """SELECT Movie_ID, Title, strftime('%Y', Release_Date) AS Release_Year
            FROM Movies
            WHERE Title LIKE ?
            ORDER BY Movie_ID ASC; """
   
   rows = datatier.select_n_rows(dbConn, sql, [pattern])

   if rows is None:
        return []
   
   else:
      movies = []
      for row in rows:
         movies.append(Movie(row[0], row[1], row[2]))
      return movies
   


               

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
   dbCursor = dbConn.cursor()
   
   sql = '''SELECT Movies.Movie_ID, Movies.Title, strftime('%Y', Movies.Release_Date) AS Release_Year, 
                    COUNT(Ratings.Rating) AS Num_Reviews, AVG(Ratings.Rating) AS Avg_Rating,
                    Movies.Release_Date, Movies.Runtime, Movies.Original_Language, Movies.Budget, Movies.Revenue, Movie_Taglines.Tagline
             FROM Movies 
             LEFT JOIN Ratings ON Movies.Movie_ID = Ratings.Movie_ID
             LEFT JOIN Movie_Taglines ON Movies.Movie_ID = Movie_Taglines.Movie_ID
             WHERE Movies.Movie_ID = ?
             GROUP BY Movies.Movie_ID;'''
   
   row = datatier.select_one_row(dbConn, sql, [movie_id])
    
   if row is None:
      return None

   else:
      print("Movie_ID:", row[0])
      print("Title:", row[1])
      print("Release_Year:", row[2])
      print("Num_Reviews:", row[3])
      print("Avg_Rating:", row[4])
      print("Release_Date:", row[5])
      print("Runtime:", row[6])
      print("Original_Language:", row[7])
      print("Budget:", row[8])
      print("Revenue:", row[9])
      print("Tagline:", row[10])


         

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
   pass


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
   pass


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
   pass

import sqlite3

dbcon = sqlite3.connect('MovieLens-26M.db')
test = input()
get_movie_details(dbcon, test)