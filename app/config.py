from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    bot_token: str
    staff_chat_id: int | None = None
    bot_username: str | None = None


def get_settings() -> Settings:
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token or token == "PASTE_TOKEN_FROM_BOTFATHER":
        raise RuntimeError("Заполни BOT_TOKEN в файле .env")

    raw_staff_chat_id = os.getenv("STAFF_CHAT_ID", "").strip()
    staff_chat_id = int(raw_staff_chat_id) if raw_staff_chat_id else None

    bot_username = os.getenv("BOT_USERNAME", "").strip() or None

    return Settings(
        bot_token=token,
        staff_chat_id=staff_chat_id,
        bot_username=bot_username,
    )
