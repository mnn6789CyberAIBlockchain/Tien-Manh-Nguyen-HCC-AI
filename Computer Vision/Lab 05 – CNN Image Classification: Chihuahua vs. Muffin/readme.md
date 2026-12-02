# Lab 05 – CNN Image Classification: Chihuahua vs. Muffin

## Overview

This project implements a Convolutional Neural Network (CNN) using PyTorch to classify images into two categories: Chihuahuas and muffins.

Building upon the traditional neural network introduced in Lab 04, this workshop explores how convolutional layers learn spatial features from images, including edges, textures, and patterns.

The project also investigates how changes in training parameters and model architecture affect classification performance.

## Objectives

- Understand the fundamentals of convolutional neural networks.
- Implement convolutional and pooling layers.
- Apply image preprocessing and data augmentation.
- Train a CNN using PyTorch.
- Evaluate classification performance using training and validation metrics.
- Investigate overfitting and generalization.
- Compare different model configurations through controlled experiments.
- Understand the relationship between model complexity and performance.

## Dataset

**Chihuahua vs. Muffin Image Dataset**

| Dataset | Images |
|---|---:|
| Training | 120 |
| Validation | 30 |
| Total | 150 |

Classification categories:
- Chihuahua
- Muffin

Images are resized to 128 × 128 pixels and normalized before training.

The original workshop repository is available at:

https://github.com/patitimoner/workshop-chihuahua-vs-muffin

## Model Architecture

The CNN contains three convolutional layers followed by fully connected classification layers.

### Convolutional Layers

| Layer | Filters |
|---|---:|
| Conv2D – Layer 1 | 32 |
| Conv2D – Layer 2 | 64 |
| Conv2D – Layer 3 | 128 |

Each convolutional layer uses ReLU activation and max pooling.

### Classification Layers

The baseline classifier includes:
- Fully connected layer: 512 neurons
- ReLU activation
- Dropout: 0.5
- Output layer: 2 classes

## Training Configuration

- Framework: PyTorch
- Optimizer: Adam
- Learning rate: 0.001
- Loss function: CrossEntropyLoss
- Batch size: 32
- Training epochs: 10
- Image resolution: 128 × 128
- Data augmentation: Random horizontal flip and rotation

## Baseline Results

| Metric | Result |
|---|---:|
| Best validation accuracy | 96.67% |
| Final validation accuracy | 80.00% |
| Final training accuracy | 99.17% |
| Final validation loss | 0.3862 |

The baseline model achieved 96.67% validation accuracy during training, although its final validation accuracy decreased to 80.00%.

This demonstrated the importance of monitoring validation performance throughout training.

## Additional Experiments

Three controlled experiments investigated how different model configurations affected performance.

### Experiment 1 – Reduced Training Epochs

The number of training epochs was reduced from 10 to 5.

- Best validation accuracy: 96.67%
- Final validation accuracy: 70.00%
- Training time: 2.63 seconds

### Experiment 2 – Reduced Learning Rate

The learning rate was reduced from 0.001 to 0.0001.

- Best validation accuracy: 96.67%
- Final validation accuracy: 93.33%
- Final training accuracy: 98.33%
- Training time: 4.76 seconds

The smaller learning rate produced a more gradual training process and better final validation performance than the baseline.

### Experiment 3 – Smaller Fully Connected Layer

The first fully connected layer was reduced from 512 to 128 neurons.

- Best validation accuracy: 100.00%
- Final validation accuracy: 100.00%
- Final training accuracy: 90.00%
- Training time: 4.36 seconds

Trainable parameters decreased from 16,872,002 to 4,287,938, representing an approximately 74.6% reduction.

## Overall Experiment Comparison

| Configuration | Best Validation | Final Validation |
|---|---:|---:|
| Baseline | 96.67% | 80.00% |
| Reduced Epochs | 96.67% | 70.00% |
| Reduced Learning Rate | 96.67% | 93.33% |
| Smaller Fully Connected Layer | 100.00% | 100.00% |

Note: These results are from a small validation dataset of 30 images. They represent the observed experimental outcomes and should not be interpreted as guaranteed performance on unseen real-world images.

## Key Findings

- CNNs can automatically learn spatial features from images.
- Convolutional and pooling layers help extract increasingly complex visual patterns.
- Data augmentation introduces additional variation during training.
- Learning rate changes influence the speed and behavior of optimization.
- Reducing model complexity can sometimes improve validation performance.
- Training accuracy alone is insufficient for evaluating generalization.
- Small validation datasets can produce noticeable accuracy fluctuations.

## Technologies Used

- Python
- PyTorch
- Torchvision
- NumPy
- Matplotlib
- tqdm
- Google Colab
- Jupyter Notebook

## How to Run

1. Open the `.ipynb` notebook using Google Colab.
2. Clone the original workshop repository or provide the dataset in the expected folder structure.
3. Install the required Python packages.
4. Execute the notebook cells sequentially.
5. Review the training results, prediction visualizations, and experimental comparisons.

## Learning Outcomes

This project strengthened practical understanding of convolutional neural networks, image preprocessing, data augmentation, model training, optimization, and performance evaluation.

The controlled experiments also demonstrated how architecture and hyperparameter adjustments influence model behavior and computational efficiency.

## Project Files

- `L05_Tien_Manh_Nguyen_CNN_1_Chihuahua_or_Muffin.ipynb` – Complete CNN implementation and experimental analysis.
- `Lab05_Tien_Manh_Nguyen_ITAI_1378.pdf` – Reflective journal documenting technical learning and experimental findings.

## Acknowledgments

The original workshop concept and code are credited to DeepSense.ai and the original workshop contributors. This notebook includes additional experiments and analysis.
