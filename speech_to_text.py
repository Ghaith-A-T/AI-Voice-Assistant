import os
import wave
import queue
import torch
import whisper
import pyaudio
import numpy as np


from silero_vad import load_silero_vad, get_speech_timestamps



# إعدادات التسجيل
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000
RECORD_SECONDS = 5
OUTPUT_FILE = "input.wav"


# تحميل نموذج Whisper مرة واحدة فقط
print("📥 Loading Whisper model...")
model = whisper.load_model("base")

def record_audio():
    audio = pyaudio.PyAudio()

    stream = audio.open(
        format=FORMAT,
        channels=CHANNELS,
        rate=RATE,
        input=True,
        frames_per_buffer=CHUNK,
    )

    print("🎤 بدأ التسجيل...")

    print("🔴 جاري التسجيل...")

    frames = []

    for _ in range(int(RATE / CHUNK * RECORD_SECONDS)):
        data = stream.read(CHUNK)
        frames.append(data)

    print("✅ انتهى التسجيل")

    stream.stop_stream()
    stream.close()
    audio.terminate()

    wf = wave.open(OUTPUT_FILE, "wb")
    wf.setnchannels(CHANNELS)
    wf.setsampwidth(audio.get_sample_size(FORMAT))
    wf.setframerate(RATE)
    wf.writeframes(b"".join(frames))
    wf.close()

    print("💾 تم حفظ الملف:", OUTPUT_FILE)


def speech_to_text(filename="input.wav"):

    print("🔄 Converting speech to text...")

    result = model.transcribe(
        filename,
        language="ar"
    )

    text = result["text"].strip()

    print("\n📝 Recognized Text:")
    print(text)

    return text


# ==========================================================
# Web Version
# تستخدم هذه الدالة في نسخة Flask.
# تستقبل الملف الصوتي المرسل من المتصفح،
# ثم تحفظه مؤقتًا وتحوله إلى نص باستخدام Whisper.
# ==========================================================

def web_speech_to_text(audio_file):
    temp_filename = "uploaded_audio.wav"

    audio_file.save(temp_filename)

    text = speech_to_text(temp_filename)

    if os.path.exists(temp_filename):
        os.remove(temp_filename)

    return text


if __name__ == "__main__":
    record_audio()
    speech_to_text()