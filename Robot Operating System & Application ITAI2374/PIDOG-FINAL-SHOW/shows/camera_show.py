"""
PiDog Final Show
Camera Object Recognition Show

PiDog looks at an object and reacts based on
what the object detector reports.

Current version supports:
- Simulation mode
- Future real camera AI detection
- Different reactions for common objects
"""

import os
import sys


# =================================================
# PROJECT ROOT IMPORT FIX
# =================================================

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)


from pidog_controller import PiDogController
from vision.object_detector import ObjectDetector


# =================================================
# CAMERA SHOW
# =================================================

def run_camera_show(dog):

    print("\n" + "=" * 60)
    print("📷 PIDOG CAMERA OBJECT RECOGNITION")
    print("=" * 60)

    # -----------------------------------------------
    # START
    # -----------------------------------------------

    dog.set_light(
        "blue",
        bps=2
    )

    dog.speak(
        "Now I will use my camera to look at the world."
    )

    dog.pause(1)

    # PiDog looks around before detection
    print("\n🐶 PiDog is looking around...")

    dog.head_move(
        yaw=20,
        pitch=5,
        speed=80
    )

    dog.pause(1)

    dog.head_move(
        yaw=-20,
        pitch=5,
        speed=80
    )

    dog.pause(1)

    dog.head_move(
        yaw=0,
        pitch=0,
        speed=80
    )

    # -----------------------------------------------
    # OBJECT DETECTION
    # -----------------------------------------------

    detector = ObjectDetector()

    detected_object = detector.detect_object()

    # -----------------------------------------------
    # NO OBJECT
    # -----------------------------------------------

    if not detected_object:

        dog.set_light(
            "red",
            bps=2
        )

        dog.speak(
            "I could not detect an object this time."
        )

        dog.pause(1)

        dog.set_light(
            "blue",
            bps=2
        )

        return None

    # -----------------------------------------------
    # OBJECT FOUND
    # -----------------------------------------------

    print(
        f"\n📦 PiDog detected: {detected_object}"
    )

    dog.set_light(
        "green",
        bps=2
    )

    # -----------------------------------------------
    # PERSON
    # -----------------------------------------------

    if detected_object == "person":

        dog.speak(
            "Hello! I can see a person."
        )

        dog.wag_tail(
            count=3,
            speed=100
        )

        dog.head_move(
            yaw=15,
            speed=80
        )

        dog.pause(0.5)

        dog.head_move(
            yaw=-15,
            speed=80
        )

        dog.pause(0.5)

        dog.head_move(
            yaw=0,
            speed=80
        )

    # -----------------------------------------------
    # BOTTLE
    # -----------------------------------------------

    elif detected_object == "bottle":

        dog.speak(
            "I can see a bottle."
        )

        dog.set_light(
            "blue",
            bps=3
        )

        dog.wag_tail(
            count=2,
            speed=90
        )

    # -----------------------------------------------
    # BALL
    # -----------------------------------------------

    elif detected_object == "ball":

        dog.speak(
            "I can see a ball. I want to play!"
        )

        dog.set_light(
            "yellow",
            bps=3
        )

        dog.wag_tail(
            count=4,
            speed=110
        )

    # -----------------------------------------------
    # PHONE
    # -----------------------------------------------

    elif detected_object == "phone":

        dog.speak(
            "I can see a phone."
        )

        dog.set_light(
            "purple",
            bps=2
        )

        dog.head_move(
            pitch=10,
            speed=70
        )

        dog.pause(1)

        dog.head_move(
            pitch=0,
            speed=70
        )

    # -----------------------------------------------
    # CHAIR
    # -----------------------------------------------

    elif detected_object == "chair":

        dog.speak(
            "I can see a chair."
        )

        dog.set_light(
            "orange",
            bps=2
        )

        dog.wag_tail(
            count=2,
            speed=90
        )

    # -----------------------------------------------
    # UNKNOWN OBJECT
    # -----------------------------------------------

    else:

        dog.speak(
            f"I can see a {detected_object}."
        )

        dog.wag_tail(
            count=2,
            speed=90
        )

    # -----------------------------------------------
    # SUCCESS ENDING
    # -----------------------------------------------

    dog.pause(1)

    dog.speak(
        "My computer vision demonstration is complete."
    )

    dog.set_light(
        "green",
        bps=2
    )

    dog.pause(1)

    return detected_object


# =================================================
# INDIVIDUAL TEST
# =================================================

if __name__ == "__main__":

    dog = PiDogController()

    try:

        run_camera_show(dog)

    finally:

        dog.close()