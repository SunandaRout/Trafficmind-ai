"""Optional Ultralytics YOLO detector adapter."""
from pathlib import Path
class VehicleDetector:
    def __init__(self, model_path="yolov8n.pt", confidence=0.35):
        try:
            from ultralytics import YOLO
        except ImportError as exc:
            raise RuntimeError("Install optional packages: pip install -r requirements-ai.txt") from exc
        self.model = YOLO(model_path)
        self.confidence = confidence
    def detect(self, frame):
        return self.model.predict(frame, conf=self.confidence, verbose=False)
