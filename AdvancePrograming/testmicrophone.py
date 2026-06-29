import speech_recognition as sr

r = sr.Recognizer()
r.pause_threshold = 0.8

def listen_text(prompt, device_index=None, retries=3):
    for attempt in range(retries):
        with sr.Microphone(device_index=device_index) as source:
            print(prompt)
            print("Calibrating (stay silent)...")
            r.adjust_for_ambient_noise(source, duration=1.0)
            print("Speak now...")
            audio = r.listen(source, timeout=5, phrase_time_limit=5)

        try:
            text = r.recognize_google(audio)
            print("You said:", text)
            return text
        except sr.UnknownValueError:
            print("Could not understand audio (try again)")
        except sr.RequestError as e:
            print("Speech service error:", e)
            return None
    return None

print("Mics:")
for i, name in enumerate(sr.Microphone.list_microphone_names()):
    print(i, ":", name)


mic_index = None

t1 = listen_text("Say the first value:", device_index=mic_index)
t2 = listen_text("Say the second value:", device_index=mic_index)
print("Done:", t1, t2)