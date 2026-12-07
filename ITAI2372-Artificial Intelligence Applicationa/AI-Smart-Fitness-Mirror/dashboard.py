import cv2
import math
import time
import json
from datetime import datetime
from pathlib import Path

import mediapipe as mp
import gradio as gr

from pose_detection import create_pose_detector
from fitness_feedback import get_form_feedback
from voice_coach import speak_feedback, voice_status, VOICE_AVAILABLE


# Project paths and MediaPipe detector.
BASE_DIR = Path(__file__).resolve().parent
HISTORY_FILE = BASE_DIR / "workout_history.json"
detector = create_pose_detector()


POSE_CONNECTIONS = [
    (11, 12),
    (11, 13), (13, 15),
    (12, 14), (14, 16),
    (11, 23), (12, 24),
    (23, 24),
    (23, 25), (25, 27),
    (24, 26), (26, 28),
    (27, 29), (29, 31),
    (15, 17), (15, 19), (15, 21),
    (16, 18), (16, 20), (16, 22),
]


def calculate_angle(a, b, c):
    radians = (
        math.atan2(c[1] - b[1], c[0] - b[0])
        - math.atan2(a[1] - b[1], a[0] - b[0])
    )
    angle = abs(math.degrees(radians))
    return 360 - angle if angle > 180 else angle


def get_angle(landmarks, a, b, c):
    if not all(landmarks[i].visibility > 0.5 for i in (a, b, c)):
        return None
    point_a = (landmarks[a].x, landmarks[a].y)
    point_b = (landmarks[b].x, landmarks[b].y)
    point_c = (landmarks[c].x, landmarks[c].y)
    return calculate_angle(point_a, point_b, point_c)


def create_state():
    return {
        "active": False,
        "squat_count": 0,
        "pushup_count": 0,
        "squat_stage": None,
        "pushup_stage": None,
        "elapsed_seconds": 0.0,
        "started_at": None,
    }


def format_time(seconds):
    total_seconds = max(0, int(seconds))
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}" if hours else f"{minutes:02d}:{seconds:02d}"


def get_elapsed_seconds(state):
    elapsed = float(state.get("elapsed_seconds", 0.0) or 0.0)
    if state.get("active") and state.get("started_at") is not None:
        elapsed += max(0.0, time.monotonic() - state["started_at"])
    return elapsed


def get_elapsed_time(state):
    return format_time(get_elapsed_seconds(state))


def start_workout(exercise, state):
    state = state or create_state()
    if not state["active"]:
        state["active"] = True
        state["started_at"] = time.monotonic()
    return state, f"{exercise} session running. Let's go!", get_elapsed_time(state)


def stop_workout(state):
    state = state or create_state()
    if state["active"]:
        state["elapsed_seconds"] = get_elapsed_seconds(state)
        state["started_at"] = None
        state["active"] = False
    return state, "Workout paused. Your progress is saved in this session.", get_elapsed_time(state)


def load_history():
    if not HISTORY_FILE.exists():
        return []
    try:
        with HISTORY_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def format_history():
    sessions = load_history()
    if not sessions:
        return "No completed sessions saved yet."
    lines = []
    for item in reversed(sessions[-10:]):
        lines.append(
            f'{item.get("date", "Unknown date")} | '
            f'{item.get("duration", "00:00")} | '
            f'Squats: {item.get("squats", 0)} | '
            f'Push-ups: {item.get("pushups", 0)}'
        )
    return "\n".join(lines)


def finish_and_save_workout(state):
    state = state or create_state()
    elapsed = get_elapsed_seconds(state)
    state["elapsed_seconds"] = elapsed
    state["started_at"] = None
    state["active"] = False

    session = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "duration_seconds": round(elapsed, 1),
        "duration": format_time(elapsed),
        "squats": int(state["squat_count"]),
        "pushups": int(state["pushup_count"]),
    }

    if elapsed <= 0 and session["squats"] == 0 and session["pushups"] == 0:
        return state, "No workout activity to save yet.", get_elapsed_time(state), session["squats"], session["pushups"], format_history()

    try:
        sessions = load_history()
        sessions.append(session)
        with HISTORY_FILE.open("w", encoding="utf-8") as file:
            json.dump(sessions, file, indent=2)
        message = (
            f'Session saved! Duration: {session["duration"]}, '
            f'Squats: {session["squats"]}, Push-ups: {session["pushups"]}.'
        )
    except OSError as exc:
        message = f"Could not save workout history: {exc}"

    # Keep the finished session visible in the timer and counters until Reset.
    return state, message, get_elapsed_time(state), session["squats"], session["pushups"], format_history()


def reset_workout():
    state = create_state()
    return state, "Workout reset. Ready for a fresh session!", "00:00", 0, 0, 0


def draw_pose(frame, landmarks):
    height, width = frame.shape[:2]
    points = [
        (int(landmark.x * width), int(landmark.y * height))
        for landmark in landmarks
    ]
    for start, end in POSE_CONNECTIONS:
        if landmarks[start].visibility > 0.5 and landmarks[end].visibility > 0.5:
            cv2.line(frame, points[start], points[end], (255, 165, 0), 3)
    for index, landmark in enumerate(landmarks):
        if landmark.visibility > 0.5:
            cv2.circle(frame, points[index], 5, (0, 255, 0), -1)
    return frame


def process_frame(frame, exercise, state, voice_enabled):
    state = state or create_state()

    if frame is None:
        return (
            None, state["squat_count"], state["pushup_count"], 0,
            get_elapsed_time(state), "Waiting for camera...", state,
        )

    image = frame.copy()
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=image)
    results = detector.detect(mp_image)

    angle = None
    feedback = "Position yourself in camera"

    if results.pose_landmarks:
        landmarks = results.pose_landmarks[0]
        image = draw_pose(image, landmarks)

        if state["active"]:
            if exercise == "Squats":
                left = get_angle(landmarks, 23, 25, 27)
                right = get_angle(landmarks, 24, 26, 28)
                angles = [value for value in (left, right) if value is not None]
                if angles:
                    angle = sum(angles) / len(angles)
                    if angle < 100:
                        state["squat_stage"] = "down"
                    elif angle > 160:
                        if state["squat_stage"] == "down":
                            state["squat_count"] += 1
                        state["squat_stage"] = "up"
                else:
                    feedback = "Make knees and ankles visible"
            else:
                left = get_angle(landmarks, 11, 13, 15)
                right = get_angle(landmarks, 12, 14, 16)
                angles = [value for value in (left, right) if value is not None]
                if angles:
                    angle = sum(angles) / len(angles)
                    if angle < 90:
                        state["pushup_stage"] = "down"
                    elif angle > 155:
                        if state["pushup_stage"] == "down":
                            state["pushup_count"] += 1
                        state["pushup_stage"] = "up"
                else:
                    feedback = "Make shoulders and elbows visible"

            form_cue = get_form_feedback(exercise, landmarks)
            if feedback in ("Make knees and ankles visible", "Make shoulders and elbows visible"):
                feedback = f"{feedback}. {form_cue}"
            else:
                feedback = form_cue

            if voice_enabled:
                speak_feedback(feedback)
        else:
            feedback = "Click START WORKOUT when ready"
    else:
        feedback = "No person detected. Move into the camera view."

    count = state["squat_count"] if exercise == "Squats" else state["pushup_count"]
    cv2.putText(image, f"EXERCISE: {exercise.upper()}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 165, 0), 2)
    cv2.putText(image, f"REPS: {count}", (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)

    status_text = "WORKOUT ACTIVE" if state["active"] else "WORKOUT PAUSED"
    status_color = (0, 255, 0) if state["active"] else (220, 220, 220)
    cv2.putText(image, status_text, (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, status_color, 2)

    return (
        image,
        state["squat_count"],
        state["pushup_count"],
        round(angle, 1) if angle is not None else 0,
        get_elapsed_time(state),
        feedback,
        state,
    )


def create_dashboard():
    with gr.Blocks(
        theme=gr.themes.Soft(primary_hue="orange", neutral_hue="slate"),
        title="AI Smart Fitness Mirror",
    ) as demo:
        state = gr.State(create_state())

        gr.Markdown("# AI SMART FITNESS MIRROR")
        gr.Markdown("Your Personal AI Fitness Coach")
        gr.Markdown("---")

        with gr.Row():
            with gr.Column(scale=2):
                gr.Markdown("### LIVE WORKOUT CAMERA")
                webcam = gr.Image(
                    sources=["webcam"], streaming=True, type="numpy",
                    label="Camera Input", height=450,
                )
                camera_display = gr.Image(label="AI Pose Tracking", height=450)

            with gr.Column(scale=1):
                gr.Markdown("### WORKOUT CONTROL")
                exercise = gr.Radio(
                    choices=["Squats", "Push-ups"], value="Squats",
                    label="Select Exercise",
                )
                timer_display = gr.Textbox(
                    value="00:00", label="Workout Timer", interactive=False,
                )
                voice_enabled = gr.Checkbox(
                    value=VOICE_AVAILABLE,
                    label="Enable spoken coaching",
                    info="Voice cues are rate-limited to avoid repeating constantly.",
                )
                gr.Markdown(f"*{voice_status()}*")
                start_button = gr.Button("START / RESUME WORKOUT", variant="primary")
                stop_button = gr.Button("STOP / PAUSE WORKOUT", variant="secondary")
                finish_button = gr.Button("FINISH & SAVE SESSION", variant="primary")
                reset_button = gr.Button("RESET WORKOUT", variant="stop")
                feedback = gr.Textbox(
                    value="Welcome! Select an exercise and start when ready.",
                    label="AI Form Coaching Feedback",
                    interactive=False, lines=3,
                )

        gr.Markdown("---")
        gr.Markdown("### WORKOUT STATISTICS")
        with gr.Row():
            squat_reps = gr.Number(value=0, label="Squat Repetitions", interactive=False)
            pushup_reps = gr.Number(value=0, label="Push-up Repetitions", interactive=False)
            joint_angle = gr.Number(value=0, label="Joint Angle", interactive=False)

        gr.Markdown("---")
        gr.Markdown("### RECENT WORKOUT HISTORY")
        history_display = gr.Textbox(
            value=format_history(), label="Saved sessions (most recent 10)",
            lines=8, interactive=False,
        )

        start_button.click(
            fn=start_workout, inputs=[exercise, state],
            outputs=[state, feedback, timer_display],
        )
        stop_button.click(
            fn=stop_workout, inputs=[state],
            outputs=[state, feedback, timer_display],
        )
        finish_button.click(
            fn=finish_and_save_workout, inputs=[state],
            outputs=[state, feedback, timer_display, squat_reps, pushup_reps, history_display],
        )
        reset_button.click(
            fn=reset_workout, inputs=[],
            outputs=[state, feedback, timer_display, squat_reps, pushup_reps, joint_angle],
        )

        webcam.stream(
            fn=process_frame,
            inputs=[webcam, exercise, state, voice_enabled],
            outputs=[
                camera_display, squat_reps, pushup_reps, joint_angle,
                timer_display, feedback, state,
            ],
            stream_every=0.1,
        )

        gr.Markdown("---")
        gr.Markdown(
            "**AI Smart Fitness Mirror V1.0**  \n"
            "Computer Vision | MediaPipe | OpenCV | Gradio | Form Feedback | Voice | Session History"
        )
        gr.Markdown(
            "*Prototype note: form cues are approximate 2D pose estimates, "
            "not medical advice or a substitute for a qualified trainer.*"
        )

    return demo


if __name__ == "__main__":
    app = create_dashboard()
    app.launch()
