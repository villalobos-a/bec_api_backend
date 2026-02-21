import re
from pdfminer.high_level import extract_text

RFC_REGEX = re.compile(r"\b([A-Z&Ñ]{3,4}\d{6}[A-Z0-9]{3})\b", re.IGNORECASE)

def extract_rfc_from_pdf(file_path: str) -> str:
    text = extract_text(file_path) or ""
    match = RFC_REGEX.search(text)

    if not match:
        raise ValueError("RFC_NOT_FOUND")

    return match.group(1).upper()