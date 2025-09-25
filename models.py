from pydantic import BaseModel

class UsageInput(BaseModel):
    user_id: str
    electricity: float
    water: float
    gas: float
    transport: str
