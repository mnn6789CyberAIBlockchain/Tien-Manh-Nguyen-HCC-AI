# Lab 11 – Model Optimization and Deployment

## Overview

This bonus project explores model optimization and deployment using YOLOv8n, Python, and FastAPI.

The project compares two inference configurations using the same pretrained YOLOv8 nano model. The baseline processes images at 640 pixels, while the candidate uses 320 pixels. The experiments measure inference latency and detection quality to understand the trade-off between speed and accuracy.

The second part packages the detector into a small FastAPI application. The API supports image uploads, health checks, input validation, configuration switching, and rollback to a known baseline.

## Objectives

- Understand model optimization and inference performance.
- Compare different YOLO input resolutions.
- Measure median and 95th-percentile inference latency.
- Evaluate missed detections and false positives.
- Build a detection API using FastAPI.
- Validate uploaded images before inference.
- Test configuration switching and rollback.
- Understand model versioning and reproducible deployment.
- Explore shadow releases, canary releases, and deployment security.

## Technologies Used

- Python
- Ultralytics YOLOv8n
- PyTorch
- OpenCV
- NumPy
- Pandas
- Matplotlib
- FastAPI
- HTTPX
- Google Colab
- COCO8 dataset

## Part 1 – Model Optimization

### Baseline Configuration

- Model: YOLOv8n
- Input size: 640
- Confidence threshold: 0.25
- Device: CPU
- Batch size: 1

### Candidate Configuration

The candidate changed only the input size:

- Model: YOLOv8n
- Input size: 320
- Confidence threshold: 0.25
- Device: CPU
- Batch size: 1

The same model weights and labeled images were used for both conditions.

### Benchmarking Method

Each configuration was warmed up before timing. The benchmark collected 104 prediction timings per condition, using eight images repeatedly.

The timing boundary included model preprocessing, inference, and postprocessing. Model loading, disk reads, network transfer, and visualization were excluded.

### Experimental Results

| Measurement | Baseline 640 | Candidate 320 |
|---|---:|---:|
| Median latency | 136.88 ms | 39.86 ms |
| p95 latency | 307.80 ms | 47.46 ms |
| Timed calls | 104 | 104 |
| Missed objects | 11 | 18 |
| False positives | 5 | 7 |
| Weight file size | 6.55 MB | 6.55 MB |

The candidate configuration was approximately 3.43 times faster based on median latency. However, it produced more missed objects and false positives.

These results demonstrate that reducing inference resolution can improve speed while reducing detection quality. The evaluation used only eight labeled images, so the results should not be treated as a complete benchmark.

## Part 2 – Detection API

A FastAPI application was created to expose the YOLO detector through two endpoints.

### `GET /health`

Returns the service readiness status, model version, configuration ID, and active input size.

### `POST /v1/detections`

Accepts a multipart image upload using the field name `file`.

A successful response includes:

- Model version
- Configuration ID
- Input size
- Detection labels
- Confidence scores
- Bounding-box coordinates

Invalid image uploads are rejected with HTTP 400 and a descriptive error message.

### API Testing

The application was tested using FastAPI's `TestClient`.

The tests verified:

- Valid image uploads return HTTP 200.
- The response includes the expected model version.
- The response contains a detections list.
- Invalid image uploads return HTTP 400.
- Error responses contain a detail message.

These tests validate application behavior in the notebook but do not measure production network performance or concurrent-user capacity.

## Part 3 – Configuration Switching and Rollback

The API reads its active configuration from `active_config.json` when the application starts.

Two configurations were tested:

- `cfg-640`: Baseline configuration.
- `cfg-320`: Candidate configuration.

The candidate was activated and verified through the health endpoint. The application was then restarted with the baseline configuration.

The rollback checks confirmed:

- The baseline configuration ID was restored.
- The active input size returned to 640.
- The known image returned the same number of detections as the original baseline test.

The experiment demonstrates why deployment should include a known-good configuration and a tested rollback procedure.

## Key Findings

- Smaller input resolution can significantly reduce inference latency.
- Faster inference may come at the cost of detection quality.
- Model weights and inference configurations should be tracked separately.
- API input validation helps prevent invalid data from reaching the model.
- Automated tests can verify API behavior and configuration changes.
- A rollback procedure should be tested rather than assumed.
- Shadow and canary releases can reduce the risks of deploying a new configuration.
- Authentication and upload-size limits are important API security considerations.

## Limitations and Future Improvements

This experiment used a small labeled dataset of eight images and repeated timing measurements. It is not sufficient to establish production-level detection accuracy.

Future improvements could include:

- Testing on a larger and more diverse dataset.
- Evaluating the detector in different environments.
- Testing quantization and other optimization methods.
- Completing an optional ONNX export and validating its outputs.
- Measuring real API latency under network conditions.
- Testing concurrent requests and server load.
- Adding API authentication and upload-size limits.
- Implementing shadow or canary deployment.
- Testing on actual edge hardware before deployment.

The project is an educational prototype, not a production-validated detection service.

## How to Run

1. Open the notebook in Google Colab.
2. Install the required packages.
3. Download the COCO8 dataset and YOLOv8n weights.
4. Run the notebook cells sequentially.
5. Review the baseline and candidate benchmark results.
6. Inspect the detection API tests.
7. Review configuration switching and rollback outputs.

## Project Files

- `Lab_11_Nguyen_TienManh_ITAI1378.ipynb` – Complete notebook with model optimization, benchmark results, API implementation, tests, and reflections.
- `detection_api.py` – FastAPI application generated by the notebook.
- `active_config.json` – Active model configuration generated by the notebook.

## Assignment Classification

Optional bonus laboratory for ITAI 1378 – Computer Vision. Included as additional practical work beyond the required course labs.
