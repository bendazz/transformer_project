"""One-time sanity check: confirms the Gemini key in .env works.

Run from the project root:
    python3 check_key.py

Prints a clear success or failure message. Does NOT print the key.
"""

import os
import sys
from dotenv import load_dotenv
from google import genai

load_dotenv()

key = os.environ.get("GEMINI_API_KEY")
if not key:
    print("FAIL: GEMINI_API_KEY is not set. Is .env in the project root?")
    sys.exit(1)

print(f"Found GEMINI_API_KEY (length {len(key)}). Calling Gemini...")

client = genai.Client(api_key=key)
response = client.models.generate_content(
    model="gemini-flash-lite-latest",
    contents="Reply with exactly one word: pong",
)

print(f"Model replied: {response.text!r}")
print("OK — your key works.")
