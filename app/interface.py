from io import BytesIO

import streamlit as st
from PIL import Image, UnidentifiedImageError

from app.inference import load_model, predict


MAX_FILE_SIZE = 10 * 1024 * 1024
MIN_RESOLUTION = 224
CONFIDENCE_THRESHOLD = 0.70


@st.cache_resource
def get_model():
    return load_model()


def validate_image(uploaded_file):
    data = uploaded_file.getvalue()

    if len(data) > MAX_FILE_SIZE:
        raise ValueError(
            "The image must not exceed 10 MB."
        )

    try:
        image = Image.open(BytesIO(data))

        if image.format not in ("JPEG", "PNG"):
            raise ValueError(
                "Only JPEG and PNG images are supported."
            )

        image.load()

    except (UnidentifiedImageError, OSError):
        raise ValueError(
            "The file is not a valid image."
        )

    width, height = image.size

    if width < MIN_RESOLUTION or height < MIN_RESOLUTION:
        raise ValueError(
            "The image must be at least 224 x 224 pixels."
        )

    return image.convert("RGB")


def render_interface():
    st.set_page_config(
        page_title="ACME Agriculture Assistant",
        page_icon="🌱",
        layout="centered",
    )

    st.title("🌱 ACME Agriculture Assistant")

    st.write(
        "Upload a bean leaf image to identify "
        "possible diseases using deep learning."
    )

    st.info(
        "Use a clear image of a single leaf, "
        "with good lighting and minimal occlusion."
    )

    uploaded_file = st.file_uploader(
        "Select an image",
        type=["jpg", "jpeg", "png"],
    )

    if uploaded_file is None:
        return

    try:
        image = validate_image(uploaded_file)

    except ValueError as error:
        st.error(str(error))
        return

    st.image(
        image,
        caption="Uploaded image",
        use_container_width=True,
    )

    if st.button("Analyze image", type="primary"):

        try:
            with st.spinner("Analyzing image..."):
                model = get_model()
                result = predict(image, model)

        except Exception:
            st.error(
                "The image could not be analyzed. "
                "Please try again."
            )
            return

        confidence = result["confidence"]

        if confidence < CONFIDENCE_THRESHOLD:
            st.warning(
                "Inconclusive result. "
                "Please upload a clearer image."
            )

        else:
            st.success(
                f"Prediction: {result['class']}"
            )

            st.metric(
                "Confidence",
                f"{confidence * 100:.2f}%",
            )

        st.subheader("Class probabilities")

        for label, score in result["scores"].items():
            st.write(f"{label}: {score * 100:.2f}%")
            st.progress(float(score))

        st.caption(
            "This is a preliminary prediction, "
            "not a definitive diagnosis. "
            "Seek professional advice when necessary."
        )