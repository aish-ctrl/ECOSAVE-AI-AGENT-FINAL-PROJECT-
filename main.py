from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

# Create FastAPI app
app = FastAPI()

# Allow frontend to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # For security you can replace "*" with ["http://127.0.0.1:5500"]
    allow_methods=["*"],
    allow_headers=["*"],
)

# Model for usage input
class Usage(BaseModel):
    user_id: str
    electricity: float
    water: float
    gas: float
    transport: str

# Add usage data (currently just returns success)
@app.post("/add_usage")
async def add_usage(usage: Usage):
    # TODO: Save usage to a database (SQLite, PostgreSQL, etc.)
    return {"status": "success", "data": usage.dict()}

# Get AI advice (currently mock logic)
@app.post("/get_advice")
async def get_advice(usage: Usage):
    # TODO: Replace with real AI/ML model
    advice = f"Try reducing {usage.electricity * 0.1:.2f} kWh electricity tomorrow."
    return {"advice": advice}
