# Voice-Agent-Interrupt-Handler

## 📌 Project Overview

This project implements a **real-time conversational voice AI agent** using the **LiveKit Agents framework** in Python.  
It integrates a full **voice pipeline** including:

- **Speech-to-Text (STT)**  
- **Voice Activity Detection (VAD)**  
- **Turn detection**  
- **Language model (LLM)**  
- **Text-to-Speech (TTS)**

The agent detects user speech and avoids interrupting itself on trivial user sounds or filler words for a smoother, natural interaction.

This setup follows the **LiveKit Voice AI Quickstart** guide to get a voice agent running in your local terminal.:contentReference[oaicite:0]{index=0}

---

## 🧠 Voice Pipeline

The agent uses LiveKit’s voice pipeline:

1. **STT:** Live spoken user audio is converted to text.
2. **VAD:** Detects when the user is speaking.
3. **Turn Detection:** Determines conversational turns.
4. **LLM:** Generates AI responses.
5. **TTS:** Synthesizes spoken audio replies.

All this is managed inside a LiveKit Agents session.

---

## 📁 Folder Structure

```text
Voice-Agent-Interrupt-Handler/
├── .venv/            # Virtual environment
├── .env.local        # Environment variables
├── agent.py          # Main agent script
├── pyproject.toml    # Dependency and project config
├── uv.lock           # Dependency lock file
└── readme.md
```
## 🧾 Prerequisites

Before running the agent locally, make sure you have:

- **Python 3.9+** installed
- A **LiveKit server or LiveKit Cloud account**
- Required API keys for:
  - LiveKit

---
## 💻 Setup & Run Instructions

Follow these steps to run the agent in your local console using LiveKit, as shown in the Voice AI Quickstart.

---

### 1️⃣ Clone or Navigate to the Project

```bash
cd Voice-Agent-Interrupt-Handler
```
### 2️⃣ Create & Activate the Virtual Environment

**Windows (CMD / PowerShell)**

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3️⃣ Install Dependencies

Install the required dependencies using **uv** or **pip**:

```bash
uv sync
```
**or**

```bash
pip install -r requirements.txt
```
### 4️⃣ Create `.env.local`

Create a file named **`.env.local`** in the project root and add your environment variables:

```env
LIVEKIT_URL=your_livekit_url
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_API_SECRET=your_livekit_api_secret
```
This file should contain all credentials required for LiveKit.

### 5️⃣ Run the Agent in Console Mode

Start the voice agent and interact with it directly from the terminal:

```bash
uv run agent.py console
```
This runs the agent in console chat mode, allowing you to speak and receive responses in your terminal.

## 🚀 Example Interaction

Once the agent is running, you can:

- Speak or type input
- Hear voice responses from the agent
- View **STT output and runtime logs** in real time

---

## 📖 Notes

- This setup follows the **LiveKit Voice AI Quickstart** documentation for Python
- Console mode is the simplest way to test the agent locally
- Filler word handling is lightly included to improve conversational flow

---

## 🔗 Reference

**LiveKit Voice AI Quickstart — Build and run your first voice agent**  
https://docs.livekit.io/agents/start/voice-ai-quickstart.md

