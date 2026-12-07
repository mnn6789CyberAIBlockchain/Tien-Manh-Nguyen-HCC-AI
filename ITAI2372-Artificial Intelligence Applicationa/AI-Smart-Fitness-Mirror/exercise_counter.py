
import math


def calculate_angle(a, b, c):
    """
    Calculate the angle at point b,
    using three (x, y) coordinates.
    """

    radians = (
        math.atan2(c[1] - b[1], c[0] - b[0])
        - math.atan2(a[1] - b[1], a[0] - b[0])
    )

    angle = abs(math.degrees(radians))

    if angle > 180:
        angle = 360 - angle

    return angle


class SquatCounter:
    def __init__(self):
        self.count = 0
        self.stage = None

        # Adjustable squat thresholds
        self.down_threshold = 100
        self.up_threshold = 160

    def update(self, knee_angle):
        """
        Update squat position and count repetitions.
        """

        feedback = "Stand straight"

        if knee_angle < self.down_threshold:
            self.stage = "down"
            feedback = "Squat position"

        elif knee_angle > self.up_threshold:
            if self.stage == "down":
                self.count += 1

            self.stage = "up"
            feedback = "Standing position"

        return self.count, self.stage, feedback
