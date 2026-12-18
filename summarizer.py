import requests
import json
import os
from dotenv import load_dotenv
from webscrapper import scrape_site

load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")

if not api_key:
  raise ValueError("OPENROUTER_API_KEY is missing")

def summarizefun(weburl):
    response = requests.post(
    url="https://openrouter.ai/api/v1/responses",
    headers={
      "Authorization": f"Bearer {api_key}",
      # "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
      # "X-OpenRouter-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai.
    },
    json={
      "model": "mistralai/mistral-nemo",
      "input": f"Summarize this Website I am giving scrapped content from request library. This is the website {scrape_site(weburl)}"
    }
  )
    response.raise_for_status()
    data = response.json()
    return data["output"][0]["content"][0]["text"]

