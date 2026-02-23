from urllib.parse import quote

import requests

from config import BARK_KEY


def notify(title: str, url: str) -> None:
    """Send a Bark push notification with a clickable link."""
    bark_url = f"https://api.day.app/{BARK_KEY}/{quote(title)}?url={quote(url)}"

    resp = requests.get(bark_url, timeout=15)
    resp.raise_for_status()
    data = resp.json()

    if data.get("code") != 200:
        raise RuntimeError(f"Bark API error: {data.get('message', 'unknown')}")
