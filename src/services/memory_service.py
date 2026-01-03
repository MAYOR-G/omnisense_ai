from collections import deque

# This dictionary acts as our database
# Key: session_id (str) -> Value: List of messages
# We use 'deque' (double-ended queue) to automatically enforce the limit (Sliding Window)
sessions = {}

MAX_HISTORY = 10  # Only remember last 10 messages

def get_chat_history(session_id: str):
    """Retrieve history for a specific user."""
    return list(sessions.get(session_id, []))

def add_message(session_id: str, role: str, text: str):
    """
    Save a message to the history.
    role must be 'user' or 'model' (Gemini uses 'model' instead of 'assistant')
    """
    if session_id not in sessions:
        # Create a new deque with a max length
        sessions[session_id] = deque(maxlen=MAX_HISTORY)
    
    # Add the message object
    sessions[session_id].append({"role": role, "parts": [text]})

def clear_history(session_id: str):
    if session_id in sessions:
        del sessions[session_id]