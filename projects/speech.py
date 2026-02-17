import speech_recognition as sr

r = sr.Recognizer()              # the recognizer object

with sr.Microphone() as mic:     # open the microphone
    print("Adjusting for ambient noise... please wait 1 second")
    r.adjust_for_ambient_noise(mic, duration=1)  # reduces background noise
    print("Say something now:")
    audio = r.listen(mic, timeout=5, phrase_time_limit=6)  # listens

try:
    text = r.recognize_google(audio)   # sends to Google speech API (requires internet)
    print("You said:", text)
except sr.UnknownValueError:
    print("Could not understand audio")
except sr.RequestError:
    print("Network or API error (check internet)")
