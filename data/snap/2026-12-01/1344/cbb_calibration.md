# CBB calibration, season to date — 840 games graded (updated 2026-12-01 13:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.78 (n=804) | 9.52 (n=105) | 9.99 (n=369) | 9.63 (n=330) |
| Opener | 10.00 (n=777) | 9.76 (n=103) | 10.32 (n=358) | 9.71 (n=316) |
| Torvik | 12.76 (n=837) | 11.52 (n=106) | 13.91 (n=390) | 11.83 (n=341) |
| TeamRankings | 11.60 (n=794) | 10.41 (n=106) | 12.28 (n=370) | 11.19 (n=318) |
| BPI | 10.08 (n=805) | 9.96 (n=105) | 10.43 (n=370) | 9.72 (n=330) |
| Model consensus | 11.71 (n=840) | 10.59 (n=106) | 12.68 (n=392) | 10.94 (n=342) |
| Fair line | 9.87 (n=804) | 9.78 (n=105) | 10.20 (n=369) | 9.54 (n=330) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 66-59 (52.8%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 60-54 (52.6%)
- CHECK flags (edge 5+, usually data problems): 6-5 (54.5%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 23-10 (69.7%)
- MKT flags, all tiers: 127-92 (58.0%)
- FADE (away side vs a home favorite of 7+): 112-91 (55.2%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 55-64 (46.2%)
- Baseline, every game's Under vs the closing total: 394-409 (49.1%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 42-63
- Pace SLOW games, Under vs the closing total: 50-57
- Pace CLASH games, Under vs the closing total: 14-16
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 17-20
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 244-218
- Totals MAE: Torvik 14.79 (n=837) · TR projection 12.71 (n=34) vs closing total 13.29 (n=803)
- TR projected margin MAE (Tier 1-type games only): 8.72 (n=34) vs closing line 8.59 (n=34)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close |
|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 164 | +0.60 | 38% | -0.29 | 34% | 83-80 (50.9%) |
| MKT (all tiers) | 276 | -0.04 | 13% | +1.77 | 92% | 160-116 (58.0%) |
| MKT Tier 1 | 44 | -0.14 | 14% | +1.80 | 82% | 30-14 (68.2%) |
| TOTAL-MKT | 198 | +0.06 | 14% | +2.13 | 86% | 97-101 (49.0%) |
| FADE home fav 7+ | 214 | +0.63 | 55% | +0.80 | 59% | 118-96 (55.1%) |
| ROT (opponent of a team missing a core player) | 149 | +0.17 | 34% | +0.14 | 34% | 66-83 (44.3%) |
| FAT (opponent of the tired team) | 67 | -0.06 | 25% | -0.29 | 30% | 38-29 (56.7%) |
| ALT (home team at altitude) | 7 | +0.57 | 29% | +0.00 | 43% | 4-3 (57.1%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 68 | +0.09 | 29% | +2.26 | 84% | 40-28 (58.8%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 140 | +1.69 | 63% | -0.13 | 35% | 73-67 (52.1%) |

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
