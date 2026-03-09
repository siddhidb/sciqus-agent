import requests

key = "b98fbc11589f83fef145fe46566e6cf63d06cf7135f60e99337fe0e6bed01748"

url = "https://serpapi.com/search.json"

params = {
    "engine": "google",
    "q": "sciqus jobs",
    "api_key": key
}

response = requests.get(url, params=params)

print(response.json())