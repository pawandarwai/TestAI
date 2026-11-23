"""
TestAI - AI-powered Electronic Tongue and Food Safety Analyzer
FastAPI Application Entry Point
"""

import asyncio
import json
from typing import Dict, Any

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .schemas import (
    SensorReading,
    PredictRequest,
    PredictResponse,
    AnalyzeFoodRequest,
    AnalyzeFoodResponse,
)
from .ml_service import ml_service
from .simulator import VirtualSensorSimulator, BASE_LIQUIDS
from .food_service import food_service
from .food_scoring import DISCLAIMER

app = FastAPI(
    title="TestAI API",
    description="AI-powered Electronic Tongue and Food Safety Analyzer Backend",
    version="0.2.0",
)

# CORS middleware to allow Vite frontend and external integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "*",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "project": "TestAI",
        "tagline": "AI-powered Electronic Tongue & Food Safety Analyzer",
        "status": "running",
        "endpoints": [
            "GET /health",
            "POST /api/liquid/predict",
            "GET /api/metrics",
            "WebSocket /ws/simulator",
        ],
    }


@app.get("/health")
def health():
    """Health check endpoint to verify backend service status."""
    return {
        "status": "ok",
        "message": "Backend OK",
        "hardware_connected": False,
        "mode": "SIMULATED",
    }


@app.post("/api/liquid/predict", response_model=PredictResponse)
def predict_liquid(reading: PredictRequest):
    """
    Predict chemical liquid category from multi-sensor reading.
    Returns:
    - label: Top predicted chemical identity
    - confidence: Prediction probability (0.0 to 1.0)
    - top3: Ranked top-3 predictions with probabilities
    - shap_contributions: Feature-level SHAP attributions for predicted class
    - adulteration_estimate_if_milk: Water dilution estimation if liquid is milk
    - source: Data provenance tag (SIMULATED or HARDWARE)
    """
    try:
        response = ml_service.predict(reading)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference error: {str(e)}")


@app.get("/api/metrics")
def get_metrics():
    """
    Return dynamically evaluated test and cross-device metrics from ml/reports/metrics.json.
    Ensures zero hardcoded metrics in UI.
    """
    try:
        return ml_service.get_metrics_json()
    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="metrics.json not found. Please run 'python ml/train.py' first.",
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error reading metrics: {str(e)}")


@app.get("/api/simulator/liquids")
def get_available_liquids():
    """List of selectable simulated liquids for UI controls."""
    return {
        "available_liquids": list(BASE_LIQUIDS.keys()),
        "source": "simulated",
    }


# =============================================================
# Food Safety & Nutritional Scoring Endpoints
# =============================================================

@app.get("/api/food/search")
def search_food_products(q: str = "", limit: int = 50):
    """
    Search packaged Indian foods by name, brand, or ingredients.
    Returns list of matching foods with rule-based Nutri-Score (0-100),
    verdict ('Safe to eat', 'Eat in moderation', 'Avoid / limit'),
    reasons list, and medical disclaimer.
    """
    return food_service.search_foods(query=q, limit=limit)


@app.post("/api/food/analyze", response_model=AnalyzeFoodResponse)
def analyze_custom_food(product: AnalyzeFoodRequest):
    """
    Analyze a custom food product's nutrition and ingredients on-the-fly.
    Outputs:
    - score: 0 to 100
    - nutri_grade: A, B, C, D, E
    - verdict: 'Safe to eat', 'Eat in moderation', 'Avoid / limit'
    - reasons: list of transparent explanations
    - flagged_additives: list of detected high/moderate risk E-numbers
    - disclaimer: 'General guidance, not medical advice.'
    """
    return food_service.analyze_food(product)


@app.websocket("/ws/simulator")
async def websocket_simulator(websocket: WebSocket):
    """
    WebSocket endpoint streaming virtual electronic tongue sensor readings.
    Streams a new reading every 1.0 second.
    Client can send messages: {"liquid": "orange_juice"} to change the liquid under test.
    Every emitted message is stamped with "source": "simulated".
    """
    await websocket.accept()
    sim = VirtualSensorSimulator()

    async def client_listener():
        """Listen for liquid change commands from the client."""
        try:
            while True:
                msg_text = await websocket.receive_text()
                try:
                    payload = json.loads(msg_text)
                    if "liquid" in payload and payload["liquid"] in BASE_LIQUIDS:
                        sim.set_liquid(payload["liquid"])
                        print(f"Simulator switched liquid to: {payload['liquid']}")
                except json.JSONDecodeError:
                    pass
        except WebSocketDisconnect:
            pass
        except asyncio.CancelledError:
            pass

    listener_task = asyncio.create_task(client_listener())

    try:
        while True:
            # Generate next virtual reading with noise and slow drift
            reading = sim.generate_next_reading()
            await websocket.send_json(reading)
            await asyncio.sleep(1.0)
    except WebSocketDisconnect:
        print("WebSocket client disconnected.")
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        listener_task.cancel()
