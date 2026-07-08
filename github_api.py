import requests
import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

print("================================")
print("GitHub Token:", GITHUB_TOKEN)
print("================================")

headers = {
    "Authorization" : f"Bearer {GITHUB_TOKEN}"
}

def get_user(username):
    url = f"https://api.github.com/users/{username}"
    
    response = requests.get(url=url , headers = headers)
    data = response.json()
    return data