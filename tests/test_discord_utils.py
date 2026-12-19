import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.discord_utils import get_steam_ids_from_discord, load_discord_profiles

PROFILES = {
    "discord_1": {
        "connections": {"steam": {"id": "111", "name": "profile-1"}},
    },
    "discord_2": {
        "connections": {"steam": {"id": "222", "name": "profile-2"}},
    },
    "discord_without_steam": {
        "connections": {"twitter": {"id": "333"}},
    },
    "discord_without_connections": {},
}


class TestDiscordUtils(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp_dir.cleanup)
        self.fname = Path(self.tmp_dir.name) / "profiles.json"
        self.fname.write_text(json.dumps(PROFILES), encoding="utf-8")

    def test_load_discord_profiles(self) -> None:
        with patch("src.discord_utils.DISCORD_FNAME", self.fname):
            profiles = load_discord_profiles()

        assert profiles == PROFILES

    def test_get_steam_ids_from_discord(self) -> None:
        with patch("src.discord_utils.DISCORD_FNAME", self.fname):
            steam_ids = get_steam_ids_from_discord(verbose=False)

        assert steam_ids == {"111": "discord_1", "222": "discord_2"}

    def test_get_steam_ids_from_discord_empty(self) -> None:
        self.fname.write_text("{}", encoding="utf-8")

        with patch("src.discord_utils.DISCORD_FNAME", self.fname):
            steam_ids = get_steam_ids_from_discord(verbose=False)

        assert steam_ids == {}


if __name__ == "__main__":
    unittest.main()
