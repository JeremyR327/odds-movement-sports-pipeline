# CBB calibration, season to date — 1221 games graded (updated 2026-12-10 22:41 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.49 (n=1170) | 9.96 (n=150) | 9.38 (n=540) | 9.46 (n=480) |
| Opener | 9.66 (n=1137) | 10.13 (n=146) | 9.62 (n=527) | 9.55 (n=464) |
| Torvik | 12.44 (n=1218) | 11.68 (n=151) | 13.46 (n=571) | 11.50 (n=496) |
| TeamRankings | 11.49 (n=1153) | 10.47 (n=151) | 12.10 (n=537) | 11.13 (n=465) |
| BPI | 9.82 (n=1172) | 10.10 (n=150) | 9.90 (n=542) | 9.66 (n=480) |
| Model consensus | 11.43 (n=1221) | 10.63 (n=151) | 12.25 (n=573) | 10.73 (n=497) |
| Fair line | 9.63 (n=1170) | 10.05 (n=150) | 9.61 (n=540) | 9.51 (n=480) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 80-80 (50.0%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 71-70 (50.4%)
- CHECK flags (edge 5+, usually data problems): 9-10 (47.4%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 30-18 (62.5%)
- MKT flags, all tiers: 199-160 (55.4%)
- FADE (away side vs a home favorite of 7+): 189-174 (52.1%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 108-102 (51.4%)
- Baseline, every game's Under vs the closing total: 597-572 (51.1%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 82-96
- Pace SLOW games, Under vs the closing total: 93-92
- Pace CLASH games, Under vs the closing total: 29-26
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 28-33
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 337-304
- Totals MAE: Torvik 13.66 (n=1218) · TR projection 11.75 (n=33) vs closing total 12.13 (n=1169)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 229 | +0.65 | 42% | -0.23 | 36% | 112-116 (49.1%) | 116-112 (50.9%) |
| MKT (all tiers) | 443 | -0.02 | 13% | +1.70 | 92% | 244-199 (55.1%) | 242-201 (54.6%) |
| MKT Tier 1 | 62 | -0.08 | 13% | +1.77 | 85% | 37-25 (59.7%) | 36-26 (58.1%) |
| TOTAL-MKT | 324 | +0.02 | 15% | +2.04 | 87% | 165-159 (50.9%) | 167-157 (51.5%) |
| FADE home fav 7+ | 379 | +0.66 | 53% | +0.71 | 56% | 195-184 (51.5%) | 208-171 (54.9%) |
| ROT (opponent of a team missing a core player) | 255 | +0.09 | 32% | +0.08 | 33% | 127-128 (49.8%) | 128-127 (50.2%) |
| FAT (opponent of the tired team) | 102 | -0.15 | 26% | -0.29 | 31% | 55-47 (53.9%) | 51-51 (50.0%) |
| ALT (home team at altitude) | 25 | +0.20 | 20% | +0.04 | 39% | 15-10 (60.0%) | 15-10 (60.0%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 115 | +0.03 | 32% | +2.25 | 87% | 66-49 (57.4%) | 65-50 (56.5%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 191 | +0.82 | 58% | +0.11 | 39% | 107-84 (56.0%) | 109-82 (57.1%) |
| MKT + FIRST-MOVE same side | 75 | -0.01 | 21% | +2.68 | 92% | 47-28 (62.7%) | 46-29 (61.3%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 184 | +0.45 | 41% | +0.42 | 47% | 102-82 (55.4%) | 106-78 (57.6%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 270 | +0.17 | 26% | +0.29 | 42% | 148-122 (54.8%) | 155-115 (57.4%) |
| FAST-OVER: over in FAST-pace games (tracked) | 187 | -0.49 | 32% | -0.25 | 41% | 100-87 (53.5%) | 95-92 (50.8%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 240 | +0.15 | 22% | -1.03 | 18% | 125-115 (52.1%) | 128-112 (53.3%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 628-541 (53.7%) · conference games 49-39 (55.7%) · non-conference 579-502 (53.6%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
