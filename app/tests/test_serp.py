import os

import requests

from dotenv import load_dotenv
load_dotenv(override=True)
key = os.getenv("SERP_API_KEY")

print("KEY =", key)

url = "https://serpapi.com/search.json"
params = {
    "q": "Infosys news",
    "api_key": key,
    "tbm": "nws"
}

print(requests.get(url, params=params).json())