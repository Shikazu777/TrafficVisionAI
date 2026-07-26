import cv2

from utils.config import *


class VideoManager:

    def __init__(self, source=VIDEO_SOURCE):

        self.source = source

        self.capture = None

    # ----------------------------------------

    def open(self):

        self.capture = cv2.VideoCapture(

            self.source

        )

        self.capture.set(

            cv2.CAP_PROP_FRAME_WIDTH,

            FRAME_WIDTH

        )

        self.capture.set(

            cv2.CAP_PROP_FRAME_HEIGHT,

            FRAME_HEIGHT

        )

        if not self.capture.isOpened():

            raise RuntimeError(

                "Unable to open video source."

            )

    # ----------------------------------------

    def read(self):

        if self.capture is None:

            return False, None

        success, frame = self.capture.read()

        return success, frame
    
        # ----------------------------------------

    def resize(self, frame):

        return cv2.resize(

            frame,

            (FRAME_WIDTH, FRAME_HEIGHT)

        )

    # ----------------------------------------

    def create_window(self):

        cv2.namedWindow(

            WINDOW_NAME,

            cv2.WINDOW_NORMAL

        )

        cv2.resizeWindow(

            WINDOW_NAME,

            FRAME_WIDTH,

            FRAME_HEIGHT

        )

    # ----------------------------------------

    def show(self, frame):

        cv2.imshow(

            WINDOW_NAME,

            frame

        )

    # ----------------------------------------

    def key_pressed(self):

        return cv2.waitKey(1) & 0xFF

    # ----------------------------------------

    def restart(self):

        if self.capture is None:
            return

        self.capture.set(

            cv2.CAP_PROP_POS_FRAMES,

            0

        )

    # ----------------------------------------

    def release(self):

        if self.capture is not None:

            self.capture.release()

            self.capture = None

        cv2.destroyAllWindows()