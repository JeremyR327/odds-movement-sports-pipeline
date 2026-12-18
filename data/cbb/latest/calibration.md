# CBB calibration, season to date — 1474 games graded (updated 2026-12-18 17:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.43 (n=1412) | 9.66 (n=183) | 9.46 (n=656) | 9.32 (n=573) |
| Opener | 9.59 (n=1377) | 9.83 (n=179) | 9.68 (n=642) | 9.42 (n=556) |
| Torvik | 12.48 (n=1471) | 11.33 (n=184) | 13.79 (n=696) | 11.29 (n=591) |
| TeamRankings | 11.55 (n=1397) | 9.99 (n=184) | 12.43 (n=656) | 11.04 (n=557) |
| BPI | 9.79 (n=1414) | 9.74 (n=183) | 9.99 (n=658) | 9.59 (n=573) |
| Model consensus | 11.52 (n=1474) | 10.19 (n=184) | 12.64 (n=698) | 10.61 (n=592) |
| Fair line | 9.60 (n=1412) | 9.74 (n=183) | 9.71 (n=656) | 9.44 (n=573) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 92-92 (50.0%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 82-82 (50.0%)
- CHECK flags (edge 5+, usually data problems): 10-10 (50.0%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 36-23 (61.0%)
- MKT flags, all tiers: 242-206 (54.0%)
- FADE (away side vs a home favorite of 7+): 249-244 (50.5%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 137-126 (52.1%)
- Baseline, every game's Under vs the closing total: 711-700 (50.4%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 109-121
- Pace SLOW games, Under vs the closing total: 109-124
- Pace CLASH games, Under vs the closing total: 43-40
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 35-43
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 376-358
- Totals MAE: Torvik 13.72 (n=1471) · TR projection 11.75 (n=33) vs closing total 12.27 (n=1411)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 268 | +0.64 | 43% | -0.30 | 35% | 132-135 (49.4%) | 137-130 (51.3%) |
| MKT (all tiers) | 554 | -0.03 | 13% | +1.68 | 92% | 298-256 (53.8%) | 296-258 (53.4%) |
| MKT Tier 1 | 78 | -0.15 | 13% | +1.68 | 85% | 47-31 (60.3%) | 46-32 (59.0%) |
| TOTAL-MKT | 413 | +0.02 | 16% | +2.03 | 87% | 215-198 (52.1%) | 217-196 (52.5%) |
| FADE home fav 7+ | 510 | +0.54 | 50% | +0.55 | 53% | 255-255 (50.0%) | 270-240 (52.9%) |
| ROT (opponent of a team missing a core player) | 340 | +0.07 | 33% | +0.05 | 34% | 164-176 (48.2%) | 165-175 (48.5%) |
| FAT (opponent of the tired team) | 116 | -0.21 | 26% | -0.32 | 31% | 65-51 (56.0%) | 61-55 (52.6%) |
| ALT (home team at altitude) | 35 | +0.37 | 31% | +0.33 | 48% | 19-16 (54.3%) | 19-16 (54.3%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 159 | -0.06 | 30% | +2.20 | 88% | 86-73 (54.1%) | 85-74 (53.5%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 248 | +0.83 | 56% | +0.12 | 39% | 132-116 (53.2%) | 137-111 (55.2%) |
| MKT + FIRST-MOVE same side | 108 | -0.05 | 21% | +2.50 | 92% | 62-46 (57.4%) | 60-48 (55.6%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 233 | +0.33 | 39% | +0.30 | 45% | 123-110 (52.8%) | 127-106 (54.5%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 319 | +0.09 | 24% | +0.25 | 42% | 172-147 (53.9%) | 177-142 (55.5%) |
| FAST-OVER: over in FAST-pace games (tracked) | 247 | -0.20 | 38% | +0.03 | 45% | 129-118 (52.2%) | 125-122 (50.6%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 301 | +0.19 | 25% | -0.93 | 20% | 161-140 (53.5%) | 165-136 (54.8%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 742-669 (52.6%) · conference games 61-49 (55.5%) · non-conference 681-620 (52.3%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
