
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_post():
    response = requests.get(BASE_URL + "/posts/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_create_post():
    data = {
        "title": "My CI Test",
        "body": "Testing GitHub Actions",
        "userId": 1
    }

    response = requests.post(BASE_URL + "/posts", json=data)

    assert response.status_code == 201
    assert response.json()["title"] == "My CI Test"
