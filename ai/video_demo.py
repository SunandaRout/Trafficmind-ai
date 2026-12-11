"""Optional single-video preview. Press q to quit."""
import os, cv2
from ai.detection.detect import VehicleDetector
def main():
    source = os.getenv("VIDEO_SOURCE","data/raw_videos/sample.mp4")
    detector = VehicleDetector(os.getenv("YOLO_MODEL","yolov8n.pt"))
    cap = cv2.VideoCapture(source)
    if not cap.isOpened(): raise SystemExit(f"Could not open video source: {source}")
    try:
        while True:
            ok, frame = cap.read()
            if not ok: break
            result = detector.model.track(frame,persist=True,tracker="bytetrack.yaml",verbose=False)
            cv2.imshow("TRAFFICMIND AI local video demo — q to quit", result[0].plot() if result else frame)
            if cv2.waitKey(1) & 0xFF == ord("q"): break
    finally:
        cap.release()
        cv2.destroyAllWindows()
if __name__ == "__main__": main()
