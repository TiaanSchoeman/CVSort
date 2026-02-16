from pydantic import BaseModel
from typing import List, Optional


class Candidate(BaseModel):
    id: Optional[int] = None
    name: Optional[str] = None
    email: Optional[str] = None
    skills: List[str] = []
    years_experience: Optional[int] = None
    score: float = 0.0