"""Day 1 — Sentiment Classifier.

A FastAPI app that asks Gemini to label text as positive, negative, or neutral.

Run from the project root:
    uvicorn main:app --reload

Then open http://localhost:8000 in a browser.
"""

import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-flash-lite-latest"


# ─── The two things students should experiment with ────────────────────────
CATEGORIES = ["positive", "negative", "neutral"]

SYSTEM_PROMPT = """You are a sentiment classifier.
Read the user's text and reply with EXACTLY one word from this list:
positive, negative, neutral.
No punctuation, no explanation, just the single word."""
# ───────────────────────────────────────────────────────────────────────────


app = FastAPI()


@app.get("/categories")
def get_categories():
    return {"categories": CATEGORIES}


@app.get("/classify")
def classify(text: str):
    response = client.models.generate_content(
        model=MODEL,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
        contents=text,
    )
    raw = (response.text or "").strip().lower()

    # The model is mostly well-behaved, but it sometimes adds punctuation
    # ("positive.") or extra words ("This is positive."). Try an exact match
    # first, then fall back to substring search.
    category = None
    if raw in CATEGORIES:
        category = raw
    else:
        for cat in CATEGORIES:
            if cat in raw:
                category = cat
                break

    return {"category": category, "raw": response.text}


app.mount("/", StaticFiles(directory="static", html=True), name="static")
