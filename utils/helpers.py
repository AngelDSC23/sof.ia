def simple_normalize(text: str) -> str:
    if text is None:
        return ""
    return text.strip().lower()
