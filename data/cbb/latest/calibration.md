# CBB calibration, season to date — 1918 games graded (updated 2027-01-01 07:04 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.45 (n=1836) | 9.50 (n=231) | 9.58 (n=876) | 9.28 (n=729) |
| Opener | 9.59 (n=1797) | 9.53 (n=226) | 9.77 (n=861) | 9.39 (n=710) |
| Torvik | 12.38 (n=1915) | 11.45 (n=234) | 13.68 (n=931) | 11.05 (n=750) |
| TeamRankings | 11.66 (n=1810) | 9.98 (n=233) | 12.65 (n=878) | 10.97 (n=699) |
| BPI | 9.84 (n=1838) | 9.65 (n=231) | 10.08 (n=878) | 9.61 (n=729) |
| Model consensus | 11.59 (n=1918) | 10.40 (n=234) | 12.77 (n=933) | 10.51 (n=751) |
| Fair line | 9.63 (n=1836) | 9.57 (n=231) | 9.81 (n=876) | 9.45 (n=729) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 105-111 (48.6%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 95-100 (48.7%)
- CHECK flags (edge 5+, usually data problems): 10-11 (47.6%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 47-32 (59.5%)
- MKT flags, all tiers: 325-275 (54.2%)
- FADE (away side vs a home favorite of 7+): 355-343 (50.9%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 176-171 (50.7%)
- Baseline, every game's Under vs the closing total: 924-911 (50.4%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 151-165
- Pace SLOW games, Under vs the closing total: 143-161
- Pace CLASH games, Under vs the closing total: 54-56
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 45-53
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 470-450
- Totals MAE: Torvik 13.73 (n=1915) · TR projection 11.75 (n=33) vs closing total 12.43 (n=1835)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 324 | +0.63 | 43% | -0.42 | 33% | 155-168 (48.0%) | 161-162 (49.8%) |
| MKT (all tiers) | 753 | -0.04 | 12% | +1.60 | 92% | 399-354 (53.0%) | 397-356 (52.7%) |
| MKT Tier 1 | 103 | -0.12 | 14% | +1.62 | 86% | 60-43 (58.3%) | 59-44 (57.3%) |
| TOTAL-MKT | 542 | +0.04 | 17% | +2.03 | 88% | 273-269 (50.4%) | 276-266 (50.9%) |
| FADE home fav 7+ | 725 | +0.48 | 47% | +0.46 | 50% | 364-361 (50.2%) | 383-342 (52.8%) |
| ROT (opponent of a team missing a core player) | 466 | +0.10 | 33% | +0.11 | 35% | 228-238 (48.9%) | 231-235 (49.6%) |
| FAT (opponent of the tired team) | 137 | -0.23 | 24% | -0.29 | 30% | 73-64 (53.3%) | 67-70 (48.9%) |
| ALT (home team at altitude) | 46 | +0.39 | 35% | +0.45 | 55% | 28-18 (60.9%) | 28-18 (60.9%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 207 | -0.10 | 27% | +2.19 | 90% | 115-92 (55.6%) | 112-95 (54.1%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 375 | +0.84 | 57% | +0.09 | 39% | 193-182 (51.5%) | 201-174 (53.6%) |
| MKT + FIRST-MOVE same side | 146 | -0.08 | 18% | +2.44 | 93% | 84-62 (57.5%) | 82-64 (56.2%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 337 | +0.25 | 37% | +0.25 | 43% | 174-163 (51.6%) | 179-158 (53.1%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 427 | +0.07 | 23% | +0.21 | 41% | 224-203 (52.5%) | 229-198 (53.6%) |
| FAST-OVER: over in FAST-pace games (tracked) | 335 | -0.20 | 37% | -0.01 | 43% | 173-162 (51.6%) | 169-166 (50.4%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 395 | +0.21 | 24% | -0.94 | 18% | 210-185 (53.2%) | 214-181 (54.2%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 954-881 (52.0%) · conference games 123-117 (51.2%) · non-conference 831-764 (52.1%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
