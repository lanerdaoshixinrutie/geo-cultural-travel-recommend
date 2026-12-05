import math

def distance(lat1,lon1,lat2,lon2):
  """
  lat means latitude//lon means longitude.
  sqrt is radical sign.
  def is function.
  """
  
    R=6371.0  #earth radius.
    lat1,lon1,lat2,lon2 = map(math.radians,[lat1,lon1,lat2,lon2])  #the Angle turns into anarc.
    a = math.sin((lat2-lat1)/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin((lon2-lon1)/2)**2  #function one.
    return R*2*math.atan2(math.sqrt(a),math.sqrt(1-a))  #function two.

print(distance(40.86,114.89,40.82,114.88)
      
