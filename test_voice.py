import pyttsx3

engine = pyttsx3.init('sapi5')
engine.setProperty('rate', 150)
engine.setProperty('volume', 1)

engine.say("This is a test of your voice output")
engine.runAndWait()
