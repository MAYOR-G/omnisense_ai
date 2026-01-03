import shutil
import os
from fastapi import UploadFile

def save_upload_file_temporarily(upload_file: UploadFile) -> str:
    """
    Saves an uploaded file to disk and returns the path.
    We need this because some APIs require a physical file path, not just bytes.
    """
    try:
        # Create a temp directory if it doesn't exist
        os.makedirs("temp_files", exist_ok=True)
        
        # Define the path 
        file_path = f"temp_files/{upload_file.filename}"
        
        # Write the bytes to the file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(upload_file.file, buffer)
            
        return file_path
    except Exception as e:
        raise ValueError(f"Error saving file: {str(e)}")

def delete_temp_file(file_path: str):
    """Clean up after ourselves!"""
    if os.path.exists(file_path):
        os.remove(file_path)