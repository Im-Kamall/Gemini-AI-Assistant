# 🤖 Gemini AI Assistant

<p align="center">

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)
![Google Gemini](https://img.shields.io/badge/Google-Gemini%20API-4285F4?logo=google)
![Status](https://img.shields.io/badge/Status-Completed-success)
![License](https://img.shields.io/badge/License-MIT-green)

</p>

---

# 📌 Project Overview

Gemini AI Assistant is a modern AI-powered conversational web application built using **Flask** and the **Google Gemini API**. It provides intelligent conversations, remembers previous interactions, offers a clean and responsive interface, and demonstrates how Generative AI can be integrated into a real-world web application.

This project was developed as part of the **QSkill Python Development Internship** to showcase practical AI application development using Python and modern web technologies.

---

# 🚀 Live Demo

### 🌐 Live Application

https://gemini-ai-assistant-6yeq.onrender.com

---

# 💻 GitHub Repository

YOUR_GITHUB_REPOSITORY_LINK: https://github.com/Im-Kamall/Gemini-AI-Assistant

---

# ✨ Features

- 🤖 AI-powered chatbot using Google Gemini API
- 💬 Multi-turn conversational interface
- 🧠 Conversation memory using JSON
- 🌐 Optional Google Search grounding
- 🎨 Modern responsive UI
- 🌙 Dark / Light mode
- 📋 Copy AI response
- 🗑 Clear conversation
- ⏳ Typing indicator
- 📱 Mobile responsive layout
- ⚡ Fast Flask backend
- 🔒 API Key secured using environment variables
- 🚀 Ready for deployment on Render

---

# 🏗️ Project Architecture

```
User
   │
   ▼
Modern Web Interface
(HTML + CSS + JavaScript)
   │
   ▼
Flask Backend
(app.py)
   │
   ▼
Conversation Memory
(JSON)
   │
   ▼
Google Gemini API
   │
   ▼
AI Response
```

---

# 📂 Project Structure

```
Gemini_AI_Assistant/
│
├── app.py
├── requirements.txt
├── .gitignore
├── .env
│
├── data/
│   └── chat_history.json
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   └── index.html
│
└── README.md
```

---

# ⚙️ Technologies Used

### Programming Language

- Python 3

### Backend

- Flask

### AI

- Google Gemini API
- google-genai SDK

### Frontend

- HTML5
- CSS3
- JavaScript

### Deployment

- Render

### Environment

- python-dotenv

### Version Control

- Git
- GitHub

---

# 🧠 How It Works

1. User enters a question.
2. Flask receives the request.
3. Previous conversation history is loaded.
4. Context is sent to Gemini API.
5. Gemini generates a response.
6. Response is stored in conversation history.
7. Chat interface updates instantly.

---

# 🚀 Installation

Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

Move inside project

```bash
cd Gemini_AI_Assistant
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run

```bash
python app.py
```

Open

```
http://127.0.0.1:5000
```

---

# 🔑 Environment Variables

Create a `.env` file.

```
GEMINI_API_KEY=YOUR_API_KEY
GEMINI_MODEL=gemini-3.1-flash-lite
ENABLE_GOOGLE_SEARCH=false
```

---

# 📷 Application Highlights

- Modern Dashboard
- Conversation Memory
- AI Chat Interface
- Typing Animation
- Copy Response
- Dark Mode
- Responsive Design

---

# 🎯 Learning Outcomes

This project helped in understanding:

- Flask Web Development
- REST Architecture
- Environment Variables
- Google Gemini Integration
- Prompt Engineering
- AI Chatbot Development
- JSON Data Handling
- Frontend & Backend Integration
- Deployment using Render
- GitHub Project Management

---

# 📈 Future Improvements

- User Authentication
- SQLite / MongoDB storage
- Voice Assistant
- Image Upload
- File Analysis
- PDF Chat
- AI Agents
- Multi-language Support
- Speech-to-Text
- Text-to-Speech

---

# 📋 QSkill Internship Objectives Covered

✅ Python Programming

✅ Flask Development

✅ API Integration

✅ Environment Variables

✅ AI Application Development

✅ Frontend Integration

✅ Deployment

✅ GitHub Version Control

✅ Professional Documentation

---

# 👨‍💻 Developer

**Kamal Solanki**

B.E. Computer Science & Engineering

SAL Institute of Tech Engineering & Research

Python Developer | AI Enthusiast | Data Science Student

---

# ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.

It motivates further open-source development.

---

# 📄 License

This project is developed for educational purposes as part of the **QSkill Python Development Internship**.
