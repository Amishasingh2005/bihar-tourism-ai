# 🎤 Voice Driven Bihar Tourism Assistant

An AI-powered tourism assistant built using Django, Gemini LLM, Speech Recognition, and Text-to-Speech technologies. The application allows users to ask about tourist places in Bihar using voice commands and receive intelligent responses in English, Hindi, or Bhojpuri.

---

## 🚀 Features

- Voice-based user interaction
- Speech-to-Text using Google Speech Recognition
- Gemini LLM integration
- Bihar tourist place validation using AI
- Dynamic tourist information retrieval from Wikipedia API
- Multilingual responses
  - English
  - Hindi
  - Bhojpuri
- Text-to-Speech output
- Tourist place image display
- Error handling for invalid places, timeout, connection issues, and API limits
- Responsive UI with auto-scroll functionality

---

## 🛠️ Technologies Used

- Python
- Django
- HTML
- CSS
- JavaScript
- Google Gemini API
- Wikipedia REST API
- SpeechRecognition
- gTTS (Google Text-to-Speech)
- Playsound
- SQLite

---

## 📌 Project Workflow

1. User clicks the Speak button.
2. Voice input is captured through the microphone.
3. Speech Recognition converts voice into text.
4. Gemini extracts the tourist place name.
5. Gemini verifies whether the place belongs to Bihar.
6. If the place is not in Bihar, a custom error message is displayed.
7. If valid:
   - Wikipedia API fetches tourist information.
   - Gemini generates a user-friendly explanation.
8. The response is displayed on the webpage.
9. The response is also spoken using Text-to-Speech.

---

## 🏛️ Key Functionalities

- Bihar Tourism Information Assistant
- Voice-Based Search
- AI-Powered Place Validation
- Multilingual Responses
- Automatic Voice Output
- Tourist Place Images
- User-Friendly Interface

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/bihar-tourism-ai.git
```

### Create Virtual Environment

```bash
python -m venv env
```

### Activate Environment

```bash
env\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create .env File

```env
API_KEY=your_gemini_api_key
```

### Run Server

```bash
python manage.py runserver
```

Open:

http://127.0.0.1:8000/

---

## 🔮 Future Enhancements

- Google Maps Integration
- Hotel Recommendations
- Nearby Tourist Attractions
- Tourist Route Planning
- Cloud Deployment

---

## 👩‍💻 Author

Amisha Singh

---

## 📄 License

This project is developed for educational and learning purposes.
