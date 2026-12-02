# Lab 03 – Computer Vision with Classical Machine Learning

## Overview

This project demonstrates how traditional computer vision techniques can be combined with classical machine learning algorithms to build a face-recognition classification system.

Using the Olivetti Faces dataset, the notebook explores image feature extraction, classification, model evaluation, and overfitting prevention.

The project compares Histogram of Oriented Gradients (HOG) and Local Binary Patterns (LBP) features using Support Vector Machine (SVM) and Random Forest classifiers.

## Objectives

- Understand the classical machine learning pipeline for computer vision.
- Prepare and explore a face-image dataset.
- Extract visual features using HOG and LBP.
- Implement SVM and Random Forest classifiers.
- Compare model performance using training and validation accuracy.
- Understand overfitting and generalization.
- Apply cross-validation for model evaluation.
- Select a model based on validation performance.

## Dataset

**Olivetti Faces Dataset**

- 400 grayscale face images.
- 40 individuals.
- 10 images per individual.
- Image resolution: 64 × 64 pixels.

The dataset is accessed through scikit-learn's `fetch_olivetti_faces()` function.

Dataset information: https://scikit-learn.org/stable/datasets/real_world.html#the-olivetti-faces-dataset

## Methodology

### 1. Data Preparation

The dataset was divided into three subsets:

- Training: 240 images (60%)
- Validation: 80 images (20%)
- Testing: 80 images (20%)

### 2. Feature Extraction

**Histogram of Oriented Gradients (HOG)**

Extracts edge and gradient information to represent facial structure and shape.

- Original image: 4,096 pixel values.
- HOG representation: 1,764 features.

**Local Binary Patterns (LBP)**

Captures local texture patterns using a compact histogram representation.

- LBP representation: 10 features.

### 3. Classification Algorithms

Two classical machine learning algorithms were implemented:

- Support Vector Machine (SVM)
- Random Forest Classifier

Each algorithm was evaluated using HOG and LBP features.

### 4. Overfitting Analysis

The project demonstrates how complex models can achieve perfect training accuracy without necessarily generalizing equally well to unseen data.

A five-fold cross-validation experiment was also performed to examine model performance across different training and validation subsets.

## Experimental Results

| Model | Training Accuracy | Validation Accuracy |
|---|---:|---:|
| SVM + HOG | 100.0% | 96.3% |
| SVM + LBP | 57.1% | 41.2% |
| Random Forest + HOG | 100.0% | 88.7% |
| Random Forest + LBP | 100.0% | 38.8% |

**Selected Model: SVM + HOG**

SVM combined with HOG achieved the highest validation accuracy of 96.3%, with an overfitting gap of approximately 3.7 percentage points.

It was selected as the best-performing combination among the four experiments.

Note: The notebook's held-out test-set evaluation remains to be completed.

## Additional Experiments

### Overfitting Demonstration

A complex Random Forest model achieved:

- Training accuracy: 100%
- Validation accuracy: 92.5%
- Performance gap: 7.5 percentage points.

### Cross-Validation

A more constrained Random Forest model using HOG features was evaluated using five-fold cross-validation.

- Mean cross-validation accuracy: 77.9%
- Standard deviation: 7.5%

These experiments demonstrate why validation performance and generalization matter when selecting machine learning models.

## Key Findings

- HOG provided stronger face-recognition performance than LBP in this experiment.
- SVM performed better than Random Forest with both tested feature representations.
- Perfect training accuracy does not guarantee strong generalization.
- Cross-validation provides additional insight into model performance.
- Feature extraction plays an important role in classical computer vision systems.

## Technologies Used

- Python
- OpenCV
- NumPy
- Matplotlib
- Seaborn
- scikit-learn
- scikit-image
- Google Colab
- Jupyter Notebook

## How to Run

1. Open the `.ipynb` file in Google Colab.
2. Install or verify the required libraries.
3. Execute the notebook cells sequentially.
4. Allow scikit-learn to download the Olivetti Faces dataset.
5. Review the generated visualizations, model comparisons, and evaluation results.

## Learning Outcomes

This project provided practical experience with classical computer vision, feature engineering, supervised classification, model evaluation, and overfitting analysis.

It established a foundation for understanding how traditional machine learning techniques can be applied to image recognition problems.

