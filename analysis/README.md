# Analysis pipeline

## Requirements
```
pip install pandas numpy pyreadstat zipfile_deflate64
```

## How to reproduce

1. Download `CY09_MS_STU_PUF.zip` from OECD webfs (login required)
2. Extract the `.sav` file (requires `zipfile_deflate64` — standard `unzip` fails on Deflate64)
3. Run `analysis.py` → outputs `../data/results.json`

## Variables used
- `ESCS` — Economic, Social and Cultural Status index
- `W_FSTUWT` — final student weight
- `PV1MATH`–`PV10MATH` — 10 plausible values for math
- `PV1READ`–`PV10READ`, `PV1SCIE`–`PV10SCIE` — reading and science
- `CNTSCHID` — school ID (for between-school variance)

## Countries
| Code | Label | n |
|------|-------|---|
| QUA | Ukraine (17 regions) | 7,105 |
| POL | Poland | 7,103 |
| EST | Estonia | 6,304 |
| ROU | Romania | 7,725 |
