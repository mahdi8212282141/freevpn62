import os
import re
import urllib.request
import urllib.parse

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@freevpn62"

def get_configs():
    configs = set()

    with open("sources.txt", "r") as f:
        sources = [x.strip() for x in f if x.strip()]

    for source in sources:
        try:
            req = urllib.request.Request(
                source,
                headers={"User-Agent": "Mozilla/5.0"}
            )
            with urllib.request.urlopen(req, timeout=20) as response:
                data = response.read().decode("utf-8", errors="ignore")

            found = re.findall(r'vless://[^\s"<>]+', data)

            for config in found:
                config = config.rstrip(".,;)")
                if config not in configs:
                    configs.add(config)

        except Exception as error:
            print("Source error:", source, error)

    return list(configs)[:10]


def send_message(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    data = urllib.parse.urlencode({
        "chat_id": CHANNEL,
        "text": message,
        "disable_web_page_preview": "true"
    }).encode()

    req = urllib.request.Request(url, data=data)

    with urllib.request.urlopen(req, timeout=30) as response:
        print(response.read().decode())


configs = get_configs()

if not configs:
    send_message("⚠️ امروز کانفیگ سالمی از منابع دریافت نشد.")
else:
    message = "🚀 کانفیگ‌های رایگان VLESS\n\n"

    for i, config in enumerate(configs, 1):
        message += f"🔹 کانفیگ {i}\n{config}\n\n"

    message += "\n📡 کانال: @freevpn62"

    send_message(message)
