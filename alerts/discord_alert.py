import requests

WEBHOOK_URL = "https://discord.com/api/webhooks/1461844666248073249/gNA2vK1o4hILkCX-i9GYXS98vlm51kXHAeLAdXt8_2ghaB51QmcEinpI82NflHe6YXO7"

def send_discord_alert(message):
    data = {"content": message}
    response = requests.post(WEBHOOK_URL, json=data)
    if response.status_code != 204:
        print(f"Failed to send alert: {response.status_code}, {response.text}")
