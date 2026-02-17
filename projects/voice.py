import pyttsx3

# 1. create engine
engine = pyttsx3.init()  

# 2. optional: change speaking rate (default ~200)
engine.setProperty('rate', 160)

# 3. optional: choose voice (0 or 1 usually)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # try 0 or 1

# 4. queue text
engine.say(" woooohwooooooooohaaaahhhhhhh  ahhh aaaaahhhhh aaahahah hahahaha ")
 
# 5. play queued speech and wait until finished
engine.runAndWait()
