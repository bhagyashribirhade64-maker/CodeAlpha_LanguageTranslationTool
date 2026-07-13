import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyperclip

# Supported Languages
languages = {
    "Auto Detect": "auto",
    "English": "en",
    "Hindi": "hi",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Punjabi": "pa",
    "Bengali": "bn",
    "Tamil": "ta",
    "Telugu": "te",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Urdu": "ur",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh-CN",
    "Arabic": "ar"
}

# Translate Function
def translate_text():
    text = input_text.get("1.0", tk.END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter text.")
        return

    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.config(state="normal")
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
        output_text.config(state="disabled")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# Copy Function
def copy_text():
    text = output_text.get("1.0", tk.END)
    pyperclip.copy(text)
    messagebox.showinfo("Copied", "Translated text copied!")

# Clear Function
def clear_text():
    input_text.delete("1.0", tk.END)

    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.config(state="disabled")

# Main Window
root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("700x550")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Language Translation Tool",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

# Input
tk.Label(root, text="Enter Text:", font=("Arial", 12)).pack()

input_text = tk.Text(root, height=6, width=70)
input_text.pack()

# Language Frame
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Source").grid(row=0, column=0, padx=10)

source_lang = ttk.Combobox(
    frame,
    values=list(languages.keys()),
    state="readonly",
    width=20
)
source_lang.current(0)
source_lang.grid(row=1, column=0, padx=10)

tk.Label(frame, text="Target").grid(row=0, column=1, padx=10)

target_lang = ttk.Combobox(
    frame,
    values=list(languages.keys())[1:],
    state="readonly",
    width=20
)
target_lang.current(1)
target_lang.grid(row=1, column=1, padx=10)

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

translate_btn = tk.Button(
    btn_frame,
    text="Translate",
    command=translate_text,
    bg="green",
    fg="white",
    width=15
)
translate_btn.grid(row=0, column=0, padx=10)

copy_btn = tk.Button(
    btn_frame,
    text="Copy",
    command=copy_text,
    bg="blue",
    fg="white",
    width=15
)
copy_btn.grid(row=0, column=1, padx=10)

clear_btn = tk.Button(
    btn_frame,
    text="Clear",
    command=clear_text,
    bg="red",
    fg="white",
    width=15
)

clear_btn.grid(row=0, column=2, padx=10)

# Output
tk.Label(root, text="Translated Text:", font=("Arial", 12)).pack()

output_text = tk.Text(root, height=6, width=70, state="disabled")
output_text.pack()

root.mainloop()