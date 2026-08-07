# 🚀 AI CAREER CONNECT

> **An AI-powered web application that helps users discover career paths using Artificial Intelligence, Voice commands (Speech-to-Text & Text-to-Speech), and an Interactive Analytics Dashboard.**

---

## 💡 What is AI Career Connect? (Simple Overview)

Imagine having a personal career counsellor available 24/7. **AI Career Connect** is a web application built using **Python (Flask)**. 

### How it works:
1. **You enter your profile:** Tell the app your skills (e.g., Python, Marketing), your interests, and your education level.
2. **AI gives you career advice:** The app sends your info to **Mistral AI**, which analyzes your background and suggests tailored career options with match percentages.
3. **Voice Control:** You can speak into your microphone to ask career questions (Speech-to-Text) and listen to the AI's response aloud (Text-to-Speech).
4. **Dynamic Dashboard:** View charts and graphs showing your career score trends and chat activity.

---

## 🛠️ The Tech Stack (What Technologies Were Used?)

If you are a beginner, here is what each technology does in this project:

| Technology | What it does in this project |
| :--- | :--- |
| **Flask (Python)** | The backend framework — connects web pages, database, and AI APIs. |
| **SQLite Database** | A lightweight database that saves user logins, career profiles, and chat history. |
| **Mistral AI API** | The artificial intelligence engine that generates career recommendations and answers career questions. |
| **Speech-to-Text (STT)** | Converts your spoken voice into text using your browser microphone. |
| **Text-to-Speech (TTS)** | Converts text into an MP3 audio file so the browser can speak back to you. |
| **Chart.js & HTML/CSS** | Creates modern dark-themed pages with interactive graphs and smooth animations. |

---

## 📂 Project Folder Structure (Why Each Folder Exists)

```text
AI CAREER CONNECT/
├── run.py                 <-- Entry point: Starts the Flask server
├── config.py              <-- Configuration: Database link, API keys, upload settings
├── requirements.txt       <-- List of Python packages required
├── .env                   <-- Secret keys file (API keys go here)
├── explanation.txt        <-- Detailed explanation file for each folder
│
├── app/                   <-- Main application folder
│   ├── __init__.py        <-- Application factory (initializes Flask, database, logins)
│   │
│   ├── models/            <-- Database tables (User, CareerProfile, Recommendation, ChatHistory)
│   ├── routes/            <-- URL endpoints (Auth, Dashboard, Career, Voice)
│   ├── services/          <-- AI & Voice logic (Mistral API, Speech-to-Text, Text-to-Speech)
│   ├── templates/         <-- HTML web pages (Login, Dashboard, Profile)
│   ├── static/            <-- CSS styles & JavaScript logic (Chart.js, Voice controls)
│   └── utils/             <-- Shared helper functions
│
├── instance/              <-- Contains the SQLite database file (ai_career.db)
├── uploads/               <-- Temporary storage for voice recordings (.mp3 / .wav)
└── tests/                 <-- Automated unit tests to ensure everything works
```

---

## ⚡ How to Setup and Run (Step-by-Step Guide for Beginners)

### Step 1: Open Terminal in Project Folder
Open VS Code terminal or PowerShell in your project directory:
```powershell
cd "c:\Users\K. HIRSHITHA\OneDrive\Desktop\AI CAREER CONNECT"
```

### Step 2: Create and Activate Virtual Environment
```powershell
# Create virtual environment
python -m venv env

# Activate virtual environment (Windows)
env\scripts\activate
```

### Step 3: Install Required Dependencies
```powershell
pip install -r requirements.txt
```

### Step 4: Configure your `.env` File
Open the `.env` file in the main folder and add your **Mistral API Key**:
```env
SECRET_KEY=dev-secret-key-ai-career-connect
MISTRAL_API_KEY=your_actual_mistral_api_key_here
MISTRAL_MODEL=mistral-large-latest
FLASK_ENV=development
```
> 💡 *Note: You can get a free API key at [console.mistral.ai](https://console.mistral.ai).*

### Step 5: Start the App!
```powershell
python run.py
```

### Step 6: Open in Browser
Go to your web browser and open:
👉 **`http://127.0.0.1:5000`**

---

## 🌟 Key Features Walkthrough

1. **User Sign Up & Login:** Secure authentication with password encryption.
2. **Career Profile Builder:** Save your skills, education, and years of experience.
3. **AI Recommendation Engine:** Generates instant career suggestions with relevance scores.
4. **Interactive Chat:** Chat directly with the AI career counsellor.
5. **Voice Input (Speech-to-Text):** Click the 🎤 button to speak instead of typing.
6. **Voice Output (Text-to-Speech):** Hear responses read out loud.
7. **Analytics Dashboard:** Beautiful visual charts powered by Chart.js.

---

## 🧪 Testing

To run automated tests and verify everything is working smoothly:
```powershell
python -m pytest tests/ -v
```

---

## 📝 License
This project is open-source and built for educational and career-connected applications.
