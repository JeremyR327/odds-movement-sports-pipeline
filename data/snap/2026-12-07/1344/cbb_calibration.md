# CBB calibration, season to date — 1124 games graded (updated 2026-12-07 13:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.53 (n=1078) | 9.71 (n=141) | 9.55 (n=494) | 9.45 (n=443) |
| Opener | 9.71 (n=1045) | 9.89 (n=137) | 9.80 (n=481) | 9.56 (n=427) |
| Torvik | 12.50 (n=1121) | 11.52 (n=142) | 13.58 (n=523) | 11.56 (n=456) |
| TeamRankings | 11.56 (n=1063) | 10.33 (n=142) | 12.26 (n=493) | 11.15 (n=428) |
| BPI | 9.88 (n=1080) | 9.90 (n=141) | 10.03 (n=496) | 9.69 (n=443) |
| Model consensus | 11.52 (n=1124) | 10.47 (n=142) | 12.45 (n=525) | 10.77 (n=457) |
| Fair line | 9.67 (n=1078) | 9.83 (n=141) | 9.76 (n=494) | 9.51 (n=443) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 75-76 (49.7%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 67-67 (50.0%)
- CHECK flags (edge 5+, usually data problems): 8-9 (47.1%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 28-18 (60.9%)
- MKT flags, all tiers: 179-140 (56.1%)
- FADE (away side vs a home favorite of 7+): 168-147 (53.3%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 91-92 (49.7%)
- Baseline, every game's Under vs the closing total: 545-532 (50.6%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 72-92
- Pace SLOW games, Under vs the closing total: 86-85
- Pace CLASH games, Under vs the closing total: 24-22
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 24-30
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 309-282
- Totals MAE: Torvik 13.64 (n=1121) · TR projection 11.75 (n=33) vs closing total 12.11 (n=1077)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 208 | +0.62 | 40% | -0.26 | 35% | 100-107 (48.3%) | 102-105 (49.3%) |
| MKT (all tiers) | 389 | -0.02 | 13% | +1.74 | 93% | 217-172 (55.8%) | 216-173 (55.5%) |
| MKT Tier 1 | 59 | -0.08 | 14% | +1.81 | 85% | 35-24 (59.3%) | 34-25 (57.6%) |
| TOTAL-MKT | 281 | +0.03 | 15% | +2.09 | 87% | 144-137 (51.2%) | 146-135 (52.0%) |
| FADE home fav 7+ | 329 | +0.65 | 53% | +0.69 | 56% | 173-156 (52.6%) | 183-146 (55.6%) |
| ROT (opponent of a team missing a core player) | 234 | +0.08 | 32% | +0.05 | 33% | 114-120 (48.7%) | 116-118 (49.6%) |
| FAT (opponent of the tired team) | 92 | -0.13 | 26% | -0.27 | 32% | 50-42 (54.3%) | 48-44 (52.2%) |
| ALT (home team at altitude) | 21 | +0.33 | 24% | +0.11 | 42% | 14-7 (66.7%) | 14-7 (66.7%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 103 | +0.07 | 33% | +2.29 | 86% | 56-47 (54.4%) | 55-48 (53.4%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 177 | +0.82 | 57% | +0.10 | 39% | 99-78 (55.9%) | 102-75 (57.6%) |
| MKT + FIRST-MOVE same side | 67 | -0.03 | 21% | +2.72 | 91% | 41-26 (61.2%) | 40-27 (59.7%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 170 | +0.43 | 41% | +0.39 | 46% | 93-77 (54.7%) | 96-74 (56.5%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 251 | +0.18 | 25% | +0.29 | 42% | 138-113 (55.0%) | 144-107 (57.4%) |
| FAST-OVER: over in FAST-pace games (tracked) | 173 | -0.60 | 30% | -0.36 | 39% | 96-77 (55.5%) | 90-83 (52.0%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 206 | +0.15 | 22% | -1.05 | 18% | 106-100 (51.5%) | 109-97 (52.9%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 580-497 (53.9%) · conference games 41-34 (54.7%) · non-conference 539-463 (53.8%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
