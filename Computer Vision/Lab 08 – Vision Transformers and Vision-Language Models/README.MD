# Lab 08 – Vision Transformers and Vision-Language Models

## Overview

This project explores Vision Transformers (ViTs) and Vision-Language Models (VLMs) through practical experiments using Hugging Face's SmolVLM.

The notebook demonstrates how AI models can interpret visual information, answer questions about images, perform multiple tasks through prompting, read charts, generate accessibility descriptions, and identify potential hallucinations.

The project also includes a practical reliability audit to evaluate whether a small VLM is suitable for a real-world accessibility application.

## Objectives

- Understand how Vision Transformers process images through patches.
- Visualize image patch grids at different resolutions.
- Load and run an open-weight Vision-Language Model.
- Perform visual question answering.
- Use prompts to perform image classification, counting, and description.
- Generate accessibility alt text.
- Evaluate document and chart understanding.
- Identify hallucinations and unsupported visual claims.
- Compare different VLM model sizes.
- Audit model reliability for a potential workplace application.

## Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- SmolVLM-500M-Instruct
- SmolVLM-256M-Instruct
- Pillow (PIL)
- NumPy
- Matplotlib
- Google Colab
- NVIDIA Tesla T4 GPU

## Models

### SmolVLM-500M-Instruct

The primary model used for image understanding, visual question answering, chart interpretation, and accessibility experiments.

### SmolVLM-256M-Instruct

A smaller model used in an additional experiment to compare response quality and detail against the 500M model.

## Implementation

### 1. Vision Transformer Patch Visualization

A 384 × 384 image was divided into different patch configurations:

- 48 × 48 patches: 64 total patches.
- 96 × 96 patches: 16 total patches.

The experiment demonstrates how patch size affects the amount of visual information represented in each patch and the number of image tokens processed.

### 2. Visual Question Answering

The SmolVLM-500M model was used to answer questions about an image, including:

- Object identification.
- Color and position.
- Visual descriptions.
- Basic reasoning about visible content.

### 3. One Model, Multiple Tasks

Different prompts were used to make the same VLM perform:

- Image classification.
- Object counting.
- Visual description.

This demonstrates how prompt engineering can adapt one model to different visual tasks.

### 4. Accessibility Alt Text

Two images were tested using weak and professional prompting strategies.

The professional prompt emphasized:
- Concise descriptions.
- Important visible details.
- Screen-reader accessibility.
- Avoiding unsupported assumptions.

### 5. Chart Understanding

A custom sales chart was created with known values.

| Month | Sales |
|---|---:|
| January | 120 |
| February | 95 |
| March | 140 |
| April | 180 |
| May | 165 |
| June | 210 |

The model answered four questions about the chart and achieved 2 correct answers out of 4.

**Observed accuracy: 50%.**

The model correctly identified the highest-sales month and March's sales value but made mistakes when calculating numerical differences.

### 6. Hallucination Testing

Two false-premise questions were tested against the cat image and sales chart.

The model passed three of four tests but accepted a false assumption about declining sales after June.

This demonstrated the risk of hallucinations when a model follows misleading prompts instead of verifying visual evidence.

### 7. Agent Perception Preview

The notebook explored how a VLM can be prompted to provide a situation description and recommended action.

This experiment introduced the perception component of an AI agent workflow.

## Independent Deployment Audit

### Scenario: Accessibility Alt Text

A practical audit was conducted to evaluate SmolVLM for generating accessibility descriptions for a community organization's photo library.

Three images were tested:
- Cat photograph.
- Car photograph.
- Sales chart.

Each image was evaluated using three differently worded prompts.

### Audit Findings

**Cat image:** The model produced relatively consistent descriptions.

**Car image:** Responses were inconsistent. The model identified a specific vehicle, returned an unrelated parking-permit description, and provided another description mentioning a tag number.

**Sales chart:** The model identified the highest and lowest sales months correctly in two responses but incorrectly associated several other months with sales values in one response.

### Deployment Recommendation

**Deploy with human review.**

The model demonstrated useful accessibility capabilities but was not sufficiently reliable for unsupervised publication.

Incorrect descriptions could mislead people who depend on screen readers. Human reviewers should verify important details and correct unsupported claims before captions are published.

## Additional Bonus Experiments

### Bonus A – Model Size Comparison

Compared SmolVLM-256M-Instruct against the original SmolVLM-500M-Instruct.

The smaller model successfully identified the cat but produced less detailed and less specific responses in some cases.

### Bonus B – Receipt Reader

Created a custom receipt using Pillow and tested the model's ability to extract financial information.

Ground-truth results:
- Receipt total: $9.75.
- Bread price: $2.50.

The model correctly extracted both values.

### Bonus C – Patch Size Probe

Used a 96-pixel patch grid to investigate whether the model could read a small detail on a car image.

The model returned the license plate characters as MCP-907. This result was identified as requiring manual verification.

## Key Findings

- Vision Transformers represent images using patches.
- Smaller patches preserve more local detail but increase the number of tokens.
- VLMs can perform different tasks through prompt changes.
- Professional prompts can improve the structure and usefulness of generated descriptions.
- Visual recognition does not guarantee accurate numerical reasoning.
- Models can accept false assumptions and produce hallucinations.
- Smaller models can offer practical local inference but may sacrifice response detail.
- Ground-truth testing is essential when evaluating model reliability.
- Human review remains important for accessibility applications where incorrect information can affect users.

## How to Run

1. Open the notebook in Google Colab.
2. Select a GPU runtime, preferably NVIDIA T4.
3. Install the required Transformers and Accelerate packages.
4. Run the setup cells.
5. Allow the model weights to download.
6. Provide the required car image as `my_car.jpg` when prompted by the notebook workflow.
7. Execute the remaining cells sequentially.
8. Review the model responses, experiments, and audit findings.

The primary model is downloaded from Hugging Face:

https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct

The smaller comparison model:

https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct

## Learning Outcomes

This laboratory provided practical experience with Vision Transformers, Vision-Language Models, multimodal inference, prompt engineering, visual question answering, accessibility, and AI reliability evaluation.

It also developed an important professional skill: evaluating an AI system based on evidence rather than assuming that a convincing response is necessarily correct.

## Project Files

- `L08_NGUYEN_TIEN_ITAI1378.ipynb` – Complete implementation, experiments, reflections, and deployment audit.
