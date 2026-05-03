# Final Week Project Plan — Undergrad Deep Learning Course

## Context

This is the last week of an undergrad deep learning course. So far the students have learned:
- Feedforward neural networks (FFNs)
- Convolutional neural networks (CNNs)
- The basics of transformers: vocabularies, character embeddings, position embeddings, and how the final input embedding is the sum of those two

We considered going deeper into transformer internals (attention, building a tiny GPT) but decided that's too much for one week. Instead, the final week is a project where students **build FastAPI apps that use a hosted transformer model** — i.e., what an AI engineer actually does day-to-day.

## Model and API

- **Provider:** Google Gemini (free tier — no payment setup required)
- **Model:** `gemini-flash-lite-latest`
- **Get / rotate / manage API keys at:** https://aistudio.google.com/apikey
- **Python SDK:** `google-genai` (the new SDK, `from google import genai`)
- **Why Gemini and not Claude/OpenAI:** the students should not have to set up paid accounts this late in the semester. The free tier is generous enough for a week of classroom experimentation.
- **Why not RAG:** the students' database course (some of them are in both) is doing a RAG project this same week, so this course will deliberately focus on **non-RAG** uses of an LLM.

## Teaching style (important — match the existing course style)

The instructor's pattern, established earlier in the course, is:
- **Monolithic `main.py`** — one FastAPI file holding the model setup, endpoints, and any logic
- **`static/` folder** with `index.html`, `script.js`, `style.css` — vanilla JS, no build step, no framework
- Every concept is introduced by **building a small FastAPI app that uses it**

When generating new code for this project, match that style exactly — don't introduce React, build tools, separate model files, etc.

## Environment setup

Each student needs:
1. A Google account → grab a free key at https://aistudio.google.com/apikey
2. `pip install fastapi uvicorn google-genai python-dotenv`
3. A `.env` file (gitignored) in the project containing `GEMINI_API_KEY=their-key`
4. `main.py` reads it via `load_dotenv()` from `python-dotenv`

A `.gitignore` excluding `.env` should be in place. A `.env.example` with `GEMINI_API_KEY=paste-your-key-here` makes a good template for students to copy.

**IDE caveat to flag to instructor:** if the student edits `.env` in the Claude Code IDE pane, the file's contents are sent to Claude via a system reminder. Edit `.env` outside the IDE session (or close the file in the IDE before pasting) when handling real keys.

## Five-day plan

Each day is one mini-app. Each app should be a single FastAPI `main.py` + a `static/` folder following the style above. The pedagogical thread is **prompt engineering as the new skill** — same model, different system prompts and structures, very different behaviors.

### Day 1 — Sentiment Classifier
- Endpoints: `GET /categories`, `GET /classify?text=...`
- System prompt instructs Gemini to respond with one word: `positive`, `negative`, or `neutral`
- UI: textarea + Classify button + three colored result cards (the matching one lights up green/red/blue)
- **New concept:** the system prompt. Students rewrite it (add a "sarcastic" category, ask for a 1–10 score, etc.) and watch the model behavior change with no retraining.
- **Defensive pattern:** the model sometimes adds punctuation or extra words, so the endpoint should fall back to substring-matching one of the known categories.

### Day 2 — Structured JSON Extraction
- Take free-form text (a recipe, a resume, an email) and extract a JSON object with named fields
- System prompt asks for **JSON only**, with a defined schema
- UI: textarea on the left, rendered JSON tree on the right
- **New concept:** structured output. Show how prompt design (give the schema, give an example) and `response_mime_type="application/json"` make outputs parseable.

### Day 3 — Multi-turn Chatbot
- Persist a conversation history; each turn appends to it and sends the whole history to Gemini
- System prompt sets a personality (Shakespeare, a pirate, a chemistry tutor — students pick)
- UI: chat-style scrolling message list + input box
- **New concept:** conversation state. The model is stateless; the *application* keeps history. Show what happens when you forget to send history (the bot loses memory).

### Day 4 — Tool / Function Calling
- Define a Python function (e.g., `get_weather(city)`, `calculate(expression)`, `lookup_word(word)`)
- Register it as a tool with Gemini
- The model decides when to call it, the app executes the call and feeds the result back
- UI: chat interface that visibly shows tool calls happening (e.g., "🔧 calling get_weather('Boston')...")
- **New concept:** the model as a *router* — it decides, the application acts. This is the modern AI engineer's bread and butter.

### Day 5 — Student Choice / Showcase
- Students pick: extend one of the previous apps, or combine two (e.g., a chatbot that classifies sentiment of each user message; a JSON extractor with a chat refinement loop)
- Half the day to build, half to demo to the class
- Goal: leave them excited to learn more next semester

## What the next-Claude should do first

When the instructor opens a fresh repo and asks for help:
1. Read this note end-to-end before suggesting anything
2. Ask which day the instructor wants to start with (likely Day 1)
3. Match the teaching style described above (monolithic FastAPI, vanilla JS, dark theme with the listed hex colors)
4. Walk through env setup with the student-facing perspective in mind — these are undergrads, not pros
