import uuid
from typing import List
from app.models.schemas import WeatherDataCreate, WeatherDataResponse

class WeatherRepository:
    def __init__(self):
        self._data: List[WeatherDataResponse] = []

    def save(self, data: WeatherDataCreate) -> WeatherDataResponse:
        new_record = WeatherDataResponse(id=str(uuid.uuid4()), **data.dict())
        self._data.append(new_record)
        return new_record

    def get_all(self) -> List[WeatherDataResponse]:
        return self._data

