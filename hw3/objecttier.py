#
# objecttier
# Builds objects from data retrieved through the data tier.
#
# Original author:
#   Ellen Kidane
#
import datatier      # Do NOT import other modules!!!

########################################################
#
# Intersection:
#
# Constructor(...)
# Properties:
#   Intersection_ID: int
#   Intersection_Name: string
#   Num_Red_Cameras: int
#   Num_Speed_Cameras: int
#
class Intersection:
   def __init__(self, Intersection_id, Intersection_name, Num_red_cameras, Num_speed_cameras):
      self.Intersection_id = Intersection_id
      self.Intersection_name = Intersection_name
      self.Num_red_cameras = Num_red_cameras
      self.Num_speed_cameras = Num_speed_cameras

   @property
   def Intersection_ID(self):
      return self.Intersection_id

   @property
   def Intersection_Name(self):
      return self.Intersection_name

   @property
   def Num_Red_Cameras(self):
      return self.Num_red_cameras

   @property
   def Num_Speed_Cameras(self):
      return self.Num_speed_cameras


########################################################
#
# Camera:
#
# Constructor(...)
# Properties:
#   Camera_ID: int
#   Type: string
#   Address: string
#   Latitude: float
#   Longitude: float
#   Num_Violations: int
#
class Camera:
   def __init__(self, Camera_ID, Type, Address, Latitude, Longitude, Num_Violations):
      self._Camera_ID = Camera_ID
      self._Type = Type
      self._Address = Address
      self._Latitude = Latitude
      self._Longitude = Longitude
      self._Num_Violations = Num_Violations
      
   @property
   def Camera_ID(self):
      return self._Camera_ID
   
   @property
   def Type(self):
      return self._Type  

   @property
   def Address(self):
      return self._Address

   @property
   def Latitude(self):
      return self._Latitude

   @property
   def Longitude(self):
      return self._Longitude

   @property
   def Num_Violations(self):
      return self._Num_Violations
####################################################################
#
# get_intersections:
#
# gets and returns all intersections whose name are "like"
# the pattern. Patterns are based on SQL, which allow
# the _ and % wildcards. Pass "%" to get all intersections.
#
# Returns: list of intersections in ascending order by name;
#          returns None if an error occurs.
#
def get_intersections(dbConn, pattern):

   sql = """SELECT Intersections.Intersection_ID, Intersections.Intersection, 
            COUNT(DISTINCT RedCameras.Camera_ID) AS Red_Cameras, 
            COUNT(DISTINCT SpeedCameras.Camera_ID) AS Speed_Cameras
            FROM Intersections 
            LEFT JOIN RedCameras ON Intersections.Intersection_ID = RedCameras.Intersection_ID
            LEFT JOIN SpeedCameras ON Intersections.Intersection_ID = SpeedCameras.Intersection_ID
            WHERE Intersections.Intersection LIKE ?
            GROUP BY Intersections.Intersection
            ORDER BY Intersections.Intersection ASC;"""
    
   rows = datatier.select_n_rows(dbConn, sql, [pattern])
   if rows is None:
      return None
    
   return list(Intersection(row[0], row[1], row[2], row[3]) for row in rows)

      
   



####################################################################
#
# get_cameras:
#
# gets and returns all cameras at a given intersection; the 
# given intersection name must match exactly (no wildcards).
# If there is no match, an empty list is returned.
#
# Returns: a list of cameras in ascending order by ID,
#          first red cameras and then speed cameras;
#          returns None if an error occurs.
#
def get_cameras(dbConn, name):
   sql = """SELECT RedCameras.Camera_ID, 'Red' AS Type, RedCameras.Address, RedCameras.Latitude, RedCameras.Longitude,
            SUM(RedViolations.Num_Violations) AS Num_Violations
            FROM RedCameras 
            JOIN Intersections ON RedCameras.Intersection_ID = Intersections.Intersection_ID
            LEFT JOIN RedViolations ON RedCameras.Camera_ID = RedViolations.Camera_ID
            WHERE Intersections.Intersection = ?
            GROUP BY RedCameras.Camera_ID, RedCameras.Address, RedCameras.Latitude, RedCameras.Longitude
            UNION
           SELECT SpeedCameras.Camera_ID, 'Speed' AS Type, SpeedCameras.Address, SpeedCameras.Latitude, SpeedCameras.Longitude,
           SUM(SpeedViolations.Num_Violations) AS Num_Violations
           FROM SpeedCameras 
           JOIN Intersections ON SpeedCameras.Intersection_ID = Intersections.Intersection_ID
           LEFT JOIN SpeedViolations ON SpeedCameras.Camera_ID = SpeedViolations.Camera_ID
           WHERE Intersections.Intersection = ?
           GROUP BY SpeedCameras.Camera_ID, SpeedCameras.Address, SpeedCameras.Latitude, SpeedCameras.Longitude"""

   rows = datatier.select_n_rows(dbConn, sql, [name, name])

   if rows is None:
      return None

   cameras = []  
   for row in rows:
      cameras.append(Camera(row[0], row[1], row[2], row[3], row[4], row[5]))  

   return cameras