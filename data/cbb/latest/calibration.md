# CBB calibration, season to date — 1625 games graded (updated 2026-12-21 22:41 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.63 (n=1559) | 9.71 (n=206) | 9.77 (n=726) | 9.44 (n=627) |
| Opener | 9.77 (n=1521) | 9.72 (n=201) | 9.97 (n=711) | 9.55 (n=609) |
| Torvik | 12.48 (n=1622) | 11.17 (n=207) | 13.86 (n=769) | 11.27 (n=646) |
| TeamRankings | 11.71 (n=1538) | 10.00 (n=207) | 12.67 (n=724) | 11.15 (n=607) |
| BPI | 9.97 (n=1561) | 9.79 (n=206) | 10.25 (n=728) | 9.70 (n=627) |
| Model consensus | 11.63 (n=1625) | 10.18 (n=207) | 12.84 (n=771) | 10.66 (n=647) |
| Fair line | 9.77 (n=1559) | 9.75 (n=206) | 9.97 (n=726) | 9.55 (n=627) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 96-96 (50.0%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 86-86 (50.0%)
- CHECK flags (edge 5+, usually data problems): 10-10 (50.0%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 38-29 (56.7%)
- MKT flags, all tiers: 264-238 (52.6%)
- FADE (away side vs a home favorite of 7+): 278-274 (50.4%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 147-139 (51.4%)
- Baseline, every game's Under vs the closing total: 784-774 (50.3%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 119-140
- Pace SLOW games, Under vs the closing total: 122-133
- Pace CLASH games, Under vs the closing total: 46-46
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 40-45
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 408-388
- Totals MAE: Torvik 13.80 (n=1622) · TR projection 11.75 (n=33) vs closing total 12.41 (n=1558)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 281 | +0.63 | 42% | -0.34 | 33% | 138-142 (49.3%) | 143-137 (51.1%) |
| MKT (all tiers) | 621 | -0.04 | 13% | +1.64 | 92% | 326-295 (52.5%) | 324-297 (52.2%) |
| MKT Tier 1 | 87 | -0.13 | 14% | +1.68 | 86% | 50-37 (57.5%) | 49-38 (56.3%) |
| TOTAL-MKT | 446 | +0.02 | 16% | +2.00 | 87% | 227-219 (50.9%) | 229-217 (51.3%) |
| FADE home fav 7+ | 572 | +0.51 | 49% | +0.53 | 52% | 285-287 (49.8%) | 301-271 (52.6%) |
| ROT (opponent of a team missing a core player) | 388 | +0.09 | 32% | +0.07 | 33% | 192-196 (49.5%) | 194-194 (50.0%) |
| FAT (opponent of the tired team) | 122 | -0.22 | 25% | -0.30 | 32% | 68-54 (55.7%) | 64-58 (52.5%) |
| ALT (home team at altitude) | 39 | +0.41 | 33% | +0.41 | 51% | 22-17 (56.4%) | 22-17 (56.4%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 173 | -0.09 | 29% | +2.17 | 88% | 96-77 (55.5%) | 94-79 (54.3%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 291 | +0.82 | 56% | +0.13 | 39% | 151-140 (51.9%) | 156-135 (53.6%) |
| MKT + FIRST-MOVE same side | 117 | -0.08 | 21% | +2.47 | 91% | 68-49 (58.1%) | 66-51 (56.4%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 268 | +0.29 | 37% | +0.28 | 44% | 143-125 (53.4%) | 147-121 (54.9%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 358 | +0.10 | 24% | +0.22 | 41% | 194-164 (54.2%) | 199-159 (55.6%) |
| FAST-OVER: over in FAST-pace games (tracked) | 276 | -0.20 | 37% | +0.00 | 44% | 148-128 (53.6%) | 143-133 (51.8%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 324 | +0.19 | 24% | -0.93 | 19% | 174-150 (53.7%) | 178-146 (54.9%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 816-742 (52.4%) · conference games 76-61 (55.5%) · non-conference 740-681 (52.1%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
