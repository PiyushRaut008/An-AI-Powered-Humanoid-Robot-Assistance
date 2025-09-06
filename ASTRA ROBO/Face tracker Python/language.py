import google.generativeai as genai
from googletrans import Translator

# 🔐 Set your Gemini API key
genai.configure(api_key="AIzaSyBKDiGgaWbXVkuNt2VSCVb0qu2iSdCW3Jk")

# 🔁 Initialize translator
translator = Translator()

# 🌟 Setup Gemini model
model = genai.GenerativeModel('gemini-pro')

# 💬 Chat function
def multilingual_chat():
    print("🌐 Multilingual AI Chatbot (Gemini powered) - Type 'exit' to stop\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Goodbye! 👋")
            break

        # Detect input language
        detected_lang = translator.detect(user_input).lang

        # Translate input to English for Gemini
        input_in_english = translator.translate(user_input, dest='en').text

        # Get response from Gemini
        try:
            gemini_response = model.generate_content(input_in_english)
            reply_in_english = gemini_response.text
        except Exception as e:
            print("Error with Gemini:", e)
            continue

        # Translate Gemini's reply to user's original language
        final_reply = translator.translate(reply_in_english, dest=detected_lang).text

        print(f"Bot ({detected_lang}): {final_reply}\n")

# 🚀 Run the chatbot
multilingual_chat()
