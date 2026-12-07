
class PushupCounter:
    def __init__(self):
        self.count = 0
        self.stage = None

        # Initial elbow-angle thresholds
        self.down_threshold = 90
        self.up_threshold = 155

    def update(self, elbow_angle):
        """Detect push-up movement and count repetitions."""

        feedback = "Start in plank position"

        if elbow_angle < self.down_threshold:
            self.stage = "down"
            feedback = "Push-up down position"

        elif elbow_angle > self.up_threshold:
            if self.stage == "down":
                self.count += 1

            self.stage = "up"
            feedback = "Push-up extended position"

        return self.count, self.stage, feedback
