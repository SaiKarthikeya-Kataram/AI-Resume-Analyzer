
import os
from pathlib import Path
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env", interpolate=False)


def get_api_key():
    api_key = os.getenv("OPENAI_API_KEY", "").strip()

    if not api_key:
        raise ValueError("OpenAI API key is not configured.")

    if api_key == "your-openai-api-key-here":
        raise ValueError("Replace the placeholder API key.")

    return api_key


def create_auth_headers(api_key):
    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }


# Test 1: Check environment configuration
print("TEST 1: ENVIRONMENT CONFIGURATION")

try:
    api_key = get_api_key()
    print("API key loaded successfully.")

except ValueError as error:
    print(error)


# Test 2: Simulate API authentication
print("\nTEST 2: AUTHENTICATION HEADERS")

dummy_key = "demo-test-key"
headers = create_auth_headers(dummy_key)

assert headers["Authorization"] == "Bearer demo-test-key"
assert headers["Content-Type"] == "application/json"

print("Authorization header created successfully.")
print("Content-Type:", headers["Content-Type"])


# Test 3: Verify environment file
print("\nTEST 3: ENVIRONMENT FILE")

assert (BASE_DIR / ".env").is_file()

print(".env file exists.")
print("Secret credentials are not displayed.")

print("\nAll local authentication checks completed.")
