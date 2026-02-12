import requests
import sys

url = "http://api.openweathermap.org/geo/1.0/direct?q=Burlington&limit=5&appid=c4d4a822a97fa320a179f54e125cfa7a"

response = requests.get(url)

try:
    response.raise_for_status()

    
except:
    print("error")
    print(response.status_code)
    sys.exit()

json = response.json()
lat, lon = json['lat'], json['lon']
print(lat, lon)