from fastapi import FastAPI
from pydantic import BaseModel, Field

flights_db = [
    {"id": 1, "flight_number": "VN-213", "destination": "Da Nang", "available_seats": 45, "status": "scheduled", "created_at": "2026-07-01T06:00:00Z"},
    {"id": 2, "flight_number": "VJ-122", "destination": "Phu Quoc", "available_seats": 12, "status": "scheduled", "created_at": "2026-07-01T07:30:00Z"}
]

app = FastAPI()
class createFlight(BaseModel):
    id: int
    flight_number: str = Field(min_length=5,max_length=10)
    destination:  str = Field(min_length=1)
    available_seats : int = Field(gt=0)
    status: str
    created_at: str

@app.get("/flights")
def get_flight():
    return {
        "data": flights_db
    }

@app.post("/flights")
def create_flights(new: createFlight):
    for flight in flights_db:
        if flight["id"] == new.id:
            return {
                "message":"id bị trùng"
            }
    new = {
        "id": new.id,
        "flight_number": new.flight_number,
        "destination": new.destination,
        "available_seats": new.available_seats,
        "status": new.status,
        "created_at":new.created_at
    }
    flights_db.append(new)
    return {
        "message": "Thêm thành công",
        "data": new
    }

@app.delete("/flights/{id}")
def delete_flight(id: int):
    for f in flights_db:
        if f['id'] == id:
            flights_db.remove(f)
            return {
                "message": "Xoá thành công",
                "data": f
            }
    return {
        "message":"Chuyến bay không tồn tại",
        "data": None
    }    
    