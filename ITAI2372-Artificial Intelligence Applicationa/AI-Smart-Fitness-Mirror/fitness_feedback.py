import math


def calculate_angle(a, b, c):
    """Return the angle at point b, in degrees."""
    radians = (
        math.atan2(c[1] - b[1], c[0] - b[0])
        - math.atan2(a[1] - b[1], a[0] - b[0])
    )
    angle = abs(math.degrees(radians))
    return 360 - angle if angle > 180 else angle


def _visible(landmarks, indices, threshold=0.5):
    """Check whether all required landmarks are confidently visible."""
    return all(
        getattr(landmarks[index], "visibility", 0.0) >= threshold
        for index in indices
    )


def _point(landmarks, index):
    landmark = landmarks[index]
    return (landmark.x, landmark.y)


def _average_available(values):
    available = [value for value in values if value is not None]
    return sum(available) / len(available) if available else None


def evaluate_squat_form(landmarks):
    """
    Provide simple, non-diagnostic squat technique cues from 2D landmarks.

    Returns a short coaching message. Uses the side with the clearest
    visible landmarks where possible.
    """
    left_ids = (11, 23, 25, 27)
    right_ids = (12, 24, 26, 28)

    knee_angles = []
    torso_angles = []

    for shoulder, hip, knee, ankle in (
        (11, 23, 25, 27),
        (12, 24, 26, 28),
    ):
        if _visible(landmarks, (hip, knee, ankle)):
            knee_angles.append(
                calculate_angle(
                    _point(landmarks, hip),
                    _point(landmarks, knee),
                    _point(landmarks, ankle),
                )
            )

        if _visible(landmarks, (shoulder, hip)):
            shoulder_point = _point(landmarks, shoulder)
            hip_point = _point(landmarks, hip)

            # Angle of the shoulder-to-hip line relative to vertical.
            dx = shoulder_point[0] - hip_point[0]
            dy = shoulder_point[1] - hip_point[1]
            torso_angles.append(
                abs(math.degrees(math.atan2(dx, abs(dy) + 1e-9)))
            )

    knee_angle = _average_available(knee_angles)
    torso_angle = _average_available(torso_angles)

    if knee_angle is None:
        return "Move back so your hips, knees, and ankles are visible."

    if knee_angle > 160:
        return "Stand tall and get ready for your next squat."

    if knee_angle > 100:
        return "Lower a little more when comfortable."

    if torso_angle is not None and torso_angle > 45:
        return "Keep your chest lifted and maintain a steady torso."

    return "Good depth. Keep your feet planted and move with control."


def evaluate_pushup_form(landmarks):
    """
    Provide simple push-up technique cues from shoulder, hip, ankle,
    elbow, and wrist landmarks. Returns one short coaching message.
    """
    sides = (
        (11, 13, 15, 23, 27),
        (12, 14, 16, 24, 28),
    )

    elbow_angles = []
    body_angles = []

    for shoulder, elbow, wrist, hip, ankle in sides:
        if _visible(landmarks, (shoulder, elbow, wrist)):
            elbow_angles.append(
                calculate_angle(
                    _point(landmarks, shoulder),
                    _point(landmarks, elbow),
                    _point(landmarks, wrist),
                )
            )

        if _visible(landmarks, (shoulder, hip, ankle)):
            body_angles.append(
                calculate_angle(
                    _point(landmarks, shoulder),
                    _point(landmarks, hip),
                    _point(landmarks, ankle),
                )
            )

    elbow_angle = _average_available(elbow_angles)
    body_angle = _average_available(body_angles)

    if elbow_angle is None:
        return "Turn sideways and keep your shoulders, elbows, and wrists visible."

    if body_angle is not None and body_angle < 155:
        return "Keep your body in a straighter line from shoulders to ankles."

    if elbow_angle < 90:
        return "Good lower position. Keep your core engaged."

    if elbow_angle < 155:
        return "Press up smoothly while keeping your body aligned."

    return "Keep your core tight and lower with control."


def get_form_feedback(exercise, landmarks):
    """Return a coaching cue for the selected exercise."""
    if landmarks is None:
        return "No body detected. Move into the camera view."

    if exercise == "Squats":
        return evaluate_squat_form(landmarks)

    if exercise == "Push-ups":
        return evaluate_pushup_form(landmarks)

    return "Select an exercise to receive coaching."
