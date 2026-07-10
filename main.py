from speech import speak, listen
from reasoning import analyze

speak("Hello. I am your healthcare assistant Please tell me your symptoms..")

while True:

    

    user_text = listen()

    if user_text == "":
        speak("Sorry I could not understand.")
        continue

    if "exit" in user_text.lower():
        speak("Take care. Goodbye.")
        break

    result = analyze(user_text)

    response = (
        f"{result['condition']}. "
        f"Advice: {result['advice']}"
    )

    speak(response)