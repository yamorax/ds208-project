"""Fetch the fixed season snapshot once and preserve the original bytes."""

from hashlib import sha256
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import URLError
from urllib.request import urlopen

REVISION = "83733587353df8a41f2fd4f516147d5aa83f5a8d"
FILENAME = "wta_matches_2025.csv"
URL = f"https://raw.githubusercontent.com/Aneeshers/tennis-sackmann-archive/{REVISION}/wta/{FILENAME}"
DIGEST = "e4eb002bc6d828b0bd21e04ed286e68722ddc8ccbbb27ea980bf62e938377f96"
RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"


def checked_bytes(data):
    """Reject any change to the exact source file used in the presentation."""
    if sha256(data).hexdigest() != DIGEST:
        raise ValueError("The CSV checksum differs from the pinned 2025 WTA snapshot.")
    return data


def season_file(raw_dir=RAW_DIR):
    """Reuse a verified cache or atomically save a verified first download."""
    path = Path(raw_dir) / FILENAME
    if path.exists():
        checked_bytes(path.read_bytes())
        return path
    try:
        with urlopen(URL, timeout=30) as response:
            data = checked_bytes(response.read())
    except (OSError, URLError) as exc:
        raise RuntimeError(f"Download the unchanged CSV from {URL} to {path} and rerun.") from exc
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        tmp_path = Path(temp.name)
        try:
            temp.write(data)
        except OSError:
            temp.close()
            tmp_path.unlink(missing_ok=True)
            raise
    try:
        tmp_path.replace(path)
    finally:
        tmp_path.unlink(missing_ok=True)
    return path
