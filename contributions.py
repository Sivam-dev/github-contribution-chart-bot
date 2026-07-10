import os
import requests
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

URL = "https://api.github.com/graphql"

headers = {
    "Authorization": f"Bearer {GITHUB_TOKEN}"
}


def get_contributions(username):

    query = """
    query($username: String!) {

      user(login: $username) {

        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                contributionCount
                date
              }
            }
          }
        }
      }
    }
    """

    variables = {
        "username": username
    }

    response = requests.post(
        url=URL,
        headers=headers,
        json={
            "query": query,
            "variables": variables
        }
    )

    data = response.json()

    # Handle invalid usernames
    if data.get("data", {}).get("user") is None:
        return None

    weeks = (
        data["data"]
            ["user"]
            ["contributionsCollection"]
            ["contributionCalendar"]
            ["weeks"]
    )

    return weeks