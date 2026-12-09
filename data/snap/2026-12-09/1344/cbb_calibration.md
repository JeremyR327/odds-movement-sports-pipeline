# CBB calibration, season to date — 1181 games graded (updated 2026-12-09 13:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.48 (n=1133) | 9.73 (n=146) | 9.46 (n=522) | 9.43 (n=465) |
| Opener | 9.65 (n=1100) | 9.92 (n=142) | 9.69 (n=509) | 9.52 (n=449) |
| Torvik | 12.45 (n=1178) | 11.60 (n=147) | 13.46 (n=551) | 11.56 (n=480) |
| TeamRankings | 11.48 (n=1116) | 10.30 (n=147) | 12.06 (n=519) | 11.19 (n=450) |
| BPI | 9.83 (n=1135) | 9.93 (n=146) | 9.94 (n=524) | 9.67 (n=465) |
| Model consensus | 11.43 (n=1181) | 10.48 (n=147) | 12.25 (n=553) | 10.79 (n=481) |
| Fair line | 9.62 (n=1133) | 9.85 (n=146) | 9.67 (n=522) | 9.50 (n=465) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 77-78 (49.7%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 69-69 (50.0%)
- CHECK flags (edge 5+, usually data problems): 8-9 (47.1%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 29-18 (61.7%)
- MKT flags, all tiers: 189-154 (55.1%)
- FADE (away side vs a home favorite of 7+): 180-167 (51.9%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 102-97 (51.3%)
- Baseline, every game's Under vs the closing total: 576-556 (50.9%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 77-94
- Pace SLOW games, Under vs the closing total: 92-88
- Pace CLASH games, Under vs the closing total: 26-25
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 28-31
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 327-294
- Totals MAE: Torvik 13.69 (n=1178) · TR projection 11.75 (n=33) vs closing total 12.17 (n=1132)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 222 | +0.67 | 43% | -0.21 | 36% | 108-113 (48.9%) | 111-110 (50.2%) |
| MKT (all tiers) | 421 | -0.02 | 13% | +1.72 | 93% | 230-191 (54.6%) | 227-194 (53.9%) |
| MKT Tier 1 | 60 | -0.08 | 13% | +1.80 | 85% | 36-24 (60.0%) | 35-25 (58.3%) |
| TOTAL-MKT | 306 | +0.03 | 15% | +2.07 | 88% | 158-148 (51.6%) | 160-146 (52.3%) |
| FADE home fav 7+ | 362 | +0.68 | 54% | +0.73 | 57% | 186-176 (51.4%) | 198-164 (54.7%) |
| ROT (opponent of a team missing a core player) | 248 | +0.07 | 32% | +0.05 | 33% | 123-125 (49.6%) | 124-124 (50.0%) |
| FAT (opponent of the tired team) | 97 | -0.11 | 27% | -0.25 | 32% | 53-44 (54.6%) | 50-47 (51.5%) |
| ALT (home team at altitude) | 22 | +0.32 | 23% | +0.10 | 40% | 14-8 (63.6%) | 14-8 (63.6%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 110 | +0.06 | 33% | +2.30 | 87% | 61-49 (55.5%) | 60-50 (54.5%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 187 | +0.81 | 57% | +0.08 | 38% | 104-83 (55.6%) | 106-81 (56.7%) |
| MKT + FIRST-MOVE same side | 73 | -0.03 | 21% | +2.68 | 92% | 45-28 (61.6%) | 44-29 (60.3%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 179 | +0.41 | 40% | +0.39 | 46% | 98-81 (54.7%) | 102-77 (57.0%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 264 | +0.16 | 25% | +0.29 | 42% | 145-119 (54.9%) | 152-112 (57.6%) |
| FAST-OVER: over in FAST-pace games (tracked) | 180 | -0.55 | 31% | -0.31 | 40% | 98-82 (54.4%) | 92-88 (51.1%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 224 | +0.15 | 22% | -1.03 | 19% | 115-109 (51.3%) | 118-106 (52.7%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 608-524 (53.7%) · conference games 47-36 (56.6%) · non-conference 561-488 (53.5%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
