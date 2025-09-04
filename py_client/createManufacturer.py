import requests

endpoint = "http://127.0.0.1:8000/products/manufacturer/"

data = {
    "name": "Gloria",
    "license_number": "123abc"
}

response = requests.post(endpoint, json=data)

print(response.json())
# print(response.json())