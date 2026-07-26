# ==========================
# MODEL
# ==========================

MODEL_PATH = "models/yolo11n.pt"

# ==========================
# VIDEO
# ==========================

VIDEO_SOURCE = 0

WINDOW_NAME = "TrafficVision AI"

FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

# ==========================
# DETECTION
# ==========================

CONFIDENCE = 0.35

IOU = 0.45

# Vehicle Classes
VEHICLE_CLASSES = [
    2,   # Car
    3,   # Motorcycle
    5,   # Bus
    7    # Truck
]

CLASS_NAMES = {

    2: "Car",

    3: "Bike",

    5: "Bus",

    7: "Truck"

}

# ==========================
# TRACKING
# ==========================

TRACKER = "bytetrack.yaml"

# ==========================
# COUNTING LINE
# ==========================

LINE_COLOR = (0,255,255)

LINE_THICKNESS = 3

# Percentage from top of frame

LINE_POSITION = 0.60

# ==========================
# UI
# ==========================

FONT_SCALE = 0.7

FONT_THICKNESS = 2

BOX_THICKNESS = 2

# ==========================
# OUTPUT
# ==========================

CSV_FILE = "output/counts.csv"

SCREENSHOT_FOLDER = "screenshots"