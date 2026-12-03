# CBB calibration, season to date — 877 games graded (updated 2026-12-02 19:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.68 (n=838) | 9.32 (n=115) | 9.85 (n=385) | 9.60 (n=338) |
| Opener | 9.89 (n=809) | 9.58 (n=111) | 10.16 (n=374) | 9.69 (n=324) |
| Torvik | 12.73 (n=874) | 11.41 (n=116) | 13.85 (n=408) | 11.87 (n=350) |
| TeamRankings | 11.55 (n=831) | 10.08 (n=116) | 12.29 (n=387) | 11.21 (n=328) |
| BPI | 9.95 (n=839) | 9.57 (n=115) | 10.28 (n=386) | 9.71 (n=338) |
| Model consensus | 11.64 (n=877) | 10.24 (n=116) | 12.61 (n=410) | 10.97 (n=351) |
| Fair line | 9.76 (n=838) | 9.49 (n=115) | 10.05 (n=385) | 9.53 (n=338) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 67-60 (52.8%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 61-54 (53.0%)
- CHECK flags (edge 5+, usually data problems): 6-6 (50.0%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 25-14 (64.1%)
- MKT flags, all tiers: 139-104 (57.2%)
- FADE (away side vs a home favorite of 7+): 122-102 (54.5%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 63-64 (49.6%)
- Baseline, every game's Under vs the closing total: 415-422 (49.6%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 46-63
- Pace SLOW games, Under vs the closing total: 53-60
- Pace CLASH games, Under vs the closing total: 15-16
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 17-20
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 246-227
- Totals MAE: Torvik 14.13 (n=874) · TR projection 11.75 (n=33) vs closing total 12.52 (n=837)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 171 | +0.63 | 40% | -0.21 | 35% | 85-85 (50.0%) | 73-68 (51.8%) |
| MKT (all tiers) | 303 | -0.04 | 13% | +1.77 | 92% | 174-129 (57.4%) | 98-78 (55.7%) |
| MKT Tier 1 | 51 | -0.14 | 12% | +1.71 | 82% | 32-19 (62.7%) | 17-8 (68.0%) |
| TOTAL-MKT | 209 | +0.08 | 15% | +2.21 | 87% | 109-100 (52.2%) | 75-68 (52.4%) |
| FADE home fav 7+ | 235 | +0.66 | 55% | +0.83 | 60% | 128-107 (54.5%) | 75-70 (51.7%) |
| ROT (opponent of a team missing a core player) | 162 | +0.12 | 33% | +0.07 | 33% | 74-88 (45.7%) | 39-44 (47.0%) |
| FAT (opponent of the tired team) | 73 | -0.08 | 26% | -0.26 | 31% | 40-33 (54.8%) | 21-15 (58.3%) |
| ALT (home team at altitude) | 9 | +0.56 | 33% | +0.00 | 44% | 6-3 (66.7%) | 4-0 (100.0%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 74 | +0.14 | 31% | +2.34 | 85% | 44-30 (59.5%) | 20-13 (60.6%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 134 | +0.85 | 59% | +0.02 | 37% | 70-64 (52.2%) | 36-26 (58.1%) |
| MKT + FIRST-MOVE same side | 50 | -0.16 | 14% | +2.78 | 90% | 35-15 (70.0%) | 14-6 (70.0%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 51 | +0.33 | 35% | +0.20 | 39% | 28-23 (54.9%) | 29-22 (56.9%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 126 | +0.05 | 17% | +0.01 | 31% | 73-53 (57.9%) | 76-50 (60.3%) |
| FAST-OVER: over in FAST-pace games (tracked) | 67 | -0.51 | 30% | -0.25 | 40% | 35-32 (52.2%) | 34-33 (50.7%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 74 | +0.01 | 16% | -1.47 | 14% | 45-29 (60.8%) | 46-28 (62.2%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 459-378 (54.8%) · conference games 0-0 · non-conference 459-378 (54.8%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
