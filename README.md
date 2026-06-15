# Project 1: Rule-Based AI Chatbot 🤖

## Overview
A rule-based chatbot built as part of the DecodeLabs Industrial Training Kit (Batch 2026).
The goal was to master **control flow and logic** — the foundation before moving into
probabilistic/generative AI models. The bot responds to predefined inputs using a
dictionary-based knowledge base, runs in a continuous loop, and has both a terminal
version and a web-based version.

## Features
- Continuous input loop (`while True`)
- Input sanitization (handles case differences and extra whitespace)
- Dictionary-based knowledge base with 8+ intents
- Fallback response for unrecognized input
- Clean exit command (terminal version)
- Partial keyword matching (e.g., detects "name" anywhere in a sentence)
- Web-based chat interface built with Flask

## How It Looks

![DecodeBot Web Chat UI](screenshot/chat-ui.png)

## Project Structure

```
Project1_ChatBot/
├── chatbot.py        # Terminal version of the chatbot
├── app.py            # Flask server for the web version
├── templates/
│   └── index.html    # Chat UI for the web version
├── screenshot/
│   └── chat-ui.png   # Screenshot of the web UI
└── README.md
```

## How to Run

### Terminal Version
```bash
python chatbot.py
```
Type messages and press Enter. Type `bye` to exit.

### Web Version
```bash
python app.py
```
Then open `http://127.0.0.1:5000` in your browser.

## Example Interactions
- "Hello" → Hi there! How can I help you today?
- "What can you do" → I can chat with you about basic things and answer simple questions!
- "Tell me your name" → My name is DecodeBot!
- "asdfgh" → I do not understand. Try saying 'help'.

## What I Learned
- Control flow with `if`/`elif`/loops
- Why dictionaries (`O(1)` lookup) are more efficient than long if-elif chains (`O(n)`)
- The "IPO model" (Input → Process → Output) as a blueprint for AI systems
- How rule-based logic forms the deterministic "guardrails" layer underneath generative AI
- Basics of Flask for turning a Python script into a web app

## Tech Stack
- Python 3
- Flask
- HTML / CSS / JavaScript

## Author
Built as part of the DecodeLabs Industrial Training Kit, 2026.