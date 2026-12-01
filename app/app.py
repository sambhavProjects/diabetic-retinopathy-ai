
import streamlit as st
from PIL import Image
from src.preprocessing import validate_image

# Page configuration
st.set_page_config(
    page_title="Diabetic Retinopathy AI Screening",
    page_icon="👁️",
    layout="wide"
)

# Title
st.title("👁️ Diabetic Retinopathy AI Screening")
st.subheader("AI-Driven Retinal Image Analysis & Explainable Screening System")

st.write(
    "Upload a retinal fundus image to explore the screening system."
)

# Medical disclaimer
st.warning(
    "Research prototype only. This application is not a medical diagnosis "
    "and should not replace professional eye care."
)

# Image uploader
uploaded_file = st.file_uploader(
    "Upload a retinal fundus image",
    type=["jpg", "jpeg", "png"]
)

# Validate uploaded image
if uploaded_file is not None:

    try:
        image = Image.open(uploaded_file)

        # Validate image
        is_valid, message = validate_image(image)

        if is_valid:
            st.success(message)

            # Display image
            st.image(
                image.convert("RGB"),
                caption="Uploaded retinal image",
                width="stretch"
            )

        else:
            st.error(message)

    except Exception:
        st.error("Unable to open this image. Please upload a valid image.")


# DR severity categories
st.divider()
st.header("Diabetic Retinopathy Severity Levels")

severity_levels = {
    0: "No DR — No visible signs of diabetic retinopathy",
    1: "Mild DR — Mild non-proliferative changes",
    2: "Moderate DR — Moderate non-proliferative changes",
    3: "Severe DR — Severe non-proliferative changes",
    4: "Proliferative DR — Advanced retinal changes"
}

for grade, description in severity_levels.items():
    st.write(f"**Grade {grade}:** {description}")
# Footer
st.divider()

st.caption(
    "AI-Driven Retinal Image Analysis and Explainable Screening System "
    "for Early Detection of Diabetic Retinopathy"
)

st.caption("Student Research Project | Prototype Version 1.0")
st.caption("For educational and research purposes only.")