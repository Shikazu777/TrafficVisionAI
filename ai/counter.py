import cv2

from utils.config import *


class VehicleCounter:

    def __init__(self):

        self.counted_ids = set()

        self.previous_positions = {}

        self.total = {

            "Car": 0,

            "Bike": 0,

            "Bus": 0,

            "Truck": 0

        }

        self.line_y = None

    # ----------------------------------------

    def initialize(self, frame):

        if self.line_y is not None:
            return

        height = frame.shape[0]

        self.line_y = int(

            height * LINE_POSITION

        )

    # ----------------------------------------

    def draw_line(self, frame):

        self.initialize(frame)

        width = frame.shape[1]

        cv2.line(

            frame,

            (0, self.line_y),

            (width, self.line_y),

            LINE_COLOR,

            LINE_THICKNESS

        )

        cv2.putText(

            frame,

            "COUNTING LINE",

            (20, self.line_y - 15),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.7,

            LINE_COLOR,

            2

        )
        
            # ----------------------------------------

    def update(self, detections):

        events = []

        for detection in detections:

            track_id = detection["id"]

            label = detection["label"]

            center_x, center_y = detection["center"]

            if track_id not in self.previous_positions:

                self.previous_positions[track_id] = center_y

                continue

            previous_y = self.previous_positions[track_id]

            self.previous_positions[track_id] = center_y

            crossed = (

                previous_y < self.line_y and

                center_y >= self.line_y

            )

            if crossed and track_id not in self.counted_ids:

                self.counted_ids.add(track_id)

                self.total[label] += 1

                events.append({

                    "id": track_id,

                    "label": label,

                    "center": (

                        center_x,

                        center_y

                    )

                })

        return events

    # ----------------------------------------

    def get_totals(self):

        return self.total.copy()
    
        # ----------------------------------------

    def reset(self):

        self.counted_ids.clear()

        self.previous_positions.clear()

        self.total = {

            "Car": 0,

            "Bike": 0,

            "Bus": 0,

            "Truck": 0

        }

    # ----------------------------------------

    def total_vehicles(self):

        return sum(

            self.total.values()

        )

    # ----------------------------------------

    def export(self):

        return {

            "Cars": self.total["Car"],

            "Bikes": self.total["Bike"],

            "Buses": self.total["Bus"],

            "Trucks": self.total["Truck"],

            "Total": self.total_vehicles()

        }

    # ----------------------------------------

    def draw_stats(self, frame):

        x = 20
        y = 20

        panel_width = 230
        panel_height = 180

        overlay = frame.copy()

        cv2.rectangle(

            overlay,

            (x, y),

            (x + panel_width, y + panel_height),

            (25, 25, 25),

            -1

        )

        cv2.addWeighted(

            overlay,

            0.45,

            frame,

            0.55,

            0,

            frame

        )

        cv2.rectangle(

            frame,

            (x, y),

            (x + panel_width, y + panel_height),

            (0, 255, 255),

            2

        )

        cv2.putText(

            frame,

            "Vehicle Counter",

            (35, 50),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.7,

            (255, 255, 255),

            2

        )

        stats = [

            ("Cars", self.total["Car"]),

            ("Bikes", self.total["Bike"]),

            ("Buses", self.total["Bus"]),

            ("Trucks", self.total["Truck"]),

            ("Total", self.total_vehicles())

        ]

        yy = 85

        for name, value in stats:

            cv2.putText(

                frame,

                f"{name}: {value}",

                (35, yy),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.65,

                (255, 255, 255),

                2

            )

            yy += 28