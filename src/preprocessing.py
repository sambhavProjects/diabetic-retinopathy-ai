from PIL import Image


def preprocess_image(image, image_size=224):
    """
    Prepare a retinal fundus image for model input.

    Args:
        image: PIL Image or image file path.
        image_size: Target image size.

    Returns:
        Preprocessed RGB image resized to image_size x image_size.
    """

    if isinstance(image, str):
        image = Image.open(image)

    # Convert image to RGB
    image = image.convert("RGB")

    # Resize image
    image = image.resize(
        (image_size, image_size),
        Image.Resampling.LANCZOS
    )

    return image