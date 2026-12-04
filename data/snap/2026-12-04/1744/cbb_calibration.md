# CBB calibration, season to date — 960 games graded (updated 2026-12-04 17:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.67 (n=918) | 9.63 (n=121) | 9.65 (n=425) | 9.70 (n=372) |
| Opener | 9.86 (n=886) | 9.84 (n=117) | 9.90 (n=412) | 9.83 (n=357) |
| Torvik | 12.76 (n=957) | 11.65 (n=122) | 13.81 (n=451) | 11.87 (n=384) |
| TeamRankings | 11.66 (n=908) | 10.30 (n=122) | 12.33 (n=426) | 11.34 (n=360) |
| BPI | 9.94 (n=920) | 9.83 (n=121) | 10.08 (n=427) | 9.81 (n=372) |
| Model consensus | 11.67 (n=960) | 10.47 (n=122) | 12.57 (n=453) | 10.99 (n=385) |
| Fair line | 9.73 (n=918) | 9.75 (n=121) | 9.81 (n=425) | 9.63 (n=372) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 72-63 (53.3%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 64-56 (53.3%)
- CHECK flags (edge 5+, usually data problems): 8-7 (53.3%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 26-16 (61.9%)
- MKT flags, all tiers: 154-123 (55.6%)
- FADE (away side vs a home favorite of 7+): 136-120 (53.1%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 75-76 (49.7%)
- Baseline, every game's Under vs the closing total: 454-463 (49.5%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 53-78
- Pace SLOW games, Under vs the closing total: 65-70
- Pace CLASH games, Under vs the closing total: 19-16
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 19-23
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 269-243
- Totals MAE: Torvik 13.75 (n=957) · TR projection 11.75 (n=33) vs closing total 12.16 (n=917)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 183 | +0.61 | 40% | -0.19 | 35% | 92-90 (50.5%) | 94-88 (51.6%) |
| MKT (all tiers) | 343 | -0.03 | 13% | +1.76 | 93% | 190-153 (55.4%) | 190-153 (55.4%) |
| MKT Tier 1 | 54 | -0.11 | 13% | +1.74 | 83% | 33-21 (61.1%) | 32-22 (59.3%) |
| TOTAL-MKT | 242 | +0.07 | 16% | +2.16 | 87% | 124-118 (51.2%) | 126-116 (52.1%) |
| FADE home fav 7+ | 268 | +0.65 | 55% | +0.81 | 60% | 141-127 (52.6%) | 148-120 (55.2%) |
| ROT (opponent of a team missing a core player) | 185 | +0.12 | 34% | +0.07 | 34% | 87-98 (47.0%) | 89-96 (48.1%) |
| FAT (opponent of the tired team) | 81 | -0.07 | 27% | -0.24 | 32% | 46-35 (56.8%) | 44-37 (54.3%) |
| ALT (home team at altitude) | 14 | +0.29 | 21% | -0.08 | 42% | 9-5 (64.3%) | 9-5 (64.3%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 82 | +0.06 | 32% | +2.24 | 84% | 46-36 (56.1%) | 45-37 (54.9%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 155 | +0.83 | 58% | +0.08 | 39% | 82-73 (52.9%) | 85-70 (54.8%) |
| MKT + FIRST-MOVE same side | 56 | -0.12 | 18% | +2.66 | 89% | 36-20 (64.3%) | 35-21 (62.5%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 117 | +0.33 | 38% | +0.42 | 48% | 64-53 (54.7%) | 67-50 (57.3%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 195 | +0.10 | 25% | +0.29 | 42% | 109-86 (55.9%) | 114-81 (58.5%) |
| FAST-OVER: over in FAST-pace games (tracked) | 140 | -0.76 | 29% | -0.62 | 36% | 82-58 (58.6%) | 77-63 (55.0%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 177 | +0.11 | 20% | -1.11 | 18% | 98-79 (55.4%) | 101-76 (57.1%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 496-421 (54.1%) · conference games 15-14 (51.7%) · non-conference 481-407 (54.2%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
