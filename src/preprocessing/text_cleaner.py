"""Reusable text preprocessing utilities for Tokopedia negative review classification."""
import html
import re


def clean_review_text(text: str) -> str:
    """Decode HTML entities, lowercase, and normalize whitespace while preserving negation and sentiment words."""
    if text is None:
        return ""
    decoded = html.unescape(str(text))
    lowered = decoded.lower()
    # Keep alphanumeric, Indonesian/standard letters, and basic punctuation markers; normalize whitespace
    cleaned = re.sub(r"[^a-z0-9\s!?.,-]", " ", lowered)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned
