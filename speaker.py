import pyttsx3

# Initialise once at module level to avoid re-init overhead on every call
_engine = pyttsx3.init()
_engine.setProperty("rate", 175)
_engine.setProperty("volume", 1.0)

# Optionally pick a female voice if available
voices = _engine.getProperty("voices")
for voice in voices:
    if "female" in voice.name.lower() or "zira" in voice.name.lower():
        _engine.setProperty("voice", voice.id)
        break

def speak(text: str) -> None:
    _engine.say(text)
    _engine.runAndWait()