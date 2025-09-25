from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import SessionLocal, Usage
from models import UsageInput
from utils import get_ai_advice
import pandas as pd

app = FastAPI()

# Allow frontend to communicate
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add usage
@app.post("/add_usage")
def add_usage(data: UsageInput):
    session: Session = SessionLocal()
    usage = Usage(
        user_id=data.user_id,
        electricity=data.electricity,
        water=data.water,
        gas=data.gas,
        transport=data.transport
    )
    session.add(usage)
    session.commit()
    session.close()
    return {"status": "success"}

# Get AI advice
@app.post("/get_advice")
def get_advice(data: UsageInput):
    advice = get_ai_advice(data.electricity, data.water, data.gas, data.transport)
    return {"advice": advice}

# Get all user stats for charts
@app.get("/get_stats/{user_id}")
def get_stats(user_id: str):
    session: Session = SessionLocal()
    usages = session.query(Usage).filter(Usage.user_id==user_id).all()
    stats = [
        {
            "date": u.date.strftime("%Y-%m-%d"),
            "electricity": u.electricity,
            "water": u.water,
            "gas": u.gas,
            "transport": u.transport
        } for u in usages
    ]
    session.close()
    return stats

# Optional: Upload CSV bills
@app.post("/upload_bills")
def upload_bills(file: UploadFile = File(...)):
    df = pd.read_csv(file.file)
    session: Session = SessionLocal()
    for _, row in df.iterrows():
        usage = Usage(
            user_id=row.get("user_id", "demo"),
            electricity=row.get("electricity", 0),
            water=row.get("water", 0),
            gas=row.get("gas", 0),
            transport=row.get("transport", "")
        )
        session.add(usage)
    session.commit()
    session.close()
    return {"status": "success"}