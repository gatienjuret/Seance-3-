import urllib.request, json

url = "https://api.whatdoestrumpthink.com/api/v1/quotes/random"

# On appelle l'URL et on affiche directement le message
with urllib.request.urlopen(url) as response:
    print(json.load(response)['message'])