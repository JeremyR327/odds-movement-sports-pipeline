# CBB calibration, season to date — 1509 games graded (updated 2026-12-19 10:41 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.47 (n=1444) | 9.85 (n=186) | 9.52 (n=670) | 9.30 (n=588) |
| Opener | 9.63 (n=1408) | 10.01 (n=182) | 9.73 (n=656) | 9.40 (n=570) |
| Torvik | 12.51 (n=1506) | 11.47 (n=187) | 13.88 (n=712) | 11.23 (n=607) |
| TeamRankings | 11.67 (n=1428) | 10.18 (n=187) | 12.64 (n=670) | 11.01 (n=571) |
| BPI | 9.82 (n=1446) | 9.95 (n=186) | 10.02 (n=672) | 9.56 (n=588) |
| Model consensus | 11.60 (n=1509) | 10.38 (n=187) | 12.80 (n=714) | 10.58 (n=608) |
| Fair line | 9.63 (n=1444) | 9.92 (n=186) | 9.75 (n=670) | 9.41 (n=588) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 92-92 (50.0%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 82-82 (50.0%)
- CHECK flags (edge 5+, usually data problems): 10-10 (50.0%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 36-25 (59.0%)
- MKT flags, all tiers: 246-213 (53.6%)
- FADE (away side vs a home favorite of 7+): 259-250 (50.9%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 142-132 (51.8%)
- Baseline, every game's Under vs the closing total: 723-720 (50.1%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 109-129
- Pace SLOW games, Under vs the closing total: 110-128
- Pace CLASH games, Under vs the closing total: 43-41
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 37-44
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 383-367
- Totals MAE: Torvik 13.88 (n=1506) · TR projection 11.75 (n=33) vs closing total 12.40 (n=1443)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 268 | +0.64 | 43% | -0.30 | 35% | 132-135 (49.4%) | 137-130 (51.3%) |
| MKT (all tiers) | 571 | -0.04 | 13% | +1.66 | 92% | 304-267 (53.2%) | 302-269 (52.9%) |
| MKT Tier 1 | 80 | -0.16 | 12% | +1.66 | 85% | 47-33 (58.8%) | 46-34 (57.5%) |
| TOTAL-MKT | 428 | +0.02 | 16% | +2.01 | 87% | 220-208 (51.4%) | 222-206 (51.9%) |
| FADE home fav 7+ | 526 | +0.52 | 49% | +0.54 | 52% | 265-261 (50.4%) | 281-245 (53.4%) |
| ROT (opponent of a team missing a core player) | 351 | +0.09 | 33% | +0.06 | 34% | 168-183 (47.9%) | 170-181 (48.4%) |
| FAT (opponent of the tired team) | 118 | -0.21 | 26% | -0.30 | 32% | 66-52 (55.9%) | 62-56 (52.5%) |
| ALT (home team at altitude) | 36 | +0.42 | 33% | +0.38 | 50% | 20-16 (55.6%) | 20-16 (55.6%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 160 | -0.07 | 29% | +2.19 | 88% | 86-74 (53.8%) | 85-75 (53.1%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 260 | +0.84 | 57% | +0.13 | 40% | 138-122 (53.1%) | 143-117 (55.0%) |
| MKT + FIRST-MOVE same side | 109 | -0.06 | 21% | +2.49 | 92% | 62-47 (56.9%) | 60-49 (55.0%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 240 | +0.30 | 38% | +0.28 | 45% | 127-113 (52.9%) | 131-109 (54.6%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 327 | +0.09 | 24% | +0.23 | 41% | 177-150 (54.1%) | 182-145 (55.7%) |
| FAST-OVER: over in FAST-pace games (tracked) | 255 | -0.20 | 38% | +0.02 | 45% | 137-118 (53.7%) | 133-122 (52.2%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 306 | +0.19 | 25% | -0.93 | 19% | 165-141 (53.9%) | 169-137 (55.2%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 763-680 (52.9%) · conference games 63-49 (56.2%) · non-conference 700-631 (52.6%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
