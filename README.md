# FamilyCare: Multi-Agent WhatsApp System

**FamilyCare** is an advanced **Multi-Agent Orchestration System** designed to manage family communications on WhatsApp. It acts as a layered "Brain" between your family members and you, handling routine conversations while ensuring your privacy and schedule remain protected.

## Key Features
- **Multi-Agent Architecture**: Three specialized AI agents (Emotion, Guard, Response) work in synchronization.
- **Privacy First**: The `GuardAgent` automatically blocks and alerts you if someone asks for personal information about other family members.
- **Scheduling Protection**: Prevents the AI from committing to meetings or dates, escalating these requests to the human owner.
- **Humanized Responses**: Simulates natural human behavior with custom casual tones and realistic response delays.
- **Memory System**: Recalls the last 10 messages of every conversation to provide high-context, personalized replies.
- **Multi-Contact Support**: Dynamically manages profiles for Mother, Father, Brother, and Sister.

## Technical Architecture
The project follows a **Multi-Agent Orchestration** pattern:

- **Brain (The Orchestrator)**: The central logic that manages the workflow and coordinates data between agents.
- **Specialized AI Agents**:
    - `EmotionAgent`: Expert in emotional intelligence. Analyzes mood, intensity, and urgency.
    - `GuardAgent`: Security expert. Detects privacy leaks and scheduling violations.
    - `ResponseAgent`: Character specialist. Mimics your specific style and relationship dynamics.
- **Utility Layers**:
    - `Humanizer`: Adds natural "human" imperfections like typos and delays.
    - `MemorySystem`: Persistent storage for conversation history.

## Getting Started

### 1. Installation
```bash
git clone https://github.com/your-username/whatsapp-agent.git
cd whatsapp-agent
pip install -r requirements.txt
```

### 2. Configuration
Create a `.env` file (see `.env.example`) and add your keys:
- **OpenRouter API Key** (for LLM access)
- **WhatsApp Cloud API Credentials** (Token, Phone ID, Business Account ID)

### 3. Local Terminal Testing
Verify the logic without needing a WhatsApp account:
```bash
python main.py
```

### 4. Real WhatsApp Testing (Cloud API + Ngrok)
To connect to real phone numbers, follow the detailed guide in:
[WhatsApp Deployment Guide](.agent/workflows/run-whatsapp.md)

## Privacy & Safety
This agent is built with strict privacy rules. The `GuardAgent` will **block any automated reply** and alert the owner if:
- They ask "Where is your brother?" or similar.
- They ask "Let's meet tomorrow" or "What is the address?".

## Future Work
- **Topic Precision**: Transition the agent towards a highly specialized knowledge base, allowing it to be extremely precise and restricted to specific authorized topics only.
- **Real-time Location Integration**: Integration with GPS/Location services to allow the agent to answer "Where are you?" questions accurately based on real-time data (e.g., "I'm currently at school").
- **Voice Message Support**: Adding Speech-to-Text (STT) and Text-to-Speech (TTS) capabilities to handle WhatsApp audio messages.
- **Calendar Synchronization**: Connecting with Google Calendar or iCloud to allow the agent to verify availability before escalating scheduling requests.
- **Mobile Dashboard**: A lightweight web interface to monitor agent activity and update contact rules remotely.

## License
MIT License.
