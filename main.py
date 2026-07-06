from fastapi import FastAPI
from database import engine
from models import Base

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Conference API running"}

@app.post("/speakers")
def create_speaker(speaker: create_speaker):
    return {"message": "Speaker created successfully", "speaker": speaker}

@app.post("/talks")
def create_talk(talk: create_talk):
    return {"message": "Talk created successfully", "talk": talk}


