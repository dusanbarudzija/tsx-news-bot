import time
import logging
from sources.press import check_press
from alerts.discord_alert import send_discord_alert  # your webhook function


logging.basicConfig(
    filename="logs/bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

console = logging.StreamHandler()
console.setLevel(logging.INFO)
formatter = logging.Formatter("%(asctime)s - %(message)s")
console.setFormatter(formatter)
logging.getLogger().addHandler(console)

def run():
    while True:
        try:
            logging.info("Bot running... checking feeds.")
            alerts = check_press()
            if alerts:
                for alert in alerts:
                    logging.info(f"🚨 PRE-MARKET ALERT: {alert}")
                    send_discord_alert(f"🚨 PRE-MARKET ALERT: {alert}")
            else:
                logging.info("No new matching headlines this cycle.")
        except Exception as e:
            logging.error(f"Error: {e}")
        time.sleep(10)  # check every 10 minutes

if __name__ == "__main__":
    run()
