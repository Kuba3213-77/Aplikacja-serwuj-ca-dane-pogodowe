from fastapi import APIRouter, Depends, HTTPException, Query
from datetime import datetime
from app.models.schemas import WeatherDataCreate, WeatherDataResponse
from app.services.weather_service import WeatherService
from app.repositories.repository import WeatherRepository

router = APIRouter(prefix="/weather", tags=["weather"])
repository_instance = WeatherRepository()

def get_weather_service() -> WeatherService:
    return WeatherService(repository_instance)

class WeatherController:
    def __init__(self, service: WeatherService = Depends(get_weather_service)):
        self.service = service

    def add_reading(self, data: WeatherDataCreate) -> WeatherDataResponse:
        return self.service.add_reading(data)

    def get_closest_reading(self, target_time: datetime) -> WeatherDataResponse:
        result = self.service.get_closest_reading(target_time)
        if not result:
            raise HTTPException(status_code=404, detail="Not found")
        return result

@router.post("/", response_model=WeatherDataResponse)
def add_reading(data: WeatherDataCreate, controller: WeatherController = Depends()):
    return controller.add_reading(data)

@router.get("/closest", response_model=WeatherDataResponse)
def get_closest(target_time: datetime = Query(...), controller: WeatherController = Depends()):
    return controller.get_closest_reading(target_time)

