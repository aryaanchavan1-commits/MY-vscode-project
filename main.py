import speech_recognition as sr
import psutil
import os

def listen_for_close():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say 'close' followed by the app name (e.g., 'close notepad'):")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio).lower()
        print(f"You said: {command}")
        if command.startswith("close"):
            app_name = command.replace("close", "").strip()
            if app_name:
                close_app(app_name)
            else:
                print("Please specify the app to close.")
        else:
            print("No close command detected.")
    except sr.UnknownValueError:
        print("Could not understand audio.")
    except sr.RequestError as e:
        print(f"Could not request results; {e}")

def close_app(app_name):
    closed = False
    for proc in psutil.process_iter(['name']):
        if app_name.lower() in proc.info['name'].lower():
            try:
                proc.terminate()
                closed = True
                print(f"Closed {proc.info['name']}")
            except Exception as e:
                print(f"Could not close {proc.info['name']}: {e}")
    if not closed:
        print(f"No running app found with name: {app_name}")

# ...existing code...
# Example usage:
if __name__ == "__main__":
    listen_for_close()
import json
import pickle
import datetime
import os
import sys
import time
import webbrowser
import numpy as np
import tensorflow as tf
import pyttsx3
import pyautogui
import speech_recognition as sr
from tensorflow.keras.models import load_model
import random
import wikipedia
import pyjokes
import psutil
import requests
from keras.preprocessing.sequence import pad_sequences
from sklearn.preprocessing import LabelEncoder

# Load chatbot model, tokenizer, label encoder, and intents data once at the top
with open("intents.json") as file:
    data = json.load(file)
model = load_model("chatbot_model.h5")
with open("tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)
with open("label_encoder.pkl","rb") as encoder_file:
    label_encoder = pickle.load(encoder_file)

def initialize_engine():
    try:
        engine = pyttsx3.init("sapi5")
    except Exception:
        engine = pyttsx3.init()
    voice = engine.getProperty("voices")
    engine.setProperty("voice", voice[1].id)
    rate = engine.getProperty("rate")
    engine.setProperty("rate", rate-50)
    volume = engine.getProperty("volume")
    engine.setProperty("volume", volume+0.25)
    return engine
 
 
 
 
def speak(text):
    engine =initialize_engine()
    engine.say(text)
    engine.runAndWait()
    
def command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        speak("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening........", end=" ", flush=True)
        r.pause_threshold = 1.0
        r.phrase_threshold = 0.3
        r.sample_rate = 48000
        r.dynamic_energy_threshold = True
        r.operation_timeout = 5
        r.non_speaking_duration = 0.5
        r.dynamic_energy_adjustment_ = 2
        r.energy_threshold = 4000
        r.phrase_time_limit = 10
        #print(sr.Microphone.list_microphone_names())
        audio = r.listen(source)
    try:
        print("\r", end=" ", flush=True)
        speak("Recognizing...")
        print("Recognizing........", end=" ", flush=True)
        query = r.recognize_google(audio, language='en-in')
        print(f"User said : {query} \n")
        speak(f"You said: {query}")
    except Exception as e:
        speak("Say that again please.")
        print("say that again please")
        return "None"
    return query

def cal_day():
   day = datetime.datetime.today().weekday() +1
   day_dict={
       1:"MONDAY",
       2:"TUESDAY",
       3:"WEEDNESDAY",
       4:"THURSDAY",
       5:"FRIDAY",
       6:"SATURDAY",
       7:"SUNDAY"
   }
   if day in day_dict.keys():
      day_of_week =  day_dict[day]
      print(day_of_week)
   return day_of_week
       
       
def WishMe():
    hour=int(datetime.datetime.now().hour)
    t=time.strftime("%I:%M:%p")
    day= cal_day
    
    if(hour>=0) and (hour<=12) and ("AM" in t):
        speak(f"GOOD MORNUNG AARYAN, it's {day} and the time is{t}")
    elif(hour>=12) and(hour<=16) and("PM" in t):
        speak(f"GOOD AFTERNOON AARYAN, its {day} and the time is {t}")
    else:
        speak(f"GOOD EVENING AARYAN, it's {day} and the time is{t}")


# Run main logic when script is executed directly

def social_media(command):
    if "facebook" in command:
        speak("Opening your facebook")
        webbrowser.open("https://www.facebook.com/")
    elif "whatsapp" in command:
        speak("opening yourr whatsapp")
        webbrowser.open("https://web.whatsapp.com/")
    elif "instagram" in command:
        speak("opening your instagram")
        webbrowser.open("https://www.instagram.com/")
    else:
        speak("no result found")
def schedule():
    day = cal_day().lower()
    speak(f"Boss today's schedule is{[day]}")
    week={
        "monday":("Boss from 9:00 am to 3:00 pm you have  regular classes, from 4:00 pm to 5:30 pm you have DSA course,from 5:30 to 6:30 free time for coding and playing,from 6:30 pm to 7:30 pm you have html and css course, from 7:30 to 8:00 you have dinner time,from 8:00 to 8:45 its your homework time, 9:00 to 9:30 you have free time and do something productive , 10:00 pm sleep ,4:45 AM wakeup"),
        "tuesday":("Boss from 9:00 am to 3:00 pm you have regular classes, from 4:00 pm to 5:30 pm you have DSA course,from 5:30 to 6:30 free time for coding and playing,from 6:30 pm to 7:30 pm you have html and css course, from 7:30 to 8:00 you have dinner time,from 8:00 to 8:45 its your homework time, 9:00 to 9:30 you have free time and do something productive , 10:00 pm sleep ,4:45 AM wakeup"),
        "wednesday":("Boss from 9:00 am to 3:00 pm you have regular classes, from 4:00 pm to 5:30 pm you have DSA course,from 5:30 to 6:30 free time for coding and playing,from 6:30 pm to 7:30 pm you have html and css course, from 7:30 to 8:00 you have dinner time,from 8:00 to 8:45 its your homework time, 9:00 to 9:30 you have free time and do something productive , 10:00 pm sleep ,4:45 AM wakeup"),
        "thursday":("Boss from 9:00 am to 3:00 pm you have  regular classes, from 4:00 pm to 5:30 pm you have DSA course,from 5:30 to 6:30 free time for coding and playing,from 6:30 pm to 7:30 pm you have html and css course, from 7:30 to 8:00 you have dinner time,from 8:00 to 8:45 its your homework time, 9:00 to 9:30 you have free time and do something productive , 10:00 pm sleep ,4:45 AM wakeup"),
        "friday":("Boss from 9:00 am to 3:00 pm you have  regular classes, from 4:00 pm to 5:30 pm you have DSA course,from 5:30 to 6:30 free time for coding and playing,from 6:30 pm to 7:30 pm you have html and css course, from 7:30 to 8:00 you have dinner time,from 8:00 to 8:45 its your homework time, 9:00 to 9:30 you have free time and do something productive , 10:00 pm sleep ,4:45 AM wakeup"),
        "saturday":("Boss from 9:00 am to 12:00 pm you have regular classes, from 4:00 pm to 5:30 pm you have DSA course,from 5:30 to 6:30 free time for coding and playing,from 6:30 pm to 7:30 pm you have html and css course, from 7:30 to 8:00 you have dinner time,from 8:00 to 8:45 its your homework time, 9:00 to 9:30 you have free time and do something productive , 10:00 pm sleep ,4:45 AM wakeup"),
        "sunday":("Boss sunday is a holiday, so you can rest and do some productive work and explore new things")
    }
    if day in week.keys():
        speak(week[day])   
        
def openApp(command):
    if "notepad" in command:
        speak("Opening Notepad")
        os.startfile("notepad.exe")
    elif "calculator" in command:
        speak("Opening Calculator")
        os.startfile("calc.exe")

def browsing(query):
    if "google" in query or "open google" in query:
        speak("Boss, what should I search on Google?")
        if mode == "voice":
            s = command().lower()
        else:
            s = input("Enter your Google search query: ").strip()
        if s:
            webbrowser.open(f"https://www.google.com/search?q={s}")
            speak(f"Searching Google for {s}")
        else:
            speak("No search query provided.")
    elif "edge" in query or "open edge" in query:
        speak("Opening Microsoft Edge")
        edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
        if os.path.exists(edge_path):
            os.startfile(edge_path)
        else:
            speak("Microsoft Edge not found.")

def tell_joke():
    joke = pyjokes.get_joke()
    speak(joke)
    if "calculater" in command:
        speak("opening your calculater")
        os.startfile("c:\windows\system32\calc.exe")
    elif "notepad" in command:
        speak("opening your notepad")
        os.startfile("c:\windows\system32\notepad.exe")
    elif "paint" in command:
        speak("opening your paint")
        os.startfile("c:\windows\system32\mspaint.exe")
    elif "cmd" in command:
        speak("opening your command prompt")
        os.startfile("c:\windows\system32\cmd.exe")
    elif "word" in command:
        speak("opening your word")
        os.startfile("C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE")
    elif "visual studio code" in command:
        speak("opening your visual studio code")
        os.startfile("C:\Program Files\Microsoft VS Code\Code.exe")

def search_wikipedia(query):
    try:
        result = wikipedia.summary(query, sentences=2)
        speak(result)
    except Exception:
        speak("Sorry, I couldn't find anything on Wikipedia.")

def wikipedia_voice_search():
    speak("What should I search on Wikipedia?")
    if mode == "voice":
        topic = command().lower()
    else:
        topic = input("Enter topic for Wikipedia search: ").strip()
    if topic:
        search_wikipedia(topic)
    else:
        speak("No topic provided.")

def get_weather(city):
    api_key = "your_openweathermap_api_key" # Replace with your API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        response = requests.get(url)
        data = response.json()
        if data["cod"] == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            speak(f"The temperature in {city} is {temp}°C with {desc}.")
        else:
            speak("City not found.")
    except Exception:
        speak("Unable to get weather information.")

def get_response_from_intents(query):
    import difflib
    best_match = None
    best_score = 0
    best_intent = None
    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            score = difflib.SequenceMatcher(None, pattern.lower(), query.lower()).ratio()
            if score > best_score:
                best_score = score
                best_match = pattern
                best_intent = intent
    if best_score > 0.6:
        response = random.choice(best_intent["responses"])
        speak(response)
        return response
    else:
        padded_sequences = pad_sequences(tokenizer.texts_to_sequences([query]), maxlen=20, truncating="post")
        result = model.predict(padded_sequences)
        tag = label_encoder.inverse_transform([np.argmax(result)])[0]
        for i in data["intents"]:
            if i["tag"].lower() == tag.lower():
                response = random.choice(i["responses"])
                speak(response)
                return response
    speak("Sorry, I don't understand.")
    return None

if __name__ == "__main__":
    #WishMe()
    mode = input("Type 'voice' for voice commands or 'text' for text input: ").strip().lower()
    while True:
        if mode == "voice":
            query = command().lower()
        else:
            query = input("Enter your command-> ").strip().lower()
        if ("facebook" in query) or ("instagram" in query) or ("whatsapp" in query) or ("discord" in query):
            social_media(query)
        elif ("university timetable" in query) or ("schedule" in query):
            schedule()
        elif ("volume up" in query):
            pyautogui.press("volumeup")
            speak("volume increased")
        elif ("volume down" in query):
            pyautogui.press("volumedown")
            speak("volume decreased")
        elif ("volume mute" in query):
            pyautogui.press("volumemute")
            speak("volume muted")
        elif ("open google" in query) or ("open edge" in query):
            browsing(query)
        elif "joke" in query:
            tell_joke()
        elif "wikipedia" in query:
            topic = query.replace("wikipedia","").strip()
            if topic:
                search_wikipedia(topic)
            else:
                wikipedia_voice_search()
        elif "weather" in query:
            speak("Which city?")
            city = input("Enter city name: ").strip()
            if city:
                get_weather(city)
        elif "exit" in query or "off" in query or "bye" in query:
            speak("Goodbye! Turning off.")
            sys.exit()
        else:
            get_response_from_intents(query)
def closeApp(command):
    command= command.lower()
    print(f" closeApp received: {command}")
    if "calculator" in command or "calculater" in command:
        print("Branch: calculator")
        speak("closing your calculator")
        os.system("taskkill /f /im calc.exe")
    elif "notepad" in command:
        print("Branch: notepad")
        speak("closing your notepad")
        os.system("taskkill /f /im notepad.exe")
    elif "paint" in command:
        print("Branch: paint")
        speak("closing your paint")
        os.system("taskkill /f /im mspaint.exe")
    elif "cmd" in command or "command prompt" in command:
        print(" Branch: cmd")
        speak("closing your command prompt")
        os.system("taskkill /f /im cmd.exe")
    elif "word" in command:
        print(" Branch: word")
        speak("closing your Word")
        os.system("taskkill /f /im WINWORD.EXE")
    elif "visual studio code" in command or "vs code" in command:
        print(" Branch: visual studio code")
        speak("closing your Visual Studio Code")
        os.system("taskkill /f /im code.exe")
        
def browsing(query):
    if "google" in query or "open google" in query:
        speak("Boss, what should I search on Google?")
        s = input("Enter your Google search query: ").strip()
        if s:
            webbrowser.open(f"https://www.google.com/search?q={s}")
            speak(f"Searching Google for {s}")
        else:
            speak("No search query provided.")
    elif "edge" in query or "open edge" in query:
        speak("Opening Microsoft Edge")
        edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
        if os.path.exists(edge_path):
            os.startfile(edge_path)
        else:
            speak("Microsoft Edge not found.")
        


def tell_joke():
    joke = pyjokes.get_joke()
    speak(joke)
  