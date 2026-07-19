import requests
import json
import time

time.sleep(1)

test_passwords = [
    "123456",
    "password",
    "MyPass@2024!",
    "a1B2c3D4@#$%"
]

print("\n" + "="*80)
print("PASSWORD STRENGTH CHECKER API - TEST RESULTS")
print("="*80)

for pwd in test_passwords:
    try:
        r = requests.post('http://127.0.0.1:8000/predict', json={'password': pwd})
        result = r.json()
        print(f"\n" + "-"*80)
        print(f"Password: {result['password']}")
        print(f"Strength: {result['strength']}")
        print(f"Score: {result['score']}/100")
        print(f"Length: {result['length']} | Uppercase: {result['uppercase']} | Lowercase: {result['lowercase']} | Digits: {result['digits']} | Special: {result['special_chars']}")
        print(f"Unique Chars: {result['unique_chars']} | Entropy: {result['entropy']}")
        print(f"Suggestions:")
        for i, sugg in enumerate(result['suggestions'], 1):
            print(f"  {i}. {sugg}")
    except Exception as e:
        print(f"Error: {e}")

print(f"\n" + "="*80)
print("Swagger UI available at: http://127.0.0.1:8000/docs")
print("OpenAPI JSON: http://127.0.0.1:8000/openapi.json")
print("="*80 + "\n")
