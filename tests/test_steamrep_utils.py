import csv
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.steamrep_utils import get_steam_ids_from_steamrep

EXPECTED_BANNED = 52081
EXPECTED_WARNED = 1843
EXPECTED_TOTAL_ROWS = 53924

HEADER = ["steamID64", "summary_rep", "full_rep"]


def write_csv(path: Path, rows: list[list[str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(rows)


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

    def test_statuses_are_split_into_banned_and_warned(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            fname = Path(tmp_dir) / "steamrep.csv"
            write_csv(
                fname,
                [
                    ["111", "BANNED", "SR BANNED"],
                    ["222", "CAUTION", "SR CAUTION"],
                ],
            )

            with patch("src.steamrep_utils.STEAMREP_FNAME", fname):
                banned_steam_ids, warned_steam_ids = get_steam_ids_from_steamrep(
                    verbose=False,
                )

        assert banned_steam_ids == {"111": "SR BANNED"}
        assert warned_steam_ids == {"222": "SR CAUTION"}

    def test_unexpected_status_raises(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            fname = Path(tmp_dir) / "steamrep.csv"
            write_csv(fname, [["111", "UNKNOWN", "SR UNKNOWN"]])

            with (
                patch("src.steamrep_utils.STEAMREP_FNAME", fname),
                self.assertRaises(ValueError),
            ):
                get_steam_ids_from_steamrep(verbose=False)

    def test_empty_file_raises(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            fname = Path(tmp_dir) / "steamrep.csv"
            fname.touch()

            with (
                patch("src.steamrep_utils.STEAMREP_FNAME", fname),
                self.assertRaises(ValueError),
            ):
                get_steam_ids_from_steamrep(verbose=False)

    def test_header_only_returns_empty_dicts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            fname = Path(tmp_dir) / "steamrep.csv"
            write_csv(fname, [])

            with patch("src.steamrep_utils.STEAMREP_FNAME", fname):
                banned_steam_ids, warned_steam_ids = get_steam_ids_from_steamrep(
                    verbose=False,
                )

        assert banned_steam_ids == {}
        assert warned_steam_ids == {}


if __name__ == "__main__":
    unittest.main()
