"""Tracking wrapper using Ultralytics integrated ByteTrack."""
class VehicleTracker:
    def __init__(self, model, tracker_config="bytetrack.yaml"):
        self.model, self.tracker_config = model, tracker_config
    def track(self, frame):
        return self.model.track(frame, persist=True, tracker=self.tracker_config, verbose=False)
