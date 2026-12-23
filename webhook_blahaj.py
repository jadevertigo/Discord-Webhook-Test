import os
import requests
from dotenv import load_dotenv

load_dotenv()

webhook_url = os.getenv("DISCORD_WEBHOOK_URL")
host = "api" + ".nekosapi.com"
base = "https://" + host
endpoint = "/v4/images/random"

rating_map = {
    "safe": "safe",
    "ech": "suggestive,borderline",
    "ecchi": "suggestive,borderline",
    "suggestive": "suggestive",
    "borderline": "borderline",
    "explicit": "explicit",
    "all": "safe,suggestive,borderline,explicit",
}

if webhook_url is None:
    print("Error: DISCORD_WEBHOOK_URL was not found in .env")
else:
    choice = input("Choose rating (safe / ech / explicit / all) [default: safe]: ").strip().lower()
    selected_rating = rating_map.get(choice, "safe")

    params = {"rating": selected_rating, "limit": 1}

    api_response = requests.get(
        base + endpoint,
        params=params,
        headers={"User-Agent": "DiscordWebhookScript/1.0"},
        timeout=10,
    )
    content_type = api_response.headers.get("Content-Type", "")

    if api_response.status_code == 200 and "application/json" in content_type and api_response.text.strip():
        data = api_response.json()
        image_url = data[0].get("url") if isinstance(data, list) and len(data) > 0 else None

        if image_url:
            payload = {"content": image_url}
            webhook_response = requests.post(webhook_url, json=payload, timeout=10)

            if webhook_response.status_code == 204:
                print(f"Sent ({selected_rating}): {image_url}")
            else:
                print(f"Webhook failed ({webhook_response.status_code}): {webhook_response.text}")
        else:
            print("JSON response did not contain a valid image URL.")
    else:
        print(f"API error ({api_response.status_code}): {api_response.text[:200]}")
