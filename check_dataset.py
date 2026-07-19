with open("dataset/password_strength.xlsx/data.csv", "r", encoding="latin1") as f:
    for i in range(10):
        print(repr(f.readline()))