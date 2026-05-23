# 🤖 MiMo Chat — Terminal AI Chatbot

**Beautiful terminal chatbot** powered by **MiMo V2.5** from Xiaomi.

A simple yet impressive CLI application that showcases MiMo's conversational AI capabilities with a beautiful terminal UI.

![MiMo Chat](https://img.shields.io/badge/MiMo-V2.5-6366f1?style=flat-square&logo=xiaomi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-3776ab?style=flat-square&logo=python&logoColor=white)
![Rich](https://img.shields.io/badge/Rich-13.0-000000?style=flat-square)

## ✨ Features

- 🎨 **Beautiful Terminal UI** — Rich library for stunning CLI experience
- 💬 **Multi-turn Conversation** — Maintains context across messages
- 📝 **Markdown Rendering** — Code blocks, tables, lists rendered beautifully
- 💾 **Persistent History** — Chat history saved automatically
- 📊 **Token Tracking** — Monitor API usage
- 🔧 **Simple Commands** — /help, /clear, /history, /save, /quit

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run

```bash
python src/main.py
```

### 3. Chat!

```
👤 You: What is machine learning?

🤖 MiMo: Machine learning is a subset of artificial intelligence 
that enables systems to learn and improve from experience without 
being explicitly programmed...
```

## 🎮 Commands

| Command | Description |
|---------|-------------|
| `/help` | Show help message |
| `/clear` | Clear chat history |
| `/history` | Show chat history |
| `/save` | Save conversation to markdown file |
| `/tokens` | Show token usage statistics |
| `/quit` or `/exit` | Exit and save history |

## ⚙️ Configuration

Set environment variables (optional):

```bash
export MIMO_API_KEY=your_api_key
export MIMO_BASE_URL=https://api.example.com/v1
export MIMO_MODEL=mimo-v2.5-pro
```

## 🏗️ Architecture

```
src/main.py
├── MiMo API Client (httpx)
├── Chat History Manager
├── Rich Terminal UI
│   ├── Welcome Banner
│   ├── Markdown Rendering
│   ├── Panels & Tables
│   └── Status Spinners
└── Command Handler (/help, /clear, etc.)
```

## 📁 Project Structure

```
mimo-chat/
├── src/
│   └── main.py           # Main application
├── requirements.txt      # Python dependencies
├── README.md             # This file
└── .gitignore
```

## 🤖 Why This Project?

This project demonstrates:

1. **MiMo V2.5 API Integration** — Real-world API usage
2. **Beautiful CLI Design** — Professional terminal UI with Rich
3. **Conversation Context** — Multi-turn dialogue with memory
4. **Error Handling** — Graceful API error management
5. **User Experience** — Intuitive commands and feedback

## 📄 License

MIT License

---

**Built with ❤️ for MiMo Orbit 100T**
