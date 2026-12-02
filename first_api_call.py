# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 19:38:22 2026

@author: Nagham
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

# ---------- Settings (change these when you switch provider) ----------
MODEL = "gemini-3.1-flash-lite"
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
INPUT_PRICE = 0.25    # USD per 1M input tokens
OUTPUT_PRICE = 1.50   # USD per 1M output tokens

# ---------- Load the API key ----------
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise SystemExit("GEMINI_API_KEY is missing. Check your .env file and the key name.")

print("API key loaded successfully")

# ---------- Create the client ----------
client = OpenAI(api_key=api_key, base_url=BASE_URL)

# ---------- Your prompts (write your own about your own subject) ----------
SYSTEM_PROMPT = "You are a friendly teaching assistant who explains machine learning concepts simply."
USER_PROMPT = "Explain overfitting in 3 short sentences, with one everyday example."

# ---------- Send the request ----------
response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": USER_PROMPT},
    ],
)

# ---------- Print the answer ----------
answer = response.choices[0].message.content
print("Model:", MODEL)
print("Answer:", answer)

# ---------- Read token counts ----------
usage = response.usage

if usage is None:
    raise SystemExit("This model did not return token counts. Try another model.")

input_tokens = usage.prompt_tokens
output_tokens = usage.completion_tokens
total_tokens = usage.total_tokens

# ---------- Estimate the cost ----------
cost = (input_tokens * INPUT_PRICE + output_tokens * OUTPUT_PRICE) / 1_000_000

print()
print("Input tokens: ", input_tokens)
print("Output tokens:", output_tokens)
print("Total tokens: ", total_tokens)
print(f"Estimated cost: ${cost:.6f}  (about ${cost * 1000:.2f} per 1,000 calls)")