import speech_recognition as sr
import pyttsx3
engine = pyttsx3.init()
r = sr.Recognizer()
firstq = "What is the capital of Bangladesh?"
oper = ""
points = 0
engine.say("What is the capital of Bangladesh? is it A rajsahi, B chittagong or C Dhaka")
engine.runAndWait()
print("What is the capital of Bangladesh?Is it A) Rajsahi B) chittagong C) Dhaka")


def listen_text(prompt, device_index=None, retries=3):

    for attempt in range(retries):
        with sr.Microphone(device_index=device_index) as source:
            print(prompt)
            print("Calibrating (stay silent)...")

            engine.say("callibrating stay silent ")
            engine.runAndWait()
            r.adjust_for_ambient_noise(source, duration=1.0)
            print("Speak now...")

            engine.say("speak now")
            engine.runAndWait()
            audio = r.listen(source, timeout=5, phrase_time_limit=5)

        try:
            text = r.recognize_google(audio)
            print("You said:", text)
            return text
        except sr.UnknownValueError:
            print("Could not understand audio (try again)")

            engine.say("Could not understand audio (try again)")
            engine.runAndWait()
        except sr.RequestError as e:
            print("Speech service error:", e)

            engine.say("speech service error")
            engine.runAndWait()


            return None
    return None

def operator():

    b = sr.Recognizer()
    with sr.Microphone() as source:
        print("Adjusting for ambient noise, please wait...")
        r.adjust_for_ambient_noise(source, duration=1)
        print("say your operator")
        engine.say("say your operator")
        engine.runAndWait()
        audio = r.listen(source)
        print("Recording complete, processing...")

    try:
        oper = r.recognize_google(audio)
        print(f"You said: {oper}")
        if oper == "Dhaka":
            engine.say("you are correct")
            engine.runAndWait()
            points = +1
            print("points =",points)




        else:
            print("you are wrong")
            engine.say("you are wrong")
            engine.runAndWait()












    except sr.UnknownValueError:
        print("Sorry, could not understand audio")
        return None
    except sr.RequestError as e:
        print(f"Could not request results from Google Speech Recognition service; {e}")
        return None


operator()