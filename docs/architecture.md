# System Architecture

## 1. Overview

The proposed system is an AI-driven retinal image analysis and explainable screening system designed to classify the severity of Diabetic Retinopathy (DR) from retinal fundus images.

The system uses a deep learning model based on EfficientNet-B0 and a Grad-CAM visualization technique to provide a visual explanation of the model's prediction.

## 2. System Pipeline

The system follows these stages:

1. Retinal fundus image upload
2. Image validation
3. Image preprocessing
4. Deep learning classification
5. Severity prediction
6. Explainability visualization
7. Result presentation

## 3. Architecture Components

### 3.1 Image Input

The user uploads a retinal fundus image through the web interface. The system accepts supported image formats such as JPG, JPEG and PNG.

### 3.2 Image Validation

The uploaded image is checked for:
- Supported image format
- Valid image content
- Successful image loading

### 3.3 Preprocessing

The image is prepared for model input through:
- RGB conversion
- Resizing to 224 × 224 pixels
- Normalization using the selected pretrained model's normalization parameters

Training-time augmentation will be applied separately during model training.

### 3.4 Deep Learning Model

EfficientNet-B0 will be used as the baseline classification model through transfer learning.

The model will be adapted to classify retinal images into five DR severity categories.

### 3.5 Classification Output

The model will generate a predicted severity grade and class probability scores.

The five classes are:

- Grade 0: No DR
- Grade 1: Mild DR
- Grade 2: Moderate DR
- Grade 3: Severe DR
- Grade 4: Proliferative DR

### 3.6 Explainability

Grad-CAM will be used to generate heatmap visualizations of image regions that influence the model's prediction.

These heatmaps will help users interpret model behavior but will not be treated as clinical evidence of lesions.

### 3.7 User Interface

The system interface will be developed using Streamlit.

The interface will allow users to:
- Upload retinal images
- View predicted DR severity
- View probability scores
- View Grad-CAM visualizations

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Deep learning | PyTorch |
| Baseline model | EfficientNet-B0 |
| Image processing | OpenCV, Pillow |
| Data handling | NumPy, Pandas |
| Evaluation | Scikit-learn |
| Explainability | Grad-CAM |
| Web interface | Streamlit |
| Version control | Git and GitHub |

## 5. System Flow

Retinal Image Upload → Validation → Preprocessing → EfficientNet-B0 → Classification → Grad-CAM → Result Display

## 6. Evaluation

The model will be evaluated using:
- Accuracy
- Precision
- Recall (Sensitivity)
- Specificity
- F1-score
- Confusion matrix

Class-wise and macro-averaged metrics will also be considered.

## 7. Limitations and Safety

- The system is an academic research prototype.
- Predictions may be affected by image quality and dataset limitations.
- Grad-CAM does not confirm the presence of specific retinal lesions.
- The system is not intended to replace ophthalmologists or professional medical diagnosis.

## 8. System Architecture Diagram

```mermaid
flowchart TD
    A[User Uploads Retinal Image] --> B[Image Validation]
    B --> C[Preprocessing]
    C --> D[EfficientNet-B0 Model]
    D --> E[5-Class DR Prediction]
    E --> F[Class Probabilities]
    E --> G[Grad-CAM Explanation]
    F --> H[Streamlit Results Dashboard]
    G --> H
```