
import torch
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image

# Select device
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# Model name
MODEL_NAME = "Salesforce/blip-image-captioning-base"

print("Loading BLIP AI model...")

# Load processor and model
processor = BlipProcessor.from_pretrained(MODEL_NAME)

model = BlipForConditionalGeneration.from_pretrained(
    MODEL_NAME
)

model.to(DEVICE)
model.eval()

print(f"BLIP model loaded successfully on {DEVICE}!")


def generate_caption(image):
    """
    Generate a caption for an uploaded image.
    """

    # Convert image to RGB
    image = image.convert("RGB")

    # Process image
    inputs = processor(
        image,
        return_tensors="pt"
    ).to(DEVICE)

    # Generate caption
    with torch.no_grad():
        output = model.generate(
            **inputs,
            max_new_tokens=50,
            num_beams=4
        )

    # Decode generated text
    caption = processor.decode(
        output[0],
        skip_special_tokens=True
    )

    return caption
