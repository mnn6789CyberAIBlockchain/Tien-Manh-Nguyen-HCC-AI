
# ITAI 1378 – Computer Vision

**Student:** Tien Manh Nguyen  
**Program:** Applied Artificial Intelligence  
**Institution:** Houston City College (HCC)  
**Course:** ITAI 1378 – Computer Vision

## Course Overview

This repository contains my coursework, laboratory assignments, experiments, and team final project completed for ITAI 1378 – Computer Vision and AI.

Throughout this course, I explored how artificial intelligence systems interpret and process visual information. I started with fundamental image processing techniques and gradually moved into machine learning, neural networks, convolutional neural networks, object detection, image segmentation, vision-language models, and AI-powered visual monitoring.

The course also gave me practical experience working with pretrained models, evaluating model performance, experimenting with computer vision configurations, and developing applications that use AI predictions.

In addition to the required coursework, I completed optional bonus laboratories covering visual AI agents, video object tracking, and model optimization and deployment.

My final team project brought several of these concepts together in a working image classification application called **Smart Recycling Helper**.

## Learning Objectives and Skills

During this course, I developed practical experience in:

- Understanding image representation, pixels, color channels, and image transformations.
- Applying image processing techniques using OpenCV and NumPy.
- Extracting visual features for classical machine learning.
- Building and evaluating image classification models.
- Developing basic neural networks and convolutional neural networks.
- Applying transfer learning with pretrained architectures.
- Performing object detection and image segmentation.
- Experimenting with Vision Transformers and vision-language models.
- Building a visual monitoring agent using perception, reasoning, and action.
- Tracking objects across video frames.
- Benchmarking inference performance and comparing model configurations.
- Building an API for computer vision inference.
- Testing configuration changes and rollback behavior.
- Considering privacy, security, reliability, and human review in AI applications.

## Technologies and Tools

| Category | Technologies |
|---|---|
| Programming | Python |
| Image Processing | OpenCV, Pillow, NumPy |
| Data Analysis | Pandas, Matplotlib |
| Classical Machine Learning | Scikit-learn |
| Deep Learning | PyTorch, Torchvision |
| Neural Networks | CNNs, EfficientNet-B0 |
| Object Detection | YOLOv8, YOLO11 |
| Object Tracking | ByteTrack |
| Image Segmentation | YOLO Segmentation, SAM2 |
| Vision-Language Models | SmolVLM |
| AI Applications | Gradio, FastAPI |
| Development Environment | Google Colab, Jupyter Notebook |
| Version Control | Git, GitHub |

## Laboratory Assignments

The following projects document my practical work throughout the course. Each project includes its original notebook, experiments, outputs, and project-specific documentation where applicable.

### Lab 01 – Exploring Real-World Applications of Computer Vision

**Project type:** Research and technical analysis

Explored real-world computer vision applications through AI-powered smart glasses, focusing on Ray-Ban Meta.

Topics included:

- Image and video capture.
- Multimodal AI capabilities.
- Object detection and optical character recognition.
- Accessibility and hands-free interaction.
- Privacy, battery life, cloud dependency, and low-light limitations.
- Future possibilities involving augmented reality and edge computing.

**Key learning:** Understanding how computer vision moves beyond traditional image classification into real-world interactive applications.

### Lab 02 – Image Processing: From Pixels to Perception

**Project type:** Image processing and experimentation

Explored how digital images are represented and manipulated using Python.

Experiments included:

- RGB and grayscale image representation.
- Brightness and contrast adjustments.
- Convolution and Gaussian blur.
- Sobel edge detection and sharpening.
- Histogram equalization and CLAHE.
- Image scaling, rotation, translation, perspective transformation, and shearing.
- Creative image filters and simulated style-transfer effects.

**Key learning:** Understanding how image processing techniques transform raw pixels into useful visual information.

### Lab 03 – Computer Vision with Classical Machine Learning

**Project type:** Classical machine learning and face recognition

Developed a face-recognition classification experiment using the Olivetti Faces dataset.

Techniques included:

- Image preprocessing.
- Histogram of Oriented Gradients (HOG).
- Local Binary Patterns (LBP).
- Support Vector Machines (SVM).
- Random Forest classification.
- Training and validation comparisons.
- Overfitting analysis and cross-validation.

The dataset contained 400 grayscale face images representing 40 individuals.

**Key learning:** Understanding how handcrafted visual features can be combined with classical machine learning algorithms for image classification.

### Lab 04 – Building a Basic Neural Network

**Project type:** Neural network image classification

Developed a basic fully connected neural network using PyTorch to classify Chihuahua and Muffin images.

Topics included:

- Image loading and preprocessing.
- Flattening image tensors.
- Neural network architecture.
- Training and validation.
- Cross-entropy loss and optimization.
- Accuracy and loss monitoring.
- Prediction visualization.

**Key learning:** Understanding the fundamental structure and training process of neural networks.

### Lab 05 – Convolutional Neural Networks

**Project type:** Deep learning and image classification

Developed a CNN to distinguish Chihuahua and Muffin images.

Experiments included:

- Convolutional layers.
- Pooling and feature extraction.
- Data augmentation.
- Dropout and regularization.
- Adam optimization.
- Training and validation comparisons.
- Experiments with learning rates, training epochs, and fully connected layer size.

One experiment reduced the fully connected layer size from 512 to 128 and reduced the parameter count from approximately 16.87 million to 4.29 million, while achieving 100% validation accuracy in that experiment.

**Key learning:** Understanding how CNN architectures extract visual features and how model configuration affects performance and generalization.

### Lab 06 – Object Detection and Image Segmentation

**Project type:** Object detection and segmentation

Explored pretrained computer vision models for identifying objects and generating segmentation masks.

Technologies included:

- YOLO11 object detection.
- YOLO11 segmentation.
- Meta SAM2.
- PyTorch and OpenCV.

Experiments included detecting people, buses, and other objects in images, generating segmentation masks, and using YOLO detection boxes as prompts for SAM2.

The lab also introduced important evaluation concepts such as Intersection over Union (IoU), precision, recall, and mean Average Precision (mAP).

**Key learning:** Understanding the differences between image classification, object detection, and image segmentation.

### Lab 08 – Vision Transformers and Vision-Language Models

**Project type:** Vision-language model experimentation

Explored pretrained SmolVLM models and their ability to interpret images and answer visual questions.

Experiments included:

- Image patch representation.
- Visual question answering.
- Image descriptions and accessibility alt text.
- Chart interpretation.
- Hallucination testing.
- Agent perception.
- Model deployment and reliability considerations.

The notebook also compared model behavior and examined situations where a vision-language model produced inconsistent or incorrect interpretations.

**Key learning:** Understanding how vision-language models combine visual inputs with language-based reasoning, and why their outputs require verification.

### Lab 09 – Build a Visual Monitoring Agent

<badge color="info">Optional bonus</badge>

**Project type:** Computer vision and AI agents

Developed a basic visual monitoring agent using YOLOv8n and Python.

The system followed a Perception, Reasoning, and Action (PRA) workflow.

Features included:

- Object detection from video frames.
- Confidence-based reasoning.
- Alert generation and logging.
- Short-term memory and cooldown logic.
- Restricted-zone monitoring.
- ReAct-style decision logging.
- Human-review escalation for uncertain detections.

One experiment reduced repeated alerts from 57 to 4 by introducing a five-second cooldown.

**Key learning:** Understanding how an object detector can become part of an agent workflow through reasoning, memory, and actions.

### Lab 10 – Video Analysis and Object Tracking

<badge color="info">Optional bonus</badge>

**Project type:** Video analytics and multi-object tracking

Explored how computer vision systems can track objects across video frames using YOLOv8n and ByteTrack.

Experiments included:

- Person detection in video.
- Multi-object tracking and track IDs.
- Track continuity and fragmentation.
- Restricted-zone monitoring.
- Dwell-time calculations.
- Processing latency measurements.
- Comparing ByteTrack matching configurations.

The experiment demonstrated how changing tracker parameters can affect track fragmentation and downstream measurements.

**Key learning:** Understanding the difference between detecting objects in individual frames and maintaining object tracks over time.

### Lab 11 – Model Optimization and Deployment

<badge color="info">Optional bonus</badge>

**Project type:** Model benchmarking and API deployment

Explored inference optimization and the process of exposing a computer vision model through an API.

Experiments included:

- YOLOv8n inference benchmarking.
- Comparing input resolutions of 640 and 320.
- Median and p95 latency measurements.
- Detection quality comparisons.
- FastAPI application development.
- Image upload validation.
- Health-check endpoints.
- Configuration switching.
- Baseline rollback testing.

The 320-input configuration achieved approximately 3.43 times faster median inference than the 640 baseline, while producing more missed detections and false positives in the experiment.

**Key learning:** Understanding the trade-off between inference speed and detection quality, and why model deployment requires testing, configuration management, and rollback procedures.

## Team Final Project – Smart Recycling Helper

<badge color="success">Course capstone</badge>

**Project type:** Applied computer vision application and image classification

<AsyncImageGroup query={["Smart recycling waste sorting cardboard glass metal paper plastic bins illustration","EfficientNet computer vision waste classification app Gradio interface","recycling material classification six categories cardboard glass metal paper plastic trash"]} aspectRatio="5:4" layout="carousel"/>

**GitHub repository:**  
https://github.com/VI-K13/Final-Smart-Recycling-Helper-ITAI1378

### Project Overview

Smart Recycling Helper is a team-developed computer vision application designed to identify common waste categories from photographs.

Our team used EfficientNet-B0 with transfer learning to classify images into six categories:

1. Cardboard
2. Glass
3. Metal
4. Paper
5. Plastic
6. Trash

We developed a Gradio interface where users can upload a photo or capture an image and receive a predicted category with confidence scores.

The application also includes a 50% confidence threshold. If the highest prediction confidence falls below this threshold, it displays "Not sure."

### Dataset

We used the TrashNet dataset, which originally contained 2,527 images.

After identifying and excluding six images involved in cross-label duplicate conflicts, we used 2,521 images.

| Dataset split | Images |
|---|---:|
| Training | 1,765 |
| Validation | 378 |
| Testing | 378 |
| **Total** | **2,521** |

### Model and Technologies

- EfficientNet-B0.
- Transfer learning.
- PyTorch and Torchvision.
- Google Colab.
- Gradio.
- NumPy, Pandas, and Matplotlib.

### Final Evaluation

| Metric | Blueprint Goal | Final Result |
|---|---:|---:|
| Test accuracy | At least 90% | 88.89% |
| Macro F1 score | At least 0.85 | 0.865 |
| Average GPU inference time | At most 1 second | 0.015 seconds |
| Average CPU inference time | At most 1 second | 0.043 seconds |

The final model correctly classified 336 of 378 held-out test images.

Although accuracy remained slightly below the original 90% target, the project met the macro F1 and inference-time targets.

### Security and Monitoring Features

We also added practical security and monitoring features:

- Password protection for the shared application.
- Google Colab Secrets support.
- SHA-256 model integrity checks.
- EXIF metadata removal from saved demonstration photos.
- Image upload size restrictions.
- Application queue limits.
- Usage reporting and a security checklist.

These additions helped us understand that developing an AI application involves more than training a model. Data privacy, access control, integrity, and monitoring are also important.

### Team Members

- Abraham Barreto
- Tien Manh Nguyen
- Viktoriya Kurmisheva

**Key learning:** Applying computer vision concepts to a complete team project, from dataset preparation and transfer learning to model evaluation, application development, and basic security practices.

## Course Learning Outcomes

Completing this course helped me build a practical understanding of computer vision systems and their development lifecycle.

Some of my most important learning outcomes include:

**1. Image Processing and Representation**

I learned how digital images are represented as numerical data and how image transformations and filters can extract or modify visual information.

**2. Machine Learning and Deep Learning**

I gained experience using handcrafted visual features, classical machine learning algorithms, neural networks, and CNNs for image classification.

**3. Modern Computer Vision Models**

I explored pretrained models for object detection, segmentation, and vision-language tasks.

**4. AI Agents and Video Intelligence**

Through the bonus laboratories, I experimented with visual monitoring agents, object tracking, memory, decision-making, and event detection.

**5. Model Evaluation and Deployment**

I learned how to evaluate models using different metrics, compare inference configurations, build an API, and test rollback behavior.

**6. Responsible AI and Security**

I explored privacy, model reliability, human review, data protection, access control, and monitoring in computer vision applications.

## Repository Structure

```text
ITAI-1378-Computer-Vision/
│
├── README.md
│
├── Lab-01-Real-World-Applications/
│   ├── README.md
│   └── lab notebook or research document
│
├── Lab-02-Image-Processing/
│   ├── README.md
│   └── notebook/
│
├── Lab-03-Classical-ML-Face-Recognition/
│   ├── README.md
│   └── notebook/
│
├── Lab-04-Basic-Neural-Network/
│   ├── README.md
│   └── notebook/
│
├── Lab-05-CNN-Chihuahua-Muffin/
│   ├── README.md
│   └── notebook/
│
├── Lab-06-Object-Detection-Segmentation/
│   ├── README.md
│   └── notebook/
│
├── Lab-08-Vision-Transformers-VLMs/
│   ├── README.md
│   └── notebook/
│
├── Lab-09-Visual-Monitoring-Agent-Bonus/
│   ├── README.md
│   └── notebook/
│
├── Lab-10-Video-Analysis-Tracking-Bonus/
│   ├── README.md
│   └── notebook/
│
├── Lab-11-Model-Optimization-Deployment-Bonus/
│   ├── README.md
│   └── notebook/
│
└── Final-Project-Smart-Recycling-Helper/
    └── GitHub repository link
```

The final team project is maintained in its own GitHub repository:

https://github.com/VI-K13/Final-Smart-Recycling-Helper-ITAI1378

## References and Dataset Sources

- [TrashNet Dataset – Gary Thung and Mindy Yang](https://github.com/garythung/trashnet)
- [PyTorch Documentation](https://pytorch.org/docs/stable/index.html)
- [Torchvision Documentation](https://docs.pytorch.org/vision/stable/index.html)
- [Ultralytics Documentation](https://docs.ultralytics.com/)
- [Hugging Face Documentation](https://huggingface.co/docs)
- [OpenCV Documentation](https://docs.opencv.org/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Gradio Documentation](https://www.gradio.app/docs)

Individual laboratory READMEs contain additional project-specific references and instructions.

## Final Reflection

ITAI 1378 gave me the opportunity to explore computer vision from its fundamental concepts to more advanced AI applications.

I started by understanding pixels, image transformations, and visual features. I then progressed into machine learning, neural networks, CNNs, object detection, segmentation, and vision-language models.

The optional bonus laboratories allowed me to explore additional areas such as visual AI agents, object tracking, and model deployment. My team final project gave me the opportunity to apply these concepts in a working application and consider the practical challenges of building and testing an AI system.

One of my biggest takeaways is that building a useful AI application requires more than selecting a model and achieving a high accuracy score. Data quality, evaluation, reliability, security, privacy, and user experience all matter.

This course strengthened my interest in applied artificial intelligence, computer vision, and AI agent development, and provided practical experience that I can continue building on in future projects.
