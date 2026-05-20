from typing import Optional
from datetime import datetime
from app.repositories.repository import WeatherRepository
from app.models.schemas import WeatherDataCreate, WeatherDataResponse

class WeatherService:
    def __init__(self, repository: WeatherRepository):
        self._repository = repository

    def add_reading(self, data: WeatherDataCreate) -> WeatherDataResponse:
        return self._repository.save(data)

    def get_closest_reading(self, target_time: datetime) -> Optional[WeatherDataResponse]:
        data = self._repository.get_all()
        return min(data, key=lambda r: abs(r.timestamp - target_time)) if data else None

