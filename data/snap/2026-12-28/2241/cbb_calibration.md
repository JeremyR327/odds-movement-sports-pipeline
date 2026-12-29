# CBB calibration, season to date — 1758 games graded (updated 2026-12-28 22:41 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.50 (n=1688) | 9.66 (n=217) | 9.63 (n=799) | 9.30 (n=672) |
| Opener | 9.64 (n=1650) | 9.67 (n=212) | 9.82 (n=784) | 9.42 (n=654) |
| Torvik | 12.33 (n=1755) | 11.19 (n=219) | 13.63 (n=845) | 11.11 (n=691) |
| TeamRankings | 11.61 (n=1662) | 10.11 (n=219) | 12.51 (n=797) | 11.01 (n=646) |
| BPI | 9.86 (n=1690) | 9.77 (n=217) | 10.08 (n=801) | 9.63 (n=672) |
| Model consensus | 11.52 (n=1758) | 10.27 (n=219) | 12.65 (n=847) | 10.54 (n=692) |
| Fair line | 9.66 (n=1688) | 9.70 (n=217) | 9.82 (n=799) | 9.46 (n=672) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 100-102 (49.5%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 90-92 (49.5%)
- CHECK flags (edge 5+, usually data problems): 10-10 (50.0%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 42-31 (57.5%)
- MKT flags, all tiers: 293-256 (53.4%)
- FADE (away side vs a home favorite of 7+): 318-305 (51.0%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 159-157 (50.3%)
- Baseline, every game's Under vs the closing total: 852-835 (50.5%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 132-154
- Pace SLOW games, Under vs the closing total: 133-148
- Pace CLASH games, Under vs the closing total: 50-48
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 42-50
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 437-413
- Totals MAE: Torvik 13.75 (n=1755) · TR projection 11.75 (n=33) vs closing total 12.42 (n=1687)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 305 | +0.66 | 44% | -0.35 | 34% | 150-154 (49.3%) | 156-148 (51.3%) |
| MKT (all tiers) | 680 | -0.04 | 12% | +1.62 | 92% | 360-320 (52.9%) | 358-322 (52.6%) |
| MKT Tier 1 | 95 | -0.12 | 14% | +1.63 | 86% | 54-41 (56.8%) | 53-42 (55.8%) |
| TOTAL-MKT | 487 | +0.05 | 16% | +2.04 | 88% | 242-245 (49.7%) | 245-242 (50.3%) |
| FADE home fav 7+ | 647 | +0.49 | 48% | +0.51 | 52% | 326-321 (50.4%) | 344-303 (53.2%) |
| ROT (opponent of a team missing a core player) | 435 | +0.09 | 32% | +0.09 | 34% | 213-222 (49.0%) | 215-220 (49.4%) |
| FAT (opponent of the tired team) | 135 | -0.24 | 24% | -0.30 | 30% | 72-63 (53.3%) | 66-69 (48.9%) |
| ALT (home team at altitude) | 42 | +0.36 | 31% | +0.40 | 50% | 25-17 (59.5%) | 25-17 (59.5%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 185 | -0.10 | 29% | +2.17 | 89% | 100-85 (54.1%) | 98-87 (53.0%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 318 | +0.83 | 56% | +0.13 | 39% | 165-153 (51.9%) | 172-146 (54.1%) |
| MKT + FIRST-MOVE same side | 128 | -0.07 | 19% | +2.44 | 92% | 72-56 (56.2%) | 70-58 (54.7%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 291 | +0.29 | 38% | +0.28 | 44% | 151-140 (51.9%) | 155-136 (53.3%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 383 | +0.09 | 23% | +0.22 | 41% | 203-180 (53.0%) | 208-175 (54.3%) |
| FAST-OVER: over in FAST-pace games (tracked) | 303 | -0.17 | 38% | -0.00 | 44% | 162-141 (53.5%) | 157-146 (51.8%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 357 | +0.19 | 24% | -0.95 | 18% | 188-169 (52.7%) | 192-165 (53.8%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 881-806 (52.2%) · conference games 82-73 (52.9%) · non-conference 799-733 (52.2%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
