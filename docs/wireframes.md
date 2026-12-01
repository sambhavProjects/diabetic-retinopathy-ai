# UI/UX Wireframe Design

## 1. Overview

This document describes the proposed user interface and user experience for the AI-Driven Retinal Image Analysis and Explainable Screening System for Early Detection of Diabetic Retinopathy.

The interface will be designed to be simple, understandable and easy to use.

The application will contain three primary screens.

## 2. Screen 1 — Image Upload

### Purpose
Allow users to upload a retinal fundus image for analysis.

### Proposed Layout
- Application title and brief description at the top.
- Image upload area in the center.
- Supported image formats: JPG, JPEG and PNG.
- Preview of the uploaded image.
- Analyze button.
- Disclaimer indicating that the system is a research prototype.

### Wireframe

```text
+--------------------------------------------------+
|   Diabetic Retinopathy AI Screening System        |
|--------------------------------------------------|
|                                                  |
|    Upload a Retinal Fundus Image                 |
|                                                  |
|       [ Browse / Upload Image ]                   |
|                                                  |
|       [ Image Preview Area ]                     |
|                                                  |
|               [ Analyze Image ]                  |
|                                                  |
|   Research prototype - not a diagnosis           |
+--------------------------------------------------+
```

## 3. Screen 2 — Prediction Results

### Purpose
Display the predicted diabetic retinopathy severity grade.

### Proposed Layout
- Uploaded image.
- Predicted DR grade.
- Severity description.
- Class probability scores for all five classes.
- Button to view explainability.
- Disclaimer.

### Wireframe

```text
+--------------------------------------------------+
|              Prediction Results                  |
|--------------------------------------------------|
|                                                  |
|        [ Uploaded Retinal Image ]                |
|                                                  |
|        Predicted Grade: 2                        |
|        Severity: Moderate DR                     |
|                                                  |
|        Class Probability Scores                   |
|        Grade 0:  5%                              |
|        Grade 1: 10%                              |
|        Grade 2: 70%                              |
|        Grade 3: 10%                              |
|        Grade 4:  5%                              |
|                                                  |
|        [ View Explanation ]                       |
|                                                  |
+--------------------------------------------------+
```

The probability values shown above are illustrative examples only, not actual model predictions.

## 4. Screen 3 — Explainability

### Purpose
Provide a visual explanation of the model's prediction using Grad-CAM.

### Proposed Layout
- Original retinal image.
- Grad-CAM heatmap.
- Brief explanation of the visualization.
- Option to return to results.

### Wireframe

```text
+--------------------------------------------------+
|              Model Explanation                   |
|--------------------------------------------------|
|                                                  |
|      [ Original Retinal Image ]                  |
|                                                  |
|      [ Grad-CAM Heatmap Image ]                  |
|                                                  |
|   Heatmap shows regions influencing the          