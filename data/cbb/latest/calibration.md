# CBB calibration, season to date — 1834 games graded (updated 2026-12-30 10:41 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.53 (n=1753) | 9.58 (n=222) | 9.69 (n=843) | 9.30 (n=688) |
| Opener | 9.67 (n=1715) | 9.58 (n=217) | 9.89 (n=828) | 9.41 (n=670) |
| Torvik | 12.48 (n=1831) | 11.44 (n=225) | 13.81 (n=897) | 11.14 (n=709) |
| TeamRankings | 11.74 (n=1734) | 10.03 (n=224) | 12.76 (n=846) | 11.02 (n=664) |
| BPI | 9.89 (n=1755) | 9.68 (n=222) | 10.17 (n=845) | 9.62 (n=688) |
| Model consensus | 11.68 (n=1834) | 10.44 (n=225) | 12.88 (n=899) | 10.56 (n=710) |
| Fair line | 9.69 (n=1753) | 9.61 (n=222) | 9.91 (n=843) | 9.46 (n=688) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 105-109 (49.1%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 95-98 (49.2%)
- CHECK flags (edge 5+, usually data problems): 10-11 (47.6%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 44-32 (57.9%)
- MKT flags, all tiers: 308-264 (53.8%)
- FADE (away side vs a home favorite of 7+): 343-331 (50.9%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 166-165 (50.2%)
- Baseline, every game's Under vs the closing total: 883-869 (50.4%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 137-159
- Pace SLOW games, Under vs the closing total: 138-153
- Pace CLASH games, Under vs the closing total: 52-50
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 45-50
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 453-434
- Totals MAE: Torvik 13.72 (n=1831) · TR projection 11.75 (n=33) vs closing total 12.41 (n=1752)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 322 | +0.63 | 43% | -0.42 | 33% | 155-166 (48.3%) | 161-160 (50.2%) |
| MKT (all tiers) | 717 | -0.04 | 12% | +1.62 | 92% | 378-339 (52.7%) | 376-341 (52.4%) |
| MKT Tier 1 | 99 | -0.10 | 14% | +1.64 | 87% | 56-43 (56.6%) | 55-44 (55.6%) |
| TOTAL-MKT | 514 | +0.04 | 17% | +2.04 | 88% | 258-256 (50.2%) | 261-253 (50.8%) |
| FADE home fav 7+ | 698 | +0.48 | 48% | +0.47 | 51% | 351-347 (50.3%) | 369-329 (52.9%) |
| ROT (opponent of a team missing a core player) | 451 | +0.10 | 33% | +0.11 | 35% | 219-232 (48.6%) | 222-229 (49.2%) |
| FAT (opponent of the tired team) | 137 | -0.23 | 24% | -0.29 | 30% | 73-64 (53.3%) | 67-70 (48.9%) |
| ALT (home team at altitude) | 44 | +0.36 | 32% | +0.43 | 52% | 27-17 (61.4%) | 27-17 (61.4%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 202 | -0.10 | 28% | +2.18 | 90% | 112-90 (55.4%) | 109-93 (54.0%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 343 | +0.81 | 56% | +0.09 | 39% | 178-165 (51.9%) | 185-158 (53.9%) |
| MKT + FIRST-MOVE same side | 142 | -0.07 | 18% | +2.44 | 93% | 81-61 (57.0%) | 79-63 (55.6%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 301 | +0.27 | 37% | +0.28 | 45% | 158-143 (52.5%) | 161-140 (53.5%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 393 | +0.08 | 23% | +0.22 | 41% | 210-183 (53.4%) | 214-179 (54.5%) |
| FAST-OVER: over in FAST-pace games (tracked) | 315 | -0.17 | 38% | -0.01 | 44% | 167-148 (53.0%) | 163-152 (51.7%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 374 | +0.21 | 25% | -0.95 | 18% | 198-176 (52.9%) | 202-172 (54.0%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 912-840 (52.1%) · conference games 88-81 (52.1%) · non-conference 824-759 (52.1%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
