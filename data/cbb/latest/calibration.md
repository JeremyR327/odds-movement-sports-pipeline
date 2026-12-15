# CBB calibration, season to date — 1368 games graded (updated 2026-12-14 22:41 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.46 (n=1310) | 9.80 (n=179) | 9.37 (n=600) | 9.44 (n=531) |
| Opener | 9.62 (n=1276) | 9.99 (n=175) | 9.57 (n=587) | 9.54 (n=514) |
| Torvik | 12.53 (n=1365) | 11.49 (n=180) | 13.81 (n=637) | 11.40 (n=548) |
| TeamRankings | 11.58 (n=1294) | 10.16 (n=180) | 12.38 (n=599) | 11.15 (n=515) |
| BPI | 9.81 (n=1312) | 9.89 (n=179) | 9.94 (n=602) | 9.63 (n=531) |
| Model consensus | 11.55 (n=1368) | 10.35 (n=180) | 12.62 (n=639) | 10.71 (n=549) |
| Fair line | 9.62 (n=1310) | 9.89 (n=179) | 9.63 (n=600) | 9.52 (n=531) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 85-85 (50.0%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 76-75 (50.3%)
- CHECK flags (edge 5+, usually data problems): 9-10 (47.4%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 35-22 (61.4%)
- MKT flags, all tiers: 220-182 (54.7%)
- FADE (away side vs a home favorite of 7+): 213-210 (50.4%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 120-119 (50.2%)
- Baseline, every game's Under vs the closing total: 668-641 (51.0%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 96-111
- Pace SLOW games, Under vs the closing total: 103-111
- Pace CLASH games, Under vs the closing total: 37-36
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 31-39
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 362-331
- Totals MAE: Torvik 13.68 (n=1365) · TR projection 11.75 (n=33) vs closing total 12.20 (n=1309)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 245 | +0.64 | 42% | -0.28 | 36% | 119-125 (48.8%) | 124-120 (50.8%) |
| MKT (all tiers) | 496 | -0.03 | 13% | +1.70 | 93% | 270-226 (54.4%) | 268-228 (54.0%) |
| MKT Tier 1 | 75 | -0.12 | 13% | +1.69 | 85% | 45-30 (60.0%) | 44-31 (58.7%) |
| TOTAL-MKT | 373 | +0.01 | 15% | +1.99 | 87% | 190-183 (50.9%) | 191-182 (51.2%) |
| FADE home fav 7+ | 440 | +0.58 | 51% | +0.60 | 54% | 219-221 (49.8%) | 233-207 (53.0%) |
| ROT (opponent of a team missing a core player) | 304 | +0.06 | 32% | +0.04 | 32% | 149-155 (49.0%) | 150-154 (49.3%) |
| FAT (opponent of the tired team) | 109 | -0.12 | 28% | -0.22 | 32% | 61-48 (56.0%) | 57-52 (52.3%) |
| ALT (home team at altitude) | 31 | +0.39 | 29% | +0.34 | 48% | 18-13 (58.1%) | 18-13 (58.1%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 141 | -0.02 | 30% | +2.23 | 89% | 79-62 (56.0%) | 78-63 (55.3%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 212 | +0.85 | 58% | +0.14 | 39% | 114-98 (53.8%) | 118-94 (55.7%) |
| MKT + FIRST-MOVE same side | 91 | -0.03 | 21% | +2.57 | 92% | 55-36 (60.4%) | 54-37 (59.3%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 211 | +0.39 | 40% | +0.35 | 46% | 114-97 (54.0%) | 118-93 (55.9%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 300 | +0.13 | 24% | +0.27 | 42% | 163-137 (54.3%) | 169-131 (56.3%) |
| FAST-OVER: over in FAST-pace games (tracked) | 222 | -0.30 | 36% | -0.10 | 43% | 119-103 (53.6%) | 114-108 (51.4%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 273 | +0.16 | 22% | -1.00 | 18% | 146-127 (53.5%) | 149-124 (54.6%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 691-618 (52.8%) · conference games 53-43 (55.2%) · non-conference 638-575 (52.6%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
