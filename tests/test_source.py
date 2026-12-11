from io import BytesIO
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from src.source import FILENAME, season_file


class SourceTests(TestCase):
    def test_first_download_then_offline_cache(self):
        sample = b"synthetic,csv\n"
        with TemporaryDirectory() as temp, patch("src.source.DIGEST", sha256(sample).hexdigest()):
            with patch("src.source.urlopen", return_value=BytesIO(sample)) as fetch:
                path = season_file(temp)
                self.assertEqual(path.read_bytes(), sample)
                fetch.assert_called_once()
            with patch("src.source.urlopen", side_effect=AssertionError("offline")):
                self.assertEqual(season_file(temp), path)

    def test_corrupt_cache_is_left_untouched(self):
        with TemporaryDirectory() as temp:
            path = Path(temp) / FILENAME
            path.write_bytes(b"bad cache")
            with self.assertRaisesRegex(ValueError, "checksum"):
                season_file(temp)
            self.assertEqual(path.read_bytes(), b"bad cache")

    def test_wrong_download_never_enters_cache(self):
        with TemporaryDirectory() as temp, patch("src.source.urlopen", return_value=BytesIO(b"wrong")):
            with self.assertRaisesRegex(ValueError, "checksum"):
                season_file(temp)
            self.assertFalse((Path(temp) / FILENAME).exists())
