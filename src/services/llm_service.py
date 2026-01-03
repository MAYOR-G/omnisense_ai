import google.generativeai as genai
from PIL import Image
from src.core.config import settings
import os 

class LLMService:
    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel("gemini-flash-latest")

    async def generate_text(self, prompt: str) -> str:
        """Text-only generation"""
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error: {str(e)}"

    async def generate_multimodal(self, prompt: str, image: Image.Image) -> str:
        """Text + Image generation"""
        try:
            response = self.model.generate_content([prompt, image])
            return response.text
        except Exception as e:
            return f"Multimodal Error: {str(e)}"

    async def generate_audio_analysis(self, prompt: str, audio_path: str) -> str:
        """
        1. Upload audio to Google
        2. Ask Gemini to listen
        3. Return answer
        """
        try:
            print(f"Uploading audio file: {audio_path}...")
            # 1. Upload the file to Gemini's File API
            audio_file = genai.upload_file(path=audio_path)
            print(f"Upload complete: {audio_file.uri}")

            # 2. Generate Content
            response = self.model.generate_content([prompt, audio_file])
            
            # 3. Cleanup is handled by caller (main.py), but we return text here
            return response.text
            
        except Exception as e:
            return f"Audio Error: {str(e)}"
        
    async def generate_chat_response(self, history: list, new_prompt: str) -> str:
        """
        Starts a chat session with previous history.
        """
        try:
            # 1. Initialize chat with history
            chat_session = self.model.start_chat(history=history)
            
            # 2. Send the new message
            response = chat_session.send_message(new_prompt)
            return response.text
        except Exception as e:
            return f"Chat Error: {str(e)}"
        
    
    async def generate_chat_stream(self, history: list, new_prompt: str):
        """
        Generates text token-by-token (Streaming).
        """
        try:
            # 1. Start Chat
            chat_session = self.model.start_chat(history=history)
            
            # 2. Send message with stream=True
            response = chat_session.send_message(new_prompt, stream=True)
            
            # 3. Yield chunks as they arrive
            for chunk in response:
                if chunk.text:
                    yield chunk.text
        except Exception as e:
            yield f"Error: {str(e)}"
            
    async def generate_rag_response(self, context_chunks: list, question: str) -> str:
        """
        Generates an answer based ONLY on the provided context.
        """
        context_text = "\n\n".join(context_chunks)
        
        prompt = f"""
        You are a helpful assistant. You must answer the user's question based ONLY on the context provided below.
        If the answer is not in the context, say "I cannot find the answer in the document."
        
        CONTEXT:
        {context_text}
        
        USER QUESTION:
        {question}
        """
        return await self.generate_text(prompt)

llm_engine = LLMService()