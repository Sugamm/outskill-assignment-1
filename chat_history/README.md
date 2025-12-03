# Chat History Directory
# This directory stores all chat conversations as JSON files
# Each file is named with a unique chat ID: {uuid}.json

# Example chat file structure:
# {
#   "id": "550e8400-e29b-41d4-a716-446655440000",
#   "title": "First Chat",
#   "created_at": "2025-12-03T21:39:33.123456",
#   "updated_at": "2025-12-03T21:45:12.654321",
#   "messages": [
#     {"role": "user", "content": "Hello!"},
#     {"role": "assistant", "content": "Hi! How can I help you?"}
#   ]
# }


To create a ChatGPT-like application using Streamlit with the following requirements:

Build a chatbot interface on the right side that uses GPT OSS 120 billion parameter model from OpenRouter API
Include a "summarize conversation" button that provides a summary of the entire chat
Create a sidebar on the left with a "new chat" button
Maintain chat history across multiple chats - when you click on a chat, it should show the previous conversation
Each new chat should appear in the sidebar and be selectable
Chat history should be stored in JSON files to keep everything isolated
Optional: Implement dark mode if time permits
