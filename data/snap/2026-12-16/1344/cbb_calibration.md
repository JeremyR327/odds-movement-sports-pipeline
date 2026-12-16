# CBB calibration, season to date — 1414 games graded (updated 2026-12-16 13:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.41 (n=1354) | 9.73 (n=181) | 9.36 (n=630) | 9.35 (n=543) |
| Opener | 9.57 (n=1319) | 9.90 (n=177) | 9.56 (n=616) | 9.46 (n=526) |
| Torvik | 12.50 (n=1411) | 11.39 (n=182) | 13.77 (n=668) | 11.36 (n=561) |
| TeamRankings | 11.53 (n=1338) | 10.06 (n=182) | 12.33 (n=629) | 11.08 (n=527) |
| BPI | 9.76 (n=1356) | 9.80 (n=181) | 9.90 (n=632) | 9.59 (n=543) |
| Model consensus | 11.52 (n=1414) | 10.25 (n=182) | 12.57 (n=670) | 10.67 (n=562) |
| Fair line | 9.57 (n=1354) | 9.80 (n=181) | 9.61 (n=630) | 9.45 (n=543) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 89-88 (50.3%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 80-78 (50.6%)
- CHECK flags (edge 5+, usually data problems): 9-10 (47.4%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 35-23 (60.3%)
- MKT flags, all tiers: 230-195 (54.1%)
- FADE (away side vs a home favorite of 7+): 225-226 (49.9%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 128-122 (51.2%)
- Baseline, every game's Under vs the closing total: 686-667 (50.7%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 100-114
- Pace SLOW games, Under vs the closing total: 106-116
- Pace CLASH games, Under vs the closing total: 37-39
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 33-40
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 369-340
- Totals MAE: Torvik 13.65 (n=1411) · TR projection 11.75 (n=33) vs closing total 12.21 (n=1353)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 256 | +0.64 | 42% | -0.26 | 36% | 126-129 (49.4%) | 131-124 (51.4%) |
| MKT (all tiers) | 525 | -0.03 | 13% | +1.70 | 92% | 283-242 (53.9%) | 281-244 (53.5%) |
| MKT Tier 1 | 77 | -0.16 | 13% | +1.69 | 84% | 46-31 (59.7%) | 45-32 (58.4%) |
| TOTAL-MKT | 391 | +0.02 | 15% | +1.99 | 87% | 202-189 (51.7%) | 204-187 (52.2%) |
| FADE home fav 7+ | 468 | +0.58 | 51% | +0.60 | 54% | 231-237 (49.4%) | 246-222 (52.6%) |
| ROT (opponent of a team missing a core player) | 319 | +0.06 | 32% | +0.05 | 33% | 153-166 (48.0%) | 154-165 (48.3%) |
| FAT (opponent of the tired team) | 114 | -0.20 | 26% | -0.34 | 31% | 64-50 (56.1%) | 60-54 (52.6%) |
| ALT (home team at altitude) | 34 | +0.35 | 29% | +0.31 | 47% | 19-15 (55.9%) | 19-15 (55.9%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 149 | -0.02 | 30% | +2.25 | 89% | 82-67 (55.0%) | 82-67 (55.0%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 232 | +0.84 | 57% | +0.12 | 39% | 125-107 (53.9%) | 129-103 (55.6%) |
| MKT + FIRST-MOVE same side | 99 | -0.05 | 20% | +2.58 | 92% | 58-41 (58.6%) | 57-42 (57.6%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 217 | +0.37 | 40% | +0.32 | 46% | 116-101 (53.5%) | 120-97 (55.3%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 304 | +0.12 | 24% | +0.26 | 42% | 165-139 (54.3%) | 171-133 (56.2%) |
| FAST-OVER: over in FAST-pace games (tracked) | 231 | -0.26 | 36% | -0.06 | 44% | 122-109 (52.8%) | 117-114 (50.6%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 284 | +0.17 | 23% | -0.99 | 18% | 154-130 (54.2%) | 158-126 (55.6%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 708-645 (52.3%) · conference games 55-44 (55.6%) · non-conference 653-601 (52.1%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
