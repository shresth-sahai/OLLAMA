import json, time
from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:11434/v1", api_key="ollama")
MODEL = "llama3:8b-instruct-q4_0"

SYSTEM = "You are a terse, expert assistant. Use bullet points. Prefer concrete steps."
USER = "Set up a tiny RAG pipeline outline with Python libraries."

resp = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role":"system","content":SYSTEM},
        {"role":"user","content":USER}
    ],
    temperature=0.3
)

print(resp.choices[0].message.content)
