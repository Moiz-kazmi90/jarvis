import speech_recognition as sr
import pyttsx3
import datetime
import os
import webbrowser

# 🔊 Initialize TTS engine
engine = pyttsx3.init()

def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen to microphone and return text"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("🔎 Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"👤 You said: {query}")
    except Exception as e:
        print("⚠️ Could not understand. Please say again.")
        speak("Sorry, I didn’t catch that. Please repeat.")
        return ""
    return query.lower()

def main():
    speak("Hello, I am Jarvis. How can I help you?")
    
    while True:
        command = listen()

        if "time" in command:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")

        elif "open notepad" in command:
            speak("Opening Notepad")
            os.system("notepad.exe")

        elif "open chrome" in command:
            speak("Opening Google Chrome")
            path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            os.startfile(path)

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "exit" in command or "stop" in command:
            speak("Goodbye! Have a great day.")
            break

if __name__ == "__main__":
    main()
