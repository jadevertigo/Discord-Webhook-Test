import os
import requests
from dotenv import load_dotenv

load_dotenv()  # Reads the .env file in the current directory

webhook_url = os.getenv("DISCORD_WEBHOOK_URL")
sign = "wufff"
prefix = "-# "

if webhook_url is None:
    print("Error: DISCORD_WEBHOOK_URL was not found in .env")
else:
    typing = 1
    while typing == 1:

        message = input("Enter message to send: ")

        if message.strip() == "":
            typing = 0
        else:
            payload = {"content": prefix+ message + sign}
            response = requests.post(webhook_url, json=payload, timeout=10)

            if response.status_code == 204:
                print("Message sent!")
            else:
                print(f"Failed ({response.status_code}): {response.text}")
