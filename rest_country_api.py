import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("REST_COUNTRIES_KEY")

url = "https://api.restcountries.com/countries/v5/names.common/Canada"

headers = {
    "Authorization": f"Bearer {api_key}"
}

response = requests.get(url, headers=headers)
if response.status_code == 200:
    data = response.json()
    country = data["data"]["objects"][0]

    name = country["names"]["common"]
    capital = country["capitals"][0]["name"]
    population = country["population"]
    currency = country["currencies"][0]["code"]
    currency_name = country["currencies"][0]["name"]

    print(f"Country: {name}")
    print(f"Capital: {capital}")
    print(f"Population: {population:,}")
    print(f"Currency: {currency}")
elif response.status_code == 404:
    print(f"Country not found. Check the spelling.")
else:
    print(f"Unexpected error: {response.status_code}")
    print(response.text)