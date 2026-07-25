from flask import Flask, render_template, jsonify, send_file
import os

from speech_to_text import record_audio, speech_to_text
from ai_response import generate_response
from text_to_speech import speak


app = Flask(__name__)


last_response = ""


@app.route("/")
def home():
    return render_template("index.html")



@app.route("/record", methods=["POST"])
def record():

    global last_response

    try:

        # تسجيل الصوت
        record_audio()

        # تحويل الصوت إلى نص
        text = speech_to_text()


        # إرسال النص للذكاء الاصطناعي
        response = generate_response(text)

        last_response = response


        return jsonify({
            "text": text,
            "response": response
        })


    except Exception as e:

        return jsonify({
            "error": str(e)
        })


@app.route("/speak", methods=["POST"])
def speak_audio():

    try:

        audio_file = speak(last_response)

        return send_file(
            audio_file,
            mimetype="audio/mp3"
        )

    except Exception as e:

        return jsonify({
            "error": str(e)
        })

if __name__ == "__main__":

    app.run(debug=False)