import tkinter as tk
from tkinter import messagebox
import google.generativeai as genai

# === Gemini Setup ===
genai.configure(api_key="AIzaSyBKDiGgaWbXVkuNt2VSCVb0qu2iSdCW3Jk")
model = genai.GenerativeModel("gemini-1.5-flash")

# === Function to Identify Language ===
def identify_language():
    input_text = entry.get("1.0", tk.END).strip()
    if not input_text:
        messagebox.showwarning("Input Required", "Please enter a sentence.")
        return

    try:
        prompt = f"Identify the language being used in this transliterated sentence (written in English letters): '{input_text}'"
        response = model.generate_content(prompt)
        result = response.text.strip()
        output_label.config(text=f"Detected Language: {result}")
    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")

# === GUI Setup ===
root = tk.Tk()
root.title("Language Identifier (Transliteration)")
root.geometry("600x300")
root.configure(bg="#f0f0f0")

title = tk.Label(root, text="Transliterated Language Identifier", font=("Helvetica", 16, "bold"), bg="#f0f0f0")
title.pack(pady=10)

entry = tk.Text(root, height=4, width=60)
entry.pack(pady=10)

detect_button = tk.Button(root, text="Identify Language", command=identify_language, bg="#2196F3", fg="white", font=("Helvetica", 12, "bold"))
detect_button.pack(pady=10)

output_label = tk.Label(root, text="", font=("Helvetica", 14), bg="#f0f0f0", fg="#333")
output_label.pack(pady=10)

root.mainloop()
