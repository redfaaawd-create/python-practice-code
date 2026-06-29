import speech_recognition as sr
import pyttsx3
import pydub
r = sr.Recognizer()


with sr.Microphone() as source:
    print("Listening...")

    r.adjust_for_ambient_noise(source, duration=0.2)

    audio = r.listen(source)

try:

    text = r.recognize_google(audio)
    print("You said:", text)

except sr.UnknownValueError:
    print("Sorry, I could not understand the audio.")
except sr.RequestError as e:

    print(f"Could not request results from Google Speech Recognition service; {e}")


engine = pyttsx3.init()

engine.say(text)
engine.runAndWait()

if sr.UnknownValueError:
    engine.say("Sorry, I could not understand the audio.")
    engine.runAndWait()