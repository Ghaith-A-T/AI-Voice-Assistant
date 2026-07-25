from gtts import gTTS
import os


def speak(text):

    filename = "response.mp3"

    tts = gTTS(
        text=text,
        lang="ar"
    )

    tts.save(filename)

    return filename