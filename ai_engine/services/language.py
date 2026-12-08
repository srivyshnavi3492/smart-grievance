def detect_language(text):
    telugu_count = 0
    english_count = 0

    for char in text:
        if '\u0c00' <= char <= '\u0c7f':
            telugu_count += 1
        elif char.isascii() and char.isalpha():
            english_count += 1

    if telugu_count > 0 and english_count > 0:
        return "Mixed"
    elif telugu_count > 0:
        return "Telugu"
    elif english_count > 0:
        return "English"
    else:
        return "Unknown"