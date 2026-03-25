from fastapi.testclient import TestClient


from main import app


client = TestClient(app)


def test_read_sheep():
    response = client.get("/sheep/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Spice",
        "breed": "Gotland",
        "sex": "ewe"
    }


def test_add_sheep():
    sheep_data = {
        "id": 24,
        "name": "Lessie",
        "breed": "Lincoln Longwool",
        "sex": "ram"
    }

    response = client.post("/sheep/", json=sheep_data)
    assert response.status_code == 201

    data = response.json()
    assert data == sheep_data

    get_response = client.get("/sheep/24")
    assert get_response.status_code == 200
    assert get_response.json() == sheep_data