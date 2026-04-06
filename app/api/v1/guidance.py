from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import asyncio
import random
from app.core.rules import evaluate_technique_rules

router = APIRouter()

@router.get("/tissue-info")
async def get_tissue_info():
    """PHASE 0: Returns dummy tissue data [cite: 132]"""
    return {
        "LabelID": "TISSUE-2026",
        "Thickness": 2.5,
        "Recommended_First_Cut": 1.45,  # Based on 2.5mm band [cite: 201]
        "Blade_Target": 0.7            # Based on formula [cite: 203]
    }

@router.websocket("/ws")
async def guidance_websocket(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            # Simulate PLC Polling (Target latency <500ms) [cite: 158]
            dummy_data = {
                "feed_speed": random.uniform(1.0, 2.0),
                "split_middle": True,
                "current_depth": 0.85
            }
            
            result = evaluate_technique_rules(
                feed_speed=dummy_data["feed_speed"],
                split_middle=dummy_data["split_middle"],
                current_depth=dummy_data["current_depth"],
                min_thickness=2.5
            )
            
            await websocket.send_json({"type": "LIVE_METRICS", "payload": result})
            await asyncio.sleep(2) # Poll every 2 seconds [cite: 50]
    except WebSocketDisconnect:
        pass