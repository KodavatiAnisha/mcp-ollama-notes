Local LLM Note System

Local LLM Note System is a simple AI-powered note management application built using FastAPI and a locally running Large Language Model (LLM) through Ollama.

This project demonstrates how to integrate a local LLM with a backend API to create, store, and manage notes without relying on any cloud services.

Features

Create and save notes locally

Persistent file-based storage

Integration with a local LLM (Ollama)

REST API built using FastAPI

Fully local setup with no cloud dependency

Privacy-focused architecture

Tech Stack

Backend: FastAPI

LLM Runtime: Ollama

Language: Python

Server: Uvicorn

Storage: Local file system

Project Structure
mcp_note/
│
├── server.py
├── client.py
├── notes/
└── README.md
Installation and Setup
1. Clone the Repository
git clone https://github.com/your-username/local-llm-note-system.git
cd local-llm-note-system
2. Create Virtual Environment
python -m venv venv
venv\Scripts\activate
3. Install Dependencies
pip install fastapi uvicorn pydantic

If using Ollama client:

pip install ollama
4. Install and Run Ollama

Install Ollama from its official website.

Pull a model (example):

ollama pull llama2

Make sure Ollama is running before starting the server.

5. Run the FastAPI Server
uvicorn server:app --reload

Server runs at:

http://127.0.0.1:8000
6. Run the Client

Open a new terminal and run:

python client.py
How It Works

The client sends an HTTP POST request to the FastAPI server.

The server processes the request and stores the note locally.

If AI processing is required, the request is sent to Ollama.

The response is returned to the client.

Notes are saved inside the notes/ directory.



