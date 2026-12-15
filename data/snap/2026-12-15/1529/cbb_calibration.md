# CBB calibration, season to date — 1377 games graded (updated 2026-12-15 15:31 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.47 (n=1319) | 9.77 (n=180) | 9.41 (n=606) | 9.43 (n=533) |
| Opener | 9.62 (n=1285) | 9.95 (n=176) | 9.61 (n=593) | 9.52 (n=516) |
| Torvik | 12.51 (n=1374) | 11.43 (n=181) | 13.79 (n=643) | 11.38 (n=550) |
| TeamRankings | 11.56 (n=1303) | 10.11 (n=181) | 12.37 (n=605) | 11.12 (n=517) |
| BPI | 9.80 (n=1321) | 9.84 (n=180) | 9.94 (n=608) | 9.62 (n=533) |
| Model consensus | 11.54 (n=1377) | 10.30 (n=181) | 12.60 (n=645) | 10.69 (n=551) |
| Fair line | 9.62 (n=1319) | 9.85 (n=180) | 9.65 (n=606) | 9.50 (n=533) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 87-85 (50.6%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 78-75 (51.0%)
- CHECK flags (edge 5+, usually data problems): 9-10 (47.4%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 35-22 (61.4%)
- MKT flags, all tiers: 222-185 (54.5%)
- FADE (away side vs a home favorite of 7+): 216-210 (50.7%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 123-119 (50.8%)
- Baseline, every game's Under vs the closing total: 670-648 (50.8%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 96-111
- Pace SLOW games, Under vs the closing total: 103-112
- Pace CLASH games, Under vs the closing total: 37-38
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 31-39
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 362-333
- Totals MAE: Torvik 13.68 (n=1374) · TR projection 11.75 (n=33) vs closing total 12.20 (n=1318)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 248 | +0.64 | 42% | -0.29 | 36% | 122-125 (49.4%) | 127-120 (51.4%) |
| MKT (all tiers) | 504 | -0.03 | 13% | +1.69 | 92% | 274-230 (54.4%) | 272-232 (54.0%) |
| MKT Tier 1 | 76 | -0.16 | 13% | +1.67 | 84% | 46-30 (60.5%) | 45-31 (59.2%) |
| TOTAL-MKT | 377 | +0.02 | 15% | +2.01 | 87% | 194-183 (51.5%) | 195-182 (51.7%) |
| FADE home fav 7+ | 443 | +0.58 | 51% | +0.60 | 54% | 222-221 (50.1%) | 236-207 (53.3%) |
| ROT (opponent of a team missing a core player) | 308 | +0.07 | 32% | +0.05 | 33% | 149-159 (48.4%) | 150-158 (48.7%) |
| FAT (opponent of the tired team) | 111 | -0.14 | 27% | -0.25 | 32% | 63-48 (56.8%) | 59-52 (53.2%) |
| ALT (home team at altitude) | 32 | +0.44 | 31% | +0.40 | 50% | 18-14 (56.2%) | 18-14 (56.2%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 143 | -0.04 | 29% | +2.22 | 88% | 80-63 (55.9%) | 79-64 (55.2%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 216 | +0.85 | 57% | +0.15 | 39% | 117-99 (54.2%) | 121-95 (56.0%) |
| MKT + FIRST-MOVE same side | 93 | -0.06 | 20% | +2.55 | 91% | 56-37 (60.2%) | 55-38 (59.1%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 212 | +0.39 | 40% | +0.34 | 46% | 114-98 (53.8%) | 118-94 (55.7%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 300 | +0.13 | 24% | +0.27 | 42% | 163-137 (54.3%) | 169-131 (56.3%) |
| FAST-OVER: over in FAST-pace games (tracked) | 222 | -0.30 | 36% | -0.10 | 43% | 119-103 (53.6%) | 114-108 (51.4%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 273 | +0.16 | 22% | -1.00 | 18% | 146-127 (53.5%) | 149-124 (54.6%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 695-623 (52.7%) · conference games 53-43 (55.2%) · non-conference 642-580 (52.5%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
