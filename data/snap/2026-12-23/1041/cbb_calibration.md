# CBB calibration, season to date — 1748 games graded (updated 2026-12-23 10:41 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.51 (n=1679) | 9.69 (n=213) | 9.63 (n=797) | 9.32 (n=669) |
| Opener | 9.65 (n=1641) | 9.71 (n=208) | 9.82 (n=782) | 9.44 (n=651) |
| Torvik | 12.34 (n=1745) | 11.08 (n=214) | 13.65 (n=843) | 11.13 (n=688) |
| TeamRankings | 11.62 (n=1652) | 9.99 (n=214) | 12.52 (n=795) | 11.04 (n=643) |
| BPI | 9.87 (n=1681) | 9.78 (n=213) | 10.09 (n=799) | 9.65 (n=669) |
| Model consensus | 11.53 (n=1748) | 10.15 (n=214) | 12.67 (n=845) | 10.56 (n=689) |
| Fair line | 9.68 (n=1679) | 9.74 (n=213) | 9.82 (n=797) | 9.48 (n=669) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 100-102 (49.5%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 90-92 (49.5%)
- CHECK flags (edge 5+, usually data problems): 10-10 (50.0%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 41-31 (56.9%)
- MKT flags, all tiers: 291-254 (53.4%)
- FADE (away side vs a home favorite of 7+): 317-303 (51.1%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 157-155 (50.3%)
- Baseline, every game's Under vs the closing total: 849-829 (50.6%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 131-153
- Pace SLOW games, Under vs the closing total: 133-147
- Pace CLASH games, Under vs the closing total: 50-48
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 42-49
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 436-410
- Totals MAE: Torvik 13.73 (n=1745) · TR projection 11.75 (n=33) vs closing total 12.42 (n=1678)
- TR projected margin MAE (Tier 1-type games only): 8.82 (n=33) vs closing line 8.65 (n=33)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 305 | +0.66 | 44% | -0.35 | 34% | 150-154 (49.3%) | 156-148 (51.3%) |
| MKT (all tiers) | 673 | -0.04 | 12% | +1.63 | 93% | 358-315 (53.2%) | 356-317 (52.9%) |
| MKT Tier 1 | 92 | -0.12 | 13% | +1.65 | 87% | 53-39 (57.6%) | 52-40 (56.5%) |
| TOTAL-MKT | 480 | +0.04 | 16% | +2.02 | 88% | 239-241 (49.8%) | 242-238 (50.4%) |
| FADE home fav 7+ | 644 | +0.49 | 48% | +0.50 | 52% | 325-319 (50.5%) | 342-302 (53.1%) |
| ROT (opponent of a team missing a core player) | 432 | +0.09 | 32% | +0.08 | 34% | 213-219 (49.3%) | 215-217 (49.8%) |
| FAT (opponent of the tired team) | 133 | -0.23 | 24% | -0.29 | 31% | 71-62 (53.4%) | 66-67 (49.6%) |
| ALT (home team at altitude) | 42 | +0.36 | 31% | +0.40 | 50% | 25-17 (59.5%) | 25-17 (59.5%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 185 | -0.10 | 29% | +2.17 | 89% | 100-85 (54.1%) | 98-87 (53.0%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 317 | +0.83 | 56% | +0.13 | 39% | 164-153 (51.7%) | 171-146 (53.9%) |
| MKT + FIRST-MOVE same side | 128 | -0.07 | 19% | +2.44 | 92% | 72-56 (56.2%) | 70-58 (54.7%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 291 | +0.29 | 38% | +0.28 | 44% | 151-140 (51.9%) | 155-136 (53.3%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 382 | +0.09 | 24% | +0.23 | 41% | 202-180 (52.9%) | 207-175 (54.2%) |
| FAST-OVER: over in FAST-pace games (tracked) | 301 | -0.17 | 38% | +0.01 | 44% | 161-140 (53.5%) | 156-145 (51.8%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 354 | +0.19 | 23% | -0.95 | 18% | 187-167 (52.8%) | 191-163 (54.0%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 876-802 (52.2%) · conference games 82-70 (53.9%) · non-conference 794-732 (52.0%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
