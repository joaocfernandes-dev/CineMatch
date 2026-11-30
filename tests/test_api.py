
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "API funcionando"


def test_create_user():
    response = client.post(
        "/users",
        json={"name": "Usuario Teste"}
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Usuario Teste"
    assert "userId" in response.json()


def test_create_movie():
    response = client.post(
        "/movies",
        json={
            "title": "Filme de Teste (2026)",
            "genres": "Action|Adventure"
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Filme de Teste (2026)"
    assert "movieId" in response.json()


def test_get_recommendations():
    response = client.get("/recommendations/1?limit=5")

    assert response.status_code == 200
    assert len(response.json()) == 5
    assert "title" in response.json()[0]


def test_similar_movies():
    response = client.get("/movies/1/similar?limit=5")

    assert response.status_code == 200
    assert len(response.json()) == 5
    assert "similarity" in response.json()[0]


def test_update_preferences():
    response = client.put(
        "/users/1/preferences",
        json={
            "ratings": [
                {
                    "movieId": 1,
                    "rating": 5.0
                }
            ]
        }
    )

    assert response.status_code == 200
    assert response.json()["ratings_added"] == 1
