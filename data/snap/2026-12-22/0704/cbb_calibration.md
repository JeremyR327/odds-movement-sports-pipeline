# CBB calibration, season to date — 1675 games graded (updated 2026-12-22 07:04 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.59 (n=1606) | 9.70 (n=210) | 9.74 (n=750) | 9.39 (n=646) |
| Opener | 9.73 (n=1568) | 9.71 (n=205) | 9.94 (n=735) | 9.50 (n=628) |
| Torvik | 12.50 (n=1672) | 11.10 (n=211) | 13.95 (n=796) | 11.20 (n=665) |
| TeamRankings | 11.74 (n=1585) | 9.99 (n=211) | 12.78 (n=751) | 11.07 (n=623) |
| BPI | 9.94 (n=1608) | 9.77 (n=210) | 10.21 (n=752) | 9.69 (n=646) |
| Model consensus | 11.66 (n=1675) | 10.15 (n=211) | 12.93 (n=798) | 10.61 (n=666) |
| Fair line | 9.75 (n=1606) | 9.74 (n=210) | 9.95 (n=750) | 9.51 (n=646) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 98-99 (49.7%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 88-89 (49.7%)
- CHECK flags (edge 5+, usually data problems): 10-10 (50.0%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 40-30 (57.1%)
- MKT flags, all tiers: 275-243 (53.1%)
- FADE (away side vs a home favorite of 7+): 289-283 (50.5%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 149-145 (50.7%)
- Baseline, every game's Under vs the closing total: 810-795 (50.5%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 124-145
- Pace SLOW games, Under vs the closing total: 124-138
- Pace CLASH games, Under vs the closing total: 49-46
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 40-47
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 418-395
- Totals MAE: Torvik 13.77 (n=1672) · TR projection 11.75 (n=33) vs closing total 12.40 (n=1605)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 292 | +0.64 | 43% | -0.33 | 34% | 144-147 (49.5%) | 149-142 (51.2%) |
| MKT (all tiers) | 641 | -0.04 | 13% | +1.64 | 92% | 340-301 (53.0%) | 338-303 (52.7%) |
| MKT Tier 1 | 90 | -0.12 | 13% | +1.67 | 87% | 52-38 (57.8%) | 51-39 (56.7%) |
| TOTAL-MKT | 457 | +0.03 | 16% | +2.00 | 88% | 230-227 (50.3%) | 233-224 (51.0%) |
| FADE home fav 7+ | 594 | +0.52 | 49% | +0.54 | 53% | 297-297 (50.0%) | 313-281 (52.7%) |
| ROT (opponent of a team missing a core player) | 403 | +0.11 | 33% | +0.10 | 34% | 198-205 (49.1%) | 200-203 (49.6%) |
| FAT (opponent of the tired team) | 124 | -0.22 | 25% | -0.30 | 31% | 68-56 (54.8%) | 64-60 (51.6%) |
| ALT (home team at altitude) | 40 | +0.38 | 32% | +0.42 | 53% | 23-17 (57.5%) | 23-17 (57.5%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 178 | -0.07 | 30% | +2.19 | 89% | 98-80 (55.1%) | 96-82 (53.9%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 299 | +0.83 | 56% | +0.15 | 39% | 155-144 (51.8%) | 161-138 (53.8%) |
| MKT + FIRST-MOVE same side | 122 | -0.07 | 20% | +2.48 | 92% | 70-52 (57.4%) | 68-54 (55.7%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 277 | +0.31 | 38% | +0.29 | 45% | 147-130 (53.1%) | 151-126 (54.5%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 369 | +0.10 | 24% | +0.23 | 41% | 199-170 (53.9%) | 204-165 (55.3%) |
| FAST-OVER: over in FAST-pace games (tracked) | 286 | -0.17 | 38% | +0.01 | 45% | 153-133 (53.5%) | 148-138 (51.7%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 339 | +0.19 | 24% | -0.94 | 19% | 178-161 (52.5%) | 182-157 (53.7%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 839-766 (52.3%) · conference games 78-66 (54.2%) · non-conference 761-700 (52.1%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
