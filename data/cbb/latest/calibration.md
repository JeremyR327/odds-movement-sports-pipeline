# CBB calibration, season to date — 1089 games graded (updated 2026-12-06 07:04 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.52 (n=1045) | 9.71 (n=136) | 9.54 (n=480) | 9.44 (n=429) |
| Opener | 9.70 (n=1012) | 9.90 (n=132) | 9.80 (n=467) | 9.53 (n=413) |
| Torvik | 12.48 (n=1086) | 11.61 (n=137) | 13.51 (n=508) | 11.58 (n=441) |
| TeamRankings | 11.53 (n=1030) | 10.33 (n=137) | 12.23 (n=480) | 11.11 (n=413) |
| BPI | 9.83 (n=1047) | 9.90 (n=136) | 9.96 (n=482) | 9.65 (n=429) |
| Model consensus | 11.48 (n=1089) | 10.50 (n=137) | 12.39 (n=510) | 10.73 (n=442) |
| Fair line | 9.64 (n=1045) | 9.83 (n=136) | 9.72 (n=480) | 9.48 (n=429) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 74-73 (50.3%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 66-65 (50.4%)
- CHECK flags (edge 5+, usually data problems): 8-8 (50.0%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 28-18 (60.9%)
- MKT flags, all tiers: 174-136 (56.1%)
- FADE (away side vs a home favorite of 7+): 160-139 (53.5%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 89-87 (50.6%)
- Baseline, every game's Under vs the closing total: 530-514 (50.8%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 69-91
- Pace SLOW games, Under vs the closing total: 80-79
- Pace CLASH games, Under vs the closing total: 23-20
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 23-28
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 304-269
- Totals MAE: Torvik 13.63 (n=1086) · TR projection 11.75 (n=33) vs closing total 12.14 (n=1044)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 202 | +0.62 | 41% | -0.26 | 34% | 98-103 (48.8%) | 100-101 (49.8%) |
| MKT (all tiers) | 378 | -0.02 | 12% | +1.74 | 93% | 211-167 (55.8%) | 210-168 (55.6%) |
| MKT Tier 1 | 59 | -0.08 | 14% | +1.81 | 85% | 35-24 (59.3%) | 34-25 (57.6%) |
| TOTAL-MKT | 273 | +0.03 | 15% | +2.11 | 87% | 142-131 (52.0%) | 144-129 (52.7%) |
| FADE home fav 7+ | 313 | +0.66 | 53% | +0.71 | 57% | 165-148 (52.7%) | 174-139 (55.6%) |
| ROT (opponent of a team missing a core player) | 226 | +0.06 | 31% | +0.04 | 33% | 108-118 (47.8%) | 110-116 (48.7%) |
| FAT (opponent of the tired team) | 90 | -0.14 | 26% | -0.29 | 31% | 49-41 (54.4%) | 47-43 (52.2%) |
| ALT (home team at altitude) | 20 | +0.25 | 20% | +0.00 | 39% | 13-7 (65.0%) | 13-7 (65.0%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 96 | +0.08 | 32% | +2.31 | 85% | 54-42 (56.2%) | 53-43 (55.2%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 174 | +0.84 | 57% | +0.11 | 39% | 96-78 (55.2%) | 99-75 (56.9%) |
| MKT + FIRST-MOVE same side | 63 | -0.10 | 17% | +2.71 | 90% | 40-23 (63.5%) | 39-24 (61.9%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 162 | +0.46 | 42% | +0.42 | 48% | 86-76 (53.1%) | 90-72 (55.6%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 243 | +0.20 | 26% | +0.30 | 43% | 131-112 (53.9%) | 137-106 (56.4%) |
| FAST-OVER: over in FAST-pace games (tracked) | 169 | -0.63 | 30% | -0.38 | 39% | 95-74 (56.2%) | 89-80 (52.7%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 199 | +0.13 | 21% | -1.09 | 18% | 105-94 (52.8%) | 108-91 (54.3%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 559-485 (53.5%) · conference games 36-32 (52.9%) · non-conference 523-453 (53.6%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
