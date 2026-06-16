# 🌍 CodeAlpha — Language Translation Tool

<p align="center">
  <img src="assets/logo.png" alt="CodeAlpha Language Translation Tool" width="200"/>
</p>

<p align="center">
  <strong>AI-powered language translation using Google Translate via deep-translator</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/Google%20Translate-deep--translator-4285F4?style=for-the-badge&logo=googletranslate&logoColor=white"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge"/>
</p>

---

## 📖 Project Overview

**CodeAlpha Language Translation Tool** is a professional, AI-powered language translation application built as part of the **CodeAlpha AI Internship**.

This project uses Google Translate through the deep-translator library to satisfy the CodeAlpha Language Translation Tool requirements.

The application features a sleek, dark-themed Streamlit interface with real-time metrics, translation history, and a modular, production-ready codebase.

---

## ✨ Features

| Feature                        | Description                                                    |
| ------------------------------ | -------------------------------------------------------------- |
| 🤖 **AI Translation**         | Machine translation via Google Translate (deep-translator)     |
| 🌐 **6 Languages**            | English, French, Arabic, Spanish, German, Italian              |
| 🎨 **Dark UI**                | Professional dark theme with gradient accents                  |
| 📊 **Text Metrics**           | Real-time word & character count                               |
| 📜 **Translation History**    | Session-based history with timestamps & translation engine info|
| 📋 **Copy to Clipboard**      | One-click copy of translated text                              |
| 🗑️ **Clear History**         | Reset translation history with a single click                  |
| 📱 **Responsive Layout**      | Sidebar navigation + wide main content area                    |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│                  Streamlit UI                    │
│           (app.py — Presentation Layer)          │
│  ┌────────────┐  ┌──────────┐  ┌─────────────┐  │
│  │  Language   │  │  Text    │  │  History &  │  │
│  │  Selectors  │  │  Input   │  │  Metrics    │  │
│  └─────┬──────┘  └────┬─────┘  └──────┬──────┘  │
│        │              │               │          │
│        └──────────────┼───────────────┘          │
│                       ▼                          │
│  ┌─────────────────────────────────────────────┐ │
│  │         TranslationService                  │ │
│  │       (translator.py — Business Logic)      │ │
│  │  ┌──────────────┐             ┌──────────┐  │ │
│  │  │  Translation  │             │  Error   │  │ │
│  │  │  Inference    │             │  Handler │  │ │
│  │  └──────┬───────┘             └──────────┘  │ │
│  │         │                                   │ │
│  │         ▼                                   │ │
│  │  ┌──────────────────────────────────┐       │ │
│  │  │  deep-translator (Google Translate)│      │ │
│  │  └──────────────────────────────────┘       │ │
│  └─────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────┘
```

### Key Design Decisions

- **Separation of Concerns**: `translator.py` contains all translation API logic; `app.py` handles only UI.
- **Dataclass Results**: `TranslationResult` provides a typed, structured response from the service.
- **Error Propagation**: Errors are returned as part of the result object (not raised), allowing the UI to display friendly messages.

---

## 📁 Project Structure

```
CodeAlpha_LanguageTranslationTool/
├── app.py                  # Streamlit application (UI layer)
├── translator.py           # TranslationService class (NLP/Translation layer)
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── assets/
│   └── logo.png            # Project logo
└── screenshots/            # Application screenshots
```

---

## 🚀 Installation

### Prerequisites

- **Python 3.10+**
- **pip** (Python package manager)
- **Internet connection** (for Google Translate API requests via deep-translator)

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/your-username/CodeAlpha_LanguageTranslationTool.git
cd CodeAlpha_LanguageTranslationTool

# 2. Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # Linux / macOS
# venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the application
streamlit run app.py
```

The app will open automatically at **http://localhost:8501**.

---

## 🎯 Usage

1. **Select Source Language** — Choose the language of your input text.
2. **Select Target Language** — Choose the language you want to translate into.
3. **Enter Text** — Type or paste text into the input area.
4. **Click Translate** — Hit the 🚀 Translate button.
5. **View Result** — The translated text appears below with a copy button.
6. **Review History** — Scroll down to see all past translations in the session.

---

## 📸 Screenshots

> Add screenshots of the running application to the `screenshots/` directory.

| View              | Screenshot                          |
| ----------------- | ----------------------------------- |
| Main Interface    | `screenshots/main_interface.png`    |
| Translation       | `screenshots/translation.png`       |
| History           | `screenshots/history.png`           |
| Sidebar           | `screenshots/sidebar.png`           |

---

## 🛠️ Technologies Used

| Technology                | Purpose                              |
| ------------------------- | ------------------------------------ |
| **Python 3.10+**          | Core programming language            |
| **Streamlit**             | Web-based user interface             |
| **deep-translator**       | Google Translate API Wrapper         |

---

## 🔮 Future Improvements

- [ ] **Auto-detect source language** using deep-translator's `auto` option
- [ ] **Batch translation** — translate multiple paragraphs or files at once
- [ ] **More languages** — leverage other translation providers supported by deep-translator
- [ ] **Speech-to-text input** using Whisper for voice-based translation
- [ ] **Text-to-speech output** to pronounce translations
- [ ] **Persistent history** via SQLite or JSON file storage
- [ ] **Docker deployment** for one-command setup

---

## 📄 License

This project is licensed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgements

- **[deep-translator](https://github.com/nidhaloff/deep-translator)** — for the easy-to-use Google Translate translation library
- **[Streamlit](https://streamlit.io)** — for the rapid app development framework
- **[CodeAlpha](https://www.codealpha.tech)** — for the AI Internship programme

---

<p align="center">
  Built with ❤️ for the <strong>CodeAlpha AI Internship</strong>
</p>
