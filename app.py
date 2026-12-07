import requests

url = "https://v2.jokeapi.dev/joke/Programming?safe-mode"
response = requests.get(url, timeout=10)
response.raise_for_status()
data = response.json()

if data["type"] == "single":
    print(data["joke"])
else:
    print(data["setup"])
    print(data["delivery"])
