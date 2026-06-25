import speech_recognition as sr
from speaker import speak
from command import handle_command

class VoiceAssistaant:
    def __init__(self, name: str = "Arial"):
        self.name = name
        self.recognizer = sr.Recognizer()
        self.recognizer.pause_threshold = 1
        self.recognizer.energy_threshold = 300

    #Greeting
    def greet(self):
        from datetime import datetime
        hour = datetime.now().hour
        if hour < 12:
            period = "Good Morning"
        elif hour < 17:
            period = "Good afternoon"
        else:
            period = "Good Evening"

        message = f"{period}! I'm {self.name}, your voice assistant. How can I help you?"
        print(f"[{self.name}]: {message}")
        speak(message)

    # Listen 
    def listen(self) -> str | None:

        with sr.Microphone() as source:
            print("\n[Listening...]")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            try:
                audio = self.recognizer.listen(source, timeout=7, phrase_time_limit=10)
            except sr.WaitTimeoutError:
                speak("[Timeout] No speech detected.")
                return None
            
        print("[Processing...]")
        try:
            text = self.recognizer.recognize_google(audio)
            print(f"[You]: {text}")
            return text.lower().strip()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that. Could you repeat?")
            return None
        except sr.RequestError:
            speak("I'm having trouble reaching the speech service. Please check your internet.")
            return None
        
    # Main loop 
    def run(self):
        while True:
            query = self.listen()
            if query is None:
                continue
            
            # Exit Loop
            if any(word in query for word in ("quit", "exit", "bye", "goodbye")):
                msg = "Goodbye! Have a great day!"
                print(f"[{self.name}]: {msg}")
                speak(msg)
                break

            # Dispatch to command handler
            response = handle_command(query)
            print(f"[{self.name}]: {response}")
            speak(response)
