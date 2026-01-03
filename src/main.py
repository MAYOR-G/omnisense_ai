from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os

from src.services.llm_service import llm_engine
from src.utils.image_processing import process_uploaded_image
from src.core.config import settings
from src.utils.file_utils import save_upload_file_temporarily, delete_temp_file
from src.services.memory_service import add_message, get_chat_history, clear_history
from src.services.rag_service import rag_engine

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="A Multimodal Educational Intelligence System"
)

# 1. Mount Static Files (CSS/JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# 2. Serve the Frontend (Root URL)
@app.get("/")
async def read_index():
    return FileResponse('static/index.html')

# 3. Health Check
@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "omnisense-backend"}


# Data Model for Chat
class ChatRequest(BaseModel):
    prompt: str

class SessionChatRequest(BaseModel):
    session_id: str
    prompt: str

# Standard Chat 
@app.post("/chat")
async def chat_with_ai(request: ChatRequest):
    answer = await llm_engine.generate_text(request.prompt)
    return {"response": answer}

# Streaming Chat (Used by Frontend)
@app.post("/chat/stream")
async def chat_stream_endpoint(request: SessionChatRequest):
    session_id = request.session_id
    history = get_chat_history(session_id)
    
    # Generator for streaming response
    async def response_generator():
        full_response = ""
        async for chunk in llm_engine.generate_chat_stream(history, request.prompt):
            full_response += chunk
            yield chunk
            
        # Save to memory AFTER stream is complete
        add_message(session_id, "user", request.prompt)
        add_message(session_id, "model", full_response)

    return StreamingResponse(response_generator(), media_type="text/plain")

# Session Chat (Non-Streaming)
@app.post("/chat/session")
async def chat_with_memory(request: SessionChatRequest):
    session_id = request.session_id
    history = get_chat_history(session_id)
    response_text = await llm_engine.generate_chat_response(history, request.prompt)
    
    add_message(session_id, "user", request.prompt)
    add_message(session_id, "model", response_text)
    
    return {
        "session_id": session_id,
        "response": response_text,
        "history_count": len(get_chat_history(session_id))
    }

@app.delete("/chat/session/{session_id}")
async def reset_memory(session_id: str):
    clear_history(session_id)
    return {"message": "Memory cleared."}


@app.post("/analyze-image")
async def analyze_image(
    prompt: str,  
    file: UploadFile = File(...) 
):
    image_bytes = await file.read()
    try:
        processed_image = process_uploaded_image(image_bytes)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    response = await llm_engine.generate_multimodal(prompt, processed_image)
    return {"response": response}

@app.post("/analyze-audio")
async def analyze_audio(
    prompt: str,
    file: UploadFile = File(...)
):
    temp_path = save_upload_file_temporarily(file)
    try:
        response = await llm_engine.generate_audio_analysis(prompt, temp_path)
        return {"response": response}
    finally:
        delete_temp_file(temp_path)
        

@app.post("/upload-document")
async def upload_document(file: UploadFile = File(...)):
    # 1. Save PDF temporarily
    temp_path = save_upload_file_temporarily(file)
    
    try:
        # 2. Process and Index into Vector DB
        num_chunks = await rag_engine.add_document_to_db(temp_path, file.filename)
        return {"message": f"Successfully indexed {file.filename} into {num_chunks} chunks."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        delete_temp_file(temp_path)

class RAGQueryRequest(BaseModel):
    question: str

@app.post("/chat/rag")
async def chat_with_document(request: RAGQueryRequest):
    # 1. Search Vector DB for relevant chunks
    context_chunks = await rag_engine.search_knowledge_base(request.question)
    
    # 2. Ask Gemini to answer using those chunks
    answer = await llm_engine.generate_rag_response(context_chunks, request.question)
    
    return {"response": answer}