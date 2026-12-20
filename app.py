import json
import urllib.request

import gradio as gr

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:7b"


def extract_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, dict):
        if "text" in content:
            return str(content["text"])
        if "path" in content:
            return f"[file: {content['path']}]"
        return json.dumps(content, ensure_ascii=False)
    if isinstance(content, (list, tuple)):
        parts = [extract_text(item) for item in content]
        return " ".join(part for part in parts if part)
    return str(content)


def normalize_messages(messages):
    cleaned = []
    for msg in messages:
        cleaned.append(
            {
                "role": msg.get("role", "user"),
                "content": extract_text(msg.get("content", "")),
            }
        )
    return cleaned


def chat(message, history):
    raw_messages = history + [{"role": "user", "content": message}]
    messages = normalize_messages(raw_messages)

    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": True,
    }

    req = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )

    full_answer = ""
    with urllib.request.urlopen(req) as response:
        for line in response:
            chunk = json.loads(line.decode("utf-8"))
            full_answer += chunk["message"]["content"]
            yield full_answer


demo = gr.ChatInterface(
    fn=chat,
    title="Local AI Chatbot",
    description="A privacy-friendly chatbot powered by a local LLM (Qwen2.5 via Ollama).",
    examples=[
        "Hello! Who are you?",
        "Explain AI in one sentence.",
        "Write a short Python function that adds two numbers.",
    ],
)


if __name__ == "__main__":
    demo.launch()
