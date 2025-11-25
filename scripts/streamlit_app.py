# streamlit_app.py

import io
import torch
import streamlit as st
from PIL import Image
import torch
from transformers import (
    Blip2Processor,
    Blip2ForConditionalGeneration,
    BitsAndBytesConfig,
)



@st.cache_resource

# Very heavy Salesforce/blip2-flan-t5-xl


def load_caption_model(
    #model_name: str = "Salesforce/blip2-flan-t5-base",
    model_name_or_path = "D:/Python Workspace/Client_project/blip2-opt-2.7b",  # or your local folder
):
    """
    Load BLIP-2 model + processor once and cache it.
    """
    device = "cuda" if torch.cuda.is_available() else "cpu"

    processor = Blip2Processor.from_pretrained(model_name_or_path)
    
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_use_double_quant=True,
        bnb_4bit_quant_type="nf4",       # good default
        bnb_4bit_compute_dtype=torch.float16,
    )
    
    # 8 - bit loading
    model = Blip2ForConditionalGeneration.from_pretrained(
        model_name_or_path,
        quantization_config=bnb_config,
        device_map="auto"
    )
    
    #model.to(device)
    model.eval()

    return processor, model, device


def generate_caption(image: Image.Image, processor, model, device: str) -> str:
    """
    Given a PIL image, return a short caption.
    """
    # You can tweak this prompt
    #prompt = "A short, descriptive caption for this image:"
    prompt = (
        "Describe this image in 4–5 detailed sentences. "
        "Mention the main objects, their appearance, the background, and the overall scene."
        "\n\nDescription:"
    )

    # Prepare inputs
    inputs = processor(
        images=image,
        text=prompt,
        return_tensors="pt",
    ).to(device)

    input_ids = inputs["input_ids"]  # shape: [1, prompt_len]

    with torch.no_grad():
        generated_ids = model.generate(
            **inputs,
            max_new_tokens=180,
            num_beams=3,        # a bit better than pure greedy
            do_sample=False,    # keep it deterministic for now
            repetition_penalty=1.2, # avoid repeating itself
        )

    # generated_ids = [prompt tokens + new tokens]
    # We only want the new tokens after the prompt
    gen_only_ids = generated_ids[:, input_ids.shape[-1]:]

    caption = processor.tokenizer.batch_decode(
        gen_only_ids,
        skip_special_tokens=True,
    )[0]

    return caption.strip()



def main():
    st.title("🖼️ Simple Image Captioning (BLIP-2)")
    st.write(
        "Upload an image, and the app will generate a short description "
        "using the open-source BLIP-2 vision-language model."
    )

    # Load model once
    with st.spinner("Loading BLIP-2 model (first time may take a while)..."):
        processor, model, device = load_caption_model()

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=False,
    )

    if uploaded_file is not None:
        # Read image
        image_bytes = uploaded_file.read()
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

        st.image(image, caption="Uploaded image", use_column_width=True)

        if st.button("Generate caption"):
            with st.spinner("Generating caption..."):
                caption = generate_caption(image, processor, model, device)
            st.markdown(f"### 📷 Caption\n\n> {caption}")


if __name__ == "__main__":
    main()
