
import cv2
import mediapipe as mp

from pose_detection import create_pose_detector
from exercise_counter import calculate_angle, SquatCounter


POSE_CONNECTIONS = [
    (11, 12),
    (11, 13), (13, 15),
    (12, 14), (14, 16),
    (11, 23), (12, 24),
    (23, 24),
    (23, 25), (25, 27),
    (24, 26), (26, 28),
    (27, 29), (29, 31),
    (28, 30), (30, 32),
    (15, 17), (15, 19), (15, 21),
    (16, 18), (16, 20), (16, 22)
]


def draw_pose(frame, landmarks):
    height, width, _ = frame.shape

    points = []

    for landmark in landmarks:
        x = int(landmark.x * width)
        y = int(landmark.y * height)
        points.append((x, y))

    for start, end in POSE_CONNECTIONS:
        if (
            landmarks[start].visibility > 0.5
            and landmarks[end].visibility > 0.5
        ):
            cv2.line(
                frame,
                points[start],
                points[end],
                (0, 165, 255),
                3
            )

    for i, point in enumerate(points):
        if landmarks[i].visibility > 0.5:
            cv2.circle(frame, point, 6, (0, 255, 0), -1)

    return frame


def get_knee_angles(landmarks):
    """Calculate left and right knee angles."""

    left_points = [23, 25, 27]
    right_points = [24, 26, 28]

    left_visible = all(
        landmarks[i].visibility > 0.5 for i in left_points
    )

    right_visible = all(
        landmarks[i].visibility > 0.5 for i in right_points
    )

    angles = []

    if left_visible:
        hip = (landmarks[23].x, landmarks[23].y)
        knee = (landmarks[25].x, landmarks[25].y)
        ankle = (landmarks[27].x, landmarks[27].y)

        angles.append(calculate_angle(hip, knee, ankle))

    if right_visible:
        hip = (landmarks[24].x, landmarks[24].y)
        knee = (landmarks[26].x, landmarks[26].y)
        ankle = (landmarks[28].x, landmarks[28].y)

        angles.append(calculate_angle(hip, knee, ankle))

    if not angles:
        return None

    return sum(angles) / len(angles)


def main():
    detector = create_pose_detector()
    camera = cv2.VideoCapture(0)
    squat_counter = SquatCounter()

    if not camera.isOpened():
        print("ERROR: Could not open webcam.")
        detector.close()
        return

    print("AI FITNESS MIRROR - SQUAT TRACKING")
    print("Stand with your full body visible.")
    print("Press Q to exit.")

    try:
        while True:
            success, frame = camera.read()

            if not success:
                print("Could not read webcam frame.")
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

            knee_angle = None
            feedback = "Position yourself in camera"
            
            if results.pose_landmarks:
                landmarks = results.pose_landmarks[0]

                frame = draw_pose(frame, landmarks)

                knee_angle = get_knee_angles(landmarks)

                if knee_angle is not None:
                    count, stage, feedback = squat_counter.update(
                        knee_angle
                    )
                else:
                    count = squat_counter.count
                    feedback = "Make your legs visible"

            else:
                count = squat_counter.count

            # Display workout information
            cv2.putText(
                frame,
                f"SQUATS: {count}",
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.2,
                (0, 255, 0),
                3
            )

            if knee_angle is not None:
                angle_text = f"Knee Angle: {knee_angle:.1f}"
            else:
                angle_text = "Knee Angle: --"

            cv2.putText(
                frame,
                angle_text,
                (20, 95),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )

            cv2.putText(
                frame,
                feedback,
                (20, 135),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 165, 255),
                2
            )

            cv2.imshow(
                "AI Smart Fitness Mirror - Squat Tracking",
                frame
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        camera.release()
        cv2.destroyAllWindows()
        detector.close()


if __name__ == "__main__":
    main()
