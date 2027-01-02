
import os
import time
from pathlib import Path
from dotenv import load_dotenv
from ollama import Client


# 1. Load environment configuration
BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env", interpolate=False)

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://127.0.0.1:11434"
)

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3:4b")

OLLAMA_TIMEOUT = int(os.getenv("OLLAMA_TIMEOUT", "180"))

OLLAMA_CONTEXT_LENGTH = int(
    os.getenv("OLLAMA_CONTEXT_LENGTH", "4096")
)


# 2. Initialize the Ollama client
client = Client(
    host=OLLAMA_BASE_URL,
    timeout=OLLAMA_TIMEOUT
)


# 3. Prepare sample resume information
resume_text = """
Name: Sample Candidate
Education: B.Tech Computer Science
Skills: Python, Flask, SQL, Git
Project: AI-Powered Resume Analyzer
"""

target_role = "AI Engineer"


# 4. Prepare messages
messages = [
    {
        "role": "system",
        "content": (
            "You are a career guidance assistant. "
            "Analyze resumes accurately. "
            "Do not invent candidate qualifications. "
            "Keep your response concise."
        )
    },
    {
        "role": "user",
        "content": f"""
        Target Role: {target_role}

        Resume:
        {resume_text}

        Provide:
        1. Identified technical skills
        2. Three recommended skills to learn
        3. One career recommendation
        """
    }
]


# 5. Send the LLM API request
print("Sending request to:", OLLAMA_MODEL)
print("Generating resume analysis...\n")

start_time = time.perf_counter()

response = client.chat(
    model=OLLAMA_MODEL,
    messages=messages,
    stream=False,
    think=False,
    options={
        "temperature": 0.2,
        "num_ctx": OLLAMA_CONTEXT_LENGTH,
        "num_predict": 300
    }
)

end_time = time.perf_counter()


# 6. Extract the AI response
analysis = response.message.content

print("=" * 50)
print("AI RESUME ANALYSIS")
print("=" * 50)

print(analysis)


# 7. Display request statistics
print("\n" + "=" * 50)
print("REQUEST STATISTICS")
print("=" * 50)

print("Model:", response.model)
print("Completed:", response.done)
print("Input tokens:", response.prompt_eval_count)
print("Output tokens:", response.eval_count)
print("Completion reason:", response.done_reason)
print(f"Response time: {end_time - start_time:.2f} seconds")
print("API cost: Rs. 0")


# 8. Verify the response
assert response.done is True
assert analysis and analysis.strip()

print("\nLocal LLM API request completed successfully.")
