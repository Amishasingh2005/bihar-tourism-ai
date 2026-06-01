import requests
import speech_recognition as sr
import pyttsx3
import google.generativeai as genai
import os
from gtts import gTTS
from dotenv import load_dotenv
from django.shortcuts import render
from google.api_core.exceptions import ResourceExhausted
from playsound import playsound
import uuid
# Load API Key
load_dotenv()

genai.configure(api_key=os.getenv("API_KEY"))

# Gemini Model
model = genai.GenerativeModel("models/gemini-flash-lite-latest")


def speak_text(text):

    filename = f"{uuid.uuid4()}.mp3"

    tts = gTTS(text=text, lang='hi')

    tts.save(filename)

    playsound(filename)

    os.remove(filename)
    
def home(request):

    data = None

    if request.method == "POST":

        recognizer = sr.Recognizer()

        try:

            with sr.Microphone() as source:

                print("Listening...")

                recognizer.adjust_for_ambient_noise(source)

                try:

                    audio = recognizer.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=5
                    )

                    # Voice to text
                    query = recognizer.recognize_google(audio)

                    print(query)

                    # Extract tourist place name
                    extract_prompt = f"""
                    Extract only the tourist place name from this sentence.

                    Sentence:
                    {query}

                    Only return the place name.
                    """

                    place_response = model.generate_content(
                        extract_prompt
                    )

                    place = place_response.text.strip()

                    print(place)

                    check_prompt = f"""
                            Check whether this place is a tourist place in Bihar.

                            Place: {place}

                            Reply only YES or NO.
                            """

                    check_response = model.generate_content(check_prompt)

                    answer = check_response.text.strip().upper()

                    if answer != "YES":

                                text = "Place not found. This assistant only provides information about Bihar tourist places."

                                data = {
                                    'title': 'Place Not Found',
                                    'description': text
                                }

                                speak_text(text)

                                return render(request, 'home.html', {'data': data})

                except sr.WaitTimeoutError:

                    text = "No voice detected. Please try again."

                    data = {
                        'title': 'Timeout Error',
                        'description': text
                    }

                    speak_text(text)

                    return render(
                        request,
                        'home.html',
                        {'data': data}
                    )

            # Replace spaces
            place = place.replace(" ", "_")

            # Wikipedia API URL
            url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{place}"

            headers = {
                'User-Agent': 'Mozilla/5.0'
            }

            response = requests.get(url, headers=headers)

            # If place found
            if response.status_code == 200:

                result = response.json()

                wiki_text = result.get('extract')

                # Gemini Prompt
                prompt = f"""
                You are a Bihar tourism assistant.

                If the user speaks in Hindi, reply in Hindi.
                If the user speaks in Bhojpuri, reply in Bhojpuri.
                Otherwise reply in English.

                Explain this tourist place in a simple and attractive way.

                Tourist place information:
                {wiki_text}

                User query:
                {query}
                """

                response_ai = model.generate_content(prompt)

                text = response_ai.text

                data = {
                    'title': result.get('title'),
                    'description': text,
                    'image': result.get(
                        'thumbnail',
                        {}
                    ).get('source')
                }

                # Voice response
                speak_text(text)

            # Place not found
            else:

                text = "Place not found. Please try another tourist place."

                data = {
                    'title': 'Error',
                    'description': text
                }

                speak_text(text)

        # Voice not understood
        except sr.UnknownValueError:

            text = "Could not understand your voice."

            data = {
                'title': 'Voice Error',
                'description': text
            }

            speak_text(text)

        # Internet issue
        except sr.RequestError:

            text = "Internet connection issue."

            data = {
                'title': 'Connection Error',
                'description': text
            }

            speak_text(text)

        except ResourceExhausted:

            text = "AI limit exceeded. Please try again later."

            data = {
                'title': 'Quota Error',
                'description': text
            }

            speak_text(text)

    return render(request, 'home.html', {'data': data})