from datetime import datetime, timezone
import asyncio
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from backend.services.demo_data import build_demo_state
from decision.engine import choose_next_phase, green_seconds
from decision.safety import validate_single_green

app = FastAPI(title="TRAFFICMIND AI API", version="0.1.0",
              description="Academic prototype API — demo only.")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173","http://127.0.0.1:5173"],
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
state = build_demo_state()
mode = "AI"
manual_road = None
operator_reason = None

class OverrideRequest(BaseModel):
    road: str = Field(pattern="^(NORTH|SOUTH|EAST|WEST|ALL_RED)$")
    reason: str = Field(min_length=4, max_length=240)

class ModeRequest(BaseModel):
    mode: str = Field(pattern="^(AI|FIXED)$")

def get_decision():
    if manual_road == "ALL_RED":
        return {"road": None, "green_seconds": 0, "reason": "Manual all-red demo override"}
    if manual_road:
        return {"road": manual_road, "green_seconds": 15, "reason": f"Manual override: {operator_reason}"}
    if mode == "FIXED":
        return {"road": "NORTH", "green_seconds": 30, "reason": "Fixed-time demonstration cycle"}
    road = choose_next_phase(state["roads"])
    return {"road": road, "green_seconds": green_seconds(state["roads"][road]["pcu"]),
            "reason": "Highest explainable priority / fairness rule"}

@app.get("/health")
def health():
    return {"status":"ok","service":"trafficmind-ai","timestamp":datetime.now(timezone.utc).isoformat()}

@app.get("/api/state")
def get_state():
    d = get_decision()
    return {"project":"TRAFFICMIND AI","mode":mode,"active_road":d["road"],
            "green_seconds":d["green_seconds"],"decision_reason":d["reason"],
            "roads":state["roads"],"alerts":state["alerts"],
            "updated_at":datetime.now(timezone.utc).isoformat(),
            "prototype_notice":"Academic demo only — not approved for public-road control."}

@app.get("/api/metrics")
def metrics():
    return {"roads":state["roads"]}

@app.get("/api/decision")
def decision():
    return get_decision()

@app.post("/api/override")
def override(req: OverrideRequest):
    global manual_road, operator_reason
    if req.road != "ALL_RED":
        candidate = {r:("GREEN" if r == req.road else "RED") for r in ("NORTH","SOUTH","EAST","WEST")}
        validate_single_green(candidate)
    manual_road, operator_reason = req.road, req.reason
    return {"status":"accepted_demo_only","road":manual_road,"reason":operator_reason,
            "note":"Simulated only; no physical signal is controlled."}

@app.post("/api/mode")
def set_mode(req: ModeRequest):
    global mode, manual_road, operator_reason
    mode, manual_road, operator_reason = req.mode, None, None
    return {"mode":mode,"status":"updated"}

@app.websocket("/ws/live")
async def live_updates(ws: WebSocket):
    await ws.accept()
    try:
        while True:
            await ws.send_json(get_state())
            await asyncio.sleep(2)
    except WebSocketDisconnect:
        pass
