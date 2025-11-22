import requests
import json
import jsonpath

url = "https://reqres.in/api/users"
response = requests.get(url)
json_response = response.json()
print(json_response)