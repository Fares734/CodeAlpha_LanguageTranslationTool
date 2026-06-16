"""
Translation Service Module
==========================

This module provides the core translation functionality using Google Translate via
the deep-translator library. It handles translating text between supported
language pairs.

Author: CodeAlpha AI Internship
"""

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Optional

from deep_translator import GoogleTranslator

# Configure logging for the translation service
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Supported Languages Mapping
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


# ---------------------------------------------------------------------------
# Translation Service
# ---------------------------------------------------------------------------

class TranslationService:
    """
    Reusable translation engine powered by Google Translate through deep-translator.

    Features
    --------
    * Translates text between six supported languages using Google Translate.
    * Provides clear error messages for runtime issues.

    Usage
    -----
    >>> service = TranslationService()
    >>> result = service.translate("Bonjour le monde", "French", "Italian")
    >>> print(result.translated_text)
    """

    def __init__(self) -> None:
        """Initialize the TranslationService."""
        logger.info("TranslationService initialised with deep-translator (Google Translate).")

    @staticmethod
    def get_supported_languages() -> list[str]:
        """Return a sorted list of supported language names.

        Returns
        -------
        list[str]
            Sorted list of supported language names.
        """
        return sorted(SUPPORTED_LANGUAGES.keys())

    def translate(
        self,
        text: str,
        source_language: str,
        target_language: str,
    ) -> TranslationResult:
        """Translate *text* from *source_language* to *target_language*.

        Parameters
        ----------
        text : str
            The text to translate.
        source_language : str
            Human-readable source language name (e.g. "English").
        target_language : str
            Human-readable target language name (e.g. "French").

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
                model_name="Google Translate",
            )

        src_code = SUPPORTED_LANGUAGES[source_language]
        tgt_code = SUPPORTED_LANGUAGES[target_language]

        try:
            logger.info(
                "Translating text from %s (%s) to %s (%s)",
                source_language,
                src_code,
                target_language,
                tgt_code
            )
            translator = GoogleTranslator(source=src_code, target=tgt_code)
            translated_text = translator.translate(text)

            return TranslationResult(
                source_text=text,
                translated_text=translated_text,
                source_language=source_language,
                target_language=target_language,
                model_name="Google Translate",
            )
        except Exception as exc:
            logger.exception("Translation failed for %s→%s", src_code, tgt_code)
            return self._error_result(
                text, source_language, target_language,
                f"Translation failed ({src_code}→{tgt_code}). Error: {exc}",
            )

    @staticmethod
    def _error_result(
        text: str,
        source_language: str,
        target_language: str,
        message: str,
    ) -> TranslationResult:
        """Build a TranslationResult representing a failed translation.

        Parameters
        ----------
        text : str
            The original text.
        source_language : str
            The source language name.
        target_language : str
            The target language name.
        message : str
            The error message details.

        Returns
        -------
        TranslationResult
            Fail-configured TranslationResult object.
        """
        return TranslationResult(
            source_text=text,
            translated_text="",
            source_language=source_language,
            target_language=target_language,
            model_name="Google Translate",
            success=False,
            error_message=message,
        )
