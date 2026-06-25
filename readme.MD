
🎙️ Voice Assistant — Arial

A beginner-friendly Python voice assistant that listens to spoken commands,
understands them, and responds both verbally and in the terminal.

📁 Project Structure

voice_assistant/
├── main.py          # Entry point — run this
├── assistant.py     # VoiceAssistant class (listen → process → speak loop)
├── speaker.py       # Text-to-speech (pyttsx3, fully offline)
├── commands.py      # All command handlers (add new features here)
├── requirements.txt # Python dependencies
└── README.md