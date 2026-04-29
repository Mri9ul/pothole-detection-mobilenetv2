import streamlit as st
import numpy as np
from PIL import Image
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Load trained model
model = load_model("pothole_detector_model.keras")

st.set_page_config(
    page_title="Pothole Detection",
    page_icon="🛣️"
)

st.title("🛣️ Pothole Detection using MobileNetV2")

st.write(
    "Upload a road image and the model will predict whether a pothole is present or not."
)

uploaded_file = st.file_uploader(
    "Upload Road Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    img = Image.open(uploaded_file).convert("RGB")

    st.subheader("Uploaded Image")
    st.image(img, caption="Road Image", use_container_width=True)

    # Preprocess image
    img_resized = img.resize((224, 224))
    img_array = image.img_to_array(img_resized)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Prediction
    prediction = model.predict(img_array)[0][0]

    st.subheader("Prediction Result")

    if prediction > 0.5:
        st.error("Pothole Detected")
        st.write(f"Confidence Score: {prediction:.2f}")
    else:
        st.success("No Pothole Detected")
        st.write(f"Confidence Score: {1 - prediction:.2f}")