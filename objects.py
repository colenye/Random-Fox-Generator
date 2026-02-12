import requests
import sys
url = "https://api.api-ninjas.com/v1/randomimage"

headers = {
    "X-Api-Key" : "rLy84dx0bTiVZPgZJD059dZwf2ybur8WtPq0soe0",
    "Accept" : "image/jpg"
}
response = requests.get(url, headers=headers)

try:
    response.raise_for_status()
except:
    print("error")
    print(response.status_code)
    sys.exit()

with open("./images/object.jpg", "wb") as file:
    file.write(response.content)