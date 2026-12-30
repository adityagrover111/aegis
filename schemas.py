from pydantic import BaseModel,Field
from typing import Literal

class IncidentCreate(BaseModel):
    service:str=Field(min_length=1,max_length=100)
    severity:Literal["low","medium","high","critical"]
    message:str=Field(min_length=1,max_length=2000)

class IncidentResponse(IncidentCreate):
    id:int