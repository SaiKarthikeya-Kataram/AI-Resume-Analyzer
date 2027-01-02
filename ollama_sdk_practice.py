
import os
from pathlib import Path
from dotenv import load_dotenv
from ollama import Client


BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env", interpolate=False)


# 1. Load AI configuration
AI_PROVIDER = os.getenv("AI_PROVIDER", "ollama")

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://127.0.0.1:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "qwen3:4b"
)

OLLAMA_TIMEOUT = int(
    os.getenv("OLLAMA_TIMEOUT", "180")
)

OLLAMA_CONTEXT_LENGTH = int(
    os.getenv("OLLAMA_CONTEXT_LENGTH", "4096")
)


# 2. Display non-secret configuration
print("TEST 1: AI CONFIGURATION")

print("Provider:", AI_PROVIDER)
print("Server:", OLLAMA_BASE_URL)
print("Model:", OLLAMA_MODEL)
print("Timeout:", OLLAMA_TIMEOUT)
print("Context Length:", OLLAMA_CONTEXT_LENGTH)

assert AI_PROVIDER == "ollama"
assert OLLAMA_BASE_URL == "http://127.0.0.1:11434"
assert OLLAMA_TIMEOUT > 0
assert OLLAMA_CONTEXT_LENGTH > 0


# 3. Initialize Ollama client
print("\nTEST 2: CLIENT INITIALIZATION")

client = Client(
    host=OLLAMA_BASE_URL,
    timeout=OLLAMA_TIMEOUT
)

print("Ollama client initialized successfully.")


# 4. Retrieve installed models
print("\nTEST 3: INSTALLED MODELS")

response = client.list()

installed_models = [
    model.model for model in response.models
]

for model_name in installed_models:
    print("-", model_name)


# 5. Verify required model
print("\nTEST 4: MODEL VERIFICATION")

assert OLLAMA_MODEL in installed_models, (
    "Required AI model is not installed."
)

print(OLLAMA_MODEL, "is available.")


# 6. Retrieve model information
print("\nTEST 5: MODEL INFORMATION")

model_info = client.show(OLLAMA_MODEL)

print("Model Family:", model_info.details.family)
print("Parameters:", model_info.details.parameter_size)
print("Quantization:", model_info.details.quantization_level)


# 7. Check running models
print("\nTEST 6: RUNNING MODELS")

running_models = client.ps()

if running_models.models:
    for model in running_models.models:
        print("-", model.model)
else:
    print("No models currently loaded into memory.")


print("\nAll 6 SDK setup checks passed successfully.")
