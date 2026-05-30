from gtts import gTTS
from playsound import playsound
import os

print("AI Speech Assistive Device")
print("Type 'exit' to stop")

while True:
    text = input("Enter text: ")

    if text.lower() == "exit":
        break

    speech = gTTS(text=text, lang='en')
    speech.save("voice.mp3")

    playsound("voice.mp3")

    os.remove("voice.mp3")