import requests
import random
import webbrowser

API_KEY = "XXb6QtCtAeaVGsLZMAvkHLMpEDM9mtyU5O8SYtRpswU"

if not API_KEY:
    print("Key Invalid!")
    exit()

def search_image(query):
    url = "https://api.unsplash.com/search/photos"
    params = {
        "query": query,
        "client_id": API_KEY,
        "per_page": 30
    }

    r = requests.get(url, params=params)

    if r.status_code != 200:
        print("Error in Connection!", r.status_code)
        return

    results = r.json().get("results", [])
    if not results:
        print("No Pictures Found")
        return

    img = random.choice(results)
    img_url = img["urls"]["regular"]

    print("Random Picture:")
    print(img_url)
    webbrowser.open(img_url)

while True:
    q = input("🔍 Search (exit): ")
    if q.lower() == "exit":
        break
    search_image(q)