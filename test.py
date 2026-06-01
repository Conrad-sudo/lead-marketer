import os
import requests
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv(), override=True)

url = "https://email-scraper.p.rapidapi.com/email-extractor"

querystring = {"url": "https://www.facebook.com/profile.php?id=100007748597648"}

headers = {
    "X-RapidAPI-Key": os.environ.get("RAPIDAI_API_KEY"),
    "X-RapidAPI-Host": "email-scraper.p.rapidapi.com",
}

response = requests.get(url, headers=headers, params=querystring)

print(response.json())