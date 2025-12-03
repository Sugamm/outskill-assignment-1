# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip3 install -r requirements.txt
```

### Step 2: Get Your API Key
1. Visit [OpenRouter](https://openrouter.ai/)
2. Sign up/Login
3. Go to "API Keys" section
4. Create a new API key
5. Copy the key

### Step 3: Run the Application
```bash
python3 -m streamlit run app.py
```

The app will open automatically at: http://localhost:8501

## 📋 First Time Usage

1. **Enter API Key**: Paste your OpenRouter API key in the sidebar (top left)
2. **Start Chatting**: Type a message in the chat input at the bottom
3. **Try Features**:
   - Click "➕ New Chat" to start a new conversation
   - Click "📝 Summarize Conversation" to get an AI summary
   - Click on previous chats in the sidebar to switch between them

## 💡 Tips

- **All chats are auto-saved** - No need to manually save
- **Dark mode is enabled by default** - Easy on the eyes!
- **Chat history persists** - Your conversations are stored in `chat_history/` folder
- **Switch models** - Edit line 27 in `app.py` to use different AI models

## 🎯 Key Features

✅ Multiple chat sessions  
✅ Persistent chat history  
✅ Conversation summarization  
✅ Dark mode interface  
✅ Easy chat switching  
✅ Auto-generated chat titles  

## 📝 Available Commands

While the app is running:
- Press `Ctrl+C` in terminal to stop the app
- Edit `app.py` and save - Streamlit will auto-reload

## 🔧 Troubleshooting

**Issue: "Command not found: pip"**
- Use `pip3` instead of `pip`

**Issue: "Module not found"**
- Run: `pip3 install -r requirements.txt`

**Issue: "API Error"**
- Check your API key is valid
- Ensure you have credits in OpenRouter account

---

Need more details? Check `README.md`
