import openai
# import pyttsx3  # Commented out because import could not be resolved
import os

openai.api_key = os.getenv("api key")

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndwait()

    question = input("Ask me something: ")
    response = openai.ChatCompletion.create(
        model="gpt-5",
        messages=[{"role": "user","content":question}]
    )

    reply = response['choices'][0]['message']['content']
    print(f"AI: {reply}")
    speak(reply)
