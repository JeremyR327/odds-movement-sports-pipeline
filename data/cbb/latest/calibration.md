# CBB calibration, season to date — 871 games graded (updated 2026-12-02 22:41 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.70 (n=832) | 9.32 (n=115) | 9.88 (n=381) | 9.62 (n=336) |
| Opener | 9.90 (n=803) | 9.58 (n=111) | 10.17 (n=370) | 9.70 (n=322) |
| Torvik | 12.77 (n=868) | 11.41 (n=116) | 13.94 (n=404) | 11.87 (n=348) |
| TeamRankings | 11.59 (n=826) | 10.08 (n=116) | 12.35 (n=383) | 11.23 (n=327) |
| BPI | 9.98 (n=833) | 9.57 (n=115) | 10.33 (n=382) | 9.71 (n=336) |
| Model consensus | 11.67 (n=871) | 10.24 (n=116) | 12.68 (n=406) | 10.98 (n=349) |
| Fair line | 9.78 (n=832) | 9.49 (n=115) | 10.08 (n=381) | 9.53 (n=336) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 66-59 (52.8%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 60-53 (53.1%)
- CHECK flags (edge 5+, usually data problems): 6-6 (50.0%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 25-14 (64.1%)
- MKT flags, all tiers: 137-103 (57.1%)
- FADE (away side vs a home favorite of 7+): 120-101 (54.3%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 62-64 (49.2%)
- Baseline, every game's Under vs the closing total: 414-417 (49.8%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 46-62
- Pace SLOW games, Under vs the closing total: 53-60
- Pace CLASH games, Under vs the closing total: 15-16
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 17-20
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 244-225
- Totals MAE: Torvik 13.88 (n=868) · TR projection 11.75 (n=33) vs closing total 12.24 (n=831)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 169 | +0.64 | 40% | -0.14 | 36% | 84-84 (50.0%) | 86-82 (51.2%) |
| MKT (all tiers) | 299 | -0.04 | 13% | +1.76 | 92% | 171-128 (57.2%) | 170-129 (56.9%) |
| MKT Tier 1 | 51 | -0.14 | 12% | +1.71 | 82% | 32-19 (62.7%) | 31-20 (60.8%) |
| TOTAL-MKT | 208 | +0.08 | 15% | +2.22 | 86% | 108-100 (51.9%) | 110-98 (52.9%) |
| FADE home fav 7+ | 231 | +0.65 | 55% | +0.80 | 59% | 125-106 (54.1%) | 129-102 (55.8%) |
| ROT (opponent of a team missing a core player) | 162 | +0.12 | 33% | +0.07 | 33% | 74-88 (45.7%) | 77-85 (47.5%) |
| FAT (opponent of the tired team) | 72 | -0.07 | 26% | -0.27 | 31% | 40-32 (55.6%) | 38-34 (52.8%) |
| ALT (home team at altitude) | 9 | +0.56 | 33% | +0.00 | 44% | 6-3 (66.7%) | 6-3 (66.7%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 72 | +0.11 | 29% | +2.31 | 85% | 42-30 (58.3%) | 41-31 (56.9%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 133 | +0.87 | 59% | +0.05 | 37% | 70-63 (52.6%) | 73-60 (54.9%) |
| MKT + FIRST-MOVE same side | 48 | -0.17 | 15% | +2.75 | 90% | 33-15 (68.8%) | 32-16 (66.7%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 91 | +0.36 | 37% | +0.38 | 45% | 54-37 (59.3%) | 55-36 (60.4%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 170 | +0.08 | 22% | +0.20 | 38% | 102-68 (60.0%) | 104-66 (61.2%) |
| FAST-OVER: over in FAST-pace games (tracked) | 117 | -0.79 | 29% | -0.73 | 34% | 66-51 (56.4%) | 63-54 (53.8%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 149 | +0.07 | 19% | -1.19 | 17% | 83-66 (55.7%) | 85-64 (57.0%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 455-376 (54.8%) · conference games 0-0 · non-conference 455-376 (54.8%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
