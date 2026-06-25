from ass import VoiceAssistaant

def main():
    print("=" * 45)
    print("Voice Assistant Started\n")
    print("=" * 45)
    print("Say 'quit' or 'exit' to stop.\n")

    assistant = VoiceAssistaant()
    assistant.greet()
    assistant.run()

if __name__ == "__main__":
    main()