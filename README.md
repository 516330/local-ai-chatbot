# Local AI Chatbot

A privacy-friendly chatbot that runs fully on your own machine. It combines a
local large language model served by [Ollama](https://ollama.com) with a simple
web interface built using [Gradio](https://www.gradio.app). No API key, no cloud
service, and no internet connection are required once the model is downloaded.

## Features

- **100% local & private** — prompts and answers never leave your computer.
- **Streaming responses** — text appears word by word, just like a modern chat app.
- **Multi-turn memory** — the bot keeps the context of the current conversation.
- **Simple web UI** — a clean chat interface in the browser, no frontend code needed.
- **Lightweight dependencies** — only Gradio is required; HTTP calls use the Python standard library.

## Tech Stack

- Python 3
- Gradio (web interface)
- Ollama (local LLM runtime)
- Qwen2.5 7B (default open-source model)
- `urllib` and `json` from the standard library

## System requirements

- **Model:** Qwen2.5 7B Instruct (open-source, Apache 2.0), served by Ollama
- **Quantized size:** about 4.7 GB (Q4)
- **Context window:** 32,768 tokens
- **Memory:** 8 GB RAM minimum, 16 GB recommended
- **Platforms:** Windows, macOS, and Linux; a GPU is not required (it runs on CPU)

## Prerequisites

1. Install [Ollama](https://ollama/download) for your operating system.
2. Pull the model used by this project:

```bash
ollama pull qwen2.5:7b
```

## Installation

```bash
# 1. Create a virtual environment
python3 -m venv .venv

# 2. Activate it
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

## Running the App

```bash
python app.py
```

Then open `http://127.0.0.1:7860` in your browser and start chatting.

## How It Works

1. Gradio renders the chat interface and passes the user message plus the chat
   history to the `chat` function.
2. The messages are normalized into plain `role` / `content` pairs.
3. The function sends them to the local Ollama API (`http://localhost:11434/api/chat`)
   with streaming enabled.
4. Each incoming chunk is appended to the answer and yielded back to the UI,
   producing the streaming effect.

## Project Structure

```
local-ai-chatbot/
├── app.py             # Gradio UI and Ollama integration
├── requirements.txt   # Python dependencies
├── .gitignore
└── README.md
```
