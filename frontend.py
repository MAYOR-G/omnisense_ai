import streamlit as st
import httpx
import asyncio

# The URL of your FastAPI Backend
BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="OmniSense AI", layout="wide")
st.title("🤖 OmniSense AI: Multimodal Intelligence")

# Sidebar for Mode Selection
mode = st.sidebar.selectbox("Select Mode", ["Chat", "Vision Analysis", "Audio Analysis"])

# --- 1. CHAT MODE ---
if mode == "Chat":
    st.header("Chat with Memory")
    
    # Session ID Management
    session_id = st.sidebar.text_input("Session ID", value="user_123")
    if st.sidebar.button("Clear Memory"):
        httpx.delete(f"{BACKEND_URL}/chat/session/{session_id}")
        st.success("Memory Cleared!")

    # Chat Input
    user_input = st.text_input("Type your message...")
    
    if st.button("Send") and user_input:
        with st.spinner("Thinking..."):
            try:
                # Send to our API
                response = httpx.post(
                    f"{BACKEND_URL}/chat/session", 
                    json={"session_id": session_id, "prompt": user_input},
                    timeout=30.0
                )
                data = response.json()
                st.markdown(f"**AI:** {data['response']}")
                st.caption(f"Memory Depth: {data['history_count']} messages")
            except Exception as e:
                st.error(f"Connection Error: {e}")

# --- 2. VISION MODE ---
elif mode == "Vision Analysis":
    st.header("👁️ Vision Analysis")
    
    uploaded_file = st.file_uploader("Upload an Image", type=["jpg", "png", "jpeg"])
    prompt = st.text_input("Ask about the image", value="Describe this image in detail.")
    
    if uploaded_file and st.button("Analyze Image"):
        st.image(uploaded_file, caption="Your Image", width=300)
        with st.spinner("Looking at image..."):
            try:
                # Prepare the file for upload
                files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
                
                response = httpx.post(
                    f"{BACKEND_URL}/analyze-image", 
                    params={"prompt": prompt}, # Send prompt as query param
                    files=files,
                    timeout=30.0
                )
                st.success(response.json()["response"])
            except Exception as e:
                st.error(f"Error: {e}")

# --- 3. AUDIO MODE ---
elif mode == "Audio Analysis":
    st.header("👂 Audio Analysis")
    
    uploaded_audio = st.file_uploader("Upload Audio", type=["mp3", "wav"])
    prompt = st.text_input("Ask about the audio", value="Transcribe and summarize this.")
    
    if uploaded_audio and st.button("Analyze Audio"):
        st.audio(uploaded_audio)
        with st.spinner("Listening..."):
            try:
                files = {"file": (uploaded_audio.name, uploaded_audio, uploaded_audio.type)}
                
                response = httpx.post(
                    f"{BACKEND_URL}/analyze-audio", 
                    params={"prompt": prompt},
                    files=files,
                    timeout=60.0
                )
                st.success(response.json()["response"])
            except Exception as e:
                st.error(f"Error: {e}")