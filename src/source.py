"""Fetch the fixed season snapshot once and preserve the original bytes."""

from hashlib import sha256
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import URLError
from urllib.request import urlopen

REVISION = "8175b463e2a8f6b482046acbe80e96cc82d44042"
FILENAME = "atp_matches_2024.csv"
URL = f"https://raw.githubusercontent.com/farhadGithub/tennis-atp-data/{REVISION}/data/raw/{FILENAME}"
DIGEST = "73aec32247a0db68d8aa8fd8003eefea132905177f1cb145502d9215b53311be"
RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"


def checked_bytes(data):
    """Reject any change to the exact source file used in the presentation."""
    if sha256(data).hexdigest() != DIGEST:
        raise ValueError("The CSV checksum differs from the pinned 2024 snapshot.")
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
