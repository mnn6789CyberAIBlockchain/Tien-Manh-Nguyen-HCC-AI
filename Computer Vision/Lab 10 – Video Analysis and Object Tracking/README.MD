# Lab 10 – Video Analysis and Object Tracking

## Overview

This bonus project explores video analysis and multi-object tracking using computer vision. It demonstrates how object detection can be extended across video frames to follow objects over time, assign track IDs, and measure events such as how long a person remains inside a defined area.

The implementation uses a pretrained YOLOv8 nano model for person detection and ByteTrack for object tracking. A controlled experiment compares the default ByteTrack configuration with a modified matching threshold to examine how tracker settings affect tracking continuity and zone-based measurements.

## Objectives

- Understand the difference between object detection and object tracking.
- Apply ByteTrack to connect detections across video frames.
- Analyze the effect of changing one tracking parameter.
- Identify tracking fragmentation and other potential errors.
- Calculate time spent inside a defined monitoring zone.
- Measure processing speed and discuss real-time performance.
- Understand why a track ID should not be treated as a person's identity.

## Technologies Used

- Python
- Ultralytics YOLOv8n
- ByteTrack
- OpenCV
- NumPy
- Pandas
- Matplotlib
- PyYAML
- Google Colab
- Intel sample video dataset

## Methodology

### 1. Video Preparation

A public Intel worker-zone sample video was used. The experiment analyzed a 30-second segment, from 28 to 58 seconds, at approximately 10 frames per second.

### 2. Object Detection and Tracking

YOLOv8n detected people in each analyzed frame. ByteTrack associated detections across frames and assigned track IDs.

The implementation recorded timestamps, track IDs, bounding-box coordinates, confidence scores, and processing times.

### 3. Controlled Tracker Comparison

The baseline used the default ByteTrack configuration. The second experiment changed only one parameter:

- Baseline `match_thresh`: 0.8
- Modified `match_thresh`: 0.5

All other settings and the analyzed video segment were kept the same.

### 4. Track and Zone Analysis

Track summaries measured the first and last detection times, track duration, and number of bounding boxes.

A rectangular zone was also defined. The system used the bottom-center of each person's bounding box to determine whether the person was inside the zone and calculate approximate dwell time.

## Experimental Results

| Measurement | Baseline | Modified |
|---|---:|---:|
| Match threshold | 0.8 | 0.5 |
| Unique track IDs | 4 | 14 |
| Short tracks under 1 second | 0 | 8 |
| Median processing time | 12 ms | 13 ms |
| 95th-percentile processing time | 18 ms | 23 ms |
| Track IDs entering the zone | 4 | 4 |
| Total zone dwell time | 10.8 s | 10.8 s |

Lowering the matching threshold increased the number of track IDs and short tracks, suggesting more fragmented tracking in the modified experiment.

However, the total calculated zone dwell time remained unchanged at 10.8 seconds in both runs.

## Key Findings

- Object detection identifies objects in individual frames, while tracking connects detections over time.
- Tracker settings can affect how consistently objects retain their track IDs.
- More fragmented tracks can split one continuous visit into multiple records.
- Zone-based analysis makes it possible to estimate how long an object remains in a defined area.
- Processing speed must be considered when designing a real-time video monitoring system.
- Track IDs represent tracking estimates, not real-world identities.
- Human review and privacy protections are important when applying computer vision to workplace monitoring.

## Limitations and Future Improvements

This experiment used one 30-second video segment and one camera view. Only a limited number of timestamps were inspected, so some tracking errors may have gone unnoticed.

Future improvements could include:

- Testing additional video clips and camera angles.
- Evaluating tracking accuracy with ground-truth annotations.
- Testing additional ByteTrack parameters individually.
- Improving handling of occlusion and fragmented tracks.
- Comparing different tracking algorithms.
- Testing under different lighting and crowd conditions.
- Adding privacy safeguards and human-review procedures.

This project is an educational experiment, not a production-validated worker-monitoring system.

## How to Run

1. Open the notebook in Google Colab.
2. Install the required packages: Ultralytics, OpenCV, LAP, and the supporting Python libraries.
3. Download the Intel worker-zone sample video or provide a compatible video file.
4. Run the notebook cells sequentially.
5. Review the detection examples, tracking timelines, frame comparisons, zone dwell-time calculations, and configuration record.

## Project Files

- `Lab_10_Nguyen_TienManh_ITAI1378.ipynb` – Complete notebook containing the implementation, experiments, visualizations, and reflections.
- `lab10_config_record.json` – Experiment configuration and reproducibility record, if retained as a separate output.

## Assignment Classification

Optional bonus laboratory for ITAI 1378 – Computer Vision. Included as additional practical work beyond the required course labs.
