# CBB calibration, season to date — 1235 games graded (updated 2026-12-11 13:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.49 (n=1184) | 9.96 (n=151) | 9.41 (n=547) | 9.43 (n=486) |
| Opener | 9.65 (n=1151) | 10.13 (n=147) | 9.63 (n=534) | 9.53 (n=470) |
| Torvik | 12.43 (n=1232) | 11.71 (n=152) | 13.45 (n=578) | 11.46 (n=502) |
| TeamRankings | 11.49 (n=1167) | 10.48 (n=152) | 12.08 (n=544) | 11.13 (n=471) |
| BPI | 9.82 (n=1186) | 10.11 (n=151) | 9.91 (n=549) | 9.62 (n=486) |
| Model consensus | 11.42 (n=1235) | 10.64 (n=152) | 12.24 (n=580) | 10.71 (n=503) |
| Fair line | 9.62 (n=1184) | 10.06 (n=151) | 9.63 (n=547) | 9.48 (n=486) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 82-80 (50.6%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 73-70 (51.0%)
- CHECK flags (edge 5+, usually data problems): 9-10 (47.4%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 30-18 (62.5%)
- MKT flags, all tiers: 201-163 (55.2%)
- FADE (away side vs a home favorite of 7+): 191-179 (51.6%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 108-106 (50.5%)
- Baseline, every game's Under vs the closing total: 605-578 (51.1%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 84-96
- Pace SLOW games, Under vs the closing total: 94-94
- Pace CLASH games, Under vs the closing total: 31-28
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 28-35
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 344-309
- Totals MAE: Torvik 13.65 (n=1232) · TR projection 11.75 (n=33) vs closing total 12.10 (n=1183)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 231 | +0.64 | 42% | -0.26 | 35% | 114-116 (49.6%) | 118-112 (51.3%) |
| MKT (all tiers) | 450 | -0.03 | 13% | +1.72 | 92% | 246-204 (54.7%) | 244-206 (54.2%) |
| MKT Tier 1 | 62 | -0.08 | 13% | +1.77 | 85% | 37-25 (59.7%) | 36-26 (58.1%) |
| TOTAL-MKT | 334 | +0.02 | 15% | +2.03 | 87% | 168-166 (50.3%) | 169-165 (50.6%) |
| FADE home fav 7+ | 386 | +0.66 | 53% | +0.70 | 56% | 197-189 (51.0%) | 210-176 (54.4%) |
| ROT (opponent of a team missing a core player) | 258 | +0.08 | 32% | +0.07 | 32% | 128-130 (49.6%) | 129-129 (50.0%) |
| FAT (opponent of the tired team) | 104 | -0.15 | 26% | -0.27 | 31% | 57-47 (54.8%) | 53-51 (51.0%) |
| ALT (home team at altitude) | 26 | +0.31 | 23% | +0.21 | 42% | 15-11 (57.7%) | 15-11 (57.7%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 119 | +0.01 | 32% | +2.25 | 87% | 67-52 (56.3%) | 66-53 (55.5%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 196 | +0.84 | 58% | +0.16 | 39% | 108-88 (55.1%) | 110-86 (56.1%) |
| MKT + FIRST-MOVE same side | 78 | -0.03 | 22% | +2.68 | 92% | 47-31 (60.3%) | 46-32 (59.0%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 186 | +0.43 | 40% | +0.40 | 47% | 103-83 (55.4%) | 107-79 (57.5%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 272 | +0.17 | 25% | +0.28 | 42% | 149-123 (54.8%) | 156-116 (57.4%) |
| FAST-OVER: over in FAST-pace games (tracked) | 189 | -0.46 | 32% | -0.24 | 41% | 100-89 (52.9%) | 95-94 (50.3%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 245 | +0.15 | 22% | -1.01 | 19% | 127-118 (51.8%) | 130-115 (53.1%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 634-549 (53.6%) · conference games 49-39 (55.7%) · non-conference 585-510 (53.4%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
