
import cv2
import mediapipe as mp

from pose_detection import create_pose_detector
from exercise_counter import calculate_angle, SquatCounter
from pushup_counter import PushupCounter


def get_angle(landmarks, a, b, c):
    """Calculate angle using three visible body landmarks."""

    points = [a, b, c]

    if not all(landmarks[i].visibility > 0.5 for i in points):
        return None

    point_a = (landmarks[a].x, landmarks[a].y)
    point_b = (landmarks[b].x, landmarks[b].y)
    point_c = (landmarks[c].x, landmarks[c].y)

    return calculate_angle(point_a, point_b, point_c)


def main():
    detector = create_pose_detector()
    camera = cv2.VideoCapture(0)

    squat_counter = SquatCounter()
    pushup_counter = PushupCounter()

    exercise = "SQUAT"

    if not camera.isOpened():
        print("ERROR: Webcam unavailable.")
        detector.close()
        return

    print("AI SMART FITNESS MIRROR STARTED")
    print("Press 1 for Squat mode")
    print("Press 2 for Push-up mode")
    print("Press Q to exit")

    try:
        while True:
            success, frame = camera.read()

            if not success:
                break

            frame = cv2.flip(frame, 1)

            rgb_frame = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )

            mp_image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=rgb_frame
            )

            results = detector.detect(mp_image)

            angle = None
            feedback = "Position yourself in camera"

            if results.pose_landmarks:
                landmarks = results.pose_landmarks[0]

                # Calculate angles for the selected exercise
                if exercise == "SQUAT":
                    left = get_angle(landmarks, 23, 25, 27)
                    right = get_angle(landmarks, 24, 26, 28)

                    angles = [
                        value for value in [left, right]
                        if value is not None
                    ]

                    if angles:
                        angle = sum(angles) / len(angles)
                        count, stage, feedback = squat_counter.update(angle)
                    else:
                        feedback = "Make knees and ankles visible"
                        count = squat_counter.count

                else:
                    left = get_angle(landmarks, 11, 13, 15)
                    right = get_angle(landmarks, 12, 14, 16)

                    angles = [
                        value for value in [left, right]
                        if value is not None
                    ]

                    if angles:
                        angle = sum(angles) / len(angles)
                        count, stage, feedback = pushup_counter.update(angle)
                    else:
                        feedback = "Make shoulders and elbows visible"
                        count = pushup_counter.count

            else:
                count = (
                    squat_counter.count
                    if exercise == "SQUAT"
                    else pushup_counter.count
                )

            # Display selected exercise
            cv2.putText(
                frame,
                f"EXERCISE: {exercise}",
                (20, 45),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 165, 255),
                2
            )

            # Display repetition count
            cv2.putText(
                frame,
                f"REPS: {count}",
                (20, 90),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.1,
                (0, 255, 0),
                3
            )

            # Display joint angle
            angle_text = (
                f"ANGLE: {angle:.1f}"
                if angle is not None
                else "ANGLE: --"
            )

            cv2.putText(
                frame,
                angle_text,
                (20, 130),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )

            # Display feedback
            cv2.putText(
                frame,
                feedback,
                (20, 170),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                (0, 165, 255),
                2
            )

            cv2.imshow("AI Smart Fitness Mirror V1.0", frame)

            key = cv2.waitKey(1) & 0xFF

            if key == ord("q"):
                break
            elif key == ord("1"):
                exercise = "SQUAT"
            elif key == ord("2"):
                exercise = "PUSHUP"

    finally:
        camera.release()
        cv2.destroyAllWindows()
        detector.close()


if __name__ == "__main__":
    main()
