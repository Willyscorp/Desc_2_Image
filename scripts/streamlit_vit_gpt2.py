
import io
import streamlit as st
from PIL import Image
from transformers import pipeline


@st.cache_resource
def load_caption_model():
    """
    Load a lightweight image captioning model.
    This is small (<500MB), fast, and perfect for your laptop.
    """
    captioner = pipeline(
        "image-to-text",
        model="nlpconnect/vit-gpt2-image-captioning"
    )
    return captioner


def main():
    st.title("🖼️ Simple Image Captioning (Fast & Lightweight)")
    st.write("Upload an image and get a short caption.")

    with st.spinner("Loading model... (one-time)"):
        captioner = load_caption_model()

    uploaded = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded:
        image_bytes = uploaded.read()
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

        st.image(image, caption="Uploaded image", use_column_width=True)

        if st.button("Generate Caption"):
            with st.spinner("Generating caption..."):
                result = captioner(image)
                caption = result[0]["generated_text"].strip()

            st.markdown(f"### 📷 Caption\n\n> {caption}")


if __name__ == "__main__":
    main()
