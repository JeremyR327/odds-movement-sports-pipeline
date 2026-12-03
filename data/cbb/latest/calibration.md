# CBB calibration, season to date — 936 games graded (updated 2026-12-03 17:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.70 (n=895) | 9.63 (n=121) | 9.72 (n=412) | 9.70 (n=362) |
| Opener | 9.88 (n=864) | 9.84 (n=117) | 9.98 (n=399) | 9.79 (n=348) |
| Torvik | 12.74 (n=933) | 11.65 (n=122) | 13.80 (n=437) | 11.86 (n=374) |
| TeamRankings | 11.63 (n=887) | 10.30 (n=122) | 12.26 (n=414) | 11.36 (n=351) |
| BPI | 9.96 (n=897) | 9.83 (n=121) | 10.17 (n=414) | 9.77 (n=362) |
| Model consensus | 11.64 (n=936) | 10.47 (n=122) | 12.53 (n=439) | 10.97 (n=375) |
| Fair line | 9.76 (n=895) | 9.75 (n=121) | 9.90 (n=412) | 9.60 (n=362) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 71-61 (53.8%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 64-54 (54.2%)
- CHECK flags (edge 5+, usually data problems): 7-7 (50.0%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 26-16 (61.9%)
- MKT flags, all tiers: 148-119 (55.4%)
- FADE (away side vs a home favorite of 7+): 134-116 (53.6%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 71-72 (49.7%)
- Baseline, every game's Under vs the closing total: 448-446 (50.1%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 51-73
- Pace SLOW games, Under vs the closing total: 64-66
- Pace CLASH games, Under vs the closing total: 18-16
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 18-23
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 262-240
- Totals MAE: Torvik 13.83 (n=933) · TR projection 11.75 (n=33) vs closing total 12.27 (n=894)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 180 | +0.63 | 40% | -0.17 | 35% | 91-88 (50.8%) | 93-86 (52.0%) |
| MKT (all tiers) | 328 | -0.03 | 13% | +1.76 | 93% | 183-145 (55.8%) | 182-146 (55.5%) |
| MKT Tier 1 | 54 | -0.11 | 13% | +1.74 | 83% | 33-21 (61.1%) | 32-22 (59.3%) |
| TOTAL-MKT | 230 | +0.10 | 16% | +2.20 | 87% | 119-111 (51.7%) | 121-109 (52.6%) |
| FADE home fav 7+ | 261 | +0.64 | 55% | +0.81 | 60% | 139-122 (53.3%) | 144-117 (55.2%) |
| ROT (opponent of a team missing a core player) | 179 | +0.15 | 34% | +0.09 | 34% | 84-95 (46.9%) | 87-92 (48.6%) |
| FAT (opponent of the tired team) | 79 | -0.06 | 27% | -0.26 | 32% | 46-33 (58.2%) | 44-35 (55.7%) |
| ALT (home team at altitude) | 12 | +0.42 | 25% | +0.00 | 45% | 8-4 (66.7%) | 8-4 (66.7%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 80 | +0.06 | 31% | +2.25 | 84% | 45-35 (56.2%) | 44-36 (55.0%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 149 | +0.84 | 58% | +0.05 | 38% | 80-69 (53.7%) | 83-66 (55.7%) |
| MKT + FIRST-MOVE same side | 55 | -0.16 | 16% | +2.65 | 89% | 36-19 (65.5%) | 35-20 (63.6%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 110 | +0.34 | 38% | +0.42 | 46% | 61-49 (55.5%) | 63-47 (57.3%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 189 | +0.09 | 24% | +0.26 | 40% | 108-81 (57.1%) | 111-78 (58.7%) |
| FAST-OVER: over in FAST-pace games (tracked) | 133 | -0.81 | 28% | -0.69 | 36% | 77-56 (57.9%) | 73-60 (54.9%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 168 | +0.09 | 20% | -1.08 | 19% | 92-76 (54.8%) | 95-73 (56.5%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 485-409 (54.3%) · conference games 8-7 (53.3%) · non-conference 477-402 (54.3%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
