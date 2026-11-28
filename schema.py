from pydantic import BaseModel
from typing import Literal

class Ticket(BaseModel):
    equipment: str
    urgency: Literal["low", "medium", "high"]
    hospital: str | None
    next_action: str
