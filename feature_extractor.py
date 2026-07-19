import string

SPECIAL = string.punctuation

def extract_features(password):
    length = len(password)
    upper = sum(c.isupper() for c in password)
    lower = sum(c.islower() for c in password)
    digits = sum(c.isdigit() for c in password)
    special = sum(c in SPECIAL for c in password)
    unique = len(set(password))

    return [
        length,
        upper,
        lower,
        digits,
        special,
        unique
    ]