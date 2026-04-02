from pydantic import BaseModel, field_validator
from typing import List

class PlayerResponse(BaseModel):
    name: str
    team: str
    position: str
    ppg: float
    is_injured: bool

    @field_validator("ppg")
    @classmethod
    def check_ppg_positive(cls, v: float) -> float:
        if v < 0:
            raise ValueError("PPG must be positive")
        return v
    
class PlayerListResponse(BaseModel):
    results: List[PlayerResponse]
    total: int
    page: int

