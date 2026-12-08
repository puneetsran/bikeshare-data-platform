"""Save today's copy of the bike station list."""
import json
import urllib.request
from datetime import date
from pathlib import Path

FEED_URL = "https://gbfs.citibikenyc.com/gbfs/en/station_information.json"
DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "stations"


def fetch_stations() -> dict:
    with urllib.request.urlopen(FEED_URL, timeout=30) as response:
        return json.load(response)


def check(feed: dict) -> int:
    stations = feed["data"]["stations"]
    if len(stations) == 0:
        raise ValueError("Feed has no stations, so nothing was saved.")
    return len(stations)


def save(feed: dict) -> Path:
    folder = DATA_DIR / f"dt={date.today().isoformat()}"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "station_information.json"
    path.write_text(json.dumps(feed))
    return path


if __name__ == "__main__":
    feed = fetch_stations()
    count = check(feed)
    path = save(feed)
    print(f"Saved {count} stations to {path}")
