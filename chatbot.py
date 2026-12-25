# Simple ChatBot in Python

print("🤖 ChatBot: नमस्ते! मैं आपका chatbot हूँ।")
print("Chat बंद करने के लिए 'bye' लिखें।")

while True:
    user = input("आप: ").lower()

    if user == "hello" or user == "hi":
        print("🤖 ChatBot: नमस्ते! आप कैसे हैं?")
    
    elif "name" in user:
        print("🤖 ChatBot: मेरा नाम Python Bot है।")
    
    elif "how are you" in user:
        print("🤖 ChatBot: मैं ठीक हूँ, धन्यवाद!")
    
    elif "python" in user:
        print("🤖 ChatBot: Python एक बहुत लोकप्रिय programming language है।")
    
    elif user == "bye":
        print("🤖 ChatBot: अलविदा! आपका दिन शुभ हो।")
        break
    
    else:
        print("🤖 ChatBot: माफ़ कीजिए, मैं यह समझ नहीं पाया।")