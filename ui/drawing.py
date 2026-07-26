import cv2
import time

from ui.colors import *
from utils.config import *


class UIDrawer:

    def __init__(self):

        self.previous_time = time.time()

        self.fps = 0

    # ----------------------------------------

    def update_fps(self):

        current_time = time.time()

        difference = current_time - self.previous_time

        if difference > 0:

            self.fps = 1 / difference

        self.previous_time = current_time

    # ----------------------------------------

    def draw_title(self, frame):

        cv2.rectangle(

            frame,

            (0, 0),

            (frame.shape[1], 60),

            DARK_GRAY,

            -1

        )

        cv2.putText(

            frame,

            "TrafficVision AI",

            (25, 38),

            cv2.FONT_HERSHEY_SIMPLEX,

            1,

            CYAN,

            2

        )

        cv2.putText(

            frame,

            "YOLO11 + ByteTrack",

            (320, 38),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.7,

            WHITE,

            2

        )

    # ----------------------------------------

    def draw_fps(self, frame):

        self.update_fps()

        text = f"FPS : {self.fps:.1f}"

        (width, height), _ = cv2.getTextSize(

            text,

            cv2.FONT_HERSHEY_SIMPLEX,

            0.7,

            2

        )

        x = frame.shape[1] - width - 30

        y = 38

        cv2.putText(

            frame,

            text,

            (x, y),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.7,

            GREEN,

            2

        )
        
            # ----------------------------------------

    def draw_dashboard(self, frame, totals):

        x = 20
        y = 80

        width = 250
        height = 190

        overlay = frame.copy()

        cv2.rectangle(

            overlay,

            (x, y),

            (x + width, y + height),

            DARK_GRAY,

            -1

        )

        cv2.addWeighted(

            overlay,

            0.55,

            frame,

            0.45,

            0,

            frame

        )

        cv2.rectangle(

            frame,

            (x, y),

            (x + width, y + height),

            CYAN,

            2

        )

        cv2.putText(

            frame,

            "Vehicle Statistics",

            (35, 110),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.75,

            WHITE,

            2

        )

        stats = [

            ("Cars", totals["Car"], CAR_COLOR),

            ("Bikes", totals["Bike"], BIKE_COLOR),

            ("Buses", totals["Bus"], BUS_COLOR),

            ("Trucks", totals["Truck"], TRUCK_COLOR)

        ]

        yy = 145

        total = 0

        for name, value, color in stats:

            total += value

            cv2.circle(

                frame,

                (40, yy - 5),

                6,

                color,

                -1

            )

            cv2.putText(

                frame,

                f"{name}: {value}",

                (55, yy),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.65,

                WHITE,

                2

            )

            yy += 30

        cv2.line(

            frame,

            (35, yy),

            (245, yy),

            GRAY,

            1

        )

        yy += 28

        cv2.putText(

            frame,

            f"Total: {total}",

            (35, yy),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.7,

            GREEN,

            2

        )

    # ----------------------------------------

    def draw_status(self, frame):

        text = "SYSTEM ONLINE"

        (w, h), _ = cv2.getTextSize(

            text,

            cv2.FONT_HERSHEY_SIMPLEX,

            0.7,

            2

        )

        x = frame.shape[1] - w - 30

        y = frame.shape[0] - 25

        cv2.circle(

            frame,

            (x - 18, y - 8),

            6,

            GREEN,

            -1

        )

        cv2.putText(

            frame,

            text,

            (x, y),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.7,

            WHITE,

            2

        )

    # ----------------------------------------

    def draw_active_vehicles(self, frame, detections):

        text = f"Active Vehicles : {len(detections)}"

        cv2.putText(

            frame,

            text,

            (20, frame.shape[0] - 25),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.7,

            YELLOW,

            2

        )
        
            # ----------------------------------------

    def draw_detections(self, frame, detections):

        for detection in detections:

            x1, y1, x2, y2 = detection["box"]

            label = detection["label"]

            track_id = detection["id"]

            confidence = detection["confidence"]

            color = get_vehicle_color(label)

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

                BLACK,

                FONT_THICKNESS

            )

    # ----------------------------------------

    def draw(self, frame, detections, totals):

        self.draw_title(frame)

        self.draw_fps(frame)

        self.draw_dashboard(frame, totals)

        self.draw_active_vehicles(frame, detections)

        self.draw_status(frame)

        self.draw_detections(frame, detections)

        return frame