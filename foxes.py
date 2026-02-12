import requests
import sys

url = "https://randomfox.ca/floof"

response = requests.get(url)

try:
    response.raise_for_status()
except:
    print(response.status_code)

if response.headers["Content-Type"] == "application/json":
    json = response.json()
else:
    print("not json type")
    sys.exit()

imgResponse = requests.get(json["image"])

with open("images/fox.jpg", "wb") as file:
    file.write(imgResponse.content)