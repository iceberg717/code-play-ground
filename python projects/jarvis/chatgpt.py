import speech_recognition as sr
import pyttsx4 as pyttsx3
import webbrowser
import requests
import musiclibrary
import threading
import time

# Initialize recognizer and TTS engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "134647a644dc446abb2a24c21ba7fe11"

def speak(text):
    """Speak text using pyttsx3"""
    engine.say(text)
    engine.runAndWait()

def listen(timeout=8, phrase_time_limit=7):
    """Listen for a command and return recognized text"""
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1.5)
        print("Listening...")
        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            command = recognizer.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return None
        except sr.RequestError as e:
            print("Speech Recognition Error:", e)
            return None

def process_command(c): 
    if not c:
        speak("I didn't hear anything. Please say that again.")
        return

    if "open google" in c:
        webbrowser.open("https://google.com")
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
    elif "how are you" in c:
        speak("I am excellent, sir. Waiting for your command.")
    elif "open instagram" in c:
        webbrowser.open("https://instagram.com")
    elif c.startswith("play "):
        song = c.split(" ", 1)[1]
        link = musiclibrary.music.get(song)
        if link:
            webbrowser.open(link)
        else:
            speak(f"Sorry sir, I don't have {song} in the library.")
    elif "search" in c and "google" in c:
        query = c.replace("search", "").replace("google", "").strip()
        if query:
            webbrowser.open(f"https://www.google.com/search?q={query}")
        else:
            speak("What should I search on Google?")
    elif "search" in c and "youtube" in c:
        query = c.replace("search", "").replace("youtube", "").strip()
        if query:
            webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
        else:
            speak("What should I search on YouTube?")
    elif "news" in c:
        r = requests.get(
            "https://newsapi.org/v2/everything",
            params={
                "q": "Apple",
                "from": "2025-10-02",
                "sortBy": "popularity",
                "apiKey": newsapi
            }
        )
        data = r.json()
        if data.get("status") == "ok":
            articles = data.get("articles", [])
            if not articles:
                speak("No news found for today.")
            else:
                speak("Here are the top headlines.")
                for i, article in enumerate(articles[:5], start=1):  # Limit to top 5
                    headline = article['title']
                    print(f"{i}. {headline}")
                    speak(headline)
        else:
            speak("Sorry, I couldn't fetch the news right now.")
    else:
        speak("I didn't understand that command.")

def hotword_listener():
    """Continuously listen for the hotword 'Jarvis'"""
    while True:
        command = listen(timeout=5, phrase_time_limit=5)
        if command and "jarvis" in command:
            speak("Jarvis activated. Say your command.")
            time.sleep(0.3)  # Short pause
            user_command = listen(timeout=10, phrase_time_limit=7)
            process_command(user_command)
        # Small delay to prevent high CPU usage
        time.sleep(0.1)

if __name__ == "__main__":
    speak("Jarvis at your service. Say 'Jarvis' to start a command.")
    
    # Start the hotword listener in a background thread
    listener_thread = threading.Thread(target=hotword_listener)
    listener_thread.daemon = True  # Daemon thread will exit when main program exits
    listener_thread.start()
    
    # Keep the main program alive
    while True:
        time.sleep(1)
