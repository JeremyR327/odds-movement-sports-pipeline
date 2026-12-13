# CBB calibration, season to date — 1343 games graded (updated 2026-12-13 13:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.44 (n=1288) | 9.74 (n=176) | 9.39 (n=589) | 9.39 (n=523) |
| Opener | 9.60 (n=1255) | 9.94 (n=172) | 9.59 (n=576) | 9.50 (n=507) |
| Torvik | 12.42 (n=1340) | 11.48 (n=177) | 13.63 (n=624) | 11.33 (n=539) |
| TeamRankings | 11.49 (n=1270) | 10.14 (n=177) | 12.33 (n=587) | 11.00 (n=506) |
| BPI | 9.77 (n=1290) | 9.84 (n=176) | 9.91 (n=591) | 9.60 (n=523) |
| Model consensus | 11.43 (n=1343) | 10.32 (n=177) | 12.45 (n=626) | 10.61 (n=540) |
| Fair line | 9.59 (n=1288) | 9.84 (n=176) | 9.62 (n=589) | 9.46 (n=523) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 85-83 (50.6%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 76-73 (51.0%)
- CHECK flags (edge 5+, usually data problems): 9-10 (47.4%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 35-21 (62.5%)
- MKT flags, all tiers: 218-177 (55.2%)
- FADE (away side vs a home favorite of 7+): 211-202 (51.1%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 118-118 (50.0%)
- Baseline, every game's Under vs the closing total: 654-633 (50.8%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 96-109
- Pace SLOW games, Under vs the closing total: 101-107
- Pace CLASH games, Under vs the closing total: 36-35
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 30-39
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 360-326
- Totals MAE: Torvik 13.74 (n=1340) · TR projection 11.75 (n=33) vs closing total 12.23 (n=1287)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 241 | +0.64 | 41% | -0.28 | 35% | 119-121 (49.6%) | 124-116 (51.7%) |
| MKT (all tiers) | 487 | -0.03 | 13% | +1.70 | 92% | 266-221 (54.6%) | 264-223 (54.2%) |
| MKT Tier 1 | 73 | -0.12 | 14% | +1.67 | 85% | 44-29 (60.3%) | 43-30 (58.9%) |
| TOTAL-MKT | 364 | +0.02 | 15% | +2.01 | 87% | 183-181 (50.3%) | 184-180 (50.5%) |
| FADE home fav 7+ | 430 | +0.60 | 51% | +0.62 | 54% | 217-213 (50.5%) | 231-199 (53.7%) |
| ROT (opponent of a team missing a core player) | 293 | +0.04 | 31% | +0.02 | 32% | 143-150 (48.8%) | 144-149 (49.1%) |
| FAT (opponent of the tired team) | 107 | -0.12 | 27% | -0.23 | 32% | 59-48 (55.1%) | 55-52 (51.4%) |
| ALT (home team at altitude) | 31 | +0.39 | 29% | +0.34 | 48% | 18-13 (58.1%) | 18-13 (58.1%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 136 | -0.02 | 30% | +2.23 | 88% | 76-60 (55.9%) | 75-61 (55.1%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 210 | +0.87 | 59% | +0.16 | 39% | 113-97 (53.8%) | 117-93 (55.7%) |
| MKT + FIRST-MOVE same side | 88 | -0.03 | 22% | +2.58 | 92% | 53-35 (60.2%) | 52-36 (59.1%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 207 | +0.39 | 40% | +0.35 | 46% | 111-96 (53.6%) | 115-92 (55.6%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 296 | +0.13 | 25% | +0.27 | 42% | 160-136 (54.1%) | 166-130 (56.1%) |
| FAST-OVER: over in FAST-pace games (tracked) | 220 | -0.33 | 35% | -0.13 | 42% | 117-103 (53.2%) | 112-108 (50.9%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 268 | +0.15 | 22% | -1.01 | 17% | 141-127 (52.6%) | 144-124 (53.7%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 679-608 (52.8%) · conference games 52-43 (54.7%) · non-conference 627-565 (52.6%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
