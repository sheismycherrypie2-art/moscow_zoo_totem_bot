from collections import defaultdict
from typing import Any

# in-memory хранилище
_user_state: dict[int, dict[str, Any]] = defaultdict(dict)


def get_state(user_id: int) -> dict[str, Any]:
    return _user_state[user_id]


def reset_state(user_id: int) -> None:
    _user_state[user_id] = {}
