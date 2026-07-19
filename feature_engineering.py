import math
import pandas as pd

def entropy(password):
    pool = 0

    if any(c.islower() for c in password):
        pool += 26

    if any(c.isupper() for c in password):
        pool += 26

    if any(c.isdigit() for c in password):
        pool += 10

    if any(not c.isalnum() for c in password):
        pool += 32

    if pool == 0:
        return 0

    return len(password) * math.log2(pool)


def extract_features(password):

    return {
        "length": len(password),
        "uppercase": sum(c.isupper() for c in password),
        "lowercase": sum(c.islower() for c in password),
        "digits": sum(c.isdigit() for c in password),
        "special": sum(not c.isalnum() for c in password),
        "entropy": entropy(password)
    }


def dataframe(passwords):

    rows = []

    for p in passwords:
        rows.append(extract_features(p))

    return pd.DataFrame(rows)