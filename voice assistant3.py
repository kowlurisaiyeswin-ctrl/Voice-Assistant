import tkinter as tk
import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import os
import threading
import random

# ---------- VOICE ----------
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    def run():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=run).start()
    update_output("Jarvis: " + text)

# ---------- UI ----------
def update_output(text):
    output_box.insert(tk.END, text + "\n")
    output_box.see(tk.END)

def update_status(text):
    status_label.config(text=text)

# ---------- LISTEN ----------
def listen():
    r = sr.Recognizer()
    r.energy_threshold = 300
    r.pause_threshold = 0.8

    with sr.Microphone() as source:
        try:
            update_status("🎤 Listening...")
            r.adjust_for_ambient_noise(source, duration=1)

            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            command = r.recognize_google(audio)

            update_output("You: " + command)
            return command.lower()

        except:
            return ""

# ---------- OFFLINE BRAIN ----------
def offline_brain(cmd):
    responses = {
        "hello": ["Hello sir", "Hi there", "Greetings"],
        "who are you": ["I am JARVIS, your assistant"],
        "how are you": ["All systems running perfectly"],
        "your name": ["I am JARVIS"],
    }

    for key in responses:
        if key in cmd:
            return random.choice(responses[key])

    return None

# ---------- COMMAND ----------
def process(cmd):
    if cmd == "":
        return True

    # TIME
    if "time" in cmd:
        now = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")

    elif "date" in cmd:
        today = datetime.datetime.now().strftime("%A, %d %B %Y")
        speak(today)

    # WEBSITES
    elif "open youtube" in cmd:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")

    elif "open google" in cmd:
        webbrowser.open("https://google.com")
        speak("Opening Google")

    elif "open whatsapp" in cmd:
        webbrowser.open("https://web.whatsapp.com")
        speak("Opening WhatsApp")

    # MUSIC
    elif "play music" in cmd:
        path = "C:\\Users\\Public\\Music"
        try:
            songs = os.listdir(path)
            os.startfile(os.path.join(path, songs[0]))
            speak("Playing music")
        except:
            speak("No music found")

    # APPS
    elif "open" in cmd:
        app = cmd.replace("open", "").strip()

        apps = {
            "notepad": "notepad",
            "calculator": "calc",
            "cmd": "cmd",
            "chrome": "start chrome",
            "edge": "start msedge"
        }

        if app in apps:
            os.system(apps[app])
            speak(f"Opening {app}")
        else:
            speak("Application not found")

    # EXIT
    elif "stop" in cmd or "exit" in cmd:
        speak("Shutting down")
        return False

    # OFFLINE AI RESPONSE
    else:
        response = offline_brain(cmd)
        if response:
            speak(response)
        else:
            speak("I do not have information on that yet")

    return True

# ---------- MAIN LOOP ----------
def jarvis_loop():
    speak("JARVIS online. Say hey jarvis.")

    while True:
        cmd = listen()

        if "hey jarvis" in cmd:
            speak("Yes sir")
            cmd = listen()

            if not process(cmd):
                break

# ---------- START ----------
def start():
    threading.Thread(target=jarvis_loop, daemon=True).start()

# ---------- GUI ----------
root = tk.Tk()
root.title("JARVIS SYSTEM")
root.geometry("600x600")
root.configure(bg="#0a0f1c")

# TITLE
title = tk.Label(
    root,
    text="J.A.R.V.I.S",
    font=("Orbitron", 30, "bold"),
    fg="#00f7ff",
    bg="#0a0f1c"
)
title.pack(pady=10)

# STATUS
status_label = tk.Label(
    root,
    text="⚡ System Idle",
    font=("Consolas", 12),
    fg="#00ffcc",
    bg="#0a0f1c"
)
status_label.pack()

# OUTPUT TERMINAL
output_box = tk.Text(
    root,
    height=25,
    width=70,
    bg="#02050a",
    fg="#00f7ff",
    insertbackground="white",
    font=("Consolas", 10),
    bd=0
)
output_box.pack(pady=10)

# BUTTON
btn = tk.Button(
    root,
    text="▶ ACTIVATE",
    command=start,
    bg="#00f7ff",
    fg="black",
    font=("Arial", 12, "bold")
)
btn.pack(pady=10)

root.mainloop()