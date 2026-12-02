# Lab 04 – Chihuahua or Muffin Image Classification

## Overview

This project explores the fundamentals of deep learning through a binary image-classification task using PyTorch.

The objective is to train a neural network to distinguish between two visually different image categories: Chihuahuas and muffins.

The workshop covers the complete introductory deep-learning workflow, including image preprocessing, dataset loading, neural network construction, model training, and prediction visualization.

## Objectives

- Understand the fundamentals of neural networks.
- Prepare image datasets for deep learning.
- Convert images into normalized PyTorch tensors.
- Organize datasets using ImageFolder and DataLoader.
- Implement a fully connected neural network.
- Understand forward propagation and backpropagation.
- Train a classifier using CrossEntropyLoss and SGD.
- Evaluate model performance using validation accuracy.
- Visualize individual image predictions and confidence scores.

## Dataset

The project uses a small image dataset containing:

| Dataset | Number of Images |
|---|---:|
| Training | 120 |
| Validation | 30 |
| Total | 150 |

Two classification categories:
- Chihuahua
- Muffin

Images are resized to 224 × 224 pixels and normalized before being passed into the neural network.

The original dataset is provided through the workshop repository.

## Model Architecture

A basic fully connected neural network was implemented using PyTorch.

| Layer | Neurons |
|---|---:|
| Input | 150,528 |
| Hidden Layer 1 | 128 |
| Hidden Layer 2 | 64 |
| Hidden Layer 3 | 32 |
| Output | 2 |

The input consists of flattened RGB image values.

## Training Configuration

- Framework: PyTorch
- Loss function: CrossEntropyLoss
- Optimizer: Stochastic Gradient Descent (SGD)
- Learning rate: 0.1
- Batch size: 32
- Training epochs: 3
- Image size: 224 × 224

## Experimental Results

| Epoch | Training Accuracy | Validation Accuracy |
|---|---:|---:|
| 1 | 54.17% | 70.00% |
| 2 | 65.00% | 83.33% |
| 3 | 88.33% | 83.33% |

Final validation loss: 0.5356.

The model achieved 83.33% validation accuracy after three training epochs.

## Key Findings

- Image preprocessing is essential before feeding visual data into a neural network.
- PyTorch datasets and DataLoaders simplify image organization and batch processing.
- Backpropagation and gradient-based optimization allow neural networks to learn from training examples.
- Validation accuracy helps evaluate performance on images not used for training.
- Prediction confidence does not guarantee that an individual prediction is correct.
- Small datasets make evaluation less stable and can limit generalization.

## Future Improvements

Potential improvements include:

- Increasing the size and diversity of the dataset.
- Applying data augmentation.
- Experimenting with additional epochs and learning rates.
- Testing different network architectures.
- Implementing Convolutional Neural Networks (CNNs).
- Exploring transfer learning using pretrained models.

## Technologies Used

- Python
- PyTorch
- Torchvision
- NumPy
- Matplotlib
- Pillow (PIL)
- tqdm
- Google Colab
- Jupyter Notebook

## How to Run

1. Open the Jupyter notebook in Google Colab.
2. Clone or access the original workshop repository.
3. Install the required dependencies.
4. Execute the notebook cells sequentially.
5. Review the training results and validation prediction visualizations.

## Learning Outcomes

This workshop provided practical experience with the fundamentals of deep learning and image classification.

It strengthened understanding of neural network architecture, image preprocessing, tensor operations, model optimization, validation, and prediction visualization.

The project also introduced the differences between fully connected neural networks and CNNs, providing a foundation for more advanced computer vision applications.

## Project Files

- `workshop_1.ipynb` – Original PyTorch implementation.
- `L04_TienManhNguyen_ITAI_1378.pdf` – Reflective journal and learning outcomes.
