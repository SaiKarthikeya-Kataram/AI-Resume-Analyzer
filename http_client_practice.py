
import requests
import json

BASE_URL = "http://127.0.0.1:5001"


# Test 1: GET request
response = requests.get(
    f"{BASE_URL}/api/health",
    timeout=10
)

print("TEST 1: GET REQUEST")
print("Status Code:", response.status_code)
print("Response:", response.json())


# Test 2: Successful POST request
request_data = {
    "resume_text": "Skills: Python, Flask, SQL",
    "target_role": "AI Engineer"
}

response = requests.post(
    f"{BASE_URL}/api/analyze",
    json=request_data,
    timeout=10
)

print("\nTEST 2: POST REQUEST")
print("Status Code:", response.status_code)
print("Content-Type:", response.headers.get("Content-Type"))
print(json.dumps(response.json(), indent=4))


# Test 3: Invalid POST request
invalid_data = {
    "resume_text": "Skills: Python"
}

response = requests.post(
    f"{BASE_URL}/api/analyze",
    json=invalid_data,
    timeout=10
)

print("\nTEST 3: INVALID REQUEST")
print("Status Code:", response.status_code)
print("Response:", response.json())


# Test 4: Invalid endpoint
response = requests.get(
    f"{BASE_URL}/api/unknown",
    timeout=10
)

print("\nTEST 4: INVALID ENDPOINT")
print("Status Code:", response.status_code)
