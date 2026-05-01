"""FlowAPI — API Playground routes (test endpoints)."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.models.database import get_api
import random
import time

router = APIRouter()


class PlaygroundRequest(BaseModel):
    api_id: str
    parameters: dict = {}


@router.post("/test")
async def test_api(req: PlaygroundRequest):
    """Test an API endpoint in the playground."""
    api = get_api(req.api_id)
    if not api:
        raise HTTPException(status_code=404, detail="API not found")

    start = time.time()

    # Simulate response based on API type
    mock_responses = {
        "weather-v1": {
            "city": req.parameters.get("city", "London"),
            "temp_c": round(random.uniform(-10, 40), 1),
            "condition": random.choice(["Sunny", "Cloudy", "Rainy", "Snowy", "Partly Cloudy"]),
            "humidity": random.randint(20, 95),
            "wind_kph": round(random.uniform(0, 60), 1),
        },
        "translate-v1": {
            "translated_text": f"[Translated: {req.parameters.get('text', 'Hello world')}]",
            "source_lang": req.parameters.get("source", "en"),
            "target_lang": req.parameters.get("target", "vi"),
            "confidence": round(random.uniform(0.85, 0.99), 3),
        },
        "sentiment-v1": {
            "sentiment": random.choice(["positive", "negative", "neutral"]),
            "confidence": round(random.uniform(0.7, 0.99), 3),
            "scores": {
                "positive": round(random.uniform(0, 1), 3),
                "negative": round(random.uniform(0, 1), 3),
                "neutral": round(random.uniform(0, 1), 3),
            },
        },
        "qrcode-v1": {
            "image_url": f"https://api.qrserver.com/v1/create-qr-code/?data={req.parameters.get('text', 'hello')}&size=200x200",
            "format": "png",
            "size": "200x200",
        },
        "jokes-v1": {
            "joke": random.choice([
                "Why do programmers prefer dark mode? Because light attracts bugs.",
                "There are only 10 types of people: those who understand binary and those who don't.",
                "A SQL query walks into a bar, walks up to two tables, and asks: 'Can I join you?'",
                "Why do Java developers wear glasses? Because they don't C#.",
                "!false — It's funny because it's true.",
            ]),
            "category": "programming",
            "id": random.randint(1, 1000),
        },
    }

    latency = time.time() - start
    response_data = mock_responses.get(req.api_id, {"message": "Mock response"})

    return {
        "status": 200,
        "data": response_data,
        "meta": {
            "api_id": req.api_id,
            "api_name": api.name,
            "method": api.method,
            "latency_ms": round((latency + random.uniform(0.01, 0.1)) * 1000, 1),
            "rate_limit_remaining": api.rate_limit - random.randint(0, 10),
        },
    }
