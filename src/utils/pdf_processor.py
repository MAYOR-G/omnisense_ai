import pypdf
from typing import List

def extract_text_from_pdf(file_path: str) -> str:
    """
    Opens a PDF file and extracts all text into a single string.
    """
    try:
        reader = pypdf.PdfReader(file_path)
        full_text = ""
        for page in reader.pages:
            full_text += page.extract_text() + "\n"
        return full_text
    except Exception as e:
        raise ValueError(f"Error reading PDF: {str(e)}")

def split_text_into_chunks(text: str, chunk_size: int = 4000) -> List[str]:
    """
    Splits a massive string into smaller chunks (e.g., 1000 chars each).
    This is critical because Embeddings models have limits.
    """
    chunks = []
    start = 0
    while start < len(text):
        # Determine the end of the chunk
        end = start + chunk_size
        
        # Simple logic: Just slice it. 
        chunk = text[start:end]
        chunks.append(chunk)

        # Move the window, with a little overlap (50 chars) so context isn't lost
        start += (chunk_size - 50)
        
    return chunks