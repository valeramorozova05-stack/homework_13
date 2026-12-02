def normalize_tag(text):
    cleaned = text.strip().lower()
    if not cleaned:
        raise ValueError("Tag cannot be empty")
    return cleaned
