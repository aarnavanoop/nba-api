from fastapi.testclient import TestClient
from main import app
import json

client = TestClient(app)

def test_health():
    response = client.get("/health/")
    assert response.status_code == 200

def test_get_player_by_valid_id():
    response = client.get("/players/1")
    assert response.status_code == 200

def test_get_player_by_invalid_id():
    response = client.get("/players/99")
    assert response.status_code == 404

def test_get_players():
    response = client.get("/players")
    assert response.status_code == 200
    data = response.json()
    assert len(data["results"]) == 3

def test_get_stars_default():
    response = client.get("/players/stars")
    assert response.status_code == 200

    data = response.json()
    for player in data:
        assert player['ppg'] >= 25.0

def test_get_stars_threshold():
    response = client.get("/players/stars?min_ppg=30")
    assert response.status_code == 200

    data = response.json()
    for player in data:
        assert player["ppg"] >= 30



