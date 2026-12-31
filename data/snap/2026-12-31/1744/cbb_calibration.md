# CBB calibration, season to date — 1877 games graded (updated 2026-12-31 17:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.47 (n=1795) | 9.54 (n=229) | 9.61 (n=862) | 9.27 (n=704) |
| Opener | 9.60 (n=1757) | 9.55 (n=224) | 9.81 (n=847) | 9.37 (n=686) |
| Torvik | 12.42 (n=1874) | 11.46 (n=232) | 13.74 (n=917) | 11.07 (n=725) |
| TeamRankings | 11.71 (n=1773) | 10.01 (n=231) | 12.70 (n=865) | 11.01 (n=677) |
| BPI | 9.84 (n=1797) | 9.67 (n=229) | 10.09 (n=864) | 9.59 (n=704) |
| Model consensus | 11.63 (n=1877) | 10.42 (n=232) | 12.82 (n=919) | 10.51 (n=726) |
| Fair line | 9.64 (n=1795) | 9.59 (n=229) | 9.83 (n=862) | 9.43 (n=704) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 105-110 (48.8%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 95-99 (49.0%)
- CHECK flags (edge 5+, usually data problems): 10-11 (47.6%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 46-32 (59.0%)
- MKT flags, all tiers: 317-273 (53.7%)
- FADE (away side vs a home favorite of 7+): 346-338 (50.6%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 172-168 (50.6%)
- Baseline, every game's Under vs the closing total: 901-893 (50.2%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 141-162
- Pace SLOW games, Under vs the closing total: 140-159
- Pace CLASH games, Under vs the closing total: 52-52
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 45-50
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 464-441
- Totals MAE: Torvik 13.70 (n=1874) · TR projection 11.75 (n=33) vs closing total 12.39 (n=1794)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 323 | +0.63 | 43% | -0.42 | 33% | 155-167 (48.1%) | 161-161 (50.0%) |
| MKT (all tiers) | 741 | -0.04 | 12% | +1.61 | 92% | 390-351 (52.6%) | 388-353 (52.4%) |
| MKT Tier 1 | 102 | -0.11 | 14% | +1.61 | 86% | 59-43 (57.8%) | 58-44 (56.9%) |
| TOTAL-MKT | 525 | +0.05 | 17% | +2.05 | 88% | 264-261 (50.3%) | 267-258 (50.9%) |
| FADE home fav 7+ | 709 | +0.48 | 48% | +0.46 | 51% | 354-355 (49.9%) | 372-337 (52.5%) |
| ROT (opponent of a team missing a core player) | 457 | +0.10 | 33% | +0.11 | 35% | 223-234 (48.8%) | 226-231 (49.5%) |
| FAT (opponent of the tired team) | 137 | -0.23 | 24% | -0.29 | 30% | 73-64 (53.3%) | 67-70 (48.9%) |
| ALT (home team at altitude) | 44 | +0.36 | 32% | +0.43 | 52% | 27-17 (61.4%) | 27-17 (61.4%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 205 | -0.10 | 27% | +2.19 | 90% | 113-92 (55.1%) | 110-95 (53.7%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 360 | +0.83 | 57% | +0.11 | 39% | 188-172 (52.2%) | 195-165 (54.2%) |
| MKT + FIRST-MOVE same side | 144 | -0.07 | 18% | +2.44 | 93% | 82-62 (56.9%) | 80-64 (55.6%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 314 | +0.25 | 36% | +0.25 | 43% | 162-152 (51.6%) | 165-149 (52.5%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 406 | +0.08 | 24% | +0.21 | 41% | 213-193 (52.5%) | 217-189 (53.4%) |
| FAST-OVER: over in FAST-pace games (tracked) | 322 | -0.17 | 38% | +0.00 | 44% | 170-152 (52.8%) | 166-156 (51.6%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 385 | +0.21 | 24% | -0.95 | 18% | 205-180 (53.2%) | 209-176 (54.3%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 930-864 (51.8%) · conference games 104-103 (50.2%) · non-conference 826-761 (52.0%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
