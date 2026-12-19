import contextlib
import io
import unittest

from src.utils import compute_intersection, merge_dicts


class TestMergeDicts(unittest.TestCase):
    def test_merges_dicts(self) -> None:
        merged = merge_dicts({"a": "1"}, {"b": "2"})

        assert merged == {"a": "1", "b": "2"}

    def test_later_dicts_win(self) -> None:
        merged = merge_dicts({"a": "1"}, {"a": "2"})

        assert merged == {"a": "2"}

    def test_no_arguments_returns_empty_dict(self) -> None:
        assert merge_dicts() == {}


class TestComputeIntersection(unittest.TestCase):
    def test_returns_intersection(self) -> None:
        steam_ids = {"111": "discord_1", "222": "discord_2"}
        banned_steam_ids = {"222": "SR BANNED", "333": "SR BANNED"}

        detected = compute_intersection(
            steam_ids,
            banned_steam_ids,
            verbose=False,
        )

        assert detected == {"222"}

    def test_no_overlap_returns_empty_set(self) -> None:
        detected = compute_intersection(
            {"111": "discord_1"},
            {"222": "SR BANNED"},
            verbose=False,
        )

        assert detected == set()

    def test_verbose_false_prints_nothing(self) -> None:
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            compute_intersection(
                {"111": "discord_1"},
                {"111": "SR BANNED"},
                verbose=False,
            )

        assert output.getvalue() == ""

    def test_verbose_true_reports_detected_ids(self) -> None:
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            compute_intersection(
                {"111": "discord_1"},
                {"111": "SR BANNED"},
                verbose=True,
            )

        printed = output.getvalue()
        assert "Detected: 1" in printed
        assert "<@discord_1> -> SR BANNED" in printed


if __name__ == "__main__":
    unittest.main()
