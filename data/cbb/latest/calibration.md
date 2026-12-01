# CBB calibration, season to date — 830 games graded (updated 2026-11-30 22:41 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.79 (n=794) | 9.52 (n=105) | 10.00 (n=366) | 9.64 (n=323) |
| Opener | 10.01 (n=767) | 9.76 (n=103) | 10.34 (n=355) | 9.71 (n=309) |
| Torvik | 12.79 (n=827) | 11.52 (n=106) | 13.90 (n=387) | 11.90 (n=334) |
| TeamRankings | 11.61 (n=785) | 10.41 (n=106) | 12.31 (n=367) | 11.19 (n=312) |
| BPI | 10.11 (n=795) | 9.96 (n=105) | 10.43 (n=367) | 9.79 (n=323) |
| Model consensus | 11.75 (n=830) | 10.59 (n=106) | 12.69 (n=389) | 11.02 (n=335) |
| Fair line | 9.89 (n=794) | 9.78 (n=105) | 10.21 (n=366) | 9.57 (n=323) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 66-59 (52.8%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 60-54 (52.6%)
- CHECK flags (edge 5+, usually data problems): 6-5 (54.5%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 23-10 (69.7%)
- MKT flags, all tiers: 125-91 (57.9%)
- FADE (away side vs a home favorite of 7+): 107-88 (54.9%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 54-62 (46.6%)
- Baseline, every game's Under vs the closing total: 391-402 (49.3%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 41-63
- Pace SLOW games, Under vs the closing total: 50-53
- Pace CLASH games, Under vs the closing total: 13-15
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 17-20
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 242-217
- Totals MAE: Torvik 14.80 (n=827) · TR projection 12.71 (n=34) vs closing total 13.27 (n=793)
- TR projected margin MAE (Tier 1-type games only): 8.72 (n=34) vs closing line 8.59 (n=34)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close |
|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 161 | +0.57 | 37% | -0.32 | 33% | 81-79 (50.6%) |
| MKT (all tiers) | 270 | -0.04 | 13% | +1.79 | 92% | 156-114 (57.8%) |
| MKT Tier 1 | 44 | -0.14 | 14% | +1.80 | 82% | 30-14 (68.2%) |
| TOTAL-MKT | 191 | +0.05 | 13% | +2.15 | 87% | 94-97 (49.2%) |
| FADE home fav 7+ | 206 | +0.65 | 55% | +0.83 | 60% | 113-93 (54.9%) |
| ROT (opponent of a team missing a core player) | 147 | +0.18 | 34% | +0.15 | 34% | 65-82 (44.2%) |
| FAT (opponent of the tired team) | 65 | -0.05 | 25% | -0.27 | 31% | 37-28 (56.9%) |
| ALT (home team at altitude) | 7 | +0.57 | 29% | +0.00 | 43% | 4-3 (57.1%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 64 | +0.20 | 31% | +2.39 | 86% | 37-27 (57.8%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 138 | +1.70 | 62% | -0.14 | 35% | 73-65 (52.9%) |

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
