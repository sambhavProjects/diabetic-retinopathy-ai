
import streamlit as st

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

# Disclaimer
st.warning(
    "Research prototype only. This application is not a medical diagnosis "
    "and should not replace professional eye care."
)

# Image uploader
uploaded_file = st.file_uploader(
    "Upload a retinal fundus image",
    type=["jpg", "jpeg", "png"]
)

# Display uploaded image
if uploaded_file is not None:
    st.image(
        uploaded_file,
        caption="Uploaded retinal image",
        use_container_width=True
    )

    st.success("Image uploaded successfully!")
