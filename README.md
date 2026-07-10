# 🤖 AI Voice Health Assistant

An AI-powered Voice Health Assistant built with **Python** that enables users to interact through voice, detects basic health symptoms using Natural Language Processing (NLP), and provides educational health suggestions through a rule-based reasoning engine.

> **Disclaimer:** This project is intended **only for educational and learning purposes**. It is **not** a medical device and should **never** be used for medical diagnosis, treatment, or emergency healthcare decisions.

---

## 🚀 Features

- 🎙️ Voice-based interaction
- 📝 Real-time Speech-to-Text (STT)
- 🧠 Basic Natural Language Processing (NLP)
- 🔍 Symptom extraction from user speech
- 📚 Knowledge base for symptom matching
- ⚙️ Rule-based reasoning engine
- 🔊 Offline Text-to-Speech (TTS)
- 💬 Interactive conversational experience
- 🐍 Built entirely with Python

---

# 🤖 AI Concepts Covered

### 🎙️ Speech Recognition
Converts the user's spoken voice into text using speech recognition techniques.

### 🧠 Natural Language Processing (NLP)
Processes user input to identify and extract health-related symptoms.

### 📚 Knowledge Base
Maps detected symptoms to possible health conditions using a predefined symptom database.

### ⚙️ Rule-Based Reasoning
Generates basic health suggestions using manually defined logical rules.

### 🔊 Text-to-Speech (TTS)
Converts generated responses back into natural speech.

### 💬 Conversational AI
Maintains a simple interactive conversation between the user and the assistant.

### 🐍 Python Integration
Combines speech recognition, NLP, reasoning, and voice output into one complete application.

---

# 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Speech Recognition | SpeechRecognition |
| Natural Language Processing | Keyword-Based NLP |
| Text-to-Speech | pyttsx3 |
| Audio Input | PyAudio |

---

# 📦 Python Libraries

Install the required packages:

```bash
pip install SpeechRecognition pyttsx3 pyaudio
```

### Libraries Used

| Library | Purpose |
|----------|---------|
| `speech_recognition` | Converts spoken audio into text |
| `pyttsx3` | Offline text-to-speech engine |
| `PyAudio` | Captures microphone input |
| `re` | Text preprocessing and pattern matching |
| `json` | Knowledge base management (optional) |

---

# 🧩 Core Components

- 🎙️ Voice Input
- 📝 Speech-to-Text (STT)
- 🔍 Symptom Extraction (Keyword-Based NLP)
- 📚 Knowledge Base (Symptom → Possible Condition Mapping)
- 🧠 Rule-Based Reasoning Engine
- 💬 Response Generation
- 🔊 Text-to-Speech (TTS)
- 🔄 Conversational Interaction Loop

---

# 🔄 System Workflow

```text
🎙️ User Voice
        │
        ▼
📝 Speech Recognition
        │
        ▼
🧠 Natural Language Processing (NLP)
        │
        ▼
🔍 Symptom Extraction
        │
        ▼
📚 Knowledge Base
        │
        ▼
🧠 Rule-Based Reasoning
        │
        ▼
💬 Response Generation
        │
        ▼
🔊 Text-to-Speech
```

---

# 📂 Project Structure

```text
AI-Voice-Health-Assistant/
│
├── app.py
├── speech.py
├── nlp.py
├── knowledge_base.py
├── reasoning.py
├── tts.py
├── requirements.txt
├── README.md
└── assets/
```

---

# ⚡ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/AI-Voice-Health-Assistant.git
```

Navigate to the project directory:

```bash
cd AI-Voice-Health-Assistant
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

---

# 💡 Example Conversation

**User:**  
> I have a headache and fever.

**Assistant:**  
> Based on the symptoms you mentioned, you may be experiencing a viral infection or the flu. Please stay hydrated, get adequate rest, and consult a healthcare professional if your symptoms worsen.

---

# 📖 Learning Objectives

This project demonstrates how to:

- Build a simple AI voice assistant using Python
- Perform speech recognition
- Implement keyword-based NLP
- Create a rule-based expert system
- Integrate speech-to-text and text-to-speech
- Develop conversational AI workflows
- Design a basic healthcare chatbot

---

# ⚠️ Disclaimer

This project is created **solely for educational and demonstration purposes**.

The responses generated are based on **simple rule-based logic** and **do not constitute medical advice, diagnosis, or treatment**.

Always consult a qualified healthcare professional for any medical concerns.

---

# 🤝 Contributing

Contributions are welcome!

If you'd like to improve the project, feel free to:

- Fork the repository
- Create a feature branch
- Commit your changes
- Open a Pull Request

---

