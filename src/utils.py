from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def merge_dicts(*dicts: dict[str, str]) -> dict[str, str]:
    merged = {}
    for d in dicts:
        merged.update(d)
    return merged


def compute_intersection(
    steam_ids: dict[str, str],
    banned_steam_ids: dict[str, str],
    *,
    verbose: bool = True,
) -> set[str]:
    detected = set(steam_ids).intersection(banned_steam_ids)

    if verbose:
        print(f"Detected: {len(detected)}")

        for i in detected:
            print(f"1. <@{steam_ids[i]}> -> {banned_steam_ids[i]}")

    return detected
