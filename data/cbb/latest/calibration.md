# CBB calibration, season to date — 895 games graded (updated 2026-12-02 10:41 ET)

Mean absolute error vs the final margin; lower is better. The closing line is the benchmark to beat.

| Predictor | All | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| Closing line | 9.72 (n=856) | 9.35 (n=118) | 9.90 (n=394) | 9.64 (n=344) |
| Opener | 9.94 (n=827) | 9.61 (n=114) | 10.20 (n=383) | 9.74 (n=330) |
| Torvik | 12.69 (n=892) | 11.33 (n=119) | 13.80 (n=417) | 11.86 (n=356) |
| TeamRankings | 11.53 (n=847) | 10.09 (n=119) | 12.24 (n=395) | 11.21 (n=333) |
| BPI | 9.97 (n=857) | 9.57 (n=118) | 10.30 (n=395) | 9.73 (n=344) |
| Model consensus | 11.63 (n=895) | 10.22 (n=119) | 12.59 (n=419) | 10.97 (n=357) |
| Fair line | 9.80 (n=856) | 9.52 (n=118) | 10.09 (n=394) | 9.56 (n=344) |

Records vs the closing line (break-even at -110 is 52.4%):
- All model flags (any tier, as logged): 68-60 (53.1%)
- EDGE flags (Tier 2-3, edge 3-5 pts; from Nov 16): 62-54 (53.4%)
- CHECK flags (edge 5+, usually data problems): 6-6 (50.0%)
- MKT flags, Tier 1 (RLM, or sharp money + steam): 25-14 (64.1%)
- MKT flags, all tiers: 141-106 (57.1%)
- FADE (away side vs a home favorite of 7+): 125-105 (54.3%)
- TOTAL-MKT flags (total RLM, or sharp money + same-way move; from Nov 18): 65-68 (48.9%)
- Baseline, every game's Under vs the closing total: 421-434 (49.2%) (a TOTAL family must beat this)
- Pace FAST games, Under vs the closing total: 47-66
- Pace SLOW games, Under vs the closing total: 54-62
- Pace CLASH games, Under vs the closing total: 15-17
- TOTAL-MKT agreeing with pace (Under + SLOW, Over + FAST): 18-21
- Retired model-total rule (stand-in total 4+ off the close, not de-biased): 253-231
- Totals MAE: Torvik 14.81 (n=892) · TR projection 12.71 (n=34) vs closing total 13.28 (n=855)
- TR projected margin MAE (Tier 1-type games only): 8.72 (n=34) vs closing line 8.59 (n=34)
- TR projected total 4+ off the close (side vs the closing total): 0-0

## Closing-line value by family (the real test at this volume)

CLV = points the close moved toward the flagged side after the FIRST snapshot the family fired (no hindsight). Open CLV = the same side as if bet at the DraftKings opener (the bet-timing test). Record = that first-flag side vs the closing number. A family that wins but has negative CLV is luck or a fading market bias, not an edge. MKT and TOTAL-MKT flags are defined by the line already moving their way, so their open CLV is positive by construction: judge them on CLV after the flag.

| Family | n | Avg CLV (pts) | % CLV > 0 | Avg open CLV | % open CLV > 0 | Record vs close |
|---|---|---|---|---|---|---|
| EDGE (Tier 2-3) | 173 | +0.63 | 40% | -0.20 | 35% | 87-85 (50.6%) |
| MKT (all tiers) | 308 | -0.04 | 13% | +1.77 | 92% | 176-132 (57.1%) |
| MKT Tier 1 | 51 | -0.14 | 12% | +1.71 | 82% | 32-19 (62.7%) |
| TOTAL-MKT | 217 | +0.07 | 15% | +2.20 | 87% | 111-106 (51.2%) |
| FADE home fav 7+ | 241 | +0.66 | 55% | +0.83 | 60% | 131-110 (54.4%) |
| ROT (opponent of a team missing a core player) | 166 | +0.12 | 33% | +0.08 | 33% | 77-89 (46.4%) |
| FAT (opponent of the tired team) | 75 | -0.08 | 25% | -0.28 | 30% | 41-34 (54.7%) |
| ALT (home team at altitude) | 9 | +0.56 | 33% | +0.00 | 44% | 6-3 (66.7%) |
| FIRST-MOVE (1.5+ off the opener before 10 AM) | 76 | +0.13 | 32% | +2.36 | 86% | 44-32 (57.9%) |
| LAG (FanDuel/Novig 1+ off the market, at that book) | 155 | +1.63 | 63% | -0.07 | 36% | 78-77 (50.3%) |

Flag families overlap (a game can be EDGE, FADE and TOTAL at once); judge each on its own record.
Change weights or thresholds only after ~300 graded games, and only where a gap holds in every tier.
