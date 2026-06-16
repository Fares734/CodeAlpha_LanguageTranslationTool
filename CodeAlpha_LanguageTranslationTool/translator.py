"""
Translation Service Module
==========================

This module provides the core translation functionality using Helsinki-NLP's
MarianMT models from Hugging Face Transformers. It handles model loading,
caching, and text translation between supported language pairs.

Performance strategy:
    - Models are cached globally via ``@st.cache_resource`` so they survive
      page refreshes and new browser sessions.
    - For language pairs without a direct Helsinki-NLP model, a *pivot*
      translation through English is performed automatically
      (e.g. French → English → Italian).

Author: CodeAlpha AI Internship
"""

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Optional

import streamlit as st
from transformers import MarianMTModel, MarianTokenizer

# Configure logging for the translation service
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Supported Languages & Model Mapping
# ---------------------------------------------------------------------------

# Mapping of human-readable language names to ISO 639-1 codes
SUPPORTED_LANGUAGES: dict[str, str] = {
    "English": "en",
    "French": "fr",
    "Arabic": "ar",
    "Spanish": "es",
    "German": "de",
    "Italian": "it",
}

# Reverse mapping: ISO code -> language name
CODE_TO_LANGUAGE: dict[str, str] = {v: k for k, v in SUPPORTED_LANGUAGES.items()}

# ---------------------------------------------------------------------------
# Verified Helsinki-NLP models (only English ↔ X pairs are guaranteed)
# For all other pairs we use pivot translation through English.
# ---------------------------------------------------------------------------

_VERIFIED_MODELS: dict[tuple[str, str], str] = {
    # English ↔ French
    ("en", "fr"): "Helsinki-NLP/opus-mt-en-fr",
    ("fr", "en"): "Helsinki-NLP/opus-mt-fr-en",
    # English ↔ Spanish
    ("en", "es"): "Helsinki-NLP/opus-mt-en-es",
    ("es", "en"): "Helsinki-NLP/opus-mt-es-en",
    # English ↔ German
    ("en", "de"): "Helsinki-NLP/opus-mt-en-de",
    ("de", "en"): "Helsinki-NLP/opus-mt-de-en",
    # English ↔ Italian
    ("en", "it"): "Helsinki-NLP/opus-mt-en-it",
    ("it", "en"): "Helsinki-NLP/opus-mt-it-en",
    # English ↔ Arabic
    ("en", "ar"): "Helsinki-NLP/opus-mt-en-ar",
    ("ar", "en"): "Helsinki-NLP/opus-mt-ar-en",
}


# ---------------------------------------------------------------------------
# Data Classes
# ---------------------------------------------------------------------------

@dataclass
class TranslationResult:
    """Container for a single translation result."""

    source_text: str
    translated_text: str
    source_language: str
    target_language: str
    model_name: str
    success: bool = True
    error_message: Optional[str] = None
    pivoted: bool = False  # True when pivot translation was used


# ---------------------------------------------------------------------------
# Cached Model Loading (survives across sessions & page refreshes)
# ---------------------------------------------------------------------------

@st.cache_resource(show_spinner=False)
def _load_model(model_name: str) -> tuple[MarianMTModel, MarianTokenizer]:
    """
    Download and cache a MarianMT model + tokenizer.

    Uses ``@st.cache_resource`` so models are loaded **once** and persist
    across page refreshes, new browser tabs, and different sessions.
    This dramatically improves performance after the first load.
    """
    logger.info("Loading model: %s (this is cached for future use)", model_name)
    tokenizer = MarianTokenizer.from_pretrained(model_name)
    model = MarianMTModel.from_pretrained(model_name)
    return model, tokenizer


def _translate_text(model_name: str, text: str) -> str:
    """Tokenize, translate, and decode text using a cached model."""
    model, tokenizer = _load_model(model_name)
    inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True)
    translated_tokens = model.generate(**inputs)
    result: str = tokenizer.decode(translated_tokens[0], skip_special_tokens=True)
    return result


# ---------------------------------------------------------------------------
# Translation Service
# ---------------------------------------------------------------------------

class TranslationService:
    """
    Reusable translation engine powered by Helsinki-NLP MarianMT models.

    Features
    --------
    * Uses only **verified** English ↔ X model pairs that exist on HF Hub.
    * For non-English pairs (e.g. French → Italian), automatically performs
      a **pivot** translation: French → English → Italian.
    * Models are cached globally via ``@st.cache_resource`` — they survive
      page refreshes, new tabs, and new sessions.
    * Provides clear error messages for unsupported pairs or runtime issues.

    Usage
    -----
    >>> service = TranslationService()
    >>> result = service.translate("Bonjour le monde", "French", "Italian")
    >>> print(result.translated_text)  # pivots through English automatically
    """

    def __init__(self) -> None:
        logger.info("TranslationService initialised.")

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    @staticmethod
    def get_supported_languages() -> list[str]:
        """Return a sorted list of supported language names."""
        return sorted(SUPPORTED_LANGUAGES.keys())

    def translate(
        self,
        text: str,
        source_language: str,
        target_language: str,
    ) -> TranslationResult:
        """
        Translate *text* from *source_language* to *target_language*.

        Parameters
        ----------
        text : str
            The text to translate.
        source_language : str
            Human-readable source language name (e.g. ``"English"``).
        target_language : str
            Human-readable target language name (e.g. ``"French"``).

        Returns
        -------
        TranslationResult
            Dataclass containing the translated text and metadata.
        """
        # --- Input validation -------------------------------------------
        if not text or not text.strip():
            return self._error_result(
                text, source_language, target_language,
                "Please enter some text to translate.",
            )

        if source_language not in SUPPORTED_LANGUAGES:
            return self._error_result(
                text, source_language, target_language,
                f"Source language '{source_language}' is not supported. "
                f"Choose from: {', '.join(self.get_supported_languages())}",
            )

        if target_language not in SUPPORTED_LANGUAGES:
            return self._error_result(
                text, source_language, target_language,
                f"Target language '{target_language}' is not supported. "
                f"Choose from: {', '.join(self.get_supported_languages())}",
            )

        if source_language == target_language:
            return TranslationResult(
                source_text=text,
                translated_text=text,
                source_language=source_language,
                target_language=target_language,
                model_name="N/A (same language)",
            )

        src_code = SUPPORTED_LANGUAGES[source_language]
        tgt_code = SUPPORTED_LANGUAGES[target_language]

        # --- Direct or pivot translation --------------------------------
        try:
            return self._execute_translation(text, src_code, tgt_code,
                                             source_language, target_language)
        except Exception as exc:
            logger.exception("Translation failed for %s→%s", src_code, tgt_code)
            return self._error_result(
                text, source_language, target_language,
                f"Translation failed ({src_code}→{tgt_code}). Error: {exc}",
            )

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _has_direct_model(src_code: str, tgt_code: str) -> bool:
        """Check if a direct model exists for this language pair."""
        return (src_code, tgt_code) in _VERIFIED_MODELS

    def _execute_translation(
        self,
        text: str,
        src_code: str,
        tgt_code: str,
        source_language: str,
        target_language: str,
    ) -> TranslationResult:
        """
        Perform translation, using pivot through English if no direct model.

        Direct:  src → tgt  (when model exists)
        Pivot:   src → en → tgt  (when no direct model)
        """
        # --- Case 1: Direct model available -----------------------------
        if self._has_direct_model(src_code, tgt_code):
            model_name = _VERIFIED_MODELS[(src_code, tgt_code)]
            translated = _translate_text(model_name, text)
            return TranslationResult(
                source_text=text,
                translated_text=translated,
                source_language=source_language,
                target_language=target_language,
                model_name=model_name,
            )

        # --- Case 2: Pivot through English ------------------------------
        # Step 1: source → English
        src_to_en_model = _VERIFIED_MODELS[(src_code, "en")]
        english_text = _translate_text(src_to_en_model, text)

        # Step 2: English → target
        en_to_tgt_model = _VERIFIED_MODELS[("en", tgt_code)]
        translated = _translate_text(en_to_tgt_model, english_text)

        pivot_label = f"{src_to_en_model}  →  {en_to_tgt_model}"

        return TranslationResult(
            source_text=text,
            translated_text=translated,
            source_language=source_language,
            target_language=target_language,
            model_name=pivot_label,
            pivoted=True,
        )

    @staticmethod
    def _error_result(
        text: str,
        source_language: str,
        target_language: str,
        message: str,
    ) -> TranslationResult:
        """Build a ``TranslationResult`` representing a failed translation."""
        return TranslationResult(
            source_text=text,
            translated_text="",
            source_language=source_language,
            target_language=target_language,
            model_name="N/A",
            success=False,
            error_message=message,
        )
