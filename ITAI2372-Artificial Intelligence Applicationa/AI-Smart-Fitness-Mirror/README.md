# AI Smart Fitness Mirror V1.0

**An AI-powered fitness coaching prototype using computer vision, human pose estimation, and real-time exercise feedback.**

## 1. Project Overview

The AI Smart Fitness Mirror is a computer-vision fitness assistant designed to make home workouts more interactive and informative.

The application uses a webcam to detect human body landmarks and analyze movements during squats and push-ups. It provides repetition counting, approximate joint-angle measurements, basic exercise-form feedback, voice coaching, and workout session tracking.

This project demonstrates how AI concepts and computer vision can be applied to a practical fitness application.

## 2. Problem Statement

People exercising at home may not have access to personal trainers or immediate feedback about their exercise movements.

Incorrect exercise form can reduce workout effectiveness and potentially increase the risk of injury. Traditional workout applications often focus on exercise instructions and repetition tracking without analyzing the user's movements in real time.

The AI Smart Fitness Mirror explores how computer vision can help address this problem through accessible, interactive workout assistance.

## 3. Proposed Solution

The project uses MediaPipe Pose Landmarker to detect body landmarks through a webcam. Python processes these landmarks to calculate approximate joint angles and evaluate exercise movements.

The application provides:
- Real-time body landmark detection.
- Automatic squat and push-up repetition counting.
- Basic exercise-form feedback.
- Optional spoken coaching.
- Workout timer and session tracking.
- Local workout history.


## 🎥 Project Demo

Watch AI Smart Fitness Mirror V1.0 in action!

[▶️ Watch the Full Project Demo](https://drive.google.com/file/d/1RQrjN4ArFfIM_ksPiHh7pL2I4rG42MrN/view?usp=sharing)

The demonstration showcases:
- Real-time webcam pose detection
- Squat and push-up repetition counting
- Joint-angle monitoring
- Exercise form feedback
- Optional voice coaching
- Workout timer and session history

## 4. Key Features

| Feature | Description |
|---|---|
| Pose Detection | Detects human body landmarks using MediaPipe |
| Squat Counter | Tracks squat repetitions using knee angles |
| Push-Up Counter | Tracks push-up repetitions using elbow angles |
| Form Feedback | Provides basic movement and posture suggestions |
| Voice Coach | Provides optional spoken feedback |
| Workout Timer | Tracks workout duration |
| Workout History | Saves completed workout summaries locally |
| Interactive Dashboard | Displays webcam output, exercise counts, angles, and feedback |

## 5. System Architecture and Workflow

The application follows this workflow:

1. **Camera Input:** The webcam captures the user's movements.
2. **Pose Detection:** MediaPipe identifies body landmarks.
3. **Landmark Processing:** Python processes the detected coordinates.
4. **Angle Calculation:** The application calculates approximate joint angles.
5. **Exercise Analysis:** Rule-based logic tracks repetitions and evaluates basic form.
6. **User Feedback:** The dashboard displays results and optional voice feedback.
7. **Session Tracking:** Workout duration and completed session summaries are recorded locally.

### Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| MediaPipe Tasks | Human pose detection |
| OpenCV | Webcam and image processing |
| Gradio | Interactive web dashboard |
| NumPy | Numerical and image processing |
| pyttsx3 | Text-to-speech feedback |

## 6. Project Structure

```text
AI-Smart-Fitness-Mirror/
│
├── dashboard.py
├── pose_detection.py
├── fitness_feedback.py
├── voice_coach.py
├── exercise_counter.py
├── pushup_counter.py
├── fitness_mirror.py
├── pose_webcam.py
├── webcam_test.py
│
├── models/
│   └── pose_landmarker_lite.task
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 7. Installation and Setup

### Requirements

- Python 3.12
- Webcam
- Windows, macOS, or Linux
- Internet connection for initial dependency installation

### Step 1: Clone the repository

```bash
git clone https://github.com/mnn6789CyberAIBlockchain/Tien-Manh-Nguyen-HCC-AI.git
```

Navigate to the project directory:

```bash
cd "Tien-Manh-Nguyen-HCC-AI/ITAI2372-Artificial Intelligence Applicationa/AI-Smart-Fitness-Mirror"
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Install dependencies

On Windows:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Step 4: Verify the pose model

Make sure the following model file exists:

```text
models/pose_landmarker_lite.task
```

### Step 5: Run the application

On Windows:

```powershell
.\.venv\Scripts\python.exe dashboard.py
```

The application will display a local Gradio URL in the terminal. Open that URL in your browser.

## 8. Project Scope and Limitations

This is an educational AI prototype developed for an HCC course project.

- Pose detection accuracy depends on camera position, lighting, and landmark visibility.
- Exercise-form feedback uses basic rule-based analysis of detected body landmarks.
- Joint-angle measurements are approximate.
- The application currently focuses on squats and push-ups.
- It does not measure body fat, muscle mass, or other body-composition metrics.
- It is not a medical or professional fitness assessment system.

## 9. Future Improvements

Potential future development includes:

- Supporting additional exercises.
- Improving repetition-counting accuracy.
- Enhancing exercise-form analysis.
- Adding personalized workout recommendations.
- Expanding workout analytics and progress visualization.
- Exploring integration with a physical smart mirror display.

## 10. Learning Outcomes

Through this project, I applied Python programming, computer vision, human pose estimation, image processing, and application development to build a functional AI-based fitness prototype.

I also learned about the challenges of integrating AI models into interactive applications, processing real-time webcam input, and translating detected body landmarks into meaningful user feedback.

## Author

**Tien Manh Nguyen**

Houston Community College (HCC)

**Course:** ITAI 2372 – Artificial Intelligence Applications

**Project:** AI Smart Fitness Mirror V1.0

