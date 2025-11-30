"""Text processing utilities."""

import re
from typing import List, Optional
from datetime import datetime


def clean_text(text: str, remove_whitespace: bool = True) -> str:
    """Clean text by removing extra whitespace and normalizing."""
    if remove_whitespace:
        # Replace multiple whitespace with single space
        text = re.sub(r'\s+', ' ', text)
    
    # Remove leading/trailing whitespace
    text = text.strip()
    
    return text


def extract_dates(text: str) -> List[str]:
    """Extract date patterns from text."""
    # Common date patterns
    patterns = [
        r'\d{1,2}/\d{1,2}/\d{4}',  # MM/DD/YYYY or M/D/YYYY
        r'\d{4}-\d{2}-\d{2}',       # YYYY-MM-DD
        r'\d{1,2}-\d{1,2}-\d{4}',   # MM-DD-YYYY
        r'\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4}\b',  # Month DD, YYYY
    ]
    
    dates = []
    for pattern in patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        dates.extend(matches)
    
    return list(set(dates))  # Remove duplicates


def extract_emails(text: str) -> List[str]:
    """Extract email addresses from text."""
    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    return re.findall(pattern, text)


def extract_phone_numbers(text: str) -> List[str]:
    """Extract phone numbers from text."""
    patterns = [
        r'\b\d{3}-\d{3}-\d{4}\b',      # XXX-XXX-XXXX
        r'\b\(\d{3}\)\s?\d{3}-\d{4}\b', # (XXX) XXX-XXXX
        r'\b\d{3}\.\d{3}\.\d{4}\b',     # XXX.XXX.XXXX
    ]
    
    phone_numbers = []
    for pattern in patterns:
        phone_numbers.extend(re.findall(pattern, text))
    
    return phone_numbers


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """Truncate text to max length."""
    if len(text) <= max_length:
        return text
    
    return text[:max_length - len(suffix)] + suffix

