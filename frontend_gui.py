import tkinter as tk
import sys
import os
import threading

# Fix backend path
sys.path.append(os.path.join(os.path.dirname(__file__), "backend"))

from backend.translate import translate_to_hindi


def run_translation():
    text = entry.get().strip()

    if text == "":
        return

    # Insert user message
    chat_box.insert(tk.END, "You: " + text + "\n")
    entry.delete(0, tk.END)

    try:
        result = translate_to_hindi(text)
        chat_box.insert(tk.END, "Bot: " + result + "\n\n")
    except:
        chat_box.insert(tk.END, "Bot: Error\n\n")

    chat_box.see(tk.END)


def send():
    threading.Thread(target=run_translation).start()


def enter_key(event):
    send()


# Window
root = tk.Tk()
root.title("AI Chatbot")
root.geometry("500x600")

# Force background color
root.configure(bg="#dcd6f7")

# Header
header = tk.Label(root, text="🤖 AI Chatbot",
                  bg="#6c63ff", fg="white",
                  font=("Arial", 16, "bold"))
header.pack(fill=tk.X)

# Chat frame
chat_frame = tk.Frame(root, bg="#dcd6f7")
chat_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# Chat box
chat_box = tk.Text(chat_frame,
                   bg="#ffffff",
                   fg="black",
                   font=("Arial", 12))
chat_box.pack(fill=tk.BOTH, expand=True)

# Input frame
input_frame = tk.Frame(root, bg="#dcd6f7")
input_frame.pack(fill=tk.X, pady=10)

# Entry
entry = tk.Entry(input_frame, font=("Arial", 12))
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, ipady=5)

entry.bind("<Return>", enter_key)

# Button
btn = tk.Button(input_frame,
                text="Send",
                command=send,
                bg="#6c63ff",
                fg="white")
btn.pack(side=tk.RIGHT, padx=5)

root.mainloop()