import requests
import json
import time

time.sleep(1)

test_cases = [
    "123456",
    "MyP@ssw0rd",
    "SuperSecure#2024!Password",
    "Admin123"
]

print("\n" + "="*90)
print("COMPREHENSIVE API TEST - ALL FEATURES")
print("="*90)

for pwd in test_cases:
    try:
        r = requests.post('http://127.0.0.1:8000/predict', json={'password': pwd})
        data = r.json()
        print(f"\nPassword: '{pwd}'")
        print(f"Strength: {data['strength']} | Score: {data['score']}/100")
        print(f"Length: {data['length']} | Entropy: {data['entropy']}")
        print(f"Crack Time: {data['crack_time']}")
        print(f"Composition: U={data['uppercase']} L={data['lowercase']} D={data['digits']} S={data['special_chars']}")
        if data['suggestions'][0] != "Your password is strong!":
            print(f"Suggestions:")
            for s in data['suggestions']:
                print(f"  - {s}")
    except Exception as e:
        print(f"Error: {e}")

print(f"\n" + "="*90)
print("Frontend running at: http://localhost:5173")
print("API available at: http://127.0.0.1:8000")
print("Swagger UI: http://127.0.0.1:8000/docs")
print("="*90 + "\n")
