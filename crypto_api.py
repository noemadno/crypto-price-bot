import requests


URL = "https://nerkhara.com/api/v1/latest.json"


def get_crypto_prices(coins):
    if not coins:
        return {}

    try:
        response = requests.get(URL, timeout=(5, 15))
        response.raise_for_status()

        data = response.json()
        coin_ids = set(coins)

        coin_data = {
            item["id"]: item
            for item in data["items"]
            if item["id"] in coin_ids
        }

        return coin_data
    
    except requests.exceptions.RequestException as error:
        print(f"API Error: {error}")
        return None