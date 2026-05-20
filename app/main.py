from fastapi import FastAPI
from app.api.endpoints import router as weather_router

app = FastAPI(title="Weather and Air Quality Backend")

app.include_router(weather_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
