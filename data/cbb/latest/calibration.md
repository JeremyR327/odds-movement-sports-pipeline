# CBB calibration, season to date — 887 games graded (updated 2026-12-02 17:44 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.68 (n=848) | 9.29 (n=116) | 9.90 (n=390) | 9.57 (n=342) |
| Opener | 9.89 (n=819) | 9.55 (n=112) | 10.20 (n=379) | 9.66 (n=328) |
| Torvik | 12.70 (n=884) | 11.33 (n=117) | 13.83 (n=413) | 11.83 (n=354) |
| TeamRankings | 11.52 (n=840) | 10.04 (n=117) | 12.29 (n=392) | 11.14 (n=331) |
| BPI | 9.94 (n=849) | 9.53 (n=116) | 10.30 (n=391) | 9.66 (n=342) |
| Model consensus | 11.61 (n=887) | 10.18 (n=117) | 12.60 (n=415) | 10.92 (n=355) |
| Fair line | 9.76 (n=848) | 9.46 (n=116) | 10.08 (n=390) | 9.50 (n=342) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 68-60 (53.1%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 62-54 (53.4%)
- CHECK flags (edge 5+, usually data problems): 6-6 (50.0%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 25-14 (64.1%)
- MKT flags, all tiers: 141-105 (57.3%)
- FADE (away side vs a home favorite of 7+): 124-104 (54.4%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 65-68 (48.9%)
- Baseline, every game's Under vs the closing total: 418-429 (49.4%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 47-66
- Pace SLOW games, Under vs the closing total: 54-61
- Pace CLASH games, Under vs the closing total: 15-17
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 18-21
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 250-230
- Totals MAE: Torvik 14.51 (n=884) · TR projection 12.71 (n=34) vs closing total 12.94 (n=847)
- TR projected margin MAE (Tier 1-type games only): 8.72 (n=34) vs closing line 8.59 (n=34)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close | Record at the flag's number |
|---|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 173 | +0.63 | 40% | -0.20 | 35% | 87-85 (50.6%) | 61-51 (54.5%) |
| MKT (all tiers) | 307 | -0.04 | 13% | +1.77 | 92% | 176-131 (57.3%) | 37-30 (55.2%) |
| MKT Tier 1 | 51 | -0.14 | 12% | +1.71 | 82% | 32-19 (62.7%) | 5-5 (50.0%) |
| TOTAL-MKT | 217 | +0.07 | 15% | +2.20 | 87% | 111-106 (51.2%) | 37-24 (60.7%) |
| FADE home fav 7+ | 239 | +0.66 | 55% | +0.82 | 59% | 130-109 (54.4%) | 31-29 (51.7%) |
| ROT (opponent of a team missing a core player) | 166 | +0.12 | 33% | +0.08 | 33% | 77-89 (46.4%) | 10-7 (58.8%) |
| FAT (opponent of the tired team) | 75 | -0.08 | 25% | -0.28 | 30% | 41-34 (54.7%) | 3-5 (37.5%) |
| ALT (home team at altitude) | 9 | +0.56 | 33% | +0.00 | 44% | 6-3 (66.7%) | 2-0 (100.0%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 75 | +0.15 | 32% | +2.35 | 85% | 44-31 (58.7%) | 4-3 (57.1%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 154 | +1.64 | 63% | -0.07 | 36% | 78-76 (50.6%) | 5-9 (35.7%) |
| MKT + FIRST-MOVE same side | 51 | -0.14 | 16% | +2.78 | 90% | 35-16 (68.6%) | 3-3 (50.0%) |
| AWAY-DOG +3 to +10, night-before number (tracked) | 18 | +0.33 | 33% | +0.28 | 44% | 9-9 (50.0%) | 10-8 (55.6%) |
| AWAY-DOG +3 to +10, game-day morning number (tracked) | 77 | +0.04 | 17% | -0.02 | 32% | 45-32 (58.4%) | 47-30 (61.0%) |
| FAST-OVER: over in FAST-pace games (tracked) | 8 | -2.00 | 25% | -2.75 | 12% | 3-5 (37.5%) | 2-6 (25.0%) |
| PIN-LEAD: DK number toward Pinnacle's side (tracked) | 14 | +0.50 | 50% | -0.71 | 36% | 8-6 (57.1%) | 9-5 (64.3%) |

Away-team baseline vs the closing line (any away-side family must beat this): all 466-381 (55.0%) · conference games 0-0 · non-conference 466-381 (55.0%)

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
