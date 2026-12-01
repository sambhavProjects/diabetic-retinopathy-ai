
import torch
from pytorch_grad_cam import GradCAM
from pytorch_grad_cam.utils.model_targets import ClassifierOutputTarget
from pytorch_grad_cam.utils.image import show_cam_on_image
import numpy as np


def generate_gradcam(model, input_tensor, target_class):
    """
    Generate a Grad-CAM heatmap for the predicted DR class.

    Args:
        model: Trained EfficientNet-B0 model.
        input_tensor: Preprocessed image tensor.
        target_class: Predicted class index.

    Returns:
        Grad-CAM visualization as an image array.
    """

    # Select the final convolutional layer of EfficientNet-B0
    target_layers = [model.features[-1]]

    # Define the class we want to explain
    targets = [ClassifierOutputTarget(target_class)]

    # Generate Grad-CAM
    with GradCAM(
        model=model,
        target_layers=target_layers
    ) as cam:

        grayscale_cam = cam(
            input_tensor=input_tensor,
            targets=targets
        )[0]

    # Convert tensor to image format
    input_image = input_tensor[0].cpu().numpy().transpose(1, 2, 0)

    # Reverse ImageNet normalization
    mean = np.array([0.485, 0.456, 0.406])
    std = np.array([0.229, 0.224, 0.225])

    input_image = input_image * std + mean
    input_image = np.clip(input_image, 0, 1)

    # Create visualization
    visualization = show_cam_on_image(
        input_image.astype(np.float32),
        grayscale_cam,
        use_rgb=True
    )

    return visualization
