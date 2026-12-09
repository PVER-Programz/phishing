import requests

response = requests.post(
    "http://localhost:5432/login",
    json={
        "userid": "test123",
        "password": "asdf"
    }
)

print(response.json())