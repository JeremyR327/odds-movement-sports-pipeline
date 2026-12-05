# CBB calibration, season to date — 978 games graded (updated 2026-12-05 17:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.61 (n=936) | 9.70 (n=122) | 9.60 (n=430) | 9.61 (n=384) |
| Opener | 9.80 (n=904) | 9.90 (n=118) | 9.83 (n=417) | 9.74 (n=369) |
| Torvik | 12.69 (n=975) | 11.65 (n=123) | 13.74 (n=456) | 11.79 (n=396) |
| TeamRankings | 11.58 (n=925) | 10.35 (n=123) | 12.24 (n=431) | 11.23 (n=371) |
| BPI | 9.89 (n=938) | 9.88 (n=122) | 10.02 (n=432) | 9.73 (n=384) |
| Model consensus | 11.59 (n=978) | 10.51 (n=123) | 12.50 (n=458) | 10.89 (n=397) |
| Fair line | 9.68 (n=936) | 9.81 (n=122) | 9.75 (n=430) | 9.57 (n=384) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 74-64 (53.6%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 66-57 (53.7%)
- CHECK flags (edge 5+, usually data problems): 8-7 (53.3%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 26-17 (60.5%)
- MKT flags, all tiers: 158-128 (55.2%)
- FADE (away side vs a home favorite of 7+): 137-124 (52.5%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 79-80 (49.7%)
- Baseline, every game's Under vs the closing total: 467-468 (49.9%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 56-78
- Pace SLOW games, Under vs the closing total: 68-73
- Pace CLASH games, Under vs the closing total: 19-17
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 19-25
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 276-249
- Totals MAE: Torvik 13.78 (n=975) · TR projection 11.75 (n=33) vs closing total 12.20 (n=935)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 187 | +0.61 | 40% | -0.21 | 35% | 94-92 (50.5%) | 96-90 (51.6%) |
| MKT (all tiers) | 353 | -0.03 | 13% | +1.74 | 93% | 195-158 (55.2%) | 194-159 (55.0%) |
| MKT Tier 1 | 55 | -0.11 | 13% | +1.73 | 84% | 33-22 (60.0%) | 32-23 (58.2%) |
| TOTAL-MKT | 255 | +0.04 | 16% | +2.14 | 86% | 131-124 (51.4%) | 133-122 (52.2%) |
| FADE home fav 7+ | 273 | +0.66 | 56% | +0.82 | 60% | 142-131 (52.0%) | 149-124 (54.6%) |
| ROT (opponent of a team missing a core player) | 188 | +0.11 | 34% | +0.06 | 34% | 90-98 (47.9%) | 92-96 (48.9%) |
| FAT (opponent of the tired team) | 86 | -0.12 | 27% | -0.28 | 32% | 46-40 (53.5%) | 45-41 (52.3%) |
| ALT (home team at altitude) | 14 | +0.29 | 21% | -0.08 | 42% | 9-5 (64.3%) | 9-5 (64.3%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 83 | +0.07 | 33% | +2.25 | 84% | 46-37 (55.4%) | 45-38 (54.2%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 157 | +0.84 | 58% | +0.07 | 39% | 82-75 (52.2%) | 85-72 (54.1%) |
| MKT + FIRST-MOVE same side | 57 | -0.12 | 18% | +2.67 | 89% | 36-21 (63.2%) | 35-22 (61.4%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 125 | +0.38 | 42% | +0.47 | 50% | 68-57 (54.4%) | 71-54 (56.8%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 203 | +0.12 | 26% | +0.33 | 43% | 113-90 (55.7%) | 118-85 (58.1%) |
| FAST-OVER: over in FAST-pace games (tracked) | 143 | -0.76 | 29% | -0.59 | 36% | 82-61 (57.3%) | 77-66 (53.8%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 183 | +0.12 | 21% | -1.08 | 18% | 101-82 (55.2%) | 104-79 (56.8%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 504-431 (53.9%) · conference games 18-17 (51.4%) · non-conference 486-414 (54.0%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
