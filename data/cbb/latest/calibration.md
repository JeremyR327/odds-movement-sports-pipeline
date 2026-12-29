# CBB calibration, season to date — 1776 games graded (updated 2026-12-29 13:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.49 (n=1699) | 9.66 (n=217) | 9.61 (n=808) | 9.29 (n=674) |
| Opener | 9.64 (n=1661) | 9.67 (n=212) | 9.82 (n=793) | 9.41 (n=656) |
| Torvik | 12.43 (n=1773) | 11.44 (n=220) | 13.75 (n=859) | 11.11 (n=694) |
| TeamRankings | 11.69 (n=1679) | 10.11 (n=219) | 12.66 (n=811) | 11.01 (n=649) |
| BPI | 9.85 (n=1701) | 9.77 (n=217) | 10.07 (n=810) | 9.62 (n=674) |
| Model consensus | 11.63 (n=1776) | 10.53 (n=220) | 12.79 (n=861) | 10.54 (n=695) |
| Fair line | 9.66 (n=1699) | 9.70 (n=217) | 9.81 (n=808) | 9.45 (n=674) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 101-104 (49.3%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 91-93 (49.5%)
- CHECK flags (edge 5+, usually data problems): 10-11 (47.6%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 42-31 (57.5%)
- MKT flags, all tiers: 297-256 (53.7%)
- FADE (away side vs a home favorite of 7+): 324-310 (51.1%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 160-160 (50.0%)
- Baseline, every game's Under vs the closing total: 858-840 (50.5%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 132-155
- Pace SLOW games, Under vs the closing total: 133-148
- Pace CLASH games, Under vs the closing total: 50-49
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 42-50
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 441-414
- Totals MAE: Torvik 13.70 (n=1773) · TR projection 11.75 (n=33) vs closing total 12.40 (n=1698)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 308 | +0.64 | 44% | -0.39 | 33% | 151-156 (49.2%) | 157-150 (51.1%) |
| MKT (all tiers) | 687 | -0.03 | 12% | +1.63 | 92% | 365-322 (53.1%) | 363-324 (52.8%) |
| MKT Tier 1 | 95 | -0.12 | 14% | +1.63 | 86% | 54-41 (56.8%) | 53-42 (55.8%) |
| TOTAL-MKT | 493 | +0.05 | 16% | +2.04 | 88% | 245-248 (49.7%) | 248-245 (50.3%) |
| FADE home fav 7+ | 658 | +0.49 | 48% | +0.50 | 52% | 332-326 (50.5%) | 350-308 (53.2%) |
| ROT (opponent of a team missing a core player) | 438 | +0.10 | 32% | +0.09 | 34% | 214-224 (48.9%) | 217-221 (49.5%) |
| FAT (opponent of the tired team) | 135 | -0.24 | 24% | -0.30 | 30% | 72-63 (53.3%) | 66-69 (48.9%) |
| ALT (home team at altitude) | 42 | +0.36 | 31% | +0.40 | 50% | 25-17 (59.5%) | 25-17 (59.5%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 192 | -0.08 | 29% | +2.19 | 90% | 106-86 (55.2%) | 103-89 (53.6%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 322 | +0.82 | 56% | +0.10 | 39% | 165-157 (51.2%) | 172-150 (53.4%) |
| MKT + FIRST-MOVE same side | 134 | -0.04 | 19% | +2.47 | 93% | 77-57 (57.5%) | 75-59 (56.0%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 292 | +0.28 | 38% | +0.28 | 45% | 152-140 (52.1%) | 155-137 (53.1%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 384 | +0.08 | 23% | +0.22 | 41% | 204-180 (53.1%) | 208-176 (54.2%) |
| FAST-OVER: over in FAST-pace games (tracked) | 306 | -0.16 | 38% | +0.01 | 44% | 163-143 (53.3%) | 159-147 (52.0%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 359 | +0.19 | 24% | -0.95 | 18% | 189-170 (52.6%) | 193-166 (53.8%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 887-811 (52.2%) · conference games 82-73 (52.9%) · non-conference 805-738 (52.2%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
