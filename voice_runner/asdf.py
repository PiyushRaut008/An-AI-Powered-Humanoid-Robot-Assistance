import tkinter as tk
from tkinter import ttk, messagebox
import google.generativeai as genai
from googletrans import Translator, LANGUAGES

# === Gemini API Setup ===
GEMINI_API_KEY = "AIzaSyBKDiGgaWbXVkuNt2VSCVb0qu2iSdCW3Jk"  # Replace with your actual Gemini API key
genai.configure(api_key=GEMINI_API_KEY)

try:
    model = genai.GenerativeModel("gemini-pro")
except Exception as e:
    messagebox.showerror("API Error", f"Could not initialize Gemini model:\n{e}")
    model = None

# === Translator Setup ===
translator = Translator()

def get_language_code(language_name):
    """Helper function to get the language code from the language name."""
    for code, name in LANGUAGES.items():
        if name.lower() == language_name.lower():
            return code
    return None

def translate_text(text, target_language_code):
    """Translates the given text to the target language."""
    try:
        translation = translator.translate(text, dest=target_language_code)
        return translation.text
    except Exception as e:
        messagebox.showerror("Translation Error", f"Could not translate text:\n{e}")
        return None

def send_message():
    if model is None:
        messagebox.showerror("Error", "Gemini model not initialized. Check API key.")
        return

    user_input = input_entry.get()
    if not user_input:
        return

    input_language_code = translator.detect(user_input).lang
    input_language_name = LANGUAGES.get(input_language_code, "Unknown")
    english_input = translate_text(user_input, 'en')

    if english_input:
        chat_history_text.config(state=tk.NORMAL)
        chat_history_text.insert(tk.END, f"You ({input_language_name}): {user_input}\n")
        chat_history_text.config(state=tk.DISABLED)
        input_entry.delete(0, tk.END)

        try:
            response = model.generate_content(english_input)
            reply_english = response.text.strip()

            translated_reply = translate_text(reply_english, input_language_code)

            if translated_reply:
                chat_history_text.config(state=tk.NORMAL)
                chat_history_text.insert(tk.END, f"Gemini (English then {input_language_name}): {translated_reply}\n\n")
                chat_history_text.config(state=tk.DISABLED)
                chat_history_text.see(tk.END)  # Scroll to the bottom
        except Exception as e:
            messagebox.showerror("Gemini Error", f"Error generating response:\n{e}")

# === GUI Setup ===
window = tk.Tk()
window.title("🌍 Gemini Multilingual Chat")
window.geometry("600x450")
window.config(bg="#f0f0f0")

# Chat History Display
chat_history_text = tk.Text(window, height=15, width=60, state=tk.DISABLED, bg="#e8f5e9")
chat_history_text.pack(pady=10)

# Input Area
input_frame = ttk.Frame(window, padding=10, background="#f0f0f0")
input_frame.pack(fill=tk.X)

input_label = ttk.Label(input_frame, text="Your Message:", background="#f0f0f0")
input_label.pack(side=tk.LEFT)

input_entry = ttk.Entry(input_frame, width=40)
input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
input_entry.bind("<Return>", lambda event=None: send_message()) # Send on Enter

send_button = ttk.Button(input_frame, text="Send", command=send_message)
send_button.pack(side=tk.LEFT, padx=5)

# Run the GUI
window.mainloop()