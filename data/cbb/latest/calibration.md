# CBB calibration, season to date — 1250 games graded (updated 2026-12-12 07:04 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.47 (n=1198) | 10.08 (n=153) | 9.38 (n=554) | 9.37 (n=491) |
| Opener | 9.63 (n=1165) | 10.24 (n=149) | 9.60 (n=541) | 9.48 (n=475) |
| Torvik | 12.46 (n=1247) | 11.82 (n=154) | 13.53 (n=586) | 11.41 (n=507) |
| TeamRankings | 11.51 (n=1182) | 10.57 (n=154) | 12.15 (n=552) | 11.07 (n=476) |
| BPI | 9.81 (n=1200) | 10.22 (n=153) | 9.90 (n=556) | 9.57 (n=491) |
| Model consensus | 11.44 (n=1250) | 10.74 (n=154) | 12.31 (n=588) | 10.65 (n=508) |
| Fair line | 9.61 (n=1198) | 10.17 (n=153) | 9.61 (n=554) | 9.44 (n=491) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 82-82 (50.0%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 73-72 (50.3%)
- CHECK flags (edge 5+, usually data problems): 9-10 (47.4%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 31-18 (63.3%)
- MKT flags, all tiers: 207-165 (55.6%)
- FADE (away side vs a home favorite of 7+): 194-184 (51.3%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 112-107 (51.1%)
- Baseline, every game's Under vs the closing total: 609-588 (50.9%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 85-98
- Pace SLOW games, Under vs the closing total: 94-98
- Pace CLASH games, Under vs the closing total: 32-28
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 28-35
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 345-315
- Totals MAE: Torvik 13.72 (n=1247) · TR projection 11.75 (n=33) vs closing total 12.16 (n=1197)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 234 | +0.64 | 42% | -0.27 | 35% | 114-119 (48.9%) | 119-114 (51.1%) |
| MKT (all tiers) | 460 | -0.03 | 13% | +1.71 | 92% | 253-207 (55.0%) | 251-209 (54.6%) |
| MKT Tier 1 | 63 | -0.08 | 13% | +1.76 | 86% | 38-25 (60.3%) | 37-26 (58.7%) |
| TOTAL-MKT | 341 | +0.02 | 15% | +2.01 | 87% | 173-168 (50.7%) | 174-167 (51.0%) |
| FADE home fav 7+ | 394 | +0.66 | 53% | +0.69 | 56% | 200-194 (50.8%) | 214-180 (54.3%) |
| ROT (opponent of a team missing a core player) | 260 | +0.07 | 32% | +0.06 | 32% | 129-131 (49.6%) | 130-130 (50.0%) |
| FAT (opponent of the tired team) | 106 | -0.14 | 26% | -0.26 | 31% | 58-48 (54.7%) | 54-52 (50.9%) |
| ALT (home team at altitude) | 26 | +0.31 | 23% | +0.21 | 42% | 15-11 (57.7%) | 15-11 (57.7%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 123 | +0.00 | 31% | +2.25 | 88% | 70-53 (56.9%) | 69-54 (56.1%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 197 | +0.85 | 58% | +0.17 | 39% | 108-89 (54.8%) | 110-87 (55.8%) |
| MKT + FIRST-MOVE same side | 82 | -0.02 | 21% | +2.66 | 93% | 50-32 (61.0%) | 49-33 (59.8%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 187 | +0.43 | 41% | +0.41 | 47% | 104-83 (55.6%) | 108-79 (57.8%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 274 | +0.17 | 25% | +0.30 | 42% | 151-123 (55.1%) | 158-116 (57.7%) |
| FAST-OVER: over in FAST-pace games (tracked) | 192 | -0.46 | 32% | -0.24 | 41% | 102-90 (53.1%) | 97-95 (50.5%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 247 | +0.15 | 22% | -1.02 | 18% | 128-119 (51.8%) | 131-116 (53.0%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 640-557 (53.5%) · conference games 50-39 (56.2%) · non-conference 590-518 (53.2%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
