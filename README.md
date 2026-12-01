# AI-Driven Retinal Image Analysis and Explainable Screening System for Early Detection of Diabetic Retinopathy

## About the Project

This project aims to develop an AI-driven retinal image analysis system to support the early screening of Diabetic Retinopathy (DR) using retinal fundus images. It uses deep learning for image classification and explainable AI techniques to provide visual insights into the model's predictions.

The system is designed as an academic research prototype and is not intended to replace professional medical diagnosis.

## Objectives

- Classify retinal fundus images into five Diabetic Retinopathy severity grades.
- Use transfer learning with EfficientNet-B0.
- Preprocess retinal images for model input.
- Generate visual explanations using Grad-CAM.
- Develop a simple interactive interface using Streamlit.
- Evaluate the model using classification metrics.

## DR Classification Classes

| Grade | Description |
|---|---|
| 0 | No DR |
| 1 | Mild DR |
| 2 | Moderate DR |
| 3 | Severe DR |
| 4 | Proliferative DR |

## Proposed System Architecture

Retinal Image Upload → Image Preprocessing → EfficientNet-B0 Classification → DR Severity Prediction → Grad-CAM Visualization → Results Interface

## Technology Stack

- Python
- PyTorch
- EfficientNet-B0
- OpenCV
- Pillow
- NumPy
- Pandas
- Scikit-learn
- Streamlit
- Grad-CAM

## Project Structure

```text
diabetic-retinopathy-ai/
├── app/
├── src/
├── configs/
├── notebooks/
├── tests/
├── docs/
├── data/
├── models/
└── outputs/
```

## Evaluation Metrics

- Accuracy
- Precision
- Recall (Sensitivity)
- Specificity
- F1-score
- Confusion Matrix

## Explainability

Grad-CAM will be used to generate heatmaps highlighting image regions that influence the model's predictions. These visualizations are intended for research interpretation and do not confirm the presence of specific retinal lesions.

## Disclaimer

This project is an educational and research prototype. Its predictions and visualizations are not medical advice or a clinical diagnosis.

## Project Status

Currently in the architecture planning and project setup phase.
