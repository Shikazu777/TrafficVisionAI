# Vehicle Colors (BGR Format)

CAR_COLOR = (0, 255, 0)

BIKE_COLOR = (0, 165, 255)

BUS_COLOR = (255, 100, 0)

TRUCK_COLOR = (0, 0, 255)

UNKNOWN_COLOR = (180, 180, 180)


# UI Colors

WHITE = (255, 255, 255)

BLACK = (0, 0, 0)

GREEN = (0, 255, 0)

RED = (0, 0, 255)

YELLOW = (0, 255, 255)

CYAN = (255, 255, 0)

BLUE = (255, 0, 0)

ORANGE = (0, 165, 255)

GRAY = (120, 120, 120)

DARK_GRAY = (40, 40, 40)


# ----------------------------------------

VEHICLE_COLORS = {

    "Car": CAR_COLOR,

    "Bike": BIKE_COLOR,

    "Bus": BUS_COLOR,

    "Truck": TRUCK_COLOR

}


def get_vehicle_color(label):

    return VEHICLE_COLORS.get(

        label,

        UNKNOWN_COLOR

    )