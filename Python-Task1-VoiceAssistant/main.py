
import speech_recognition as sr
import datetime
import webbrowser
import urllib.parse
import asyncio
import edge_tts
import pygame
import os

# =====================================
# INITIALIZATION
# =====================================

recognizer = sr.Recognizer()

pygame.mixer.init()

VOICE = "en-US-AriaNeural"


# =====================================
# TEXT TO SPEECH
# =====================================

async def speak_async(text):

    file_name = "pyvoice_response.mp3"

    try:
        communicate = edge_tts.Communicate(
            text,
            voice=VOICE
        )

        await communicate.save(file_name)

        pygame.mixer.music.load(file_name)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.1)

        pygame.mixer.music.unload()

    except Exception as error:
        print("Voice error:", error)

    finally:
        if os.path.exists(file_name):
            os.remove(file_name)


def speak(text):

    print("PyVoice:", text)

    asyncio.run(speak_async(str(text)))


# =====================================
# SPEECH RECOGNITION
# =====================================

def listen():

    try:
        with sr.Microphone() as source:

            print("\nListening...")

            recognizer.adjust_for_ambient_noise(
                source, duration=0.5
            )

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )

        print("Recognizing...")

        text = recognizer.recognize_google(audio)

        print("You:", text)

        return text.lower().strip()

    except sr.WaitTimeoutError:
        speak("I did not hear anything. Please try again.")

    except sr.UnknownValueError:
        speak("Sorry, I could not understand. Please repeat.")

    except sr.RequestError:
        speak("Speech recognition service is unavailable.")

    except Exception as error:
        print("Microphone error:", error)
        speak("There is a problem with the microphone.")

    return ""


# =====================================
# DATE AND TIME
# =====================================

def tell_time():

    current_time = datetime.datetime.now()

    formatted_time = current_time.strftime("%I:%M %p")

    speak("The current time is " + formatted_time)


def tell_date():

    current_date = datetime.datetime.now()

    formatted_date = current_date.strftime("%d %B %Y")

    speak("Today's date is " + formatted_date)


# =====================================
# GOOGLE SEARCH
# =====================================

def search_google(query):

    query = query.strip()

    if not query:
        speak("Please tell me what you want to search.")
        return

    speak("Searching Google for " + query)

    search_query = urllib.parse.quote(query)

    search_url = "https://www.google.com/search?q=" + search_query

    webbrowser.open(search_url)


# =====================================
# COMMAND PROCESSING
# =====================================

def process_command(user_command):

    if not user_command:
        return True

    words = user_command.split()

    if "hello" in words:

        speak("Hello! Nice to meet you.")

    elif "hi" in words:

        speak("Hi there! How are you?")

    elif "time" in words:

        tell_time()

    elif "date" in words or "today" in words:

        tell_date()

    elif user_command.startswith("search for "):

        query = user_command[len("search for "):]

        search_google(query)

    elif user_command.startswith("search "):

        query = user_command[len("search "):]

        search_google(query)

    elif user_command.startswith("google "):

        query = user_command[len("google "):]

        search_google(query)

    elif user_command in ["exit", "quit", "stop", "goodbye"]:

        speak("Goodbye! Have a nice day.")

        return False

    else:

        speak("Sorry, I don't know that command yet.")

    return True


# =====================================
# MAIN PROGRAM
# =====================================

def main():

    speak("Hello! Welcome to PyVoice.")

    speak("How can I help you today?")

    while True:

        user_command = listen()

        should_continue = process_command(user_command)

        if should_continue is False:
            break


# =====================================
# START PROGRAM
# =====================================

if __name__ == "__main__":

    main()
