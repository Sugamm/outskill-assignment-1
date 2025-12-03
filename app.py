import streamlit as st
import os
import json
import requests
from datetime import datetime
from pathlib import Path
import uuid

# Configure page
st.set_page_config(
    page_title="ChatGPT Clone",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Constants
CHAT_HISTORY_DIR = "chat_history"
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL_NAME = "gpt-oss-120b"  # Will be configured for OpenRouter's OSS models

# Create chat history directory if it doesn't exist
Path(CHAT_HISTORY_DIR).mkdir(exist_ok=True)

# Initialize session state
if "current_chat_id" not in st.session_state:
    st.session_state.current_chat_id = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "api_key" not in st.session_state:
    st.session_state.api_key = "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"

def get_chat_filename(chat_id):
    """Generate filename for a chat ID"""
    return os.path.join(CHAT_HISTORY_DIR, f"{chat_id}.json")

def load_all_chats():
    """Load all chat metadata"""
    chats = []
    if os.path.exists(CHAT_HISTORY_DIR):
        for filename in os.listdir(CHAT_HISTORY_DIR):
            if filename.endswith(".json"):
                try:
                    with open(os.path.join(CHAT_HISTORY_DIR, filename), 'r') as f:
                        chat_data = json.load(f)
                        chats.append({
                            "id": chat_data.get("id", filename[:-5]),
                            "title": chat_data.get("title", "Untitled Chat"),
                            "created_at": chat_data.get("created_at", ""),
                            "updated_at": chat_data.get("updated_at", "")
                        })
                except:
                    pass
    # Sort by updated_at (most recent first)
    chats.sort(key=lambda x: x.get("updated_at", ""), reverse=True)
    return chats

def load_chat(chat_id):
    """Load a specific chat's messages"""
    filename = get_chat_filename(chat_id)
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            chat_data = json.load(f)
            return chat_data.get("messages", [])
    return []

def save_chat(chat_id, messages, title=None):
    """Save chat to JSON file"""
    filename = get_chat_filename(chat_id)
    
    # Load existing chat data if it exists
    chat_data = {}
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            chat_data = json.load(f)
    
    # Update chat data
    chat_data["id"] = chat_id
    chat_data["messages"] = messages
    chat_data["updated_at"] = datetime.now().isoformat()
    
    # Set title if provided or if it's a new chat
    if title:
        chat_data["title"] = title
    elif "title" not in chat_data:
        # Generate title from first user message
        for msg in messages:
            if msg["role"] == "user":
                chat_data["title"] = msg["content"][:50] + ("..." if len(msg["content"]) > 50 else "")
                break
        if "title" not in chat_data:
            chat_data["title"] = "New Chat"
    
    # Set created_at if it's a new chat
    if "created_at" not in chat_data:
        chat_data["created_at"] = datetime.now().isoformat()
    
    # Save to file
    with open(filename, 'w') as f:
        json.dump(chat_data, f, indent=2)

def create_new_chat():
    """Create a new chat and return its ID"""
    chat_id = str(uuid.uuid4())
    st.session_state.current_chat_id = chat_id
    st.session_state.messages = []
    save_chat(chat_id, [])
    return chat_id

def call_openrouter_api(messages, api_key):
    """Call OpenRouter API"""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:8501",  # Optional
        "X-Title": "Streamlit ChatGPT Clone"  # Optional
    }
    
    data = {
        "model": "deepseek/deepseek-chat",  # Using DeepSeek as an alternative OSS model
        "messages": messages
    }
    
    response = requests.post(OPENROUTER_API_URL, headers=headers, json=data)
    
    if response.status_code == 200:
        return response.json()["choices"][0]["message"]["content"]
    else:
        raise Exception(f"API Error: {response.status_code} - {response.text}")

def summarize_conversation(messages, api_key):
    """Generate a summary of the conversation"""
    if not messages:
        return "No messages to summarize."
    
    # Create summary prompt
    conversation_text = "\n".join([
        f"{msg['role'].upper()}: {msg['content']}" 
        for msg in messages
    ])
    
    summary_messages = [
        {
            "role": "user",
            "content": f"Please provide a concise summary of the following conversation:\n\n{conversation_text}"
        }
    ]
    
    try:
        summary = call_openrouter_api(summary_messages, api_key)
        return summary
    except Exception as e:
        return f"Error generating summary: {str(e)}"

# Custom CSS for styling
st.markdown("""
<style>
    /* Dark mode styles */
    .stApp {
        background-color: #1a1a1a;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #2d2d2d;
    }
    
    /* Chat message styling */
    .stChatMessage {
        background-color: #2d2d2d;
        border-radius: 10px;
        padding: 10px;
        margin: 5px 0;
    }
    
    /* Button styling */
    .stButton button {
        width: 100%;
        border-radius: 8px;
        background-color: #4a4a4a;
        color: white;
        border: none;
        padding: 10px;
        transition: background-color 0.3s;
    }
    
    .stButton button:hover {
        background-color: #5a5a5a;
    }
    
    /* Input field styling */
    .stTextInput input {
        background-color: #2d2d2d;
        color: white;
        border: 1px solid #4a4a4a;
        border-radius: 8px;
    }
    
    /* Chat title in sidebar */
    .chat-title {
        cursor: pointer;
        padding: 10px;
        margin: 5px 0;
        background-color: #3d3d3d;
        border-radius: 8px;
        transition: background-color 0.3s;
    }
    
    .chat-title:hover {
        background-color: #4d4d4d;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("💬 Chat History")
    
    # API Key input
    api_key = st.text_input(
        "OpenRouter API Key",
        type="password",
        value=st.session_state.api_key,
        help="Enter your OpenRouter API key"
    )
    st.session_state.api_key = api_key
    
    st.markdown("---")
    
    # New Chat button
    if st.button("➕ New Chat", use_container_width=True):
        create_new_chat()
        st.rerun()
    
    st.markdown("---")
    
    # Display all chats
    st.subheader("Previous Chats")
    chats = load_all_chats()
    
    if chats:
        for chat in chats:
            is_current = chat["id"] == st.session_state.current_chat_id
            button_type = "primary" if is_current else "secondary"
            
            if st.button(
                f"{'📍 ' if is_current else ''}{chat['title']}",
                key=f"chat_{chat['id']}",
                use_container_width=True,
                type=button_type
            ):
                st.session_state.current_chat_id = chat["id"]
                st.session_state.messages = load_chat(chat["id"])
                st.rerun()
    else:
        st.info("No chats yet. Click 'New Chat' to start!")

# Main chat interface
st.title("🤖 ChatGPT Clone")

# Create initial chat if none exists
if st.session_state.current_chat_id is None:
    create_new_chat()

# Display current chat title
if st.session_state.current_chat_id:
    chats = load_all_chats()
    current_chat = next((c for c in chats if c["id"] == st.session_state.current_chat_id), None)
    if current_chat:
        st.caption(f"Chat: {current_chat['title']}")

# Summarize button
col1, col2, col3 = st.columns([1, 1, 4])
with col1:
    if st.button("📝 Summarize Conversation", use_container_width=True):
        if not st.session_state.api_key:
            st.error("Please enter your OpenRouter API key in the sidebar.")
        elif not st.session_state.messages:
            st.warning("No messages to summarize.")
        else:
            with st.spinner("Generating summary..."):
                summary = summarize_conversation(st.session_state.messages, st.session_state.api_key)
                st.info(f"**Summary:**\n\n{summary}")

st.markdown("---")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Type your message here..."):
    if not st.session_state.api_key:
        st.error("Please enter your OpenRouter API key in the sidebar.")
    else:
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get assistant response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response = call_openrouter_api(st.session_state.messages, st.session_state.api_key)
                    st.markdown(response)
                    
                    # Add assistant response to messages
                    st.session_state.messages.append({"role": "assistant", "content": response})
                    
                    # Save chat
                    save_chat(st.session_state.current_chat_id, st.session_state.messages)
                    
                except Exception as e:
                    st.error(f"Error: {str(e)}")

# Footer
st.markdown("---")
st.caption("Built with Streamlit • Powered by OpenRouter API")
