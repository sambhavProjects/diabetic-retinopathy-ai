
import torch
from torchvision import transforms


def predict_image(model, image, device="cpu"):
    """
    Predict diabetic retinopathy severity from a retinal image.

    Args:
        model: Trained DR classification model.
        image: PIL image.
        device: CPU or GPU device.

    Returns:
        Predicted class and class probabilities.
    """

    # Convert image to RGB
    image = image.convert("RGB")

    # Prepare image for the model
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225]
        )
    ])

    image_tensor = transform(image).unsqueeze(0)

    # Move image and model to the selected device
    model = model.to(device)
    image_tensor = image_tensor.to(device)

    # Set model to evaluation mode
    model.eval()

    # Make prediction
    with torch.no_grad():
        outputs = model(image_tensor)
        probabilities = torch.softmax(outputs, dim=1)

    # Get predicted class
    predicted_class = torch.argmax(probabilities, dim=1).item()

    # Convert probabilities to a list
    probabilities = probabilities[0].cpu().tolist()

    return predicted_class, probabilities
