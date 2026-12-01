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


def validate_image(image):
    """
    Validate a retinal image before preprocessing.

    Returns:
        (True, message) if valid.
        (False, message) if invalid.
    """

    # Check image dimensions
    if image.width <= 0 or image.height <= 0:
        return False, "Invalid image dimensions."

    # Check minimum image size
    if image.width < 100 or image.height < 100:
        return False, "Image resolution is too low."

    # Check image format
    if image.format not in ["JPEG", "PNG"]:
        return False, "Unsupported image format."

    return True, "Image is valid."
