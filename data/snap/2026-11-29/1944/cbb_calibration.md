# CBB calibration, season to date — 783 games graded (updated 2026-11-29 19:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.86 (n=749) | 9.58 (n=103) | 10.18 (n=345) | 9.59 (n=301) |
| Opener | 10.08 (n=722) | 9.79 (n=101) | 10.51 (n=334) | 9.69 (n=287) |
| Torvik | 12.91 (n=780) | 11.59 (n=104) | 14.16 (n=365) | 11.89 (n=311) |
| TeamRankings | 11.67 (n=743) | 10.44 (n=104) | 12.55 (n=348) | 11.07 (n=291) |
| BPI | 10.20 (n=750) | 9.98 (n=103) | 10.65 (n=346) | 9.75 (n=301) |
| Model consensus | 11.85 (n=783) | 10.63 (n=104) | 12.96 (n=367) | 10.96 (n=312) |
| Fair line | 9.96 (n=749) | 9.81 (n=103) | 10.40 (n=345) | 9.51 (n=301) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 65-58 (52.8%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 59-53 (52.7%)
- CHECK flags (edge 5+, usually data problems): 6-5 (54.5%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 22-10 (68.8%)
- MKT flags, all tiers: 116-82 (58.6%)
- FADE (away side vs a home favorite of 7+): 93-80 (53.8%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 51-57 (47.2%)
- Baseline, every game's Under vs the closing total: 374-374 (50.0%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 38-57
- Pace SLOW games, Under vs the closing total: 47-45
- Pace CLASH games, Under vs the closing total: 13-14
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 14-19
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 233-201
- Totals MAE: Torvik 14.66 (n=780) · TR projection 12.71 (n=34) vs closing total 13.17 (n=748)
- TR projected margin MAE (Tier 1-type games only): 8.72 (n=34) vs closing line 8.59 (n=34)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close |
|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 157 | +0.55 | 36% | -0.30 | 33% | 79-77 (50.6%) |
| MKT (all tiers) | 246 | -0.04 | 13% | +1.77 | 92% | 142-104 (57.7%) |
| MKT Tier 1 | 43 | -0.14 | 14% | +1.70 | 81% | 29-14 (67.4%) |
| TOTAL-MKT | 181 | +0.06 | 13% | +2.15 | 87% | 90-91 (49.7%) |
| FADE home fav 7+ | 182 | +0.66 | 56% | +0.80 | 59% | 98-84 (53.8%) |
| ROT (opponent of a team missing a core player) | 131 | +0.17 | 34% | +0.15 | 34% | 59-72 (45.0%) |
| FAT (opponent of the tired team) | 54 | -0.09 | 24% | -0.36 | 30% | 31-23 (57.4%) |
| ALT (home team at altitude) | 6 | +0.67 | 33% | +0.17 | 50% | 3-3 (50.0%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 58 | +0.12 | 29% | +2.28 | 84% | 33-25 (56.9%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 115 | +1.90 | 63% | -0.17 | 35% | 65-50 (56.5%) |

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
