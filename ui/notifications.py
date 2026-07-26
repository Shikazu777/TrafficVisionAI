import cv2
import time

from ui.colors import *


class NotificationManager:

    def __init__(self):

        self.notifications = []

        self.duration = 3

        self.spacing = 55

    # ----------------------------------------

    def add(self, label, track_id):

        self.notifications.append({

            "text": f"{label} Counted  #{track_id}",

            "color": get_vehicle_color(label),

            "time": time.time()

        })

    # ----------------------------------------

    def remove_expired(self):

        current = time.time()

        self.notifications = [

            notification

            for notification in self.notifications

            if current - notification["time"] < self.duration

        ]
        
            # ----------------------------------------

    def draw(self, frame):

        self.remove_expired()

        if not self.notifications:
            return

        frame_width = frame.shape[1]

        start_y = 80

        for index, notification in enumerate(self.notifications):

            text = notification["text"]

            color = notification["color"]

            (text_width, text_height), _ = cv2.getTextSize(

                text,

                cv2.FONT_HERSHEY_SIMPLEX,

                0.65,

                2

            )

            padding = 12

            width = text_width + (padding * 2)

            height = 40

            x = frame_width - width - 20

            y = start_y + (index * self.spacing)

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

                0.60,

                frame,

                0.40,

                0,

                frame

            )

            cv2.rectangle(

                frame,

                (x, y),

                (x + width, y + height),

                color,

                2

            )

            cv2.putText(

                frame,

                text,

                (x + padding, y + 27),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.65,

                WHITE,

                2

            )
            
                # ----------------------------------------

    def draw_animated(self, frame):

        self.remove_expired()

        if not self.notifications:
            return

        frame_width = frame.shape[1]

        start_y = 80

        current_time = time.time()

        for index, notification in enumerate(self.notifications):

            age = current_time - notification["time"]

            progress = min(age / 0.30, 1.0)

            text = notification["text"]

            color = notification["color"]

            (text_width, text_height), _ = cv2.getTextSize(

                text,

                cv2.FONT_HERSHEY_SIMPLEX,

                0.65,

                2

            )

            padding = 12

            width = text_width + (padding * 2)

            height = 40

            final_x = frame_width - width - 20

            start_x = frame_width + width

            x = int(

                start_x -

                (start_x - final_x) * progress

            )

            y = start_y + (index * self.spacing)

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

                0.60,

                frame,

                0.40,

                0,

                frame

            )

            cv2.rectangle(

                frame,

                (x, y),

                (x + width, y + height),

                color,

                2

            )

            cv2.putText(

                frame,

                text,

                (x + padding, y + 27),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.65,

                WHITE,

                2

            )

    # ----------------------------------------

    def clear(self):

        self.notifications.clear()

    # ----------------------------------------

    def count(self):

        return len(self.notifications)