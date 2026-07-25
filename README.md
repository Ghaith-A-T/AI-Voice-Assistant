# 🎙️ AI Voice Assistant

An AI-powered Voice Assistant built with **Python** and **Flask**. The application records speech, converts it into text using **OpenAI Whisper**, generates intelligent responses with **Cohere AI**, and converts the responses back into speech using **Google Text-to-Speech (gTTS)** through a modern web interface.

---

## ✨ Features

- 🎤 Voice Recording
- 📝 Speech-to-Text using OpenAI Whisper
- 🤖 AI Response Generation using Cohere AI
- 🔊 Text-to-Speech using Google TTS (gTTS)
- 🌐 Flask Web Application
- 🇸🇦 Arabic Language Support
- 📱 Responsive User Interface

---

## 🛠️ Technologies Used

- Python
- Flask
- OpenAI Whisper
- Cohere API
- Google Text-to-Speech (gTTS)
- HTML5
- CSS3
- JavaScript

---

## 📂 Project Structure

```text
AI-Voice-Assistant/
│── demo/
│   └── website-demo.mp4
│
│── static/
│   ├── style.css
│   └── script.js
│
│── templates/
│   └── index.html
│
│── app.py
│── ai_response.py
│── speech_to_text.py
│── text_to_speech.py
│── config_example.py
│── requirements.txt
│── README.md
```

---

## 🎥 Demo

Click the link below to watch the demonstration video:

👉 **[Watch Demo Video](demo/website-demo.mp4)**

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/AI-Voice-Assistant.git
cd AI-Voice-Assistant
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the API Key

Rename:

```
config_example.py
```

to:

```
config.py
```

Then add your Cohere API key:

```python
COHERE_API_KEY = "YOUR_API_KEY"
MODEL_NAME = "command-a-03-2025"
```

### 4. Run the application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📌 Future Improvements

- 🎙️ Real-time voice recording
- 🌍 Multi-language support
- 🗣️ Streaming Speech Recognition
- 🔊 Real-time Text-to-Speech
- 💬 Conversation History
- ☁️ Cloud Deployment

---


## 👨‍💻 Author

**Ghaith**
