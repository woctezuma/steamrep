from src.steamrep_utils import get_steam_ids_from_steamrep
from src.utils import merge_dicts

FLAG_SEPARATOR = ";"


def main() -> None:
    banned_steam_ids, warned_steam_ids = get_steam_ids_from_steamrep()

    steamrep = merge_dicts(banned_steam_ids, warned_steam_ids)
    steam_ids = set(steamrep)

    full_rep = set()
    for v in steamrep.values():
        for flag in v.split(FLAG_SEPARATOR):
            full_rep.add(flag)

    print(f"Steam IDs: {len(steam_ids)}")
    print(f"Full Reputation: {len(full_rep)} -> {sorted(full_rep)}")


if __name__ == "__main__":
    main()
