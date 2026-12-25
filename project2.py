import datetime
import re
import webbrowser

import requests
import wikipedia

try:
    import speech_recognition as sr
except ImportError:
    sr = None

try:
    import pyttsx3
except ImportError:
    pyttsx3 = None


def make_speaker():
    if pyttsx3 is None:
        return None

    try:
        speaker = pyttsx3.init()
        speaker.setProperty("rate", 165)
        return speaker
    except Exception:
        return None


def speak(speaker, text):
    print("Jarvis:", text)
    if speaker is not None:
        try:
            speaker.say(text)
            speaker.runAndWait()
        except Exception:
            pass


def answer_math(question):
    match = re.search(r"(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)", question)
    if not match:
        return None

    first = float(match.group(1))
    operator = match.group(2)
    second = float(match.group(3))

    if operator == "+":
        result = first + second
    elif operator == "-":
        result = first - second
    elif operator == "*":
        result = first * second
    else:
        if second == 0:
            return "Zero se division possible nahi hai."
        result = first / second

    if result.is_integer():
        return str(int(result))
    return str(round(result, 6))


def search_duckduckgo(question):
    try:
        response = requests.get(
            "https://api.duckduckgo.com/",
            params={"q": question, "format": "json", "no_html": 1, "skip_disambig": 1},
            timeout=5,
            headers={"User-Agent": "JarvisVoiceAssistant/1.0"},
        )
        response.raise_for_status()
        data = response.json()

        if data.get("Answer"):
            return re.sub(r"<[^>]+>", "", data["Answer"])
        if data.get("AbstractText"):
            return data["AbstractText"]
    except Exception:
        return None


def get_answer(question):
    text = question.lower().strip()

    if text in {"bye", "band ho jao", "exit", "quit", "stop"}:
        return "bye"

    if any(word in text for word in ("tumhara naam", "aapka naam", "tera naam")):
        return "Mera naam Jarvis hai. Main aapka voice assistant hoon."

    if any(word in text for word in ("kaise ho", "kya haal", "how are you")):
        return "Main bilkul theek hoon. Aap pooch sakte hain."

    if "samay" in text or "time" in text:
        return "Abhi ka samay " + datetime.datetime.now().strftime("%I:%M %p") + " hai."

    if "tarikh" in text or "aaj ki date" in text or "today's date" in text:
        return "Aaj ki tarikh " + datetime.datetime.now().strftime("%d %B %Y") + " hai."

    math_answer = answer_math(question)
    if math_answer is not None:
        return "Jawab hai: " + math_answer

    if text.startswith(("open ", "kholo ")):
        name = re.sub(r"^(open|kholo)\s*", "", text).strip()
        if name:
            url = name if "://" in name else "https://" + (name if "." in name else name + ".com")
            webbrowser.open(url)
            return name + " khol diya hai."

    try:
        wikipedia.set_language("en")
        result = wikipedia.summary(question, sentences=2, auto_suggest=True, redirect=True)
        if result:
            return result
    except wikipedia.exceptions.DisambiguationError as error:
        options = ", ".join(error.options[:5])
        return "Ye sawaal kai cheezon ka ho sakta hai. Kya aapka matlab " + options + " hai?"
    except Exception:
        pass

    duck_answer = search_duckduckgo(question)
    if duck_answer:
        return duck_answer

    webbrowser.open("https://www.google.com/search?q=" + requests.utils.quote(question))
    return "Mujhe exact answer nahi mila. Maine sawaal Google par search kar diya hai."


def listen_from_microphone(recognizer):
    if sr is None:
        return None, False

    try:
        with sr.Microphone() as source:
            print("Sun raha hoon...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=12)
        question = recognizer.recognize_google(audio, language="hi-IN")
        return question, True
    except sr.WaitTimeoutError:
        print("Koi awaaz nahi mili.")
    except sr.UnknownValueError:
        print("Awaaz samajh nahi aayi. Dobara bolein.")
    except sr.RequestError:
        print("Internet ya speech service available nahi hai.")
    except Exception as error:
        print("Microphone error:", error)
        if "PyAudio" in str(error):
            return None, False
    return None, True


def main():
    speaker = make_speaker()
    recognizer = sr.Recognizer() if sr is not None else None

    print("Jarvis: Namaste! Mic ya keyboard se sawal pooch sakte hain.")
    print("Mic ki zaroorat hogi: mic package PyAudio. Abhi keyboard mode bhi available hai.")

    while True:
        question = None

        if recognizer is not None:
            question, microphone_working = listen_from_microphone(recognizer)
            if not microphone_working:
                recognizer = None

        if question is None:
            try:
                question = input("Aap: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nJarvis: Phir milenge!")
                break

        if not question:
            continue

        print("Aapne kaha:", question)
        answer = get_answer(question)
        if answer == "bye":
            speak(speaker, "Alvida! Aapka din shubh ho.")
            break

        speak(speaker, answer)


if __name__ == "__main__":
    main()
