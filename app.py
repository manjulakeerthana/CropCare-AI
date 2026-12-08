import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="CropCare AI",
    page_icon="🌱",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #f2f8f1;
}
h1 {
    color: #176b35;
    text-align: center;
}
h2, h3 {
    color: #287a42;
}
</style>
""", unsafe_allow_html=True)

st.title("🌱 CropCare-AI")
st.subheader("AI Crop Disease Detection & Advisory")

st.write(
    "An intelligent agricultural support system "
    "to help farmers monitor crop health."
)

st.divider()

st.header("🌾 Crop Information")

crop = st.selectbox(
    "Select Your Crop",
    ["Rice", "Tomato", "Potato", "Maize", "Cotton", "Other"]
)

st.write("Selected Crop:", crop)

st.divider()

st.header("📷 Upload Crop Leaf Image")

uploaded_file = st.file_uploader(
    "Choose a leaf image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(
        image,
        caption="Uploaded Crop Leaf",
        use_container_width=True
    )

    if st.button("🔍 Analyze Leaf", type="primary"):

        st.info(
            "Image uploaded successfully!"
        )

        st.warning(
            "AI disease detection model is not connected yet. "
            "No disease prediction has been made."
        )

st.divider()

st.header("🩺 Disease Information & Advisory")

st.write(
    "After connecting the trained AI model, "
    "this section will display disease identification, "
    "confidence information and crop care suggestions."
)

st.divider()

st.header("🌿 About CropCare-AI")

st.write(
    "CropCare-AI aims to support farmers through "
    "technology-based crop health monitoring "
    "and early disease identification."
)

st.success("Healthy Crops | Smart Farming 🌱")
