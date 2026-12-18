# CBB calibration, season to date — 1460 games graded (updated 2026-12-17 19:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.38 (n=1398) | 9.66 (n=183) | 9.41 (n=650) | 9.26 (n=565) |
| Opener | 9.55 (n=1363) | 9.83 (n=179) | 9.63 (n=636) | 9.36 (n=548) |
| Torvik | 12.45 (n=1457) | 11.33 (n=184) | 13.78 (n=690) | 11.23 (n=583) |
| TeamRankings | 11.53 (n=1383) | 9.99 (n=184) | 12.41 (n=650) | 11.01 (n=549) |
| BPI | 9.75 (n=1400) | 9.74 (n=183) | 9.94 (n=652) | 9.53 (n=565) |
| Model consensus | 11.50 (n=1460) | 10.19 (n=184) | 12.62 (n=692) | 10.58 (n=584) |
| Fair line | 9.56 (n=1398) | 9.74 (n=183) | 9.67 (n=650) | 9.38 (n=565) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 91-92 (49.7%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 82-82 (50.0%)
- CHECK flags (edge 5+, usually data problems): 9-10 (47.4%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 36-23 (61.0%)
- MKT flags, all tiers: 240-202 (54.3%)
- FADE (away side vs a home favorite of 7+): 245-238 (50.7%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 134-125 (51.7%)
- Baseline, every game's Under vs the closing total: 707-690 (50.6%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 108-120
- Pace SLOW games, Under vs the closing total: 108-123
- Pace CLASH games, Under vs the closing total: 41-39
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 35-42
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 375-356
- Totals MAE: Torvik 13.74 (n=1457) · TR projection 11.75 (n=33) vs closing total 12.27 (n=1397)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 266 | +0.64 | 42% | -0.30 | 35% | 130-135 (49.1%) | 135-130 (50.9%) |
| MKT (all tiers) | 547 | -0.03 | 13% | +1.68 | 92% | 296-251 (54.1%) | 294-253 (53.7%) |
| MKT Tier 1 | 78 | -0.15 | 13% | +1.68 | 85% | 47-31 (60.3%) | 46-32 (59.0%) |
| TOTAL-MKT | 407 | +0.02 | 15% | +2.02 | 87% | 211-196 (51.8%) | 213-194 (52.3%) |
| FADE home fav 7+ | 500 | +0.55 | 50% | +0.57 | 53% | 251-249 (50.2%) | 267-233 (53.4%) |
| ROT (opponent of a team missing a core player) | 336 | +0.07 | 33% | +0.06 | 34% | 162-174 (48.2%) | 164-172 (48.8%) |
| FAT (opponent of the tired team) | 116 | -0.21 | 26% | -0.32 | 31% | 65-51 (56.0%) | 61-55 (52.6%) |
| ALT (home team at altitude) | 35 | +0.37 | 31% | +0.33 | 48% | 19-16 (54.3%) | 19-16 (54.3%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 157 | -0.07 | 29% | +2.20 | 88% | 86-71 (54.8%) | 85-72 (54.1%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 246 | +0.84 | 57% | +0.12 | 39% | 132-114 (53.7%) | 136-110 (55.3%) |
| MKT + FIRST-MOVE same side | 106 | -0.07 | 21% | +2.50 | 92% | 62-44 (58.5%) | 60-46 (56.6%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 228 | +0.36 | 40% | +0.31 | 46% | 122-106 (53.5%) | 126-102 (55.3%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 314 | +0.10 | 24% | +0.26 | 42% | 171-143 (54.5%) | 176-138 (56.1%) |
| FAST-OVER: over in FAST-pace games (tracked) | 245 | -0.21 | 38% | +0.02 | 45% | 128-117 (52.2%) | 124-121 (50.6%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 296 | +0.18 | 24% | -0.95 | 19% | 159-137 (53.7%) | 163-133 (55.1%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 736-661 (52.7%) · conference games 61-47 (56.5%) · non-conference 675-614 (52.4%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
