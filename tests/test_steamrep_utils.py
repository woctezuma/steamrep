import unittest

from src.steamrep_utils import get_steam_ids_from_steamrep

EXPECTED_BANNED = 52081
EXPECTED_WARNED = 1843
EXPECTED_TOTAL_ROWS = 53924


class TestSteamRepUtils(unittest.TestCase):
    def test_row_counts(self) -> None:
        banned_steam_ids, warned_steam_ids = get_steam_ids_from_steamrep(
            verbose=False,
        )

        assert len(banned_steam_ids) == EXPECTED_BANNED
        assert len(warned_steam_ids) == EXPECTED_WARNED
        assert len(banned_steam_ids) + len(warned_steam_ids) == EXPECTED_TOTAL_ROWS

    def test_banned_and_warned_are_disjoint(self) -> None:
        banned_steam_ids, warned_steam_ids = get_steam_ids_from_steamrep(
            verbose=False,
        )

        assert set(banned_steam_ids).isdisjoint(warned_steam_ids)


if __name__ == "__main__":
    unittest.main()
