# TRAFFICMIND AI — Academic Prototype

AI-assisted four-way traffic monitoring and simulated adaptive signal control.

> **Safety:** Academic prototype only. Not certified or approved for public-road control. Do not connect it to real traffic lights or public-road infrastructure. Real deployment requires written authority approval, independent safety validation, certified controllers and legal/privacy review.

## Included
- FastAPI backend and REST/WebSocket API.
- Explainable adaptive decision engine using the proposal's PCU weights and priority/fairness rules.
- Synthetic demo data: runs without CCTV, GPU, YOLO weights or ESP32.
- Optional YOLO + OpenCV + ByteTrack video preview.
- React/Vite police command-centre dashboard.
- PostgreSQL schema, unit tests and ESP32 tabletop LED example.

## Requirements
Python 3.10+, Node.js 18+. PostgreSQL and ESP32 are optional. Demo mode is the default.

## Run on Windows (PowerShell)

### Backend
```powershell
cd trafficmind-ai
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn backend.main:app --reload
```
API: http://127.0.0.1:8000  
Swagger: http://127.0.0.1:8000/docs

### Dashboard (new terminal)
```powershell
cd trafficmind-ai\dashboard
npm install
npm run dev
```
Open http://localhost:5173.

### Tests
From project root: `pytest -q`

## Step-by-step development
1. Start backend and dashboard; inspect four roads and sample metrics.
2. Read `decision/priority.py`, `decision/engine.py`, and `decision/safety.py`.
3. Install optional AI packages: `pip install -r requirements-ai.txt`.
4. Place a recorded clip in `data/raw_videos/`, set `VIDEO_SOURCE` and `YOLO_MODEL` in `.env`, then run `python -m ai.video_demo`.
5. Calibrate camera regions in `config/zones.yaml`. Sample coordinates are placeholders.
6. Fine-tune YOLO with locally labelled Indian traffic data. COCO does not provide a dedicated auto-rickshaw class; ambulance recognition also needs validation/custom data.
7. Create PostgreSQL database and execute `database/schema.sql`. The demo works without DB persistence.
8. Build and test the ESP32 tabletop LED model only; read `iot/README.md`.
9. Evaluate using `docs/TEST_PLAN.md` and report measured results honestly.

## Proposal algorithm
- `PCU = sum(class count × PCU weight)`
- `Priority = PCU + 0.25 × average waiting seconds`
- `Green = clamp(5 + 2 × PCU, 15, 45)` seconds
- If a road waited over 120 seconds, the longest-waiting road wins.
- Only one approach can be green; yellow and all-red clearance are represented.

PCU/timing values are teaching parameters from the supplied proposal, not official engineering values.

## API
GET `/health`, `/api/state`, `/api/metrics`, `/api/decision`; POST `/api/override`, `/api/mode`; WebSocket `/ws/live`.

Example override: `{"road":"NORTH","reason":"Student demonstration"}`.

## Limitations
Demo values are synthetic. The optional video adapter is a starting point, not a calibrated multi-camera system. Queue metres need homography/camera calibration. Backend authentication, persistent DB writes, production monitoring and certified signal-control hardware are not implemented. Never expose the demo API publicly.
