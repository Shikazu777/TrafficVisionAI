from ultralytics import YOLO
import cv2

from utils.config import *


class VehicleDetector:

    def __init__(self):

        print("=" * 50)
        print("Loading YOLO11 Vehicle Detector...")
        print("=" * 50)

        self.model = YOLO(MODEL_PATH)

        print("YOLO11 Loaded Successfully.")
        print("=" * 50)

    # ----------------------------------------

    def detect(self, frame):

        results = self.model.track(

            frame,

            conf=CONFIDENCE,

            iou=IOU,

            persist=True,

            tracker=TRACKER,

            verbose=False

        )

        return results

    # ----------------------------------------

    def get_frame_size(self, frame):

        h, w = frame.shape[:2]

        return w, h
    
        # ----------------------------------------

    def get_detections(self, frame):

        results = self.detect(frame)

        detections = []

        if len(results) == 0:
            return detections

        result = results[0]

        if result.boxes is None:
            return detections

        for box in result.boxes:

            if box.id is None:
                continue

            class_id = int(box.cls[0])

            if class_id not in VEHICLE_CLASSES:
                continue

            confidence = float(box.conf[0])

            track_id = int(box.id[0])

            x1, y1, x2, y2 = map(
                int,
                box.xyxy[0]
            )

            center_x = (x1 + x2) // 2

            center_y = (y1 + y2) // 2

            detections.append({

                "id": track_id,

                "class_id": class_id,

                "label": CLASS_NAMES[class_id],

                "confidence": confidence,

                "box": (
                    x1,
                    y1,
                    x2,
                    y2
                ),

                "center": (
                    center_x,
                    center_y
                )

            })

        return detections
    
        # ----------------------------------------

    def draw_detections(self, frame, detections):

        for detection in detections:

            x1, y1, x2, y2 = detection["box"]

            label = detection["label"]

            track_id = detection["id"]

            confidence = detection["confidence"]

            color = (0, 255, 255)

            cv2.rectangle(

                frame,

                (x1, y1),

                (x2, y2),

                color,

                BOX_THICKNESS

            )

            cv2.circle(

                frame,

                detection["center"],

                4,

                color,

                -1

            )

            text = f"{label} #{track_id} {confidence:.2f}"

            (w, h), _ = cv2.getTextSize(

                text,

                cv2.FONT_HERSHEY_SIMPLEX,

                FONT_SCALE,

                FONT_THICKNESS

            )

            cv2.rectangle(

                frame,

                (x1, y1 - h - 12),

                (x1 + w + 12, y1),

                color,

                -1

            )

            cv2.putText(

                frame,

                text,

                (x1 + 6, y1 - 6),

                cv2.FONT_HERSHEY_SIMPLEX,

                FONT_SCALE,

                (0, 0, 0),

                FONT_THICKNESS

            )

    # ----------------------------------------

    def get_vehicle_count(self, detections):

        counts = {

            "Car": 0,

            "Bike": 0,

            "Bus": 0,

            "Truck": 0

        }

        for detection in detections:

            label = detection["label"]

            if label in counts:

                counts[label] += 1

        return counts

    # ----------------------------------------

    def is_vehicle(self, class_id):

        return class_id in VEHICLE_CLASSES

    # ----------------------------------------

    def get_class_name(self, class_id):

        return CLASS_NAMES.get(

            class_id,

            "Unknown"

        )