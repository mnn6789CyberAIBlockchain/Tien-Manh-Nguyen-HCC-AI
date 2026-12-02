# Lab 02 – Image Processing: From Pixels to Perception

## Overview

This laboratory explores fundamental digital image processing techniques using Python. It demonstrates how computers represent images as numerical matrices and how traditional computer vision operations can manipulate, enhance, and transform visual information.

The notebook implements image processing techniques using OpenCV, NumPy, Pillow, and Matplotlib in Google Colab.

## Objectives

- Understand digital image representation using numerical matrices.
- Separate RGB channels and convert images to grayscale.
- Implement brightness and contrast adjustments.
- Apply convolution filters for blurring, sharpening, and edge detection.
- Perform histogram equalization and CLAHE.
- Apply geometric image transformations.
- Combine multiple operations to create artistic effects.
- Explore how traditional image processing concepts relate to modern AI image tools.

## Implementation

### 1. Digital Image Fundamentals
- Image dimensions and pixel values
- RGB channel separation
- Grayscale conversion

### 2. Basic Image Operations
- Brightness adjustment
- Contrast adjustment
- Pixel intensity analysis

### 3. Neighborhood Operations
- Gaussian-like blur kernel
- Sobel horizontal and vertical edge detection
- Image sharpening
- Convolution using OpenCV

### 4. Advanced Image Processing
- Histogram analysis
- Histogram equalization
- Contrast Limited Adaptive Histogram Equalization (CLAHE)

### 5. Geometric Transformations
- Scaling
- Rotation
- Translation
- Perspective transformation
- Shearing

### 6. Creative Image Effects
- Vintage effect
- Dramatic effect
- Soft glow
- Instagram-style filter

### 7. Connection to AI Image Processing

A traditional image-processing demonstration explores edge detection, texture analysis, and color transformations to illustrate concepts related to AI-based style transfer.

This is a conceptual simulation using manually designed operations, rather than a trained neural network.

## Personal Experiments

Three additional experiments investigate how changing image-processing parameters affects visual results.

| Experiment | Variables | Measurement |
|---|---|---|
| Contrast comparison | 0.5, 1.0, 1.5, 2.0 | Pixel standard deviation |
| Blur comparison | 3×3, 7×7, 15×15, 25×25 | Laplacian variance |
| Rotation comparison | 15°, 30°, 45°, 60° | Percentage of black pixels |

### Key Findings

- Increasing the contrast factor increased the measured pixel standard deviation in the tested image.
- Increasing Gaussian blur kernel size reduced image sharpness, as measured by Laplacian variance.
- Rotation experiments demonstrated how geometric transformations affect image placement within a fixed-size canvas.

## Technologies Used

- Python
- OpenCV (cv2)
- NumPy
- Pillow (PIL)
- Matplotlib
- Google Colab
- Jupyter Notebook

## Dataset and Image Sources

The notebook uses a sample image downloaded through its image acquisition section, with an optional user-uploaded image workflow.

The image source and download instructions are provided in the notebook.

## How to Run

1. Open the notebook using Google Colab.
2. Install or verify the required Python packages.
3. Execute the setup and image acquisition cells.
4. Run all cells sequentially.
5. Review the generated visualizations and experiment measurements.

## Key Learning Outcomes

This lab developed practical experience with digital image representation, pixel manipulation, convolution, image enhancement, geometric transformations, and visual analysis.

It also established a foundation for understanding how traditional computer vision techniques relate to more advanced AI-based image processing systems.
