import requests

endpoint = "http://127.0.0.1:8000/products/"


manufacturer_endpoint = "http://127.0.0.1:8000/products/manufacturer/"

manufacturer_data = {
    "name": input("Manufacturer Name:"),
    "license_number": input("License Number:")
}

response = requests.post(manufacturer_endpoint, json=manufacturer_data)
response = response.json()
print(response)

data = {
    'title': input("Name of Product:"),
    'price': float(input("Price of Product:")),
    'description': input("What can you say about your product:"),
    'manufacturer': int(response['id'])
}

response = requests.post(endpoint, json=data)


# response = requests.
print(response.json())