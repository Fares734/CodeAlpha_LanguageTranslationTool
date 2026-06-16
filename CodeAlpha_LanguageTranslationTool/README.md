# 🌍 CodeAlpha — Language Translation Tool

<p align="center">
  <img src="assets/logo.png" alt="CodeAlpha Language Translation Tool" width="200"/>
</p>

<p align="center">
  <strong>AI-powered language translation using Helsinki-NLP MarianMT transformer models</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/Hugging%20Face-Transformers-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge"/>
</p>

---

## 📖 Project Overview

**CodeAlpha Language Translation Tool** is a professional, AI-powered language translation application built as part of the **CodeAlpha AI Internship**. It leverages state-of-the-art **MarianMT** neural machine translation models from **Helsinki-NLP** to deliver high-quality translations between six major world languages — entirely offline, with **no API keys or cloud services required**.

The application features a sleek, dark-themed Streamlit interface with real-time metrics, translation history, and a modular, production-ready codebase.

---

## ✨ Features

| Feature                        | Description                                                    |
| ------------------------------ | -------------------------------------------------------------- |
| 🤖 **AI Translation**         | Neural machine translation via MarianMT transformer models     |
| 🌐 **6 Languages**            | English, French, Arabic, Spanish, German, Italian              |
| 🔒 **100% Local**             | No API keys, no cloud — runs entirely on your machine          |
| 🎨 **Dark UI**                | Professional dark theme with gradient accents                  |
| 📊 **Text Metrics**           | Real-time word & character count                               |
| 📜 **Translation History**    | Session-based history with timestamps & model info             |
| 📋 **Copy to Clipboard**      | One-click copy of translated text                              |
| ⚡ **Model Caching**          | Models loaded once and cached in memory for instant re-use     |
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
│  │  ┌──────────┐  ┌───────────┐  ┌──────────┐ │ │
│  │  │  Model   │  │  Inference │ │  Error   │ │ │
│  │  │  Cache   │  │  Engine    │ │  Handler │ │ │
│  │  └────┬─────┘  └─────┬─────┘ └──────────┘ │ │
│  │       │              │                     │ │
│  │       ▼              ▼                     │ │
│  │  ┌──────────────────────────────────┐      │ │
│  │  │   Helsinki-NLP MarianMT Models   │      │ │
│  │  │      (Hugging Face Hub)          │      │ │
│  │  └──────────────────────────────────┘      │ │
│  └─────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────┘
```

### Key Design Decisions

- **Separation of Concerns**: `translator.py` contains all NLP/ML logic; `app.py` handles only UI.
- **Model Caching**: Models are loaded once per session and stored in a dictionary cache, avoiding redundant downloads.
- **Dataclass Results**: `TranslationResult` provides a typed, structured response from the service.
- **Error Propagation**: Errors are returned as part of the result object (not raised), allowing the UI to display friendly messages.

---

## 📁 Project Structure

```
CodeAlpha_LanguageTranslationTool/
├── app.py                  # Streamlit application (UI layer)
├── translator.py           # TranslationService class (NLP layer)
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
- ~2 GB disk space for model downloads (per language pair)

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

> **Note:** The first translation for each language pair will download the MarianMT model from Hugging Face (~300 MB per pair). Subsequent translations use the cached model and are near-instant.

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
| **Hugging Face Transformers** | Model loading & inference        |
| **Helsinki-NLP MarianMT** | Pre-trained translation models       |
| **PyTorch**               | Deep learning backend                |
| **SentencePiece**         | Sub-word tokenisation                |
| **Sacremoses**            | Text pre/post-processing             |

---

## 🔮 Future Improvements

- [ ] **Auto-detect source language** using `langdetect` or a classifier model
- [ ] **Batch translation** — translate multiple paragraphs or files at once
- [ ] **More languages** — add Chinese, Japanese, Korean, Portuguese, Russian, etc.
- [ ] **Speech-to-text input** using Whisper for voice-based translation
- [ ] **Text-to-speech output** to pronounce translations
- [ ] **Translation quality scoring** using BLEU or COMET metrics
- [ ] **Persistent history** via SQLite or JSON file storage
- [ ] **Docker deployment** for one-command setup
- [ ] **REST API endpoint** using FastAPI alongside the Streamlit UI

---

## 📄 License

This project is licensed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgements

- **[Helsinki-NLP](https://huggingface.co/Helsinki-NLP)** — for the open-source MarianMT translation models
- **[Hugging Face](https://huggingface.co)** — for the Transformers library and model hub
- **[Streamlit](https://streamlit.io)** — for the rapid app development framework
- **[CodeAlpha](https://www.codealpha.tech)** — for the AI Internship programme

---

<p align="center">
  Built with ❤️ for the <strong>CodeAlpha AI Internship</strong>
</p>
