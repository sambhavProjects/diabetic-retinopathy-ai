import torch.nn as nn
from torchvision.models import efficientnet_b0, EfficientNet_B0_Weights


def build_model(num_classes=5, pretrained=True):
    """
    Build an EfficientNet-B0 model for DR classification.

    Args:
        num_classes: Number of DR severity classes.
        pretrained: Whether to use pretrained ImageNet weights.

    Returns:
        Modified EfficientNet-B0 model.
    """

    weights = EfficientNet_B0_Weights.DEFAULT if pretrained else None

    # Load EfficientNet-B0
    model = efficientnet_b0(weights=weights)

    # Replace the final classification layer
    input_features = model.classifier[1].in_features
    model.classifier[1] = nn.Linear(input_features, num_classes)

    return model