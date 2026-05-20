import os, argparse, asyncio, httpx

LAT, LON = 52.2297, 21.0122
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000/weather/")

async def fetch_data(lat: float, lon: float) -> dict:
    async with httpx.AsyncClient() as client:
        air, weather = await asyncio.gather(
            client.get(f"https://air-quality-api.open-meteo.com/v1/air-quality?latitude={lat}&longitude={lon}&hourly=pm10,pm2_5"),
            client.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m,surface_pressure")
        )
    air.raise_for_status()
    weather.raise_for_status()
    return {"air": air.json(), "weather": weather.json()}

def extract_data(data: dict) -> dict:
    w, a = data["weather"]["hourly"], data["air"]["hourly"]
    return {
        "timestamp": w["time"][0] + "Z", 
        "temperature_celsius": w["temperature_2m"][0] or 0.0,
        "pressure_hpa": w["surface_pressure"][0] or 1013.25,
        "pm10_concentration": a["pm10"][0] or 0.0,
        "pm2_5_concentration": a["pm2_5"][0] or 0.0,
    }

async def main():
    p = argparse.ArgumentParser()
    p.add_argument("--lat", type=float, default=os.getenv("STATION_LAT", LAT))
    p.add_argument("--lon", type=float, default=os.getenv("STATION_LON", LON))
    args = p.parse_args()
    
    try:
        data = await fetch_data(args.lat, args.lon)
        async with httpx.AsyncClient() as c:
            await c.post(BACKEND_URL, json=extract_data(data))
    except Exception as e:
        print(e)

if __name__ == "__main__":
    asyncio.run(main())

