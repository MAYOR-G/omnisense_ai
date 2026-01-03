<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Google%20Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Gemini"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker"/>
  <img src="https://img.shields.io/badge/ChromaDB-FF6F00?style=for-the-badge&logo=databricks&logoColor=white" alt="ChromaDB"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License"/>
</p>

<h1 align="center">🧠 OmniSense AI</h1>

<p align="center">
  <strong>A Full-Stack Multimodal AI System That Sees, Hears, Speaks, and Remembers</strong>
</p>

<p align="center">
  <em>An end-to-end learning journey through modern AI engineering—from foundational concepts to production-ready deployment.</em>
</p>

---

## 📑 Table of Contents

- [Project Overview](#-project-overview)
- [Key Features](#-key-features)
- [Technical Stack](#-technical-stack)
- [The Engineering Journey (Curriculum)](#-the-engineering-journey-curriculum)
  - [Phase 1: Foundations & Theory](#phase-1-foundations--theory)
  - [Phase 2: Backend Architecture](#phase-2-backend-architecture)
  - [Phase 3: Building the Senses](#phase-3-building-the-senses)
  - [Phase 4: Memory & State](#phase-4-memory--state)
  - [Phase 5: The Frontend Interface](#phase-5-the-frontend-interface)
  - [Phase 6: Voice Interaction](#phase-6-voice-interaction)
  - [Phase 7: Advanced RAG Implementation](#phase-7-advanced-rag-implementation)
  - [Phase 8: Production Readiness](#phase-8-production-readiness)
  - [Phase 9: Deployment & Monitoring](#phase-9-deployment--monitoring)
- [Installation & Local Setup](#-installation--local-setup)
- [Usage Guide](#-usage-guide)
- [Future Improvements](#-future-improvements)
- [License & Credits](#-license--credits)

---

## 🌐 Project Overview

**OmniSense AI** is a comprehensive, full-stack multimodal artificial intelligence system designed to demonstrate the complete lifecycle of building a modern AI application. Unlike single-purpose AI tools, OmniSense AI integrates multiple modalities—**text**, **vision**, **audio**, and **document understanding**—into a unified, conversational interface.

At its core, OmniSense AI is powered by **Google's Gemini API**, enabling it to:

- **See** — Process and understand images, extracting context and answering questions about visual content.
- **Hear** — Transcribe spoken audio and understand voice commands using Speech-to-Text.
- **Speak** — Respond with natural, synthesized speech using Text-to-Speech capabilities.
- **Remember** — Maintain session-based conversational memory for coherent, context-aware interactions.
- **Learn from Documents** — Ingest, process, and query documents using Retrieval-Augmented Generation (RAG).

This project serves as both a **functional AI application** and a **learning curriculum**, documenting every step of the development journey from foundational AI theory to cloud deployment.

---

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| 🔀 **Multimodal Processing** | Seamlessly handles Text, Image, and Audio inputs via the Google Gemini API |
| ⚡ **Real-Time Streaming** | Delivers text responses in real-time using server-sent events (SSE) for a fluid user experience |
| 🎤 **Voice-to-Voice Interface** | Full conversational loop with browser-based Speech-to-Text (STT) and Text-to-Speech (TTS) |
| 📄 **RAG Document Querying** | Upload PDFs, chunk and embed content, then query documents with semantic search |
| 🧠 **Session-Based Memory** | Persistent short-term memory within sessions for context-aware conversations |
| 🌙 **Dark-Mode Custom UI** | A sleek, modern, hand-crafted frontend with dark theme and animated visual feedback |

### Feature Highlights:

- ✅ **Multimodal Capabilities** — Text, Image, and Audio processing via Gemini
- ✅ **Real-Time Streaming Text Responses** — No waiting; see responses as they generate
- ✅ **Full Voice-to-Voice Conversational Interface** — Speak and listen naturally
- ✅ **Retrieval-Augmented Generation (RAG)** — PDF upload with vector search for intelligent document Q&A
- ✅ **Session-Based Persistent Memory** — Conversations that remember context
- ✅ **Clean, Dark-Mode Custom Frontend UI** — Professional, accessible, and visually stunning

---

## 🛠 Technical Stack

### Backend
| Technology | Purpose |
|------------|---------|
| **Python 3.11+** | Core programming language |
| **FastAPI** | High-performance async web framework |
| **Uvicorn** | ASGI server for running FastAPI |
| **Pydantic** | Data validation and settings management |

### AI/ML
| Technology | Purpose |
|------------|---------|
| **Google Gemini API** | Multimodal LLM for text, vision, and audio understanding |
| `google-generativeai` | Official Python SDK for Gemini |
| **PyTorch** | Utility library for tensor operations and ML tooling |

### Database & Storage
| Technology | Purpose |
|------------|---------|
| **ChromaDB** | Vector database for embedding storage and semantic search |
| **Redis** *(optional)* | Session caching and state persistence |

### Frontend
| Technology | Purpose |
|------------|---------|
| **HTML5** | Semantic document structure |
| **CSS3** | Custom dark-mode styling with animations |
| **JavaScript (ES6+)** | Modern JS for interactivity and API integration |
| **marked.js** | Markdown parsing and rendering |

### DevOps & Infrastructure
| Technology | Purpose |
|------------|---------|
| **Docker** | Containerization for consistent environments |
| **Docker Compose** | Multi-container orchestration |
| **GitHub Actions** | CI/CD pipeline automation |

---

## 🎓 The Engineering Journey (Curriculum)

This section documents the complete learning path and development phases covered in building OmniSense AI. Each phase builds upon the previous, creating a structured curriculum for mastering full-stack AI development.

---

### Phase 1: Foundations & Theory

> **Objective:** Build a strong conceptual foundation in AI/ML principles before writing code.

#### Topics Covered:

**1.1 AI vs. Machine Learning**
- Understanding the hierarchy: AI → ML → Deep Learning → LLMs
- Supervised, unsupervised, and reinforcement learning paradigms
- When to use traditional ML vs. modern LLMs

**1.2 Large Language Models (LLMs)**
- Transformer architecture fundamentals
- Attention mechanisms and self-attention
- Pre-training vs. fine-tuning paradigms
- Prompt engineering principles

**1.3 Embeddings & Vector Representations**
- What are embeddings and why they matter
- Word embeddings (Word2Vec, GloVe) to sentence embeddings
- Embedding models and their trade-offs

**1.4 Vector Databases**
- The need for similarity search at scale
- How vector databases differ from traditional databases
- Indexing strategies: HNSW, IVF, and flat search
- Introduction to ChromaDB

**1.5 Multimodal AI Concepts**
```
┌─────────────────────────────────────────────────────────┐
│                   MULTIMODAL FUSION                      │
├─────────────────────────────────────────────────────────┤
│  Text ──────┐                                           │
│             │                                           │
│  Image ─────┼──► Fusion Layer ──► Unified Reasoning     │
│             │     (Early/Late)                          │
│  Audio ─────┘                                           │
└─────────────────────────────────────────────────────────┘
```
- **Fusion Strategies:**
  - *Early Fusion:* Combine modalities at the input level
  - *Late Fusion:* Process modalities separately, combine outputs
  - *Cross-Modal Attention:* Allow modalities to attend to each other
- **Alignment:** Ensuring different modalities share a common representation space

---

### Phase 2: Backend Architecture

> **Objective:** Establish a robust, scalable backend foundation using modern Python practices.

#### 2.1 Project Structure

```
omnisense_ai/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Environment configuration
│   ├── dependencies.py      # Dependency injection
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes/
│   │   │   ├── chat.py      # Text chat endpoints
│   │   │   ├── vision.py    # Image processing endpoints
│   │   │   ├── audio.py     # Audio transcription endpoints
│   │   │   └── rag.py       # RAG query endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   ├── llm_service.py   # Core Gemini integration
│   │   ├── vision_service.py
│   │   ├── audio_service.py
│   │   ├── memory_service.py
│   │   └── rag_service.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py       # Pydantic models
│   └── utils/
│       └── helpers.py
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── tests/
├── .env.example
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

#### 2.2 Environment Configuration with Pydantic

```python
# app/config.py
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # API Keys
    GOOGLE_API_KEY: str
    
    # Application Settings
    APP_NAME: str = "OmniSense AI"
    DEBUG: bool = False
    
    # Redis Configuration (optional)
    REDIS_URL: str = "redis://localhost:6379"
    
    # ChromaDB Configuration
    CHROMA_PERSIST_DIR: str = "./chroma_db"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

@lru_cache()
def get_settings() -> Settings:
    return Settings()
```

#### 2.3 Dependency Injection Pattern

```python
# app/dependencies.py
from functools import lru_cache
from app.services.llm_service import LLMService
from app.config import get_settings

@lru_cache()
def get_llm_service() -> LLMService:
    settings = get_settings()
    return LLMService(api_key=settings.GOOGLE_API_KEY)
```

#### 2.4 Core LLM Service with Gemini

```python
# app/services/llm_service.py
import google.generativeai as genai
from typing import AsyncGenerator

class LLMService:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    async def generate_response(self, prompt: str) -> str:
        """Generate a complete response."""
        response = await self.model.generate_content_async(prompt)
        return response.text
    
    async def stream_response(self, prompt: str) -> AsyncGenerator[str, None]:
        """Stream response chunks for real-time output."""
        response = await self.model.generate_content_async(
            prompt, 
            stream=True
        )
        async for chunk in response:
            if chunk.text:
                yield chunk.text
```

---

### Phase 3: Building the Senses

> **Objective:** Implement vision and audio processing capabilities.

#### 3.1 Vision Module — Image Processing

```python
# app/services/vision_service.py
import google.generativeai as genai
from PIL import Image
import io
import base64

class VisionService:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    async def analyze_image(
        self, 
        image_data: bytes, 
        prompt: str = "Describe this image in detail."
    ) -> str:
        """Process an image and generate a description."""
        image = Image.open(io.BytesIO(image_data))
        
        response = await self.model.generate_content_async([
            prompt,
            image
        ])
        return response.text
    
    def encode_image_base64(self, image_data: bytes) -> str:
        """Encode image to base64 for transmission."""
        return base64.b64encode(image_data).decode('utf-8')
```

**API Endpoint:**

```python
# app/api/routes/vision.py
from fastapi import APIRouter, UploadFile, File, Depends
from app.services.vision_service import VisionService
from app.dependencies import get_vision_service

router = APIRouter(prefix="/vision", tags=["Vision"])

@router.post("/analyze")
async def analyze_image(
    file: UploadFile = File(...),
    prompt: str = "Describe this image in detail.",
    vision_service: VisionService = Depends(get_vision_service)
):
    """Analyze an uploaded image using multimodal AI."""
    image_data = await file.read()
    description = await vision_service.analyze_image(image_data, prompt)
    return {"description": description}
```

#### 3.2 Audio Module — Speech Transcription

```python
# app/services/audio_service.py
import google.generativeai as genai
from pathlib import Path
import tempfile

class AudioService:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    async def transcribe_audio(self, audio_data: bytes, mime_type: str) -> str:
        """Transcribe audio to text using Gemini."""
        # Save temporarily for processing
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            tmp.write(audio_data)
            tmp_path = tmp.name
        
        try:
            audio_file = genai.upload_file(tmp_path, mime_type=mime_type)
            response = await self.model.generate_content_async([
                "Transcribe the following audio accurately:",
                audio_file
            ])
            return response.text
        finally:
            Path(tmp_path).unlink(missing_ok=True)
```

---

### Phase 4: Memory & State

> **Objective:** Implement conversational memory for context-aware interactions.

#### 4.1 In-Memory Session Storage

```python
# app/services/memory_service.py
from typing import Dict, List
from datetime import datetime
from dataclasses import dataclass, field
import uuid

@dataclass
class Message:
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime = field(default_factory=datetime.now)

@dataclass
class Session:
    session_id: str
    messages: List[Message] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    
    def add_message(self, role: str, content: str):
        self.messages.append(Message(role=role, content=content))
    
    def get_context(self, max_messages: int = 10) -> str:
        """Get recent conversation context."""
        recent = self.messages[-max_messages:]
        return "\n".join([
            f"{msg.role}: {msg.content}" for msg in recent
        ])

class MemoryService:
    def __init__(self):
        self._sessions: Dict[str, Session] = {}
    
    def create_session(self) -> str:
        session_id = str(uuid.uuid4())
        self._sessions[session_id] = Session(session_id=session_id)
        return session_id
    
    def get_session(self, session_id: str) -> Session | None:
        return self._sessions.get(session_id)
    
    def add_to_session(self, session_id: str, role: str, content: str):
        if session := self.get_session(session_id):
            session.add_message(role, content)
```

#### 4.2 Redis-Based Persistent Storage

```python
# app/services/redis_memory_service.py
import redis
import json
from typing import Optional
from app.config import get_settings

class RedisMemoryService:
    def __init__(self):
        settings = get_settings()
        self.client = redis.from_url(settings.REDIS_URL)
        self.ttl = 3600  # 1 hour session expiry
    
    def save_session(self, session_id: str, messages: list):
        """Persist session to Redis."""
        self.client.setex(
            f"session:{session_id}",
            self.ttl,
            json.dumps(messages)
        )
    
    def load_session(self, session_id: str) -> Optional[list]:
        """Load session from Redis."""
        data = self.client.get(f"session:{session_id}")
        return json.loads(data) if data else None
    
    def extend_session(self, session_id: str):
        """Reset TTL on session access."""
        self.client.expire(f"session:{session_id}", self.ttl)
```

---

### Phase 5: The Frontend Interface

> **Objective:** Build a professional, responsive web interface.

#### 5.1 Initial Streamlit Prototype

For rapid prototyping, we started with Streamlit:

```python
# streamlit_app.py (Prototype)
import streamlit as st
import requests

st.set_page_config(page_title="OmniSense AI", page_icon="🧠")
st.title("🧠 OmniSense AI")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        response = requests.post(
            "http://localhost:8000/chat",
            json={"message": prompt}
        ).json()
        st.markdown(response["response"])
        st.session_state.messages.append({
            "role": "assistant", 
            "content": response["response"]
        })
```

#### 5.2 Custom HTML/JS Interface with Dark Mode

```html
<!-- frontend/index.html -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>OmniSense AI</title>
    <link rel="stylesheet" href="styles.css">
    <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
</head>
<body>
    <div class="app-container">
        <header class="header">
            <h1>🧠 OmniSense AI</h1>
            <div class="mode-toggle">
                <button id="chatMode" class="active">Chat</button>
                <button id="ragMode">RAG</button>
            </div>
        </header>
        
        <main class="chat-container" id="chatContainer">
            <!-- Messages rendered here -->
        </main>
        
        <footer class="input-container">
            <div class="voice-orb" id="voiceOrb"></div>
            <input type="text" id="messageInput" placeholder="Type or speak...">
            <button id="sendBtn">Send</button>
            <button id="voiceBtn">🎤</button>
        </footer>
    </div>
    <script src="app.js"></script>
</body>
</html>
```

```css
/* frontend/styles.css */
:root {
    --bg-primary: #0f0f23;
    --bg-secondary: #1a1a2e;
    --accent: #00d4ff;
    --accent-glow: rgba(0, 212, 255, 0.3);
    --text-primary: #ffffff;
    --text-secondary: #a0a0b0;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    background: var(--bg-primary);
    color: var(--text-primary);
    min-height: 100vh;
}

.app-container {
    display: flex;
    flex-direction: column;
    height: 100vh;
    max-width: 1200px;
    margin: 0 auto;
}

.chat-container {
    flex: 1;
    overflow-y: auto;
    padding: 2rem;
    display: flex;
    flex-direction: column;
    gap: 1rem;
}

.message {
    max-width: 80%;
    padding: 1rem 1.5rem;
    border-radius: 1rem;
    animation: fadeIn 0.3s ease-out;
}

.message.user {
    align-self: flex-end;
    background: linear-gradient(135deg, var(--accent), #0099cc);
}

.message.assistant {
    align-self: flex-start;
    background: var(--bg-secondary);
    border: 1px solid rgba(255, 255, 255, 0.1);
}

.voice-orb {
    width: 60px;
    height: 60px;
    border-radius: 50%;
    background: radial-gradient(circle, var(--accent), transparent);
    animation: pulse 2s infinite;
}

.voice-orb.listening {
    animation: pulse 0.5s infinite, glow 0.3s infinite alternate;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes pulse {
    0%, 100% { transform: scale(1); opacity: 0.8; }
    50% { transform: scale(1.1); opacity: 1; }
}

@keyframes glow {
    from { box-shadow: 0 0 20px var(--accent-glow); }
    to { box-shadow: 0 0 40px var(--accent); }
}
```

#### 5.3 Real-Time Streaming with SSE

```javascript
// frontend/app.js
class OmniSenseChat {
    constructor() {
        this.chatContainer = document.getElementById('chatContainer');
        this.messageInput = document.getElementById('messageInput');
        this.sendBtn = document.getElementById('sendBtn');
        this.sessionId = null;
        
        this.init();
    }
    
    async init() {
        // Create session on load
        const response = await fetch('/api/session', { method: 'POST' });
        const data = await response.json();
        this.sessionId = data.session_id;
        
        this.sendBtn.addEventListener('click', () => this.sendMessage());
        this.messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.sendMessage();
        });
    }
    
    async sendMessage() {
        const message = this.messageInput.value.trim();
        if (!message) return;
        
        this.addMessage('user', message);
        this.messageInput.value = '';
        
        // Create assistant message container for streaming
        const assistantDiv = this.addMessage('assistant', '');
        
        // Stream response using SSE
        const eventSource = new EventSource(
            `/api/chat/stream?message=${encodeURIComponent(message)}&session_id=${this.sessionId}`
        );
        
        eventSource.onmessage = (event) => {
            const data = JSON.parse(event.data);
            if (data.done) {
                eventSource.close();
            } else {
                assistantDiv.innerHTML = marked.parse(data.content);
            }
        };
        
        eventSource.onerror = () => {
            eventSource.close();
        };
    }
    
    addMessage(role, content) {
        const div = document.createElement('div');
        div.className = `message ${role}`;
        div.innerHTML = marked.parse(content);
        this.chatContainer.appendChild(div);
        this.chatContainer.scrollTop = this.chatContainer.scrollHeight;
        return div;
    }
}

// Initialize
new OmniSenseChat();
```

---

### Phase 6: Voice Interaction

> **Objective:** Implement browser-based speech recognition and synthesis for voice-to-voice conversations.

#### 6.1 Speech-to-Text (STT) Implementation

```javascript
// Voice recognition module
class VoiceRecognition {
    constructor(onResult, onListening) {
        this.recognition = new (window.SpeechRecognition || 
                                 window.webkitSpeechRecognition)();
        this.recognition.continuous = false;
        this.recognition.interimResults = true;
        this.recognition.lang = 'en-US';
        
        this.onResult = onResult;
        this.onListening = onListening;
        
        this.recognition.onresult = (event) => {
            const transcript = Array.from(event.results)
                .map(result => result[0].transcript)
                .join('');
            
            if (event.results[0].isFinal) {
                this.onResult(transcript);
            }
        };
        
        this.recognition.onstart = () => this.onListening(true);
        this.recognition.onend = () => this.onListening(false);
    }
    
    start() {
        this.recognition.start();
    }
    
    stop() {
        this.recognition.stop();
    }
}
```

#### 6.2 Text-to-Speech (TTS) Implementation

```javascript
// Voice synthesis module
class VoiceSynthesis {
    constructor() {
        this.synth = window.speechSynthesis;
        this.voice = null;
        this.loadVoices();
    }
    
    loadVoices() {
        // Wait for voices to load
        if (speechSynthesis.onvoiceschanged !== undefined) {
            speechSynthesis.onvoiceschanged = () => {
                const voices = this.synth.getVoices();
                // Prefer a natural-sounding voice
                this.voice = voices.find(v => v.name.includes('Natural')) 
                           || voices.find(v => v.lang === 'en-US')
                           || voices[0];
            };
        }
    }
    
    speak(text) {
        // Cancel any ongoing speech
        this.synth.cancel();
        
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.voice = this.voice;
        utterance.rate = 1.0;
        utterance.pitch = 1.0;
        
        return new Promise((resolve) => {
            utterance.onend = resolve;
            this.synth.speak(utterance);
        });
    }
    
    stop() {
        this.synth.cancel();
    }
}
```

#### 6.3 Animated Voice Orb

```javascript
// Visual feedback for voice interaction
class VoiceOrb {
    constructor(element) {
        this.element = element;
        this.analyser = null;
        this.animationId = null;
    }
    
    async startVisualization(stream) {
        const audioContext = new AudioContext();
        const source = audioContext.createMediaStreamSource(stream);
        this.analyser = audioContext.createAnalyser();
        this.analyser.fftSize = 256;
        source.connect(this.analyser);
        
        this.animate();
    }
    
    animate() {
        if (!this.analyser) return;
        
        const dataArray = new Uint8Array(this.analyser.frequencyBinCount);
        this.analyser.getByteFrequencyData(dataArray);
        
        // Calculate average volume
        const average = dataArray.reduce((a, b) => a + b) / dataArray.length;
        const scale = 1 + (average / 256) * 0.5;
        
        this.element.style.transform = `scale(${scale})`;
        this.element.style.boxShadow = `0 0 ${average / 2}px var(--accent)`;
        
        this.animationId = requestAnimationFrame(() => this.animate());
    }
    
    stop() {
        if (this.animationId) {
            cancelAnimationFrame(this.animationId);
        }
        this.element.style.transform = 'scale(1)';
    }
}
```

---

### Phase 7: Advanced RAG Implementation

> **Objective:** Build a complete Retrieval-Augmented Generation pipeline for document querying.

#### 7.1 Document Ingestion Pipeline

```python
# app/services/rag_service.py
from pypdf import PdfReader
from typing import List
import chromadb
from chromadb.config import Settings
import google.generativeai as genai
import uuid

class RAGService:
    def __init__(self, api_key: str, persist_dir: str = "./chroma_db"):
        genai.configure(api_key=api_key)
        self.embedding_model = "models/embedding-001"
        
        # Initialize ChromaDB
        self.chroma_client = chromadb.PersistentClient(
            path=persist_dir,
            settings=Settings(anonymized_telemetry=False)
        )
        self.collection = self.chroma_client.get_or_create_collection(
            name="documents",
            metadata={"hnsw:space": "cosine"}
        )
    
    def extract_text_from_pdf(self, pdf_data: bytes) -> str:
        """Extract all text from a PDF file."""
        reader = PdfReader(io.BytesIO(pdf_data))
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
```

#### 7.2 Chunking Strategies

```python
    def chunk_text(
        self, 
        text: str, 
        chunk_size: int = 1000, 
        overlap: int = 200
    ) -> List[str]:
        """
        Split text into overlapping chunks for embedding.
        
        Strategy: Fixed-size with overlap to maintain context.
        """
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            
            # Try to break at sentence boundary
            if end < len(text):
                # Look for sentence endings
                for sep in ['. ', '.\n', '! ', '? ']:
                    last_sep = text[start:end].rfind(sep)
                    if last_sep != -1:
                        end = start + last_sep + len(sep)
                        break
            
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            
            start = end - overlap
        
        return chunks
```

#### 7.3 Embedding Generation

```python
    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for a list of texts using Gemini."""
        embeddings = []
        
        for text in texts:
            result = genai.embed_content(
                model=self.embedding_model,
                content=text,
                task_type="retrieval_document"
            )
            embeddings.append(result['embedding'])
        
        return embeddings
```

#### 7.4 Indexing into ChromaDB

```python
    def ingest_document(
        self, 
        pdf_data: bytes, 
        document_name: str
    ) -> dict:
        """Full ingestion pipeline: extract, chunk, embed, index."""
        # Extract text
        text = self.extract_text_from_pdf(pdf_data)
        
        # Chunk text
        chunks = self.chunk_text(text)
        
        # Generate embeddings
        embeddings = self.generate_embeddings(chunks)
        
        # Generate unique IDs
        doc_id = str(uuid.uuid4())
        ids = [f"{doc_id}_{i}" for i in range(len(chunks))]
        
        # Index into ChromaDB
        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=chunks,
            metadatas=[{"source": document_name, "chunk": i} for i in range(len(chunks))]
        )
        
        return {
            "document_id": doc_id,
            "chunks_indexed": len(chunks),
            "document_name": document_name
        }
```

#### 7.5 Retrieval-Augmented Generation Endpoint

```python
    async def query(self, question: str, top_k: int = 5) -> str:
        """Query documents using RAG."""
        # Generate query embedding
        query_embedding = genai.embed_content(
            model=self.embedding_model,
            content=question,
            task_type="retrieval_query"
        )['embedding']
        
        # Search ChromaDB
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            include=["documents", "metadatas", "distances"]
        )
        
        # Build context from retrieved chunks
        context = "\n\n---\n\n".join(results['documents'][0])
        
        # Generate response with context
        model = genai.GenerativeModel('gemini-1.5-flash')
        prompt = f"""Based on the following context, answer the question.
        
Context:
{context}

Question: {question}

Answer:"""
        
        response = await model.generate_content_async(prompt)
        return response.text
```

**RAG API Endpoint:**

```python
# app/api/routes/rag.py
from fastapi import APIRouter, UploadFile, File, Depends
from app.services.rag_service import RAGService
from app.dependencies import get_rag_service

router = APIRouter(prefix="/rag", tags=["RAG"])

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    rag_service: RAGService = Depends(get_rag_service)
):
    """Upload and index a PDF document."""
    pdf_data = await file.read()
    result = rag_service.ingest_document(pdf_data, file.filename)
    return result

@router.post("/query")
async def query_documents(
    question: str,
    rag_service: RAGService = Depends(get_rag_service)
):
    """Query indexed documents using RAG."""
    answer = await rag_service.query(question)
    return {"question": question, "answer": answer}
```

---

### Phase 8: Production Readiness

> **Objective:** Containerize the application for consistent deployment.

#### 8.1 Dockerfile

```dockerfile
# Dockerfile
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### 8.2 Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - GOOGLE_API_KEY=${GOOGLE_API_KEY}
      - REDIS_URL=redis://redis:6379
      - CHROMA_PERSIST_DIR=/app/data/chroma
    volumes:
      - ./data:/app/data
    depends_on:
      - redis
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped

volumes:
  redis_data:
```

#### 8.3 GitHub Actions CI/CD Pipeline

```yaml
# .github/workflows/ci-cd.yml
name: CI/CD Pipeline

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: ${{ github.repository }}

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install pytest pytest-asyncio
      
      - name: Run tests
        run: pytest tests/ -v

  build:
    needs: test
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Log in to Container Registry
        uses: docker/login-action@v3
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
      
      - name: Build and push Docker image
        uses: docker/build-push-action@v5
        with:
          context: .
          push: true
          tags: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:latest

  deploy:
    needs: build
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
      - name: Deploy to production
        run: |
          echo "Deploying to production..."
          # Add deployment commands (e.g., Railway, Render CLI)
```

---

### Phase 9: Deployment & Monitoring

> **Objective:** Deploy to production and implement observability.

#### 9.1 Cloud Deployment Options

**Option A: Railway**
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

**Option B: Render**
```yaml
# render.yaml
services:
  - type: web
    name: omnisense-ai
    env: docker
    dockerfilePath: ./Dockerfile
    envVars:
      - key: GOOGLE_API_KEY
        sync: false
    healthCheckPath: /health
```

#### 9.2 Health Check Endpoint

```python
# app/api/routes/health.py
from fastapi import APIRouter
from datetime import datetime

router = APIRouter(tags=["Health"])

@router.get("/health")
async def health_check():
    """Health check endpoint for monitoring."""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0"
    }
```

#### 9.3 Prometheus Metrics

```python
# app/middleware/metrics.py
from prometheus_client import Counter, Histogram, generate_latest
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
import time

REQUEST_COUNT = Counter(
    'http_requests_total',
    'Total HTTP requests',
    ['method', 'endpoint', 'status']
)

REQUEST_LATENCY = Histogram(
    'http_request_duration_seconds',
    'HTTP request latency',
    ['method', 'endpoint']
)

class MetricsMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start_time = time.time()
        response = await call_next(request)
        
        REQUEST_COUNT.labels(
            method=request.method,
            endpoint=request.url.path,
            status=response.status_code
        ).inc()
        
        REQUEST_LATENCY.labels(
            method=request.method,
            endpoint=request.url.path
        ).observe(time.time() - start_time)
        
        return response

# Metrics endpoint
async def metrics_endpoint():
    return Response(
        content=generate_latest(),
        media_type="text/plain"
    )
```

#### 9.4 Grafana Dashboard Configuration

```json
{
  "dashboard": {
    "title": "OmniSense AI Monitoring",
    "panels": [
      {
        "title": "Request Rate",
        "type": "graph",
        "targets": [
          {
            "expr": "rate(http_requests_total[5m])",
            "legendFormat": "{{method}} {{endpoint}}"
          }
        ]
      },
      {
        "title": "Response Latency (p95)",
        "type": "graph",
        "targets": [
          {
            "expr": "histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m]))",
            "legendFormat": "p95 latency"
          }
        ]
      },
      {
        "title": "Error Rate",
        "type": "stat",
        "targets": [
          {
            "expr": "sum(rate(http_requests_total{status=~\"5..\"}[5m])) / sum(rate(http_requests_total[5m])) * 100",
            "legendFormat": "Error %"
          }
        ]
      }
    ]
  }
}
```

---

## 🚀 Installation & Local Setup

### Prerequisites

- **Python 3.11+** installed
- **Docker & Docker Compose** (optional, for containerized setup)
- **Google Cloud Account** with Gemini API access

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/omnisense-ai.git
cd omnisense-ai
```

### Step 2: Set Up Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` with your credentials:

```env
# Required
GOOGLE_API_KEY=your_gemini_api_key_here

# Optional
REDIS_URL=redis://localhost:6379
CHROMA_PERSIST_DIR=./chroma_db
DEBUG=true
```

### Step 3: Install Dependencies

**Option A: Using pip (Local Development)**

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

**Option B: Using Docker Compose (Recommended)**

```bash
docker-compose up --build
```

### Step 4: Run the Application

**Local Development:**

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**With Docker Compose:**

```bash
docker-compose up
```

### Step 5: Access the Application

Open your browser and navigate to:

- **Frontend UI:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/health

---

## 📖 Usage Guide

### Chat Mode

1. Open the application in your browser
2. Ensure **Chat** mode is selected in the header toggle
3. Type your message in the input field and press **Enter** or click **Send**
4. Watch the AI response stream in real-time
5. For voice input, click the **🎤** button and speak your query

### RAG Mode (Document Q&A)

1. Switch to **RAG** mode using the header toggle
2. Click **Upload Document** and select a PDF file
3. Wait for the ingestion confirmation
4. Ask questions about your uploaded documents
5. The AI will retrieve relevant context and provide informed answers

### Voice Interaction

1. Click the **🎤** microphone button to start voice recording
2. The animated orb will pulse to indicate listening
3. Speak your question clearly
4. The AI will respond both in text and via speech synthesis
5. Click the orb again to stop listening

---

## 🔮 Future Improvements

| Enhancement | Description |
|-------------|-------------|
| 🔐 **User Authentication** | Add OAuth2/JWT-based authentication for personalized experiences |
| 📑 **Extended Document Support** | Support DOCX, TXT, Markdown, and web page ingestion |
| 🌍 **Multi-Language Support** | Implement language detection and multilingual responses |
| 🧠 **Long-Term Memory** | Persist conversation history across sessions with user consent |
| 📊 **Analytics Dashboard** | Build admin dashboard for usage analytics and insights |
| 🔄 **Fine-Tuning Pipeline** | Add capability to fine-tune models on domain-specific data |
| 📱 **Mobile App** | Create React Native or Flutter mobile application |
| 🎥 **Video Understanding** | Extend multimodal capabilities to video content analysis |

---

## 📄 License & Credits

### License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2024 OmniSense AI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### Credits

- **Author:** [Mayor G]
- **AI Provider:** [Google Gemini](https://deepmind.google/technologies/gemini/)
- **Vector Database:** [ChromaDB](https://www.trychroma.com/)
- **Framework:** [FastAPI](https://fastapi.tiangolo.com/)

### Acknowledgments

Special thanks to:
- The Google DeepMind team for the Gemini API
- The FastAPI community for the excellent documentation
- All open-source contributors whose libraries made this project possible

---

<p align="center">
  <strong>Built with ❤️ and 🧠 by the OmniSense AI Team ....Thats me Mayor G🤖</strong>
</p>

<p align="center">
  <a href="#-omnisense-ai">Back to Top ↑</a>
</p>
