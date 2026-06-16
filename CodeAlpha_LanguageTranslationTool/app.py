"""
CodeAlpha Language Translation Tool — Streamlit Application
============================================================

A professional AI-powered language translation tool built with
Helsinki-NLP MarianMT models. This Streamlit application provides
an intuitive interface for translating text between six languages.

Run with:
    streamlit run app.py

Author: CodeAlpha AI Internship
"""

from __future__ import annotations

import datetime
from dataclasses import dataclass
from typing import Optional

import streamlit as st

from translator import TranslationService, TranslationResult

# ---------------------------------------------------------------------------
# Page Configuration (must be the first Streamlit call)
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="CodeAlpha — Language Translation Tool",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom CSS — Dark & Clean Professional Theme
# ---------------------------------------------------------------------------

_CUSTOM_CSS = """
<style>
/* ---- Import Google Font ------------------------------------------------ */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

/* ---- Root variables ---------------------------------------------------- */
:root {
    --bg-primary: #0f1117;
    --bg-secondary: #1a1b26;
    --bg-card: #1e2030;
    --bg-input: #252738;
    --accent-primary: #7c3aed;
    --accent-secondary: #a78bfa;
    --accent-gradient: linear-gradient(135deg, #7c3aed 0%, #2563eb 100%);
    --text-primary: #e2e8f0;
    --text-secondary: #94a3b8;
    --text-muted: #64748b;
    --border-color: #2d3148;
    --success: #10b981;
    --warning: #f59e0b;
    --error: #ef4444;
    --shadow-lg: 0 10px 40px rgba(0, 0, 0, 0.4);
    --radius: 12px;
}

/* ---- Global styles ---------------------------------------------------- */
html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
}

.stApp {
    background: var(--bg-primary) !important;
}

/* ---- Sidebar ---------------------------------------------------------- */
[data-testid="stSidebar"] {
    background: var(--bg-secondary) !important;
    border-right: 1px solid var(--border-color) !important;
}

[data-testid="stSidebar"] .stMarkdown h1,
[data-testid="stSidebar"] .stMarkdown h2,
[data-testid="stSidebar"] .stMarkdown h3 {
    color: var(--text-primary) !important;
}

[data-testid="stSidebar"] .stMarkdown p,
[data-testid="stSidebar"] .stMarkdown li {
    color: var(--text-secondary) !important;
    font-size: 0.9rem;
}

/* ---- Cards ------------------------------------------------------------- */
.card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--radius);
    padding: 1.5rem;
    margin-bottom: 1rem;
    box-shadow: var(--shadow-lg);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.card:hover {
    transform: translateY(-2px);
    box-shadow: 0 14px 50px rgba(0, 0, 0, 0.5);
}

/* ---- Hero header ------------------------------------------------------- */
.hero {
    text-align: center;
    padding: 2rem 0 1.5rem;
}

.hero h1 {
    font-size: 2.6rem;
    font-weight: 800;
    background: var(--accent-gradient);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.4rem;
    letter-spacing: -0.5px;
}

.hero p {
    color: var(--text-secondary);
    font-size: 1.1rem;
    font-weight: 400;
}

/* ---- Metrics strip ----------------------------------------------------- */
.metrics-strip {
    display: flex;
    gap: 1rem;
    justify-content: center;
    flex-wrap: wrap;
    margin: 1rem 0;
}

.metric-badge {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 999px;
    padding: 0.45rem 1.2rem;
    font-size: 0.85rem;
    color: var(--text-secondary);
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
}

.metric-badge strong {
    color: var(--accent-secondary);
}

/* ---- Translation output ------------------------------------------------ */
.translation-output {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-left: 4px solid var(--accent-primary);
    border-radius: var(--radius);
    padding: 1.5rem 1.8rem;
    margin: 1rem 0;
    font-size: 1.05rem;
    line-height: 1.7;
    color: var(--text-primary);
    min-height: 80px;
    white-space: pre-wrap;
}

/* ---- History table ----------------------------------------------------- */
.history-item {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--radius);
    padding: 1rem 1.4rem;
    margin-bottom: 0.75rem;
    transition: border-color 0.2s ease;
}

.history-item:hover {
    border-color: var(--accent-primary);
}

.history-meta {
    font-size: 0.78rem;
    color: var(--text-muted);
    margin-bottom: 0.4rem;
}

.history-pair {
    font-size: 0.85rem;
    color: var(--accent-secondary);
    font-weight: 600;
}

.history-text {
    color: var(--text-secondary);
    font-size: 0.88rem;
    margin-top: 0.25rem;
}

/* ---- Buttons ----------------------------------------------------------- */
.stButton > button {
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-family: 'Inter', sans-serif !important;
    transition: all 0.25s ease !important;
}

div[data-testid="stButton"] > button[kind="primary"],
.stButton > button[kind="primary"] {
    background: var(--accent-gradient) !important;
    color: #fff !important;
    border: none !important;
    padding: 0.6rem 2rem !important;
}

div[data-testid="stButton"] > button[kind="primary"]:hover {
    opacity: 0.9 !important;
    box-shadow: 0 4px 20px rgba(124, 58, 237, 0.4) !important;
}

/* ---- Divider ----------------------------------------------------------- */
.divider {
    height: 1px;
    background: var(--border-color);
    margin: 1.5rem 0;
}

/* ---- Status badge ------------------------------------------------------ */
.status-badge {
    display: inline-block;
    padding: 0.25rem 0.75rem;
    border-radius: 999px;
    font-size: 0.75rem;
    font-weight: 600;
}

.status-success {
    background: rgba(16, 185, 129, 0.15);
    color: var(--success);
}

.status-error {
    background: rgba(239, 68, 68, 0.15);
    color: var(--error);
}

/* ---- Scrollbar --------------------------------------------------------- */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg-primary); }
::-webkit-scrollbar-thumb { background: var(--border-color); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--text-muted); }

/* ---- Misc -------------------------------------------------------------- */
.footer-text {
    text-align: center;
    color: var(--text-muted);
    font-size: 0.78rem;
    padding: 2rem 0 1rem;
}
</style>
"""

st.markdown(_CUSTOM_CSS, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Session State Initialisation
# ---------------------------------------------------------------------------

@dataclass
class HistoryEntry:
    """Single entry in the translation history."""
    timestamp: str
    source_language: str
    target_language: str
    source_text: str
    translated_text: str
    model_name: str


def _init_session_state() -> None:
    """Ensure all required session-state keys exist."""
    if "history" not in st.session_state:
        st.session_state.history: list[HistoryEntry] = []
    if "translation_service" not in st.session_state:
        st.session_state.translation_service = TranslationService()


_init_session_state()
service: TranslationService = st.session_state.translation_service


# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------

with st.sidebar:
    st.markdown("## 🌍 CodeAlpha")
    st.markdown("### Language Translation Tool")
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    st.markdown(
        """
        **AI-Powered Translation** using Helsinki-NLP
        MarianMT transformer models running **100 % locally**.

        No API keys · No cloud calls · Fully offline
        """
    )

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    st.markdown("#### 🗣️ Supported Languages")
    for lang in service.get_supported_languages():
        flag = {
            "Arabic": "🇸🇦", "English": "🇬🇧", "French": "🇫🇷",
            "German": "🇩🇪", "Italian": "🇮🇹", "Spanish": "🇪🇸",
        }.get(lang, "🌐")
        st.markdown(f"- {flag}  {lang}")

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    st.markdown("#### ⚙️ Technical Stack")
    st.markdown(
        """
        - 🐍 Python 3.10+
        - 🤗 Hugging Face Transformers
        - 🔤 MarianMT (Helsinki-NLP)
        - 🎨 Streamlit
        """
    )

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    st.markdown(
        '<p class="footer-text">Built for CodeAlpha AI Internship<br>'
        '© 2025 — All rights reserved</p>',
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Hero Header
# ---------------------------------------------------------------------------

st.markdown(
    """
    <div class="hero">
        <h1>🌍 Language Translation Tool</h1>
        <p>AI-powered translation using Helsinki-NLP MarianMT transformer models</p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Main Translation Area
# ---------------------------------------------------------------------------

col_src, col_tgt = st.columns(2)

languages = service.get_supported_languages()

with col_src:
    source_lang = st.selectbox(
        "Source Language",
        options=languages,
        index=languages.index("English"),
        key="source_lang",
    )

with col_tgt:
    target_lang = st.selectbox(
        "Target Language",
        options=languages,
        index=languages.index("French"),
        key="target_lang",
    )

source_text = st.text_area(
    "Enter text to translate",
    height=180,
    placeholder="Type or paste your text here…",
    key="source_text",
)

# ---- Metrics strip --------------------------------------------------------
word_count = len(source_text.split()) if source_text.strip() else 0
char_count = len(source_text)

st.markdown(
    f"""
    <div class="metrics-strip">
        <span class="metric-badge">📝 Words: <strong>{word_count}</strong></span>
        <span class="metric-badge">🔤 Characters: <strong>{char_count}</strong></span>
        <span class="metric-badge">🌐 {source_lang} → {target_lang}</span>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---- Translate button -----------------------------------------------------
translate_clicked = st.button("🚀  Translate", type="primary", use_container_width=True)

# ---- Translation execution ------------------------------------------------
if translate_clicked:
    if not source_text.strip():
        st.error("⚠️ Please enter some text before translating.")
    elif source_lang == target_lang:
        st.warning("Source and target languages are the same — nothing to translate.")
        st.markdown(
            f'<div class="translation-output">{source_text}</div>',
            unsafe_allow_html=True,
        )
    else:
        with st.spinner(f"Translating from {source_lang} to {target_lang}…"):
            result: TranslationResult = service.translate(
                source_text, source_lang, target_lang,
            )

        if result.success:
            st.markdown(
                '<span class="status-badge status-success">✓ Translation complete</span>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="translation-output">{result.translated_text}</div>',
                unsafe_allow_html=True,
            )

            # ---- Copy button (uses st.code as a pragmatic clipboard helper) --
            st.code(result.translated_text, language=None)
            st.caption("💡 Click the copy icon above to copy the translated text.")

            # ---- Append to history ----------------------------------------
            entry = HistoryEntry(
                timestamp=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                source_language=source_lang,
                target_language=target_lang,
                source_text=source_text,
                translated_text=result.translated_text,
                model_name=result.model_name,
            )
            st.session_state.history.insert(0, entry)  # newest first
        else:
            st.markdown(
                '<span class="status-badge status-error">✗ Translation failed</span>',
                unsafe_allow_html=True,
            )
            st.error(f"❌ {result.error_message}")

# ---------------------------------------------------------------------------
# Translation History Section
# ---------------------------------------------------------------------------

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

hist_header_col, hist_btn_col = st.columns([4, 1])

with hist_header_col:
    st.markdown("### 📜 Translation History")

with hist_btn_col:
    if st.button("🗑️ Clear History", key="clear_history"):
        st.session_state.history = []
        st.rerun()

if st.session_state.history:
    for idx, entry in enumerate(st.session_state.history):
        # Truncate long texts for display
        src_preview = (entry.source_text[:80] + "…") if len(entry.source_text) > 80 else entry.source_text
        tgt_preview = (entry.translated_text[:80] + "…") if len(entry.translated_text) > 80 else entry.translated_text

        st.markdown(
            f"""
            <div class="history-item">
                <div class="history-meta">🕒 {entry.timestamp}  ·  🤖 {entry.model_name}</div>
                <div class="history-pair">{entry.source_language} → {entry.target_language}</div>
                <div class="history-text"><strong>Source:</strong> {src_preview}</div>
                <div class="history-text"><strong>Translation:</strong> {tgt_preview}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
else:
    st.info("No translations yet. Start translating to build your history!")


# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------

st.markdown(
    """
    <div class="footer-text">
        Built with ❤️ using Streamlit & Hugging Face Transformers<br>
        CodeAlpha AI Internship · Language Translation Tool
    </div>
    """,
    unsafe_allow_html=True,
)
