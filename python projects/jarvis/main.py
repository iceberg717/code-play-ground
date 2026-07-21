import speech_recognition as sr
import pyttsx4 as pyttsx3
import webbrowser
import pyaudio
import musiclibrary
import requests

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "134647a644dc446abb2a24c21ba7fe11"
def speak(text):
    engine.say(text)
    engine.runAndWait()
def processcommand(c): 
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "how are you" in c.lower():
        speak("excellent sir, waiting for your command")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link)
    elif "search" in c.lower() and "google" in c.lower():
        query = c.lower().replace("search", "").replace("google", "").strip()
        if query:
            webbrowser.open(f"https://www.google.com/search?q={query}")
        else:
            speak("What should I search on Google?")

    elif "search" in c.lower() and "youtube" in c.lower():
        query = c.lower().replace("search", "").replace("youtube", "").strip()
        if query:
            webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/everything?q=Apple&from=2025-10-02&sortBy=popularity&apiKey={newsapi}")
        data = r.json()
        # Check if request was successful
        if data["status"] == "ok":
            articles = data["articles"]
            print("Top headlines:\n")
            for i, article in enumerate(articles, start=1):
                headline = article['title']
                print(f"{i}. {headline}")
                speak(headline)

        else:
            print("Error fetching news:", data.get("message"))
    else:
        speak("What should I search on YouTube?")

if __name__=="__main__":
    speak("password please?")
    
    while True:
        r = sr.Recognizer()
        
        try:
            with sr.Microphone() as source:
                print("Listening...")
                recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = r.listen(source, timeout=5, phrase_time_limit=3)
                print("Recognising...")
                word = r.recognize_google(audio)
                print(word)
                
                if "hello" in word.lower():
                    
                    with sr.Microphone() as source:
                        recognizer.adjust_for_ambient_noise(source, duration=1)
                        speak("Jarvis activated, say your command sir")
                        audio = r.listen(source, timeout=5, phrase_time_limit=3)
                        command = r.recognize_google(audio)
                        processcommand(command)    
        except sr.WaitTimeoutError:
            speak("please rerun")
        except sr.UnknownValueError:
            print("Jarvis could not understand audio")
        except sr.RequestError as e:
            print(e)
    