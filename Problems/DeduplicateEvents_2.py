from datetime import datetime

events1 = [
    {"user_id": 101, "ts": "2026-12-20T09:00:00", "plan": "free"},
    {"user_id": 102, "ts": "2026-12-20T09:05:00", "plan": "trial"},
    {"user_id": 101, "ts": "2026-12-20T10:15:00", "plan": "pro"},
    {"user_id": 103, "ts": "2026-12-20T08:30:00", "plan": "free"},
    {"user_id": 102, "ts": "2026-12-20T09:05:00", "plan": "paid"},
]

def _parse_ts(ts: str | datetime) -> datetime:
    if isinstance(ts, datetime):
        return ts
    return datetime.fromisoformat(ts)

def deduple_latest_events(events: list[dict]) -> list[dict]:
    latest_by_user:dict[int, tuple[datetime,dict]] = {}
    for event in events:
        user_id = event["user_id"]
        ts_val = _parse_ts(event["ts"])
        existing = latest_by_user.get(user_id)
        if existing is None or ts_val >= existing[0]:
            latest_by_user[user_id] = (ts_val, event)
        # print(existing)
    return [record for _, record in latest_by_user.values()]
print(deduple_latest_events(events1))