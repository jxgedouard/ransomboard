import requests

def fetch_posts():
    file = requests.get("https://raw.githubusercontent.com/joshhighet/ransomwatch/main/posts.json")
    file_parsed = file.json()
    return file_parsed

def fetch_groups():
    file = requests.get("https://raw.githubusercontent.com/joshhighet/ransomwatch/main/groups.json")
    file_parsed = file.json()
    return file_parsed