
import asyncio
import edge_tts
import pygame
import os

async def speak(text):

    file_name = "voice_test.mp3"

    communicate = edge_tts.Communicate(
        text,
        voice="en-US-AriaNeural"
    )

    await communicate.save(file_name)

    pygame.mixer.init()
    pygame.mixer.music.load(file_name)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        await asyncio.sleep(0.1)

    pygame.mixer.music.unload()
    os.remove(file_name)


async def main():

    await speak("First voice test.")
    await speak("Second voice test.")
    await speak("Third voice test.")

    print("All voice tests completed.")


asyncio.run(main())
