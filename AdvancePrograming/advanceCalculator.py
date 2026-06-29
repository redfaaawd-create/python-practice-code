import  speech_recognition as sr
import pyttsx3
engine = pyttsx3.init()
oper = ""

r = sr.Recognizer()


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
        if oper == "addition":
            engine.say("say the first value")
            engine.runAndWait()
            num1 = listen_text("say the first value")

            engine.say("say the second value")
            engine.runAndWait()
            num2 = listen_text("say the second value")

            addition = int(num1) + int(num2)
            print("result is:", addition)

            engine.say("the result is")
            engine.say(str(addition))
            engine.runAndWait()


        elif oper == "subtraction":
            engine.say("say the first value")
            engine.runAndWait()
            num1 = listen_text("say the first value")

            engine.say("say the second value")
            engine.runAndWait()
            num2 = listen_text("say the second value")

            subtraction = int(num1) - int(num2)
            print("result is:", subtraction)

            engine.say("the result is")
            engine.say(str(subtraction))
            engine.runAndWait()

        elif oper == "multiplication":
            engine.say("say the first value")
            engine.runAndWait()
            num1 = listen_text("say the first value")

            engine.say("say the second value")
            engine.runAndWait()
            num2 = listen_text("say the second value")

            multiplication = int(num1) * int(num2)
            print("result is:", multiplication)

            engine.say("the result is")
            engine.say(str(multiplication))


        elif oper == "division":
            engine.say("say the first value")
            engine.runAndWait()
            num1 = listen_text("say the first value")

            engine.say("say the second value")
            engine.runAndWait()
            num2 = listen_text("say the second value")

            division = int(num1) / int(num2)
            print("result is:", division)

            engine.say("the result is")
            engine.say(str(division))
            engine.runAndWait()



        return oper
    except sr.UnknownValueError:
        print("Sorry, could not understand audio")
        return None
    except sr.RequestError as e:
        print(f"Could not request results from Google Speech Recognition service; {e}")
        return None
operator()

#28/12/25 Advance calculator is completed
