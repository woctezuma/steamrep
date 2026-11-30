# SteamRep dataset

The SteamRep dataset was published by [SteamRep][steamrep-homepage] as such:

> [!NOTE]
> **SteamRep Sunset**
> 
> SteamRep sites are in the process of sunsetting. Please remove your links and API calls. Any API calls or plugins that reference steamrep.com services will cease to work at the end of August 2025.
> 
> Communities may wish to download [the CSV archive][steamrep-csv] of SteamRep and community bans and cautions.

## Data

The dataset consists of a CSV file with 53,925 rows (including the header).

The CSV file is committed in [`data/`](data/SteamRep_Profiles_BannedCaution_2024.csv) (SHA-256: `de68284f603f14f27d8b2bbb420f19e11d3f6532082593026edb3d1db44ca3a3`). The upstream archive link below is kept for reference only, since SteamRep services sunset at the end of August 2025.

Each row contains the following fields concatenated with `","` :
- `steamID64`, which [uniquely identify][steamid-doc] Steam accounts,
- `summary_rep`, either `CAUTION` or `BANNED`,
- `full_rep`, with 52 possible values, concatenated with `";"`.

`full_rep` can contain:
```
AF2 BANNED
ASBO BANNED
BAZAAR BANNED
BAZAAR CAUTION
BBG BANNED
BBG CAUTION
BPTF BANNED
BPTF CAUTION
CvG BANNED
D2T BANNED
DGN BANNED
DGN CAUTION
FoG BANNED
FoG CAUTION
FP BANNED
FP CAUTION
GoV BANNED
GoV CAUTION
HG BANNED
HG CAUTION
JAG BANNED
LZ-TRADE BANNED
MCT BANNED
R-D2TRADE BANNED
R-D2TRADE CAUTION
R-GOTRADE BANNED
R-GOTRADE CAUTION
R-TF2TRADE BANNED
R-TF2TRADE CAUTION
RAWR BANNED
REDDIT BANNED
REDDIT CAUTION
ROK BANNED
ROK CAUTION
SKIAL BANNED
SKIAL CAUTION
SMT BANNED
SMT CAUTION
SOP BANNED
SOP CAUTION
SR BANNED
SR CAUTION
TF2OP BANNED
TF2OP CAUTION
TF2R BANNED
TF2R CAUTION
TF2T BANNED
TF2T CAUTION
TF2TP BANNED
TF2TP CAUTION
UHC BANNED
UTC BANNED
```

## Usage

To display stats about the dataset, run:
```sh
python display_stats.py
```

`data/profiles.json` is not committed (see `.gitignore`). Copy [`data/profiles.json.example`](data/profiles.json.example) to `data/profiles.json` and fill it with an export of Discord profiles, keyed by Discord ID, each with a `connections.steam.id` field.

To filter Discord profiles (in `data/profiles.json`) to look for bans and cautions, run:
```sh
python filter_members.py
```

## Testing

To run the tests, run:
```sh
python -m unittest discover -s tests
```

[steamrep-homepage]: <https://steamrep.com/>
[steamrep-csv]: <https://steamrep.com/data/2024/SteamRep_Profiles_BannedCaution_2024_csv.zip>
[steamid-doc]: <https://developer.valvesoftware.com/wiki/SteamID>
