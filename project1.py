import datetime
import re
import urllib.parse
import urllib.request
import webbrowser


def answer_math(question):
    match = re.search(r"(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)", question)
    if not match:
        return None

    a = float(match.group(1))
    operator = match.group(2)
    b = float(match.group(3))

    if operator == "+":
        result = a + b
    elif operator == "-":
        result = a - b
    elif operator == "*":
        result = a * b
    elif operator == "/":
        if b == 0:
            return "Zero se division possible nahi hai."
        result = a / b

    if result.is_integer():
        return str(int(result))
    return str(round(result, 6))


def search_wikipedia(question):
    query = urllib.parse.quote(question)
    url = (
        "https://hi.wikipedia.org/api/rest_v1/page/summary/"
        + query
    )

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "JarvisPythonBot/1.0"},
        )
        with urllib.request.urlopen(request, timeout=5) as response:
            import json

            data = json.load(response)
            extract = data.get("extract", "")
            if extract:
                title = data.get("title", "")
                return f"{title}: {extract}"
    except Exception:
        return None


def get_answer(question):
    text = question.lower().strip()

    if text in {"bye", "band ho jao", "exit", "quit"}:
        return "bye"

    if any(word in text for word in ("tumhara naam", "aapka naam", "tera naam")):
        return "Mera naam Jarvis hai. Main aapka Python assistant hoon."

    if any(word in text for word in ("kaun ho", "who are you", "kon ho")):
        return "Main Jarvis hoon, ek personal assistant jo aapke sawaalon ka jawab de sakta hai."

    if any(word in text for word in ("kya haal", "kaise ho", "how are you")):
        return "Main bilkul theek hoon! Aap bataiye."

    if "time" in text or "samay" in text or "time kya" in text:
        return "Abhi ka samay " + datetime.datetime.now().strftime("%I:%M %p") + " hai."

    if "date" in text or "tarikh" in text or "aaj kya" in text:
        return "Aaj ki tarikh " + datetime.datetime.now().strftime("%d %B %Y") + " hai."

    math_answer = answer_math(question)
    if math_answer is not None:
        return "Jawab hai: " + math_answer

    if text.startswith(("open ", "खोलो ", "kholo ")):
        site = text.replace("open", "", 1).replace("kholo", "", 1).replace("खोलो", "", 1).strip()
        if not site:
            return "Please bataiye kis website ko kholna hai."
        if "." not in site:
            site = site + ".com"
        webbrowser.open("https://" + site)
        return site + " khol raha hoon."

    if text.startswith(("google ", "search ", "dhoondo ", "search karo ")):
        query = re.sub(r"^(google|search|dhoondo|search karo)\s*", "", text).strip()
        webbrowser.open("https://www.google.com/search?q=" + urllib.parse.quote(query))
        return "Web par search kar raha hoon: " + query

    wikipedia_answer = search_wikipedia(question)
    if wikipedia_answer:
        return wikipedia_answer

    webbrowser.open("https://www.google.com/search?q=" + urllib.parse.quote(question))
    return "Mujhe exact jawab nahi mila. Maine is sawaal ko Google par search kar diya hai."


def main():
    print("Jarvis: Namaste! Aap sawaal pooch sakte hain.")
    print("(Typing mode) Band karne ke liye 'bye' likhein.")

    while True:
        try:
            question = input("Aap: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nJarvis: Phir milenge!")
            break

        if not question:
            continue

        answer = get_answer(question)
        if answer == "bye":
            print("Jarvis: Alvida! Aapka din shubh ho.")
            break
        print("Jarvis:", answer)


if __name__ == "__main__":
    main()
