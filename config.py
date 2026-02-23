import os
from dotenv import load_dotenv

load_dotenv()


def _require(key: str) -> str:
    val = os.getenv(key)
    if not val:
        raise RuntimeError(f"Missing required environment variable: {key}")
    return val


# LLM
LLM_BASE_URL: str = _require("LLM_BASE_URL")
LLM_API_KEY: str = _require("LLM_API_KEY")
LLM_MODEL: str = os.getenv("LLM_MODEL", "gpt-4o-mini")

# Cloudflare R2
R2_ACCOUNT_ID: str = _require("R2_ACCOUNT_ID")
R2_ACCESS_KEY_ID: str = _require("R2_ACCESS_KEY_ID")
R2_SECRET_ACCESS_KEY: str = _require("R2_SECRET_ACCESS_KEY")
R2_BUCKET: str = _require("R2_BUCKET")
R2_CUSTOM_DOMAIN: str = _require("R2_CUSTOM_DOMAIN")  # e.g. https://tredings.yourdomain.com

# Bark
BARK_KEY: str = _require("BARK_KEY")

# Trending
TRENDING_SINCE: str = os.getenv("TRENDING_SINCE", "daily")
TRENDING_COUNT: int = int(os.getenv("TRENDING_COUNT", "15"))
