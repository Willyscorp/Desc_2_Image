# caption_model.py
import io
from PIL import Image
from transformers import pipeline

# Load once at import time (like st.cache_resource did for Streamlit)
captioner = pipeline(
    "image-to-text",
    model="nlpconnect/vit-gpt2-image-captioning"
)

def generate_caption_from_bytes(image_bytes: bytes) -> str:
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    result = captioner(image)
    caption = result[0]["generated_text"].strip()
    return caption
