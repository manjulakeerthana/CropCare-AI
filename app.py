
import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="CropCare AI",
    page_icon="🌱",
    layout="centered"
)

st.title("🌱 CropCare AI")
st.subheader("AI Crop Disease Detection & Advisory")

st.write(
    "Upload a crop leaf image to get disease "
    "detection and prevention advice."
)

uploaded_file = st.file_uploader(
    "Upload Crop Leaf Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Crop Leaf",
        use_container_width=True
    )

    if st.button("Analyze Leaf"):
        st.info(
            "Image uploaded successfully! "
            "AI model integration is the next step."
        )

st.markdown("---")

st.write("### About CropCare AI")
st.write(
    "Our goal is to help farmers detect crop "
    "diseases early and get useful advice."
)

st.write("🌿 Healthy Crops | Smart Farming")
