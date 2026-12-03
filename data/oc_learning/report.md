# Nifty option chain pattern log
Updated 2026-12-03 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 844 snapshots over 34 trading days
- 927 patterns logged; 208 different patterns so far

## Latest read (2026-12-03 13:45:15)

Nifty trend: weekly **sideways**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-08 (weekly) | 5.1 | 25608 | 0.892 | 25700 | 25000 | 27000 | ±1.4% (25250-25965) | 14.96 |
| 2026-12-29 (monthly) | 26.1 | 25610 | 1.273 | 25500 | 25500 | 26000 | ±3.05% (24828-26392) | 14.2 |

- **Weekly, last 30 min**: `PCR up · put writing · walls up · near put wall`. Seen 10 times before; Nifty was up after it 60% of the time, average +0.38%. Too few outcomes (10/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 67 times before; Nifty was up after it 68% of the time, average +0.16%. History points to a bull call debit spread, ATM to about the call wall 27000.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 8 times before; Nifty was up after it 57% of the time, average -0.01%. Too few outcomes (7/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · few weak writers`. Seen 4 times before; Nifty was up after it 75% of the time, average +0.93%. Too few outcomes (4/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Nifty was up after it 0% of the time, average -0.24%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near put wall`. Seen 27 times before; Nifty was up after it 64% of the time, average +0.08%. No direction and the walls have not held reliably: no structure.
  - Writers: `writers even · few weak writers`. Seen 246 times before; Nifty was up after it 62% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 26000.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 9 times before; Nifty was up after it 62% of the time, average -0.05%. Too few outcomes (8/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 18 times before; Nifty was up after it 50% of the time, average +0.18%. Too few outcomes (18/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Nifty was up after it 0% of the time, average -0.24%. Too few outcomes (1/20) to trade on.

## Strong vs weak writers, weekly 2026-12-08

Strongest call writers at 26000, strongest put writers at 25600; weakest call writers at 25000, weakest put writers at 25800. Covers 80% of near-money call OI and 61% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25250 | 872 | 727 | 454.9 | 25603 | 497.1 | 25705 | +97 | -42.2 | medium |
| Call | 25300 | 5627 | 3618 | 395.2 | 25578 | 454.1 | 25695 | +87 | -58.9 | medium |
| Call | 25350 | 1832 | 1683 | 355.3 | 25568 | 413.4 | 25705 | +98 | -58.0 | medium |
| Call | 25400 | 8964 | 7574 | 318.2 | 25569 | 373.4 | 25718 | +110 | -55.1 | medium |
| Call | 25450 | 4992 | 4793 | 284.1 | 25562 | 335.5 | 25734 | +126 | -51.4 | strong |
| Call | 25500 | 42139 | 35369 | 245.8 | 25551 | 298.8 | 25746 | +138 | -52.9 | strong |
| Call | 25550 | 24226 | 24148 | 210.9 | 25541 | 265.2 | 25761 | +153 | -54.4 | strong |
| Call | 25600 | 93042 | 91243 | 202.7 | 25575 | 233.8 | 25803 | +195 | -31.1 | strong |
| Call | 25650 | 54359 | 53858 | 191.4 | 25603 | 203.1 | 25841 | +234 | -11.7 | strong |
| Call | 25700 | 137914 | 133062 | 177.4 | 25620 | 177.2 | 25877 | +270 | +0.2 | strong |
| Call | 25750 | 53868 | 52886 | 159.5 | 25646 | 151.9 | 25910 | +302 | +7.6 | strong |
| Call | 25800 | 141430 | 131710 | 136.2 | 25638 | 129.7 | 25936 | +328 | +6.5 | strong |
| Call | 25850 | 51466 | 48882 | 117.5 | 25645 | 109.8 | 25967 | +360 | +7.7 | strong |
| Call | 25900 | 95698 | 74927 | 102.7 | 25641 | 92.0 | 26003 | +395 | +10.6 | strong |
| Call | 25950 | 36157 | 25846 | 86.5 | 25627 | 76.8 | 26036 | +429 | +9.7 | strong |
| Put | 25250 | 19814 | 15613 | 51.8 | 25641 | 37.0 | 25198 | +410 | +14.8 | strong |
| Put | 25300 | 86524 | 43762 | 68.0 | 25631 | 44.3 | 25232 | +376 | +23.7 | strong |
| Put | 25350 | 25130 | 19262 | 77.4 | 25616 | 53.1 | 25273 | +335 | +24.2 | strong |
| Put | 25400 | 61738 | 37878 | 93.2 | 25621 | 63.8 | 25307 | +301 | +29.4 | strong |
| Put | 25450 | 46046 | 33338 | 104.0 | 25632 | 75.8 | 25346 | +262 | +28.1 | strong |
| Put | 25500 | 119801 | 76342 | 110.1 | 25653 | 89.7 | 25390 | +218 | +20.5 | strong |
| Put | 25550 | 50211 | 39011 | 144.2 | 25612 | 106.0 | 25406 | +202 | +38.2 | strong |
| Put | 25600 | 101824 | 84480 | 161.4 | 25623 | 123.8 | 25439 | +169 | +37.7 | strong |
| Put | 25650 | 37411 | 35005 | 172.2 | 25642 | 144.2 | 25478 | +130 | +28.0 | strong |
| Put | 25700 | 101354 | 80979 | 201.1 | 25657 | 166.2 | 25499 | +109 | +34.9 | medium |
| Put | 25750 | 15966 | 13495 | 202.9 | 25687 | 191.7 | 25547 | +61 | +11.2 | medium |
| Put | 25800 | 49924 | 39073 | 228.3 | 25678 | 218.8 | 25572 | +36 | +9.4 | weak |
| Put | 25850 | 12445 | 7985 | 249.1 | 25689 | 249.0 | 25601 | +7 | +0.1 | weak |
| Put | 25900 | 29807 | 13666 | 287.1 | 25672 | 281.1 | 25613 | -5 | +5.9 | weak |
| Put | 25950 | 7022 | 31 | 315.2 | 25692 | 315.7 | 25635 | -27 | -0.5 | weak |

## Strong vs weak writers, monthly 2026-12-29

Strongest call writers at 26000, strongest put writers at 25500; weakest call writers at -, weakest put writers at 26100. Covers 70% of near-money call OI and 70% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25250 | 328 | 230 | 571.3 | 25323 | 694.2 | 25821 | +212 | -122.9 | strong |
| Call | 25300 | 5928 | 3373 | 579.9 | 25388 | 687.0 | 25880 | +270 | -107.1 | strong |
| Call | 25350 | 368 | 260 | 556.0 | 25388 | 649.1 | 25906 | +296 | -93.1 | strong |
| Call | 25400 | 6787 | 4884 | 541.5 | 25419 | 617.4 | 25941 | +332 | -75.9 | strong |
| Call | 25450 | 639 | 451 | 503.4 | 25414 | 578.0 | 25953 | +344 | -74.5 | strong |
| Call | 25500 | 61113 | 34950 | 533.6 | 25511 | 552.1 | 26034 | +424 | -18.4 | strong |
| Call | 25550 | 788 | 719 | 482.3 | 25536 | 520.0 | 26032 | +423 | -37.7 | strong |
| Call | 25600 | 18904 | 16860 | 491.1 | 25563 | 492.1 | 26091 | +481 | -1.0 | strong |
| Call | 25650 | 1118 | 1043 | 449.3 | 25599 | 461.0 | 26099 | +490 | -11.7 | strong |
| Call | 25700 | 21442 | 20311 | 446.6 | 25618 | 431.4 | 26147 | +537 | +15.2 | strong |
| Call | 25750 | 3310 | 3258 | 405.1 | 25622 | 402.8 | 26155 | +545 | +2.3 | strong |
| Call | 25800 | 34917 | 33609 | 389.6 | 25599 | 379.0 | 26190 | +580 | +10.6 | strong |
| Call | 25850 | 1860 | 1820 | 418.9 | 25718 | 351.6 | 26269 | +659 | +67.3 | strong |
| Call | 25900 | 17236 | 16586 | 400.0 | 25711 | 327.0 | 26300 | +690 | +73.0 | strong |
| Call | 25950 | 2151 | 2120 | 400.2 | 25781 | 306.0 | 26350 | +741 | +94.2 | strong |
| Put | 25250 | 1292 | 1156 | 202.2 | 25732 | 174.3 | 25048 | +562 | +27.9 | strong |
| Put | 25300 | 14647 | 10194 | 255.4 | 25656 | 189.2 | 25045 | +565 | +66.2 | strong |
| Put | 25350 | 1155 | 1030 | 264.4 | 25626 | 204.4 | 25086 | +524 | +60.0 | strong |
| Put | 25400 | 22104 | 16212 | 317.6 | 25576 | 219.0 | 25082 | +527 | +98.5 | strong |
| Put | 25450 | 1601 | 1460 | 294.4 | 25648 | 235.0 | 25156 | +454 | +59.4 | strong |
| Put | 25500 | 112529 | 69111 | 362.6 | 25572 | 253.7 | 25137 | +472 | +109.0 | strong |
| Put | 25550 | 1463 | 1401 | 315.9 | 25643 | 269.8 | 25234 | +375 | +46.1 | strong |
| Put | 25600 | 26125 | 23561 | 390.7 | 25608 | 290.0 | 25209 | +400 | +100.7 | strong |
| Put | 25650 | 1213 | 1195 | 353.0 | 25687 | 308.1 | 25297 | +313 | +44.9 | strong |
| Put | 25700 | 21006 | 20625 | 392.8 | 25663 | 327.8 | 25307 | +302 | +65.0 | strong |
| Put | 25750 | 2945 | 2926 | 382.8 | 25697 | 352.1 | 25367 | +242 | +30.7 | strong |
| Put | 25800 | 30932 | 30404 | 426.7 | 25703 | 374.0 | 25373 | +236 | +52.7 | strong |
| Put | 25850 | 1702 | 1696 | 395.6 | 25759 | 404.6 | 25454 | +155 | -9.1 | strong |
| Put | 25900 | 15122 | 14971 | 444.5 | 25763 | 422.9 | 25456 | +154 | +21.6 | strong |
| Put | 25950 | 1010 | 1000 | 396.4 | 25867 | 457.7 | 25554 | +56 | -61.3 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 51 | 67% | +0.25% | -0.44 to +1.38% | 50% of 2 | up |
| monthly | PCR flat · quiet OI · walls same · near call wall | 37 | 69% | +0.28% | -0.97 to +1.68% | 0% of 1 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 28 | 64% | +0.08% | -0.28 to +0.90% | 0% of 1 | no clear direction |
| weekly | PCR up · put writing · walls same · near call wall | 28 | 78% | +0.28% | -0.36 to +0.92% | 20% of 5 | up |
| weekly | PCR down · call writing · walls same · near put wall | 20 | 60% | +0.13% | -1.00 to +0.85% | 60% of 5 | no clear direction |
| monthly | PCR flat · put writing · walls same · mid walls | 20 | 79% | +0.33% | -0.49 to +1.02% | 50% of 2 | up |
| weekly | PCR up · put writing · walls same · near put wall | 19 | 58% | +0.12% | -0.61 to +1.21% | 67% of 6 | no clear direction |
| weekly | PCR down · unwinding · walls same · mid walls | 16 | 75% | +0.14% | -0.40 to +0.90% | 67% of 6 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 16 | 56% | +0.28% | -0.71 to +1.70% | 50% of 2 | no clear direction |
| weekly | PCR up · put writing · walls same · mid walls | 14 | 64% | +0.16% | -0.57 to +0.89% | 60% of 5 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 14 | 77% | +0.37% | -0.07 to +1.52% | 20% of 5 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 14 | 79% | +0.19% | -0.43 to +0.75% | 33% of 6 | up |
| monthly | PCR flat · put writing · walls same · near call wall | 13 | 73% | +0.36% | -0.50 to +1.56% | 0% of 1 | no clear direction |
| monthly | PCR down · quiet OI · walls same · mid walls | 13 | 80% | +0.24% | -0.19 to +0.70% | 0% of 1 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 13 | 46% | +0.12% | -0.78 to +0.99% | 67% of 3 | no clear direction |
| monthly | PCR flat · put writing · walls same · near put wall | 12 | 70% | +0.12% | -0.83 to +0.98% | 0% of 1 | no clear direction |
| monthly | PCR up · quiet OI · walls same · mid walls | 12 | 75% | +0.20% | -0.39 to +0.91% | 50% of 2 | no clear direction |
| monthly | PCR up · put and call writing · walls same · mid walls | 12 | 75% | +0.18% | -0.24 to +0.63% | 50% of 2 | no clear direction |
| weekly | PCR up · put and call writing · walls same · near put wall | 11 | 73% | +0.27% | -1.22 to +1.24% | 50% of 4 | no clear direction |
| weekly | PCR down · call writing · walls down · mid walls | 11 | 64% | +0.13% | -0.70 to +0.54% | 50% of 4 | no clear direction |
| monthly | PCR up · put writing · walls same · near call wall | 11 | 50% | +0.18% | -0.40 to +0.93% | 50% of 2 | no clear direction |
| weekly | PCR up · put writing · walls up · near put wall | 11 | 60% | +0.38% | -0.13 to +1.65% | 20% of 5 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 11 | 64% | +0.04% | -1.01 to +1.12% | 100% of 1 | no clear direction |
| monthly | PCR down · call writing · walls same · mid walls | 11 | 40% | -0.04% | -0.51 to +0.49% | 50% of 2 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near put wall | 10 | 40% | +0.04% | -0.89 to +1.17% | 50% of 4 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · mid walls | 10 | 57% | +0.11% | -0.16 to +0.71% | 50% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 10 | 80% | +0.28% | -0.21 to +1.13% | 50% of 2 | no clear direction |
| weekly | PCR up · unwinding · walls same · mid walls | 9 | 88% | +0.34% | -0.05 to +1.06% | 75% of 4 | too few (8/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 8 | 75% | +0.03% | -1.07 to +0.39% | 100% of 1 | too few (8/10) |
| weekly | PCR up · put writing · walls up · mid walls | 8 | 62% | +0.31% | -0.26 to +1.40% | 33% of 3 | too few (8/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 8 | 33% | +0.01% | -0.29 to +0.43% | 25% of 4 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 67% | +0.24% | -0.14 to +0.91% | 0% of 1 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near call wall | 8 | 83% | +0.27% | -0.78 to +1.18% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls same · near call wall | 8 | 62% | +0.33% | -0.21 to +0.91% | 25% of 4 | too few (8/10) |
| monthly | PCR up · put writing · walls same · mid walls | 8 | 75% | +0.42% | -0.29 to +0.85% | 50% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls down · near call wall | 8 | 75% | +0.53% | -0.35 to +1.68% | 75% of 4 | too few (8/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 7 | 86% | +0.50% | -0.37 to +1.25% | 50% of 2 | too few (7/10) |
| monthly | PCR up · quiet OI · walls same · near put wall | 7 | 67% | +0.05% | -0.29 to +0.48% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 7 | 71% | +0.53% | -1.02 to +1.82% | 40% of 5 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 7 | 86% | +0.29% | -0.11 to +0.62% | 50% of 4 | too few (7/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 7 | 43% | -0.02% | -0.74 to +0.62% | 50% of 2 | too few (7/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 7 | 86% | +0.19% | -0.99 to +1.17% | 33% of 3 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 6 | 33% | +0.04% | -0.37 to +0.53% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 6 | 100% | +0.24% | +0.02 to +0.59% | 0% of 5 | too few (6/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 6 | 100% | +0.54% | +0.47 to +0.61% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 6 | 67% | +0.37% | -1.11 to +1.69% | 0% of 3 | too few (6/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 6 | 83% | +0.09% | -0.35 to +0.30% | 50% of 2 | too few (6/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 6 | 40% | +0.15% | -0.15 to +0.76% | 50% of 2 | too few (5/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 6 | 67% | +0.12% | -0.32 to +0.68% | 50% of 6 | too few (6/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 5 | 60% | +0.15% | -0.07 to +0.33% | 100% of 1 | too few (5/10) |
| weekly | PCR down · call writing · walls down · near put wall | 5 | 60% | +0.09% | -0.51 to +0.73% | 0% of 2 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 5 | 20% | -0.12% | -0.69 to +0.99% | 50% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 5 |  |  |  | 100% of 4 | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 5 | 40% | +0.06% | -0.68 to +0.75% | 50% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 5 | 75% | +0.20% | -0.02 to +0.37% | 100% of 2 | too few (4/10) |
| monthly | PCR down · quiet OI · walls same · near put wall | 5 | 40% | -0.02% | -0.37 to +0.57% | 0% of 1 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.05% | -0.08 to +0.18% | 33% of 3 | too few (5/10) |
| weekly | PCR flat · call writing · walls down · mid walls | 5 | 60% | +0.08% | -0.25 to +0.32% | 50% of 2 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 5 | 100% | +0.19% | +0.16 to +0.25% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 80% | +0.26% | -0.02 to +0.90% | 33% of 3 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · near call wall | 4 | 100% | +0.61% | +0.01 to +1.22% | 67% of 3 | too few (2/10) |
| monthly | PCR down · quiet OI · walls same · near call wall | 4 | 50% | +0.06% | -0.15 to +0.26% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.15% | +0.06 to +0.25% | 100% of 1 | too few (4/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 4 | 100% | +0.79% | +0.14 to +1.65% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 100% | +0.60% | +0.23 to +0.85% | 0% of 2 | too few (4/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 4 | 100% | +0.50% | +0.37 to +0.62% | 0% of 1 | too few (4/10) |
| monthly | PCR up · call writing · walls same · near call wall | 4 | 25% | -0.26% | -0.51 to +0.29% | 50% of 2 | too few (4/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 4 | 0% | -0.25% | -0.61 to -0.05% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put writing · walls same · mid walls | 4 | 75% | +0.17% | -0.05 to +0.50% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 4 | 50% | +0.06% | -0.63 to +0.58% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls down · near call wall | 4 | 100% | +0.76% | +0.15 to +1.56% | 33% of 3 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 4 | 67% | +0.11% | -0.19 to +0.32% | 0% of 2 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 4 | 100% | +0.53% | +0.02 to +1.21% | 100% of 1 | too few (4/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 4 | 33% | -0.12% | -0.33 to +0.03% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 100% | +0.43% | +0.17 to +0.78% | 0% of 3 | too few (3/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 3 | 100% | +0.42% | +0.23 to +0.56% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · near put wall | 3 | 67% | +0.38% | -0.18 to +0.91% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 3 | 50% | -0.03% | -0.43 to +0.37% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 3 | 67% | -0.03% | -0.44 to +0.19% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 3 | 100% | +0.10% | +0.02 to +0.21% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 3 | 33% | -0.22% | -0.37 to +0.01% | 0% of 2 | too few (3/10) |
| monthly | PCR up · call writing · walls same · near put wall | 3 | 100% | +0.25% | +0.18 to +0.33% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 3 | 67% | -0.09% | -1.22 to +0.65% | 0% of 1 | too few (3/10) |
| weekly | PCR up · call writing · walls down · mid walls | 3 | 67% | +0.18% | -0.61 to +0.64% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls up · near put wall | 3 | 67% | +0.13% | -0.39 to +0.52% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.15% | +0.08 to +0.25% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 3 | 100% | +0.28% | +0.07 to +0.50% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls down · near put wall | 3 | 100% | +0.06% | +0.01 to +0.12% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 3 | 100% | +0.12% | +0.05 to +0.16% | 100% of 2 | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 3 | 67% | +0.08% | -0.07 to +0.27% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | -0.11% | -0.96 to +0.40% | 0% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.03 to +0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 2 | 50% | +0.06% | -0.35 to +0.47% |  | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 2 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 2 | 100% | +0.17% | +0.17 to +0.18% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls same · near put wall | 2 | 0% | -0.07% | -0.07 to -0.07% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 2 | 50% | -0.57% | -1.32 to +0.18% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.20% | +0.20 to +0.20% | 100% of 2 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.38% | +0.14 to +0.63% | 0% of 2 | too few (2/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 2 | 100% | +0.30% | +0.22 to +0.38% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 2 | 100% | +0.36% | +0.35 to +0.38% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 50% | -0.08% | -0.49 to +0.34% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.17% | +0.02 to +0.33% |  | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 100% | +0.73% | +0.62 to +0.85% | 0% of 2 | too few (2/10) |
| monthly | PCR up · call writing · walls same · mid walls | 2 | 50% | +0.04% | -0.19 to +0.28% | 100% of 2 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 2 | 100% | +0.34% | +0.16 to +0.52% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 100% | +0.20% | +0.17 to +0.23% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 2 | 100% | +0.83% | +0.69 to +0.98% |  | too few (2/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.01% | -0.08 to +0.11% | 100% of 1 | too few (2/10) |
| weekly | PCR down · quiet OI · walls same · mid walls | 2 | 100% | +0.33% | +0.17 to +0.49% | 100% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 100% | +0.33% | +0.26 to +0.40% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls down · near call wall | 2 | 50% | -0.01% | -0.24 to +0.21% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls up · near put wall | 2 | 50% | +0.24% | -0.55 to +1.02% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 100% | +0.29% | +0.19 to +0.40% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near put wall | 2 | 100% | +0.54% | +0.36 to +0.72% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put writing · walls down · mid walls | 2 | 100% | +0.30% | +0.12 to +0.48% | 100% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 100% | +0.30% | +0.29 to +0.31% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put writing · walls same · near put wall | 2 | 50% | +0.04% | -0.12 to +0.21% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 100% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +1.21% | +1.21 to +1.21% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near call wall | 1 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 100% | +0.90% | +0.90 to +0.90% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.35% | +0.35 to +0.35% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · near put wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -1.13% | -1.13 to -1.13% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.14% | +1.14 to +1.14% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.59% | +0.59 to +0.59% | 0% of 1 | too few (1/10) |
| weekly | PCR down · quiet OI · walls up · mid walls | 1 | 100% | +0.18% | +0.18 to +0.18% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls up · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 1 | 0% | -0.19% | -0.19 to -0.19% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.23% | -0.23 to -0.23% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +1.86% | +1.86 to +1.86% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.61% | -0.61 to -0.61% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls up · mid walls | 1 | 100% | +0.78% | +0.78 to +0.78% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -1.33% | -1.33 to -1.33% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.72% | +0.72 to +0.72% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · unwinding · walls down · near call wall | 1 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls down · near call wall | 1 | 0% | -0.14% | -0.14 to -0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 0% | -0.40% | -0.40 to -0.40% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put and call writing · walls down · near put wall | 1 | 0% | -0.29% | -0.29 to -0.29% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR up · quiet OI · walls same · near put wall | 1 | 0% | -0.83% | -0.83 to -0.83% |  | too few (1/10) |
| weekly | PCR up · quiet OI · walls down · mid walls | 1 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.23% | +0.23 to +0.23% |  | too few (1/10) |
| weekly | PCR up · quiet OI · walls same · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| weekly | PCR up · quiet OI · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.73% | -0.39 to +2.40% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 33% | +0.16% | -0.34 to +1.05% | 50% of 2 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.61 to +1.12% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 3 | 100% | +0.61% | +0.06 to +1.12% | 100% of 3 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 3 | 67% | +0.72% | -0.63 to +2.12% | 0% of 1 | too few (3/10) |
| monthly | PCR down · put writing · walls up · mid walls | 2 | 0% | -0.50% | -0.98 to -0.02% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls same · mid walls | 2 | 100% | +0.45% | +0.25 to +0.65% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 0% | -1.15% | -1.75 to -0.54% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | +0.53% | -0.63 to +1.68% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 2 | 100% | +0.34% | +0.06 to +0.63% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.55% | +0.51 to +0.58% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +1.68% | +1.68 to +1.68% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.51% | +0.51 to +0.51% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.75% | -1.75 to -1.75% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +1.58% | +1.58 to +1.58% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.58% | +0.58 to +0.58% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.24% | -0.24 to -0.24% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 100% | +0.68% | +0.68 to +0.68% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · near call wall | 1 | 0% | -0.34% | -0.34 to -0.34% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · near put wall | 1 | 100% | +2.12% | +2.12 to +2.12% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +1.58% | +1.58 to +1.58% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.38% | +0.38 to +0.38% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +1.14% | +1.14 to +1.14% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.61% | -0.61 to -0.61% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.39% | -0.39 to -0.39% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +0.84% | +0.84 to +0.84% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 100% | +0.63% | +0.63 to +0.63% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.98% | -0.98 to -0.98% | 100% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 247 | 62% | +0.15% | up |
| intraday | weekly | writers even · few weak writers | 157 | 57% | +0.10% | no clear direction |
| intraday | monthly | writers even · weak calls | 104 | 73% | +0.14% | up |
| intraday | weekly | put writers stronger · weak calls | 80 | 76% | +0.32% | up |
| intraday | weekly | call writers stronger · few weak writers | 68 | 68% | +0.16% | up |
| intraday | monthly | put writers stronger · weak calls | 63 | 85% | +0.57% | up |
| intraday | weekly | call writers stronger · weak puts | 47 | 80% | +0.31% | up |
| intraday | weekly | put writers stronger · few weak writers | 44 | 83% | +0.36% | up |
| intraday | weekly | writers even · weak calls | 29 | 74% | +0.33% | up |
| intraday | monthly | writers even · weak puts | 24 | 83% | +0.43% | up |
| intraday | weekly | writers even · weak puts | 23 | 74% | +0.22% | up |
| intraday | monthly | call writers stronger · few weak writers | 15 | 62% | +0.06% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 67% | +0.16% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 7 | 29% | -0.51% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts | 5 | 100% | +0.66% | too few (5/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides | 1 | 0% | -0.29% | too few (1/10) |
| day | monthly | writers even · few weak writers | 19 | 50% | +0.18% | no clear direction |
| day | weekly | writers even · few weak writers | 9 | 67% | +0.41% | too few (9/10) |
| day | monthly | writers even · weak calls | 8 | 62% | +0.34% | too few (8/10) |
| day | weekly | put writers stronger · weak calls | 8 | 62% | +0.05% | too few (8/10) |
| day | weekly | call writers stronger · few weak writers | 5 | 75% | +0.93% | too few (4/10) |
| day | monthly | put writers stronger · weak calls | 4 | 100% | +0.88% | too few (4/10) |
| day | weekly | writers even · weak puts | 4 | 25% | -0.26% | too few (4/10) |
| day | weekly | call writers stronger · weak puts | 3 | 33% | +0.32% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 100% | +0.95% | too few (3/10) |
| day | monthly | call writers stronger · few weak writers | 2 | 50% | +0.66% | too few (2/10) |
| day | weekly | writers even · weak calls | 2 | 50% | +1.00% | too few (2/10) |
| day | monthly | writers even · weak puts | 1 | 100% | +1.85% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 56% | +0.10% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 77 | 52% | +0.01% | no clear direction |
| intraday | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 57 | 78% | +0.39% | up |
| intraday | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 49 | 85% | +0.68% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 49 | 61% | +0.25% | no clear direction |
| intraday | monthly | writers even · weak calls · weekly bearish · 125m up | 45 | 93% | +0.31% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m up | 42 | 46% | -0.03% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m up | 38 | 79% | +0.23% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 37 | 61% | +0.14% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 29 | 79% | +0.20% | up |
| intraday | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 28 | 92% | +0.34% | up |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m up | 28 | 77% | +0.29% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 27 | 68% | +0.36% | no clear direction |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 23 | 72% | +0.11% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m down | 19 | 69% | +0.09% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m sideways | 19 | 37% | -0.11% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 18 | 94% | +0.48% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m sideways | 17 | 88% | +0.14% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 16 | 80% | +0.42% | up |
| intraday | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 14 | 83% | +0.16% | up |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m up | 14 | 100% | +0.73% | up |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m down | 12 | 100% | +0.55% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 12 | 91% | +0.33% | up |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 12 | 75% | +0.52% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 11 | 40% | -0.10% | no clear direction |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 11 | 55% | -0.03% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 10 | 56% | +0.05% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 62% | -0.05% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 9 | 57% | -0.01% | too few (7/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m down | 9 | 88% | +0.37% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m sideways | 8 | 88% | +0.31% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 7 | 33% | -0.11% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 7 | 86% | +0.37% | too few (7/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 6 | 33% | -0.03% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m up | 5 | 40% | +0.15% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m down | 5 | 50% | -0.20% | too few (4/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 4 | 67% | +0.09% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 4 | 67% | +0.27% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 50% | +0.01% | too few (4/10) |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m sideways | 4 | 33% | -0.06% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m sideways | 4 | 100% | +0.22% | too few (4/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bearish · 125m down | 3 | 100% | +0.84% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly bearish · 125m sideways | 3 | 0% | -0.83% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 3 | 0% | -0.51% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bearish · 125m sideways | 2 | 100% | +0.39% | too few (2/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m sideways | 2 | 100% | +0.59% | too few (2/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 2 | 0% | -0.49% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m up | 2 | 0% | -0.16% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m up | 2 | 0% | -0.27% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.02% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -1.33% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 1 | 100% | +0.47% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m down | 1 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.32% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides · weekly sideways · 125m up | 1 | 0% | -0.29% | too few (1/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.33% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m down | 1 | 100% | +0.36% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m up | 1 | 100% | +0.91% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 6 | 50% | -0.28% | too few (6/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 5 | 60% | -0.14% | too few (5/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m up | 4 | 75% | +0.75% | too few (4/10) |
| day | monthly | writers even · weak calls · weekly bearish · 125m up | 4 | 75% | +0.88% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.26% | too few (4/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m down | 3 | 33% | -0.08% | too few (3/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 67% | +0.80% | too few (3/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m up | 3 | 33% | -0.47% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 100% | +0.95% | too few (3/10) |
| day | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 3 | 67% | +0.37% | too few (3/10) |
| day | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 2 | 100% | +1.32% | too few (2/10) |
| day | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 2 | 100% | +0.45% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 2 | 0% | -0.24% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 2 | 0% | -0.24% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m up | 2 | 100% | +1.73% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +0.86% | too few (2/10) |
| day | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.58% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.12% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.18% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 1 | 0% | -0.54% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m down | 1 | 0% | -0.39% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m up | 1 | 100% | +2.01% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly bearish · 125m down | 1 | 100% | +0.68% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly bearish · 125m up | 1 | 0% | -0.22% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.86% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
