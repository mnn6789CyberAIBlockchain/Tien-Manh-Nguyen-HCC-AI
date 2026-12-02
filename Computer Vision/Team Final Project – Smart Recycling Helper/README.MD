# Team Final Project – Smart Recycling Helper

## Overview

Smart Recycling Helper is a team-based computer vision project developed for ITAI 1378 – Computer Vision and AI.

The project explores how artificial intelligence can make waste sorting easier by identifying the visual category of an item from a photograph.

We developed an image classification application using EfficientNet-B0 and transfer learning. The model recognizes six waste categories: cardboard, glass, metal, paper, plastic, and trash.

Users can upload an image or take a photo through a Gradio interface. The application displays the predicted category, confidence score, and scores for all six categories. When the highest prediction confidence is below 50%, the application displays "Not sure" rather than presenting an uncertain result as reliable.

This is an educational proof of concept. It identifies visual waste categories but does not determine whether a particular item is accepted by local recycling programs or operate a physical sorting machine.

## Team Members

- Abraham Barreto
- Tien Manh Nguyen
- Viktoriya Kurmisheva

## Problem Statement

People may find it difficult to distinguish recyclable materials, particularly when different materials have similar visual appearances.

Our project investigates whether a computer vision model can classify common waste materials from photographs and provide an accessible interface for users to test predictions.

## Dataset

We used the TrashNet dataset created by Gary Thung and Mindy Yang.

The original dataset contains 2,527 images across six categories. We checked the images for readability and exact duplicates, then excluded six images involved in cross-label duplicate conflicts.

The resulting dataset contained 2,521 usable images.

| Split | Images |
|---|---:|
| Training | 1,765 |
| Validation | 378 |
| Testing | 378 |
| **Total** | **2,521** |

The dataset was split using stratification to preserve the distribution of the six categories.

Dataset source: https://github.com/garythung/trashnet

## Technical Approach

We used transfer learning with EfficientNet-B0 and pretrained ImageNet weights.

The training process used two stages:

1. Training a new six-class classification head while keeping the pretrained feature extractor frozen.
2. Fine-tuning the final feature blocks with smaller learning rates.

We applied image augmentation to training data and used validation macro F1 to select the best model checkpoint.

The final model was evaluated on a separate held-out test set.

## Technologies Used

- Python
- PyTorch
- Torchvision
- EfficientNet-B0
- Transfer Learning
- OpenCV
- NumPy
- Pandas
- Scikit-learn
- Matplotlib
- Gradio
- Google Colab

## Final Results

| Metric | Blueprint Target | Final Result |
|---|---:|---:|
| Test accuracy | At least 90% | 88.89% |
| Macro F1 | At least 0.85 | 0.865 |
| Average GPU inference time | At most 1 second | 0.015 seconds |
| Average CPU inference time | At most 1 second | 0.043 seconds |

The final model correctly classified 336 of the 378 test images.

It met the macro F1 and inference-time targets, while test accuracy remained slightly below the original 90% goal.

The Trash category was one of the most challenging classes, with a test recall of approximately 57.1%. The confusion matrix and prediction examples helped us identify these weaknesses.

## Application Features

- Upload a photo or capture one through a webcam.
- Predict one of six waste categories.
- Display confidence and scores for all categories.
- Display "Not sure" when confidence is below 50%.
- Save demonstration examples and prediction records.
- Provide a simple interface using Gradio.

The application is intended to assist with visual category identification, not replace local recycling guidance.

## Security and Monitoring

We added practical safeguards inspired by enterprise security concepts:

- Password protection for the shared demonstration interface.
- Google Colab Secrets support for credentials.
- SHA-256 fingerprinting to check model-file integrity.
- Removal of hidden EXIF information from saved demonstration photos.
- A 10 MB upload limit.
- A maximum waiting queue size of 20.
- A security checklist and usage report.

These features demonstrate basic security and monitoring practices in a classroom prototype. They do not represent a complete production security architecture.

## My Contribution and Learning

As a team member, I worked on the project notebook, model and application understanding, testing, and final presentation preparation.

This project strengthened my understanding of transfer learning, image classification, dataset preparation, model evaluation, application testing, and the practical security considerations involved in deploying an AI application.

It also helped me understand that model accuracy alone does not determine whether an application is useful. Testing errors, recognizing uncertainty, protecting uploaded data, and explaining limitations are all important parts of responsible AI development.

## Limitations and Future Improvements

Potential future work includes:

- Collecting more images under different lighting and background conditions.
- Improving recognition of underrepresented categories such as trash.
- Expanding testing beyond the original TrashNet dataset.
- Improving uncertainty handling and prediction explanations.
- Adding location-aware recycling guidance using verified local rules.
- Improving deployment security and monitoring.

## Repository

GitHub: https://github.com/VI-K13/Final-Smart-Recycling-Helper-ITAI1378

The repository includes the project notebook, documentation, AI usage log, evaluation metrics, and visualization results.
