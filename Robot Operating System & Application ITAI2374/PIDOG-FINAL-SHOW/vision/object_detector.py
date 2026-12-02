"""
PiDog Final Show
Object Detection Module

This module provides a simple foundation for:

- Laptop camera testing
- Raspberry Pi camera testing later
- Basic object recognition
- Simulation mode when AI detection is unavailable
"""

import os
import platform


class ObjectDetector:

    def __init__(self):

        self.system = platform.system()
        self.simulation = False

        print("\n📷 Initializing Object Detector...")

        # We will add the real AI model later.
        # For now, this gives us a stable foundation.

        try:
            import cv2

            self.cv2 = cv2

            print("✅ OpenCV is available.")

        except ImportError:

            self.cv2 = None
            self.simulation = True

            print("⚠️ OpenCV is not installed.")
            print("📷 Object detector will use simulation mode.")


    # =================================================
    # DETECT OBJECT FROM CAMERA
    # =================================================

    def detect_object(self):

        """
        Opens the default camera.

        Current version:
        - Tests whether the camera works
        - Lets us build the show foundation

        Real AI object classification will be added
        after the camera foundation is confirmed.
        """

        if self.simulation:

            return self.simulate_detection()


        print("\n📷 Opening camera...")

        camera = self.cv2.VideoCapture(0)


        if not camera.isOpened():

            print("⚠️ Could not open camera.")

            return None


        print("📷 Camera opened successfully.")
        print("Press SPACE to simulate detection.")
        print("Press Q to quit.")

        detected_object = None


        while True:

            success, frame = camera.read()


            if not success:

                print("⚠️ Could not read camera frame.")

                break


            # Display camera feed
            self.cv2.imshow(
                "PiDog Camera - Object Detection",
                frame
            )


            key = self.cv2.waitKey(1) & 0xFF


            # SPACE = test detection
            if key == 32:

                print(
                    "\n📦 Object detected: test object"
                )

                detected_object = "test object"

                break


            # Q = quit
            elif key == ord("q"):

                print(
                    "\n📷 Camera detection cancelled."
                )

                break


        camera.release()

        self.cv2.destroyAllWindows()


        return detected_object


    # =================================================
    # SIMULATION DETECTION
    # =================================================

    def simulate_detection(self):

        print("\n📷 SIMULATION OBJECT DETECTION")

        print(
            "Available test objects:"
        )

        objects = [
            "bottle",
            "person",
            "ball",
            "phone",
            "chair"
        ]


        for number, item in enumerate(
            objects,
            start=1
        ):

            print(
                f"{number}. {item}"
            )


        choice = input(
            "\nSelect a simulated object "
            "(1-5) or press ENTER to cancel: "
        ).strip()


        if not choice:

            return None


        try:

            choice_number = int(choice)

            if (
                choice_number < 1
                or choice_number > len(objects)
            ):

                print(
                    "⚠️ Invalid selection."
                )

                return None


            detected_object = objects[
                choice_number - 1
            ]


            print(
                f"\n📦 Detected: {detected_object}"
            )


            return detected_object


        except ValueError:

            print(
                "⚠️ Invalid input."
            )

            return None


# =================================================
# INDIVIDUAL TEST
# =================================================

if __name__ == "__main__":

    detector = ObjectDetector()

    result = detector.detect_object()

    print("\n" + "=" * 55)

    if result:

        print(
            f"🐶 FINAL RESULT: "
            f"I detected a {result}!"
        )

    else:

        print(
            "🐶 No object was detected."
        )

    print("=" * 55)