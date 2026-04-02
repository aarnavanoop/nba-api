from fastapi import FastAPI, HTTPException
from schemas import PlayerResponse, PlayerListResponse
from typing import List


app = FastAPI()

players = {
    1: {"name": "LeBron James", "team": "Lakers", "position": "SF", "ppg": 27.1, "is_injured": False},
    2: {"name": "Stephen Curry", "team": "Warriors", "position": "PG", "ppg": 29.4, "is_injured": False},
    3: {"name": "Kevin Durant", "team": "Suns", "position": "SF", "ppg": 26.9, "is_injured": True},
    4: {"name": "Giannis Antetokounmpo", "team": "Bucks", "position": "PF", "ppg": 31.1, "is_injured": False},
    5: {"name": "Jayson Tatum", "team": "Celtics", "position": "SF", "ppg": 26.9, "is_injured": False},
    6: {"name": "Luka Doncic", "team": "Mavericks", "position": "PG", "ppg": 32.4, "is_injured": True},
    7: {"name": "Nikola Jokic", "team": "Nuggets", "position": "C", "ppg": 26.4, "is_injured": False},
    8: {"name": "Damian Lillard", "team": "Bucks", "position": "PG", "ppg": 24.3, "is_injured": False},
}


@app.get("/health/", tags=["Health"])
async def get_health():
    return{"status": "ok"}

@app.get("/players/stars", tags=["Players"], response_model=List[PlayerResponse])
async def get_stars(min_ppg: float = 25.0):
    list_of_players = list(players.values())
    list_of_players = [p for p in list_of_players if p.get("ppg") >= min_ppg]
    sorted_list = sorted(list_of_players, key=lambda d: d["ppg"], reverse=True)
    return sorted_list


@app.get("/players/{player_id}", tags=["Players"], response_model=PlayerResponse)
async def get_player_id(player_id: int):
    player = players.get(player_id)

    if player is None:
        raise HTTPException(status_code = 404, detail=f"Player with ID {player_id} was not found")
    return player

@app.get("/players", tags=["Players"], response_model=PlayerListResponse)
async def get_players(page: int = 1, size: int = 3, team: str | None = None, position: str | None = None ):

    list_of_players = list(players.values())
    if team is not None:
        list_of_players = [p for p in list_of_players if p.get("team") == team]
    if position is not None:
        list_of_players = [p for p in list_of_players if p.get("position") == position]

    total = len(list_of_players)

    start = (page - 1) * size
    end = start + size

    return {
        "results": list_of_players[start:end],
        "total": total,
        "page": page
    }




