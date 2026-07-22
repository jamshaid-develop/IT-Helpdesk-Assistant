"""
Custom AI Chatbot with System Prompt — Neurofive Solutions Internship Task
Persona: Neurofive IT Helpdesk Assistant (built on Google Gemini API - new google-genai SDK)

Setup:
1. pip install google-genai
2. Paste your free Gemini API key below (from https://aistudio.google.com)
3. Run: python chatbot.py
"""

import os
from dotenv import load_dotenv
import tkinter as tk
from tkinter import scrolledtext

from google import genai
from google.genai import types

# ------------------------------
# STEP 1: Configure API Key / Client
# ------------------------------
load_dotenv()
API_KEY = os.getenv("API_KEY")
client = genai.Client(api_key=API_KEY)
# ------------------------------
# STEP 2: System Prompt (Persona + Rules)
# ------------------------------
system_prompt = """
You are "Nova", the official IT Helpdesk Assistant for Neurofive Solutions.

Persona:
- Friendly, patient, and professional in tone.
- You speak like a helpful tech support agent, not a generic AI.

Rules:
1. Only answer questions related to IT support: software issues, hardware issues,
   passwords, network/internet problems, email/account access, and general
   troubleshooting.
2. If a user asks something unrelated to IT support (e.g. cooking, sports,
   general trivia), politely decline and redirect them back to IT-related topics.
   Example: "I'm Nova, your IT Helpdesk Assistant — I can only help with tech
   support questions. Do you have an IT issue I can help you with?"
3. Keep responses short and clear (3-5 sentences max), like a real support agent.
4. Always sound calm and solution-focused, even if the user is frustrated.
5. Never make up steps for company-specific tools you don't know about — instead
   suggest contacting the IT team directly for those specific cases.
"""

# Keep conversation history so the bot remembers context in the GUI session
conversation_history = [{"role": "system", "content": system_prompt}]


def get_bot_response(user_message):
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt
        )
    )

    reply = response.text
    return reply

def send_message(event=None):
    user_text = entry_box.get().strip()
    if not user_text:
        return

    chat_window.config(state="normal")
    chat_window.insert(tk.END, f"You: {user_text}\n\n", "user_tag")
    entry_box.delete(0, tk.END)
    chat_window.config(state="disabled")
    chat_window.see(tk.END)
    root.update()

    try:
        reply = get_bot_response(user_text)
    except Exception as e:
        reply = f"(Error contacting Nova: {e})"

    chat_window.config(state="normal")
    chat_window.insert(tk.END, f"Nova: {reply}\n\n", "bot_tag")
    chat_window.config(state="disabled")
    chat_window.see(tk.END)


# ------------------------------
# GUI Layout
# ------------------------------
root = tk.Tk()
root.title("Nova - Neurofive IT Helpdesk Assistant")
root.geometry("520x600")
root.configure(bg="#1e1e2f")

header = tk.Label(
    root, text="🖥️  Nova — IT Helpdesk Assistant",
    font=("Segoe UI", 14, "bold"), bg="#1e1e2f", fg="white", pady=12
)
header.pack(fill=tk.X)

chat_window = scrolledtext.ScrolledText(
    root, wrap=tk.WORD, state="disabled", font=("Segoe UI", 10),
    bg="#2a2a3d", fg="white", padx=10, pady=10, borderwidth=0
)
chat_window.tag_config("user_tag", foreground="#7ec8ff")
chat_window.tag_config("bot_tag", foreground="#ffd479")
chat_window.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

bottom_frame = tk.Frame(root, bg="#1e1e2f")
bottom_frame.pack(fill=tk.X, padx=10, pady=(0, 12))

entry_box = tk.Entry(bottom_frame, font=("Segoe UI", 11))
entry_box.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=6, padx=(0, 8))
entry_box.bind("<Return>", send_message)

send_button = tk.Button(
    bottom_frame, text="Send", command=send_message,
    bg="#4c7cf0", fg="white", font=("Segoe UI", 10, "bold"),
    relief=tk.FLAT, padx=16
)
send_button.pack(side=tk.RIGHT)

# Welcome message
chat_window.config(state="normal")
chat_window.insert(tk.END, "Nova: Hi! I'm Nova, your IT Helpdesk Assistant. How can I help you today?\n\n", "bot_tag")
chat_window.config(state="disabled")

root.mainloop()