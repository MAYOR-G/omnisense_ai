import chromadb
import google.generativeai as genai
from src.core.config import settings
from src.utils.pdf_processor import extract_text_from_pdf, split_text_into_chunks
import time

chroma_client = chromadb.PersistentClient(path="omnisense_db")
collection = chroma_client.get_or_create_collection(name="pdf_knowledge")

class RAGService:
    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        
    def embed_text(self, text: str) -> list:
        # Use the newer, more efficient model
        model_name = "models/text-embedding-004"
        
        # Exponential Backoff Strategy
        # Attempt 1: Wait 0s. Attempt 2: Wait 2s. Attempt 3: Wait 4s.
        retries = 3
        for attempt in range(retries):
            try:
                result = genai.embed_content(
                    model=model_name,
                    content=text,
                    task_type="retrieval_document"
                )
                return result['embedding']
            except Exception as e:
                if "429" in str(e) or "Quota" in str(e):
                    wait_time = (attempt + 1) * 2 
                    print(f"⚠️ Quota hit. Pausing for {wait_time}s...")
                    time.sleep(wait_time)
                else:
                    raise e
        raise Exception("Failed to embed text after retries.")

    async def add_document_to_db(self, file_path: str, filename: str):
        raw_text = extract_text_from_pdf(file_path)
        chunks = split_text_into_chunks(raw_text)
        
        print(f"Indexing {len(chunks)} chunks for {filename}...")
        
        for i, chunk in enumerate(chunks):
            try:
                vector = self.embed_text(chunk)
                collection.add(
                    ids=[f"{filename}_chunk_{i}"],
                    embeddings=[vector],
                    documents=[chunk],
                    metadatas=[{"source": filename}]
                )
                # Small courtesy sleep to prevent burst limit triggers
                time.sleep(0.5)
            except Exception as e:
                print(f"❌ Error indexing chunk {i}: {e}")
                
        return len(chunks)

    async def search_knowledge_base(self, query: str, n_results: int = 3):
        # Embed query with retry logic embedded in embed_text
        query_vector = self.embed_text(query)
        
        results = collection.query(
            query_embeddings=[query_vector],
            n_results=n_results
        )
        # Handle case where no results are found
        if not results['documents'] or not results['documents'][0]:
            return []
        return results['documents'][0]

rag_engine = RAGService()