import speech_recognition as sr
import pyttsx3
from googletrans import Translator


def speak(text, language="en"):
    engine=pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')

    if language == "en":
        engine.setProperty('voice', voices[0].id)
    
    else:
        engine.setProperty('voice', voices[1].id)

        engine.say(text)
        engine.runAndWait()

def speech_to_text():
    recognizer=sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Please speak now in English...")
        audio=recognizer.listen(source)
    
    try:
        print("🔍 Recognizing speech....")
        text=recognizer.recognize_google(audio, language="en-US")
        print(f"✅ You said: {text}")

    except sr.UnknownValueError:
        print("❌  could not understand the audio.")
    except sr.RequestError as e:
        print(f"❌  Could not request results; {e}")
    return ""

def translate_text(text, target_language="es"):
    translator=Translator()
    translation=translator.translate(text, dest=target_language)
    return translation.text

def display_language_options():
    print("🌐 Available Languages for Translation:")
    print("1. Spanish (es)")
    print("2. French (fr)")
    print("3. German (de)")
    print("4. Chinese (zh-cn)")
    print("5. Hindi (hi)")
    print("6. Arabic (ar)")
    print("7. Russian (ru)")
    print("8. Japanese (ja)")

    choice=input("Select the target number(1-8): ")
    language_dict={
        "1": "es",

        "2": "fr",

        "3": "de",

        "4": "zh-cn",

        "5": "hi",

        "6": "ar",

        "7": "ru",

        "8": "ja"
    }
    return language_dict.get(choice, "es")

def main():
    target_language=display_language_options()
    original_text=speech_to_text()
    if original_text:
        translated_text=translate_text(original_text, target_language=target_language)
    
        speak(translated_text, language="en")
        print("✅ Translation complete.")
    
if __name__ == "__main__":
    main()
       
       
   
        