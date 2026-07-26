import cv2


class MouseManager:

    def __init__(self):
        self.mode = None
        self.points = []
        self.crossing_lines = []
        self.entry_lines = []
        self.exit_lines = []
        self.parking_zones = []
        self.mouse_position = (0, 0)

    # ----------------------------------------

    def set_mode(self, mode):
        self.mode = mode
        self.points.clear()

    # ----------------------------------------

    def clear_mode(self):
        self.mode = None
        self.points.clear()

    # ----------------------------------------

    def get_mode(self):
        return self.mode

    # ----------------------------------------

    def mouse_callback(self, event, x, y, flags, param):

        self.mouse_position = (x, y)

        if event != cv2.EVENT_LBUTTONDOWN:
            return

        if self.mode is None:
            return

        self.points.append((x, y))

        # ----------------------------
        # Line Modes
        # ----------------------------

        if self.mode in ["crossing", "entry", "exit"]:

            if len(self.points) == 2:

                line = {
                    "id": 0,
                    "start": self.points[0],
                    "end": self.points[1]
                }

                if self.mode == "crossing":
                    line["id"] = len(self.crossing_lines) + 1
                    self.crossing_lines.append(line)

                elif self.mode == "entry":
                    line["id"] = len(self.entry_lines) + 1
                    self.entry_lines.append(line)

                elif self.mode == "exit":
                    line["id"] = len(self.exit_lines) + 1
                    self.exit_lines.append(line)

                self.points.clear()
                self.mode = None
                print("Line Saved")

        # ----------------------------
        # Parking Mode
        # ----------------------------

        elif self.mode == "parking":

            if len(self.points) == 4:

                self.parking_zones.append({
                    "id": len(self.parking_zones) + 1,
                    "points": self.points.copy(),
                    "occupied": False,
                    "vehicle_id": None
                })

                self.points.clear()
                self.mode = None
                print("Parking Saved")

    # ----------------------------------------

    def draw(self, frame):

        # -----------------------------
        # Draw saved Crossing Lines
        # -----------------------------
        for line in self.crossing_lines:

            cv2.line(
                frame,
                line["start"],
                line["end"],
                (0, 255, 255),
                3
            )

            cv2.putText(
                frame,
                f"Crossing {line['id']}",
                line["start"],
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 255),
                2
            )

        # -----------------------------
        # Draw saved Entry Lines
        # -----------------------------
        for line in self.entry_lines:

            cv2.line(
                frame,
                line["start"],
                line["end"],
                (0, 255, 0),
                3
            )

            cv2.putText(
                frame,
                f"Entry {line['id']}",
                line["start"],
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        # -----------------------------
        # Draw saved Exit Lines
        # -----------------------------
        for line in self.exit_lines:

            cv2.line(
                frame,
                line["start"],
                line["end"],
                (0, 0, 255),
                3
            )

            cv2.putText(
                frame,
                f"Exit {line['id']}",
                line["start"],
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 255),
                2
            )

        # -----------------------------
        # Draw Parking Zones
        # -----------------------------
        for zone in self.parking_zones:

            points = zone["points"]
            color = (255, 0, 0)

            for i in range(len(points)):
                cv2.line(
                    frame,
                    points[i],
                    points[(i + 1) % len(points)],
                    color,
                    2
                )

            status = "OCCUPIED" if zone["occupied"] else "EMPTY"

            cv2.putText(
                frame,
                f"Parking {zone['id']}",
                points[0],
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2
            )

            cv2.putText(
                frame,
                status,
                (points[0][0], points[0][1] + 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                color,
                2
            )

        # -----------------------------
        # Draw Preview
        # -----------------------------

        if self.mode in [
            "crossing",
            "entry",
            "exit"
        ]:

            if len(self.points) == 1:

                color = {
                    "crossing": (0, 255, 255),
                    "entry": (0, 255, 0),
                    "exit": (0, 0, 255)
                }[self.mode]

                cv2.circle(
                    frame,
                    self.points[0],
                    5,
                    color,
                    -1
                )

                cv2.line(
                    frame,
                    self.points[0],
                    self.mouse_position,
                    color,
                    2
                )

                cv2.circle(
                    frame,
                    self.mouse_position,
                    5,
                    color,
                    -1
                )

        # -----------------------------
        # Parking Preview
        # -----------------------------

        elif self.mode == "parking":

            color = (255, 0, 0)

            for point in self.points:

                cv2.circle(
                    frame,
                    point,
                    5,
                    color,
                    -1
                )

            if len(self.points) > 0:

                for i in range(len(self.points) - 1):

                    cv2.line(
                        frame,
                        self.points[i],
                        self.points[i + 1],
                        color,
                        2
                    )

                cv2.line(
                    frame,
                    self.points[-1],
                    self.mouse_position,
                    color,
                    2
                )

        self.draw_controls(frame)

        return frame

    # ----------------------------------------

    def draw_controls(self, frame):

        overlay = frame.copy()

        x = frame.shape[1] - 260
        y = 80

        w = 240
        h = 320

        cv2.rectangle(
            overlay,
            (x, y),
            (x + w, y + h),
            (35, 35, 35),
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
            (x + w, y + h),
            (255, 255, 255),
            1
        )

        controls = [
            "Controls",
            "",
            "C  Crossing Line",
            "E  Entry Line",
            "X  Exit Line",
            "P  Parking Zone",
            "ESC Cancel",
            "R  Reset",
            "Q  Quit"
        ]

        yy = y + 30

        for text in controls:

            cv2.putText(
                frame,
                text,
                (x + 15, yy),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (255, 255, 255),
                1
            )

            yy += 25

        # -----------------------------
        # Mode Status
        # -----------------------------

        mode_labels = {
            "crossing": "Drawing Crossing",
            "entry": "Drawing Entry",
            "exit": "Drawing Exit",
            "parking": "Drawing Parking"
        }

        mode_required_points = {
            "crossing": 2,
            "entry": 2,
            "exit": 2,
            "parking": 4
        }

        if self.mode:
            mode_text = mode_labels.get(self.mode, self.mode.title())
            point_text = f"Point {len(self.points)} / {mode_required_points[self.mode]}"
        else:
            mode_text = "Idle"
            point_text = ""

        cv2.putText(
            frame,
            "MODE",
            (x + 15, y + h - 85),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 255, 255),
            2
        )

        cv2.putText(
            frame,
            mode_text,
            (x + 15, y + h - 65),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 255, 255),
            2
        )

        if point_text:
            cv2.putText(
                frame,
                point_text,
                (x + 15, y + h - 45),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (200, 200, 200),
                1
            )

        # -----------------------------
        # Mouse Coordinates
        # -----------------------------

        cv2.putText(
            frame,
            f"Mouse : {self.mouse_position}",
            (x + 15, y + h - 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.45,
            (180, 180, 180),
            1
        )