from PIL import Image
import io
from fastapi import UploadFile

def process_uploaded_image(file_bytes: bytes) -> Image.Image:
    """
    Converts raw bytes from an upload into a PIL Image.
    """
    try:
        # 1. Open the image from bytes
        image = Image.open(io.BytesIO(file_bytes))
        
        # 2. (Optional) Convert to RGB to ensure compatibility
        # This fixes issues with PNGs that have transparency (RGBA)
        if image.mode != "RGB":
            image = image.convert("RGB")
            
        return image
    except Exception as e:
        raise ValueError(f"Invalid image file: {str(e)}")