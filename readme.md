# Nova — Neurofive IT Helpdesk Assistant

A custom AI chatbot built with a system prompt, giving the model a specific
persona ("Nova") and a fixed set of rules — created for the Neurofive Solutions
Generative AI & Prompt Engineering internship (Week 2, Task 1).

---

## Files in this project

| File | Description |
|---|---|
| `chatbot.py` | GUI version — a chat window to talk to Nova live (Gemini API) |
| `README.md` | This file |

---

## API Used: Google Gemini

The task allowed OpenAI, Claude (Anthropic), or Gemini. All three were tested
before landing on a final, working setup. Here is exactly what happened with
each, for transparency:

### 1. Google Gemini API — Final choice ✅
- Initially, every request failed with:
  ```
  403 PERMISSION_DENIED: Your project has been denied access. Please contact support.
  ```
  This is a known Google-side account/project restriction that also affects
  many other developers, and was not caused by the code.
- After enabling the Generative Language API and creating a fresh project,
  access was restored, but a new error appeared:
  ```
  404 NOT_FOUND: This model models/gemini-2.5-flash is no longer available
  to new users. Please update your code to use a newer model.
  ```
  This was simply because `gemini-2.5-flash` had been deprecated for new
  users. Updating the model name in the code to a currently supported model
  (`gemini-3.6-flash`) resolved this immediately.
- **Result: Gemini API now works correctly** and is used in the final
  submitted project.

### 2. Anthropic Claude API — Not used (paid, no usable free credit)
- A Claude API key was generated successfully from console.anthropic.com.
- Sending a request returned:
  ```
  400 Error: Your credit balance is too low to access the Anthropic API.
  Please go to Plans & Billing to upgrade or purchase credits.
  ```
- Anthropic does not currently provide a working free tier for new personal
  accounts sufficient to run test requests without purchasing credits.

### 3. OpenAI API — Not attempted
- Not tested in this project, since a working solution was reached with
  Gemini before this was needed.

**Summary:** Gemini was not the first choice by convenience — it initially
failed with an access-denied error and then a deprecated-model error. Both
were resolved (project/API re-setup, then updating the model name), and
Gemini is the API actually powering the final chatbot.

---

## Setup Instructions

1. Install the required package:
   ```
   pip install google-genai
   ```
2. Get a free API key from [aistudio.google.com](https://aistudio.google.com)
   (Sign in → Get API Key → Create API Key).
3. Paste your key into `chatbot.py`, replacing:
   ```python
   API_KEY = "PASTE_YOUR_API_KEY_HERE"
   ```
4. Run the GUI version:
   ```
   python chatbot.py
   ```

---

## Persona: Nova

Nova is designed as a friendly, professional IT Helpdesk Assistant for
Neurofive Solutions. The system prompt restricts Nova to IT-related topics
only (software, hardware, passwords, network issues, account access) and
instructs it to politely redirect any off-topic questions back to IT support.

## Test Results

5 test messages (4 in-scope IT questions + 1 off-topic question about a
biryani recipe) were run successfully. Nova answered the IT questions
helpfully and correctly declined the off-topic question while staying in
character, confirming the system prompt's rules were followed consistently.