# ChatGPT Clone - Streamlit Application

A feature-rich ChatGPT-like application built with Streamlit and powered by OpenRouter API.

## Features

✨ **Core Features:**
- 💬 Chat interface with OpenRouter API integration (DeepSeek/OSS models)
- 📝 Conversation summarization with a single click
- 💾 Persistent chat history stored in JSON files
- 🔄 Multiple chat sessions with easy switching
- 🎨 Dark mode interface for comfortable viewing
- 📱 Responsive design with sidebar navigation

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get OpenRouter API Key

1. Visit [OpenRouter](https://openrouter.ai/)
2. Sign up for an account
3. Generate an API key from your dashboard
4. Copy the API key for use in the application

### 3. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Usage Guide

### Getting Started

1. **Enter API Key**: When you first open the app, enter your OpenRouter API key in the sidebar
2. **Start Chatting**: Type your message in the chat input at the bottom
3. **View Response**: The AI will respond to your message

### Managing Chats

- **New Chat**: Click the "➕ New Chat" button in the sidebar to start a fresh conversation
- **Switch Chats**: Click on any previous chat in the sidebar to load that conversation
- **Auto-Save**: All chats are automatically saved as you type

### Summarize Conversations

- Click the "📝 Summarize Conversation" button to get an AI-generated summary of your current chat
- The summary will appear in an info box above the chat

### Chat History

- All chats are stored in the `chat_history/` directory as JSON files
- Each chat has a unique ID and is saved with metadata (title, timestamps)
- Chat titles are automatically generated from the first user message

## Technical Details

### Architecture

- **Frontend**: Streamlit
- **API**: OpenRouter (using DeepSeek or other OSS models)
- **Storage**: JSON files (one file per chat)
- **State Management**: Streamlit session state

### File Structure

```
.
├── app.py                 # Main application file
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── chat_history/         # Directory for chat JSON files (auto-created)
    ├── {chat-id-1}.json
    ├── {chat-id-2}.json
    └── ...
```

### Chat Storage Format

Each chat is stored as a JSON file with the following structure:

```json
{
  "id": "unique-chat-id",
  "title": "Chat Title",
  "created_at": "2025-12-03T21:39:33",
  "updated_at": "2025-12-03T21:45:12",
  "messages": [
    {
      "role": "user",
      "content": "Hello!"
    },
    {
      "role": "assistant",
      "content": "Hi! How can I help you?"
    }
  ]
}
```

## OpenRouter Models

The application uses DeepSeek by default, but you can easily modify it to use other models:

**Available OSS Models:**
- `deepseek/deepseek-chat` (Default)
- `meta-llama/llama-3.1-405b-instruct` (if you want a large model)
- `google/gemma-2-9b-it`
- `mistralai/mistral-7b-instruct`

To change the model, edit line 27 in `app.py`:
```python
"model": "deepseek/deepseek-chat",  # Change this to your preferred model
```

## Customization

### Styling

The dark mode styling can be customized in the CSS section of `app.py` (lines 130-185). You can modify:
- Background colors
- Button styles
- Chat message appearance
- Sidebar styling

### Features to Add

Some ideas for extending the application:
- Export chat as PDF or text file
- Search through chat history
- Delete individual chats
- Chat folders/categories
- Voice input support
- Image generation integration

## Troubleshooting

### API Key Issues
- Make sure your OpenRouter API key is valid
- Check that you have credits in your OpenRouter account

### Chat Not Saving
- Ensure the application has write permissions in the directory
- Check that `chat_history/` folder exists

### Model Errors
- Verify the model name is correct
- Some models may require different pricing plans

## License

This project is open source and available for personal and commercial use.

## Support

For issues or questions:
1. Check the OpenRouter [documentation](https://openrouter.ai/docs)
2. Review Streamlit [documentation](https://docs.streamlit.io/)
3. Open an issue in the project repository

---

Built with ❤️ using Streamlit and OpenRouter
