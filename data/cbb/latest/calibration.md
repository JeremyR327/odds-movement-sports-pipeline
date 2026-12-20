# CBB calibration, season to date — 1593 games graded (updated 2026-12-20 15:32 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.57 (n=1527) | 9.74 (n=203) | 9.71 (n=709) | 9.34 (n=615) |
| Opener | 9.71 (n=1489) | 9.76 (n=198) | 9.91 (n=694) | 9.45 (n=597) |
| Torvik | 12.47 (n=1590) | 11.22 (n=204) | 13.88 (n=752) | 11.21 (n=634) |
| TeamRankings | 11.69 (n=1508) | 10.04 (n=204) | 12.69 (n=709) | 11.07 (n=595) |
| BPI | 9.90 (n=1529) | 9.84 (n=203) | 10.18 (n=711) | 9.60 (n=615) |
| Model consensus | 11.60 (n=1593) | 10.22 (n=204) | 12.84 (n=754) | 10.58 (n=635) |
| Fair line | 9.71 (n=1527) | 9.79 (n=203) | 9.92 (n=709) | 9.45 (n=615) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 94-95 (49.7%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 84-85 (49.7%)
- CHECK flags (edge 5+, usually data problems): 10-10 (50.0%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 38-28 (57.6%)
- MKT flags, all tiers: 257-228 (53.0%)
- FADE (away side vs a home favorite of 7+): 271-263 (50.7%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 145-137 (51.4%)
- Baseline, every game's Under vs the closing total: 769-757 (50.4%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 118-136
- Pace SLOW games, Under vs the closing total: 118-132
- Pace CLASH games, Under vs the closing total: 45-44
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 38-45
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 401-383
- Totals MAE: Torvik 13.80 (n=1590) · TR projection 11.75 (n=33) vs closing total 12.40 (n=1526)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 276 | +0.63 | 42% | -0.32 | 34% | 135-140 (49.1%) | 140-135 (50.9%) |
| MKT (all tiers) | 600 | -0.04 | 13% | +1.66 | 92% | 317-283 (52.8%) | 315-285 (52.5%) |
| MKT Tier 1 | 86 | -0.13 | 14% | +1.69 | 86% | 50-36 (58.1%) | 49-37 (57.0%) |
| TOTAL-MKT | 438 | +0.02 | 16% | +2.01 | 87% | 223-215 (50.9%) | 225-213 (51.4%) |
| FADE home fav 7+ | 553 | +0.52 | 48% | +0.53 | 52% | 278-275 (50.3%) | 294-259 (53.2%) |
| ROT (opponent of a team missing a core player) | 379 | +0.09 | 32% | +0.06 | 33% | 187-192 (49.3%) | 189-190 (49.9%) |
| FAT (opponent of the tired team) | 120 | -0.21 | 26% | -0.29 | 32% | 67-53 (55.8%) | 63-57 (52.5%) |
| ALT (home team at altitude) | 38 | +0.42 | 34% | +0.39 | 50% | 21-17 (55.3%) | 21-17 (55.3%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 170 | -0.09 | 29% | +2.17 | 88% | 94-76 (55.3%) | 92-78 (54.1%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 280 | +0.80 | 55% | +0.12 | 39% | 146-134 (52.1%) | 151-129 (53.9%) |
| MKT + FIRST-MOVE same side | 115 | -0.08 | 20% | +2.47 | 91% | 67-48 (58.3%) | 65-50 (56.5%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 263 | +0.30 | 37% | +0.29 | 44% | 142-121 (54.0%) | 146-117 (55.5%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 352 | +0.10 | 24% | +0.22 | 41% | 192-160 (54.5%) | 197-155 (56.0%) |
| FAST-OVER: over in FAST-pace games (tracked) | 271 | -0.20 | 37% | +0.00 | 44% | 144-127 (53.1%) | 140-131 (51.7%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 317 | +0.20 | 25% | -0.94 | 19% | 171-146 (53.9%) | 175-142 (55.2%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 804-722 (52.7%) · conference games 76-61 (55.5%) · non-conference 728-661 (52.4%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
