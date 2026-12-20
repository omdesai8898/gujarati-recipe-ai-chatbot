import re

def detect_language(text: str) -> str:
    """
    Detects language of input text:
    - 'gu' for Gujarati script (\u0A80-\u0AFF)
    - 'hi' for Hindi / Devanagari script (\u0900-\u097F)
    - 'en' for English or Romanized script
    """
    if not text or not text.strip():
        return "en"

    # Count Gujarati characters
    gujarati_chars = len(re.findall(r'[\u0A80-\u0AFF]', text))
    # Count Devanagari characters
    hindi_chars = len(re.findall(r'[\u0900-\u097F]', text))

    total_indic = gujarati_chars + hindi_chars
    if total_indic > 0:
        if gujarati_chars >= hindi_chars:
            return "gu"
        else:
            return "hi"

    return "en"
