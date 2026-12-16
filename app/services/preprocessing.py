def preprocess_text(text: str) -> str:
    """
    Clean and normalize the input product description.
    """

    text = text.strip()

    # Normalize Arabic characters
    text = text.replace("ي", "ی")
    text = text.replace("ك", "ک")

    # Remove extra spaces
    text = " ".join(text.split())

    return text