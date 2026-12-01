
from PIL import Image
from src.preprocessing import preprocess_image


def test_preprocess_image():
    # Create a sample image
    image = Image.new("RGB", (500, 500), color="red")

    # Preprocess the image
    processed_image = preprocess_image(image, image_size=224)

    # Check image size
    assert processed_image.size == (224, 224)

    # Check image mode
    assert processed_image.mode == "RGB"
