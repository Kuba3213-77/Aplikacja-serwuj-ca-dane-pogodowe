from datetime import datetime
from pydantic import BaseModel, field_validator

class WeatherDataCreate(BaseModel):
    timestamp: datetime
    temperature_celsius: float
    pressure_hpa: float
    pm10_concentration: float
    pm2_5_concentration: float

    @field_validator("temperature_celsius")
    def validate_temperature(cls, v):
        if not (-80 <= v <= 60): raise ValueError("Invalid temp")
        return v

    @field_validator("pressure_hpa")
    def validate_pressure(cls, v):
        if not (800 <= v <= 1100): raise ValueError("Invalid pressure")
        return v
        
    @field_validator("pm10_concentration", "pm2_5_concentration")
    def validate_pollution(cls, v):
        if v < 0: raise ValueError("Invalid pollution")
        return v

class WeatherDataResponse(WeatherDataCreate):
    id: str

