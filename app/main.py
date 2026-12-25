import json
from pathlib import Path as FilePath
from fastapi import FastAPI, HTTPException, Path

app = FastAPI()

@app.get("/")
def greet():
    return {"message": "Welcome to RouteIQ!"}

@app.get("/health")
def get_health():
    return {"status": "healthy"}


def load_data():
    file_path = FilePath(__file__).resolve().parent.parent / "data/stations.json"
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)
    
data = load_data()

@app.get("/stations")
def get_stations():
    return data

@app.get("/stations/{station_id}")
def get_station(station_id: str = Path(..., description="Id of station", example="NDLS")):
    station_id = station_id.upper()
    
    if station_id not in data:
        raise HTTPException(
            status_code=404,
            detail=f"Station ID: '{station_id}' not found!",
        )
        
    return data[station_id]