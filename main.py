from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address
from dotenv import load_dotenv
import os
import re

load_dotenv()

app = FastAPI()
limiter = Limiter(key_func=get_remote_address)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

PLATE_REGEX = re.compile(r'^[A-Z]{2}[0-9]{1,2}[A-Z]{1,3}[0-9]{4}$')

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/vehicle/{plate}")
def get_vehicle(plate: str):
    plate = plate.upper().replace(" ", "")
    if not PLATE_REGEX.match(plate):
        raise HTTPException(status_code=400, detail="Invalid plate format")
    try:
        from rtoindia import get_vehicle_info
        data = get_vehicle_info(plate)
        return data
    except Exception as e:
        raise HTTPException(status_code=503, detail=str(e))
