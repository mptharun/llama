# Llama Weather Chatbot for India

A web-based weather detection chatbot for India using Llama model with RAG (Retrieval Augmented Generation) functionality.

## Features

- **Llama 2 Integration**: Uses Ollama to run Llama 2 model locally
- **Web Interface**: Modern, responsive HTML5 interface (no Python version dependency)
- **RAG (Retrieval Augmented Generation)**: Retrieves relevant weather information from knowledge base
- **Weather Knowledge Base**: Contains information about:
  - Indian weather patterns (monsoon, summer, winter)
  - Major cities' climate data
  - Weather alerts and warnings
- **Flask Backend**: Lightweight API server
- **Auto-Installer**: Simple one-click setup

## Project Structure

```
llama chotbot/
├── backend/
│   └── main.py                 # Flask server with Llama integration
├── frontend/
│   ├── templates/
│   │   └── index.html          # Web interface
│   └── static/
│       ├── style.css           # Styling
│       └── script.js           # Frontend logic
├── rag_data/
│   └── weather_knowledge_base.py
├── requirements.txt
└── run.bat / run.sh            # Quick launcher
```

## Quick Start

### Windows
Double-click: **run.bat**

### Linux/Mac
```bash
bash run.sh
```

### Manual Start
```bash
pip install -r requirements.txt
python backend/main.py
```

Then open: **http://127.0.0.1:5000**

## Requirements

1. **Ollama** (https://ollama.ai/)
   - Download and install from the website
   - Ollama will automatically manage the Llama 2 model

2. **Python** (minimum 3.5+, 3.8+ recommended)
   - Already installed on your system

3. **Dependencies** (automatically installed)
   - Flask: Web framework
   - Requests: HTTP library

## First Time Setup

1. **Install Ollama** from https://ollama.ai/
2. **Run run.bat** (Windows) or **bash run.sh** (Linux/Mac)
3. **Wait for dependencies** to install
4. **Browser opens automatically** to http://127.0.0.1:5000
5. **Start chatting!**

## Usage

### Example Questions
- "What is the weather in Delhi?"
- "When is monsoon season in India?"
- "Tell me about summer weather in Mumbai"
- "What should I do during a heat wave?"
- "How much rainfall does Bangalore get?"
- "Explain cyclone warnings"
- "Best time to visit Goa?"

### Chat Features
- Type your question and press Enter or click Send
- View conversation history with timestamps
- Clear chat anytime
- View RAG database information

## API Endpoints

Backend runs on: `http://127.0.0.1:5000`

- `GET /` - Open web interface
- `POST /api/chat` - Send message
- `GET /api/health` - Check server status
- `GET /api/history` - Get chat history
- `POST /api/clear` - Clear history

## Troubleshooting

### "Cannot connect to backend"
- Make sure `python backend/main.py` is running
- Check if port 5000 is available
- Restart the backend server

### "Ollama not found"
- Install Ollama from https://ollama.ai/
- Restart your terminal after installation
- Make sure Ollama service is running

### Slow responses
- First response takes time (model warm-up)
- Requires 8GB+ RAM
- Subsequent responses are faster

### Dependencies won't install
- Update Python to 3.8+: https://python.org
- Try: `pip install --upgrade setuptools`
- Then: `pip install -r requirements.txt`

## Architecture

```
User Browser (http://127.0.0.1:5000)
        ↓
    HTML/CSS/JS Frontend
        ↓
Flask Backend (http://127.0.0.1:5000/api)
        ↓
    RAG Database (Search queries)
        ↓
    Ollama (Llama 2 Model on http://localhost:11434)
```

## RAG Database

Includes comprehensive weather information for India:
- **Seasons**: Monsoon, Summer, Winter, Northeast Monsoon
- **Cities**: Mumbai, Delhi, Bangalore, Chennai, Kolkata, Hyderabad, Jaipur, Goa
- **Phenomena**: Cyclones, Heat waves, Cold waves, Fog, Dust storms, Lightning
- **Health Alerts**: Heat stroke, Respiratory issues, Water-borne diseases
- **Agricultural Impact**: Kharif & Rabi crops timing

## Performance

- **First Run**: 2-5 minutes (Llama 2 model initialization)
- **Model Size**: ~4GB disk space
- **Memory**: 8GB+ RAM recommended
- **Response Time**: 5-30 seconds

## Notes

- Backend must be running for chatbot to work
- If port 5000 is in use, see Troubleshooting
- Ollama must have Llama 2 model available
- Web interface works on any browser

## Support

1. Check Troubleshooting section above
2. Ensure Ollama is running: `ollama serve`
3. Ensure backend is running: `python backend/main.py`
4. Check console for error messages

---

**Created with ❤️ for India weather information**

