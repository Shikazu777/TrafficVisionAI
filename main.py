from ai.detector import VehicleDetector
from ai.counter import VehicleCounter

from ui.drawing import UIDrawer
from ui.notifications import NotificationManager

from utils.video import VideoManager
from ui.mouse import MouseManager

class TrafficVisionAI:

    def __init__(self):

        print("=" * 60)
        print("TrafficVision AI")
        print("=" * 60)

        self.detector = VehicleDetector()

        self.counter = VehicleCounter()

        self.drawer = UIDrawer()

        self.notifications = NotificationManager()
        self.mouse = MouseManager()

        self.video = VideoManager()

        self.video.open()

        self.video.create_window()
        
        import cv2

        cv2.setMouseCallback(

         "TrafficVision AI",

         self.mouse.mouse_callback

         )
        

        print("System Ready.")
        print("=" * 60)

    # ----------------------------------------

    def process_frame(self, frame):

        detections = self.detector.get_detections(frame)

        events = self.counter.update(detections)

        totals = self.counter.get_totals()

        frame = self.mouse.draw(frame)

        self.drawer.draw(

            frame,

            detections,

            totals

        )

        return frame, events
    
        # ----------------------------------------

    def run(self):

        while True:

            success, frame = self.video.read()

            if not success:

                print("End of video.")

                break

            frame = self.video.resize(frame)

            frame, events = self.process_frame(frame)

            for event in events:

                self.notifications.add(

                    event["label"],

                    event["id"]

                )

            self.notifications.draw_animated(frame)

            self.video.show(frame)

            key = self.video.key_pressed()

            if key == ord("q"):

               print("Exiting...")

               break

            elif key == ord("r"):

               print("Counter Reset.")

               self.counter.reset()
 
               self.notifications.clear()

            elif key == ord("v"):

              print("Restarting Video.")

              self.video.restart()

            elif key == ord("c"):

               self.mouse.set_mode("crossing")

               print("Drawing Crossing Line")

            elif key == ord("e"):

              self.mouse.set_mode("entry")

              print("Drawing Entry Line")

            elif key == ord("x"):

             self.mouse.set_mode("exit")

             print("Drawing Exit Line")

            elif key == ord("p"):

              self.mouse.set_mode("parking")

              print("Drawing Parking Zone")

            elif key == 27:

                 self.mouse.clear_mode()

                 print("Drawing Cancelled")

        self.video.release()
        
        # ----------------------------------------

def main():

    app = None

    try:

        app = TrafficVisionAI()

        app.run()

    except KeyboardInterrupt:

        print("\nProgram interrupted by user.")

    except Exception as error:

        print("\nApplication Error")
        print(error)

    finally:

        if app is not None:

            try:
                app.video.release()
            except:
                pass

        print("TrafficVision AI Closed.")


# ----------------------------------------

if __name__ == "__main__":

    main()
    