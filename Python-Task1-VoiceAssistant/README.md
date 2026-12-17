
# PyVoice Assistant

## Project Overview
PyVoice Assistant is a beginner-friendly Python voice assistant that
accepts voice commands through a microphone and responds using
text-to-speech technology.

It can greet users, announce the current date and time, and perform
Google searches based on spoken commands.

## Features
- Voice input using SpeechRecognition
- Voice responses using Edge TTS
- Greeting commands (Hello and Hi)
- Current date announcement
- Current time announcement
- Google search through voice commands
- Error handling for unrecognized speech
- Continuous voice interaction
- Exit commands (Goodbye, Exit, Quit, Stop)

## Technologies Used
- Python
- SpeechRecognition
- PyAudio
- Edge TTS
- Pygame
- Datetime
- Webbrowser
- Urllib

## Project Requirements
- Python installed
- Working microphone
- Internet connection
- VS Code or another Python IDE

## Installation

1. Clone or download this project.
2. Open the project folder in VS Code.
3. Create a virtual environment:

   python -m venv venv

4. Activate the virtual environment on Windows:

   .\venv\Scripts\Activate.ps1

5. Install dependencies:

   pip install -r requirements.txt

6. Run the assistant:

   python main.py

## Example Voice Commands
- Hello
- Hi
- What is the time?
- Tell me today's date
- Search for Python programming
- Goodbye

## How It Works
1. The microphone captures the user's voice.
2. SpeechRecognition converts speech into text.
3. The program identifies the user's command.
4. The relevant function processes the command.
5. Edge TTS generates the spoken response.
6. Pygame plays the generated audio.

## Privacy Notes
- SpeechRecognition uses Google's online speech recognition
  service to recognize microphone input.
- Edge TTS sends response text to an online speech service
  to generate audio.
- Google searches open in the user's web browser.
- The application does not intentionally store voice recordings.
- An internet connection is required for these online services.

## Developer
Created as part of the Oasis Infobyte Python Programming Internship.

## Project Status
Beginner-level features implemented and tested.
