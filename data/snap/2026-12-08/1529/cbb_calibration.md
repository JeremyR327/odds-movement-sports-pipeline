# CBB calibration, season to date — 1138 games graded (updated 2026-12-08 15:31 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.52 (n=1091) | 9.80 (n=142) | 9.47 (n=501) | 9.49 (n=448) |
| Opener | 9.70 (n=1058) | 9.99 (n=138) | 9.73 (n=488) | 9.59 (n=432) |
| Torvik | 12.52 (n=1135) | 11.62 (n=143) | 13.53 (n=530) | 11.63 (n=462) |
| TeamRankings | 11.57 (n=1075) | 10.41 (n=143) | 12.17 (n=499) | 11.26 (n=433) |
| BPI | 9.86 (n=1093) | 10.01 (n=142) | 9.96 (n=503) | 9.70 (n=448) |
| Model consensus | 11.52 (n=1138) | 10.57 (n=143) | 12.36 (n=532) | 10.84 (n=463) |
| Fair line | 9.66 (n=1091) | 9.92 (n=142) | 9.69 (n=501) | 9.56 (n=448) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 76-76 (50.0%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 68-67 (50.4%)
- CHECK flags (edge 5+, usually data problems): 8-9 (47.1%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 29-18 (61.7%)
- MKT flags, all tiers: 183-142 (56.3%)
- FADE (away side vs a home favorite of 7+): 173-151 (53.4%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 94-93 (50.3%)
- Baseline, every game's Under vs the closing total: 549-541 (50.4%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 72-93
- Pace SLOW games, Under vs the closing total: 87-87
- Pace CLASH games, Under vs the closing total: 24-22
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 25-30
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 312-286
- Totals MAE: Torvik 13.68 (n=1135) · TR projection 11.75 (n=33) vs closing total 12.14 (n=1090)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 211 | +0.63 | 41% | -0.26 | 35% | 102-108 (48.6%) | 104-106 (49.5%) |
| MKT (all tiers) | 398 | -0.03 | 13% | +1.73 | 93% | 223-175 (56.0%) | 221-177 (55.5%) |
| MKT Tier 1 | 60 | -0.08 | 13% | +1.80 | 85% | 36-24 (60.0%) | 35-25 (58.3%) |
| TOTAL-MKT | 291 | +0.02 | 15% | +2.06 | 87% | 148-143 (50.9%) | 150-141 (51.5%) |
| FADE home fav 7+ | 338 | +0.65 | 53% | +0.71 | 57% | 178-160 (52.7%) | 188-150 (55.6%) |
| ROT (opponent of a team missing a core player) | 236 | +0.07 | 32% | +0.05 | 32% | 115-121 (48.7%) | 117-119 (49.6%) |
| FAT (opponent of the tired team) | 93 | -0.13 | 26% | -0.27 | 32% | 51-42 (54.8%) | 49-44 (52.7%) |
| ALT (home team at altitude) | 21 | +0.33 | 24% | +0.11 | 42% | 14-7 (66.7%) | 14-7 (66.7%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 105 | +0.07 | 32% | +2.30 | 87% | 58-47 (55.2%) | 57-48 (54.3%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 180 | +0.82 | 57% | +0.09 | 38% | 100-80 (55.6%) | 103-77 (57.2%) |
| MKT + FIRST-MOVE same side | 69 | -0.03 | 20% | +2.71 | 91% | 43-26 (62.3%) | 42-27 (60.9%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 171 | +0.43 | 41% | +0.40 | 47% | 94-77 (55.0%) | 97-74 (56.7%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 252 | +0.18 | 25% | +0.29 | 42% | 139-113 (55.2%) | 145-107 (57.5%) |
| FAST-OVER: over in FAST-pace games (tracked) | 174 | -0.60 | 30% | -0.35 | 39% | 97-77 (55.7%) | 91-83 (52.3%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 208 | +0.15 | 22% | -1.05 | 18% | 107-101 (51.4%) | 110-98 (52.9%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 588-502 (53.9%) · conference games 44-36 (55.0%) · non-conference 544-466 (53.9%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
