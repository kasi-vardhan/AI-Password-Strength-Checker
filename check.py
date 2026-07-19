with open("dataset/password_strength.xlsx/data.csv", "r", encoding="utf-8", errors="replace") as f:
    for i, line in enumerate(f, start=1):
        if 2805 <= i <= 2815:
            print(i, repr(line))