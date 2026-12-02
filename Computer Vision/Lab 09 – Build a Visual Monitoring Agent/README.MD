# Lab 09 – Build a Visual Monitoring Agent

## Overview

This bonus project implements a basic visual monitoring agent for workplace safety using computer vision and Python.

The system uses a pretrained YOLOv8 nano object detector to perceive video frames, Python rules to reason about detected objects, and alert logging to perform actions.

The project explores how an AI agent can use short-term memory, restricted-zone detection, confidence thresholds, and human-review escalation to improve monitoring decisions.

## Objectives

- Understand the Perception, Reasoning, and Action (PRA) loop.
- Use object detection as an agent's perception tool.
- Implement confidence-based reasoning rules.
- Add short-term memory to reduce repeated alerts.
- Create restricted-zone monitoring.
- Implement a ReAct-style decision log.
- Escalate uncertain detections for human review.
- Explore privacy and safety guardrails for visual monitoring systems.

## Technologies Used

- Python
- Ultralytics
- YOLOv8n
- OpenCV
- NumPy
- Matplotlib
- Google Colab
- Intel sample videos

## System Architecture

### 1. Perception

The `perceive()` function uses YOLOv8n to analyze video frames and return detected objects.

Each detection includes:

- Object label
- Confidence score
- Bounding-box coordinates

### 2. Reasoning

The `reason()` function evaluates detected objects against configurable rules.

The initial rule checks:

- Target object category.
- Minimum confidence threshold.
- Minimum number of matching detections.

### 3. Action

The `act()` function generates an alert and stores the event in a log.

Each alert includes:

- Frame number.
- Video timestamp.
- Detected object count.
- Alert message.

### 4. Memory

A short-term memory dictionary stores the last alert time and the number of checks.

A five-second cooldown prevents the system from repeatedly generating alerts for the same ongoing detection.

### 5. Zone-Aware Reasoning

A restricted rectangular area is defined using pixel coordinates.

The agent evaluates whether a detected person's bounding-box position falls inside the restricted zone before generating an alert.

### 6. ReAct-Style Decision System

A confidence-based decision function provides three possible outcomes:

| Confidence     | Decision     |
| -------------- | ------------ |
| 0.60 or higher | ALERT        |
| 0.30–0.59      | HUMAN_REVIEW |
| Below 0.30     | IGNORE       |

This allows uncertain detections to be escalated instead of automatically triggering an action.

## Experimental Results

### Experiment 1 – Basic Monitoring Agent

- Video: Worker-zone sample.
- Duration: 20 seconds.
- Target: Person.
- Confidence threshold: 0.50.
- Alerts generated: 57.

The basic agent repeatedly reported the same person across multiple frames.

### Experiment 2 – Agent with Memory

A five-second cooldown was introduced.

- Basic agent alerts: 57.
- Agent with memory alerts: 4.
- Alert reduction: Approximately 93%.

This demonstrated how short-term memory can reduce notification overload.

### Experiment 3 – Restricted-Zone Monitoring

The agent checked whether detected people were inside a designated restricted area.

- Video duration: 40 seconds.
- Target: Person.
- Alerts generated: 37.

The results demonstrated zone-based reasoning, although this experiment used a different video duration and is not directly comparable to the basic 20-second test.

### Experiment 4 – ReAct-Style Decision System

The store video was processed using three decision categories.

| Decision     | Count |
| ------------ | ----: |
| ALERT        |   106 |
| HUMAN_REVIEW |     8 |
| IGNORE       |     7 |

The experiment demonstrated how confidence thresholds can separate strong detections from uncertain observations.

### Experiment 5 – Monitoring a Different Object

The agent was configured to detect cups.

- COCO class ID: 41.
- Video: Store aisle.
- Frames checked: Approximately 59.
- Alerts generated: 0.

No detections met the configured conditions during the sampled frames.

## Key Findings

- Object detection can serve as the perception component of a visual AI agent.
- Python rules allow the agent to make decisions based on visual observations.
- Short-term memory can significantly reduce repeated notifications.
- Restricted-zone reasoning provides more context than simple object detection.
- Confidence thresholds can help identify uncertain detections.
- Human review is important when computer vision results are ambiguous.
- Privacy protection is essential when monitoring people in workplaces.

## Limitations and Future Improvements

Potential improvements include:

- Track individual objects rather than using a single global cooldown.
- Add object tracking to distinguish new events from repeated observations.
- Calibrate restricted zones to the camera's perspective.
- Test different lighting conditions and camera positions.
- Add forklift and safety-equipment detection.
- Improve confidence calibration.
- Store only necessary event information.
- Introduce stronger privacy controls and human-review workflows.

This implementation is an educational prototype using sample videos, not a production-validated workplace safety system.

## How to Run

1. Open the notebook in Google Colab.
2. Install Ultralytics and OpenCV.
3. Load the pretrained `yolov8n.pt` model.
4. Download the Intel sample videos or provide your own compatible MP4 files.
5. Run the notebook cells sequentially.
6. Review detection outputs, alerts, and agent decision logs.

## Learning Outcomes

This project provided practical experience building a basic visual monitoring agent using computer vision.

It strengthened understanding of object detection, decision-making rules, short-term memory, restricted-zone monitoring, and human-in-the-loop safeguards.

It also demonstrated how an object detector can become part of a larger agent workflow rather than functioning only as a standalone prediction model.

## Project Files

- `Lab_09_Nguyen_TienManh_ITAI1378.ipynb` – Complete visual monitoring agent implementation and experiments.

## Assignment Classification

This was an optional bonus laboratory for ITAI 1378. It is included in the portfolio as additional practical work beyond the required course labs.
