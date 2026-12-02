import requests 

url = "https://jsonplaceholder.typicode.com/users"

headers = {
    "Accept": "application/json"
}


params = {
    "id": 2,
    "name": "Polina"
}

response = requests.get(url, headers=headers, params=params)
assert response.status_code == 200
response_data = response.json()[0]
print(response_data)
required_fields = {"id", "name", "email"}
for field in required_fields:
    assert field in response_data

assert response_data["id"] == 2

print("Всё гуд! танцуем!")
