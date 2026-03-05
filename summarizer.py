import requests
from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def summarize_news(category, headlines, prompt):
    url = "https://api.groq.com/v1/summarize"
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}"}
    data = {
        "model": "llama-3.3-70b",
        "prompt": f"{prompt}\n\n{headlines}",
        "max_tokens": 300
    }
    response = requests.post(url, json=data, headers=headers)
    if response.status_code == 200:
        return response.json().get("summary", "")
    return ""

def summarize_all(news, prompt):
    summaries = {}
    for category, headlines in news.items():
        summaries[category] = summarize_news(category, "\n".join(headlines), prompt)
    return summaries