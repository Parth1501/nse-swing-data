# Nifty option chain pattern log
Updated 2026-12-02 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 813 snapshots over 33 trading days
- 895 patterns logged; 205 different patterns so far

## Latest read (2026-12-02 12:46:15)

Nifty trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-08 (weekly) | 6.1 | 25627 | 0.892 | 25700 | 25000 | 26000 | ±1.6% (25216-26037) | 15.77 |
| 2026-12-29 (monthly) | 27.1 | 25626 | 1.214 | 25500 | 25500 | 26000 | ±3.15% (24820-26432) | 14.37 |

- **Weekly, last 30 min**: `PCR down · quiet OI · walls same · mid walls`. Seen 1 times before; Nifty was up after it 100% of the time, average +0.49%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 53 times before; Nifty was up after it 64% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 26000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 23 times before; Nifty was up after it 68% of the time, average +0.16%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `call writers stronger · few weak writers`. Seen 3 times before; Nifty was up after it 100% of the time, average +1.32%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Nifty was up after it 100% of the time, average +2.12%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · unwinding · walls same · near put wall`. Seen 1 times before; Nifty was up after it 100% of the time, average +0.23%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 231 times before; Nifty was up after it 61% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 26000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 43 times before; Nifty was up after it 52% of the time, average +0.23%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near put wall`. Seen 1 times before; Nifty was up after it 100% of the time, average +1.85%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 17 times before; Nifty was up after it 53% of the time, average +0.19%. Too few outcomes (17/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Nifty was up after it 67% of the time, average +0.74%. Too few outcomes (3/20) to trade on.

## Strong vs weak writers, weekly 2026-12-08

Strongest call writers at 25700, strongest put writers at 25600; weakest call writers at 25000, weakest put writers at 26250. Covers 70% of near-money call OI and 44% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25250 | 538 | 355 | 461.3 | 25620 | 485.3 | 25711 | +85 | -24.0 | medium |
| Call | 25300 | 5019 | 2054 | 416.7 | 25607 | 446.1 | 25717 | +90 | -29.3 | medium |
| Call | 25350 | 1292 | 854 | 372.4 | 25594 | 408.2 | 25722 | +96 | -35.9 | medium |
| Call | 25400 | 7283 | 4398 | 345.5 | 25603 | 371.9 | 25746 | +119 | -26.3 | strong |
| Call | 25450 | 4727 | 4280 | 305.0 | 25588 | 336.9 | 25755 | +128 | -31.8 | strong |
| Call | 25500 | 39448 | 22960 | 286.1 | 25608 | 304.4 | 25786 | +159 | -18.3 | strong |
| Call | 25550 | 26369 | 25727 | 246.8 | 25583 | 272.6 | 25797 | +170 | -25.8 | strong |
| Call | 25600 | 106090 | 99361 | 226.9 | 25601 | 244.3 | 25827 | +200 | -17.5 | strong |
| Call | 25650 | 62724 | 61182 | 210.6 | 25628 | 217.4 | 25861 | +234 | -6.8 | strong |
| Call | 25700 | 157055 | 148935 | 191.1 | 25642 | 192.6 | 25891 | +264 | -1.5 | strong |
| Call | 25750 | 49385 | 47353 | 172.8 | 25655 | 169.4 | 25923 | +296 | +3.4 | strong |
| Call | 25800 | 108491 | 92653 | 149.2 | 25645 | 148.2 | 25949 | +322 | +1.0 | strong |
| Call | 25850 | 36292 | 31540 | 128.5 | 25634 | 129.4 | 25978 | +352 | -0.9 | strong |
| Call | 25900 | 90288 | 57343 | 114.2 | 25645 | 112.0 | 26014 | +388 | +2.3 | strong |
| Call | 25950 | 34336 | 18918 | 97.0 | 25631 | 96.8 | 26047 | +420 | +0.2 | strong |
| Call | 26000 | 202152 | 119573 | 84.2 | 25637 | 83.0 | 26084 | +457 | +1.2 | strong |
| Put | 25250 | 18229 | 10097 | 66.6 | 25635 | 61.9 | 25183 | +443 | +4.7 | strong |
| Put | 25300 | 82049 | 26514 | 81.7 | 25616 | 72.2 | 25218 | +408 | +9.5 | strong |
| Put | 25350 | 20436 | 10546 | 92.0 | 25633 | 84.2 | 25258 | +369 | +7.8 | strong |
| Put | 25400 | 57887 | 23414 | 108.8 | 25628 | 97.9 | 25291 | +335 | +10.9 | strong |
| Put | 25450 | 38085 | 19404 | 121.9 | 25643 | 113.1 | 25328 | +299 | +8.8 | strong |
| Put | 25500 | 107846 | 38253 | 144.1 | 25625 | 129.9 | 25356 | +271 | +14.1 | strong |
| Put | 25550 | 59676 | 34666 | 163.6 | 25619 | 149.4 | 25386 | +240 | +14.2 | strong |
| Put | 25600 | 111519 | 74116 | 190.0 | 25622 | 170.3 | 25410 | +217 | +19.7 | strong |
| Put | 25650 | 39289 | 32023 | 199.2 | 25654 | 193.2 | 25451 | +176 | +5.9 | strong |
| Put | 25700 | 99360 | 65642 | 225.2 | 25652 | 218.7 | 25475 | +152 | +6.5 | strong |
| Put | 25750 | 15721 | 7249 | 251.0 | 25663 | 245.1 | 25499 | +128 | +5.9 | strong |
| Put | 25800 | 34535 | 11210 | 279.8 | 25663 | 274.8 | 25520 | +106 | +5.0 | medium |

## Strong vs weak writers, monthly 2026-12-29

Strongest call writers at 26000, strongest put writers at 25500; weakest call writers at -, weakest put writers at 26100. Covers 69% of near-money call OI and 68% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25250 | 336 | 235 | 569.4 | 25318 | 704.0 | 25819 | +194 | -134.6 | strong |
| Call | 25300 | 5882 | 3270 | 577.8 | 25380 | 662.0 | 25878 | +252 | -84.2 | strong |
| Call | 25350 | 374 | 258 | 552.6 | 25372 | 628.0 | 25903 | +277 | -75.4 | strong |
| Call | 25400 | 6665 | 4683 | 539.6 | 25407 | 608.8 | 25940 | +314 | -69.2 | strong |
| Call | 25450 | 600 | 399 | 493.6 | 25378 | 573.8 | 25944 | +318 | -80.2 | strong |
| Call | 25500 | 59503 | 32548 | 536.9 | 25505 | 545.0 | 26037 | +411 | -8.1 | strong |
| Call | 25550 | 809 | 704 | 486.8 | 25520 | 509.6 | 26037 | +411 | -22.8 | strong |
| Call | 25600 | 17984 | 15668 | 499.3 | 25561 | 483.4 | 26099 | +474 | +15.9 | strong |
| Call | 25650 | 1062 | 956 | 462.7 | 25612 | 456.0 | 26113 | +487 | +6.7 | strong |
| Call | 25700 | 23941 | 22482 | 457.9 | 25632 | 426.5 | 26158 | +532 | +31.4 | strong |
| Call | 25750 | 2576 | 2504 | 425.3 | 25642 | 401.7 | 26175 | +550 | +23.6 | strong |
| Call | 25800 | 40768 | 39053 | 395.4 | 25602 | 374.6 | 26195 | +570 | +20.8 | strong |
| Call | 25850 | 1782 | 1736 | 429.7 | 25725 | 350.0 | 26280 | +654 | +79.7 | strong |
| Call | 25900 | 18363 | 17646 | 402.8 | 25713 | 328.2 | 26303 | +677 | +74.6 | strong |
| Call | 25950 | 2084 | 2049 | 423.1 | 25824 | 298.1 | 26373 | +747 | +125.1 | strong |
| Call | 26000 | 116055 | 70879 | 339.5 | 25659 | 284.9 | 26339 | +714 | +54.6 | strong |
| Put | 25250 | 950 | 804 | 201.4 | 25788 | 202.9 | 25049 | +577 | -1.6 | strong |
| Put | 25300 | 14125 | 9322 | 263.1 | 25664 | 217.0 | 25037 | +589 | +46.1 | strong |
| Put | 25350 | 968 | 835 | 279.9 | 25627 | 233.0 | 25070 | +556 | +46.9 | strong |
| Put | 25400 | 21489 | 15462 | 321.8 | 25577 | 249.5 | 25078 | +548 | +72.3 | strong |
| Put | 25450 | 1856 | 1677 | 297.6 | 25655 | 267.0 | 25152 | +473 | +30.6 | strong |
| Put | 25500 | 106957 | 62904 | 371.0 | 25572 | 284.4 | 25129 | +497 | +86.6 | strong |
| Put | 25550 | 1096 | 1020 | 331.3 | 25675 | 303.0 | 25219 | +407 | +28.3 | strong |
| Put | 25600 | 23319 | 20632 | 402.3 | 25607 | 323.6 | 25198 | +428 | +78.7 | strong |
| Put | 25650 | 1156 | 1134 | 356.0 | 25715 | 350.0 | 25294 | +332 | +6.0 | strong |
| Put | 25700 | 23192 | 22686 | 395.2 | 25680 | 366.4 | 25305 | +321 | +28.9 | strong |
| Put | 25750 | 3221 | 3192 | 390.9 | 25724 | 389.0 | 25359 | +267 | +1.9 | strong |
| Put | 25800 | 31714 | 31112 | 426.7 | 25718 | 412.6 | 25373 | +252 | +14.1 | strong |
| Put | 25850 | 1458 | 1449 | 399.4 | 25800 | 439.0 | 25451 | +175 | -39.6 | strong |
| Put | 25900 | 15362 | 15195 | 447.7 | 25769 | 468.0 | 25452 | +173 | -20.3 | strong |
| Put | 25950 | 1053 | 1041 | 388.2 | 25901 | 492.6 | 25562 | +64 | -104.5 | medium |
| Put | 26000 | 82434 | 39753 | 482.3 | 25799 | 519.8 | 25518 | +108 | -37.5 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 51 | 67% | +0.25% | -0.44 to +1.38% | 50% of 2 | up |
| monthly | PCR flat · quiet OI · walls same · near call wall | 37 | 69% | +0.28% | -0.97 to +1.68% | 0% of 1 | up |
| weekly | PCR up · put writing · walls same · near call wall | 28 | 78% | +0.28% | -0.36 to +0.92% | 20% of 5 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 23 | 57% | +0.06% | -0.28 to +0.90% | 0% of 1 | no clear direction |
| weekly | PCR down · call writing · walls same · near put wall | 20 | 60% | +0.13% | -1.00 to +0.85% | 60% of 5 | no clear direction |
| monthly | PCR flat · put writing · walls same · mid walls | 20 | 79% | +0.33% | -0.49 to +1.02% | 50% of 2 | up |
| weekly | PCR up · put writing · walls same · near put wall | 19 | 58% | +0.12% | -0.61 to +1.21% | 67% of 6 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 16 | 56% | +0.28% | -0.71 to +1.70% | 50% of 2 | no clear direction |
| weekly | PCR down · unwinding · walls same · mid walls | 14 | 70% | +0.14% | -0.40 to +0.90% | 67% of 6 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 14 | 77% | +0.37% | -0.07 to +1.52% | 20% of 5 | no clear direction |
| monthly | PCR flat · put writing · walls same · near call wall | 13 | 73% | +0.36% | -0.50 to +1.56% | 0% of 1 | no clear direction |
| weekly | PCR up · put writing · walls same · mid walls | 13 | 62% | +0.16% | -0.57 to +0.89% | 60% of 5 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 13 | 77% | +0.16% | -0.43 to +0.75% | 33% of 6 | no clear direction |
| monthly | PCR down · quiet OI · walls same · mid walls | 12 | 80% | +0.24% | -0.19 to +0.70% | 0% of 1 | no clear direction |
| monthly | PCR up · quiet OI · walls same · mid walls | 12 | 75% | +0.20% | -0.39 to +0.91% | 50% of 2 | no clear direction |
| monthly | PCR up · put and call writing · walls same · mid walls | 12 | 75% | +0.18% | -0.24 to +0.63% | 50% of 2 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 12 | 50% | +0.15% | -0.78 to +0.99% | 67% of 3 | no clear direction |
| weekly | PCR down · call writing · walls down · mid walls | 11 | 64% | +0.13% | -0.70 to +0.54% | 50% of 4 | no clear direction |
| weekly | PCR up · put and call writing · walls same · near put wall | 11 | 73% | +0.27% | -1.22 to +1.24% | 50% of 4 | no clear direction |
| monthly | PCR flat · put writing · walls same · near put wall | 11 | 78% | +0.13% | -0.83 to +0.98% | 0% of 1 | too few (9/10) |
| monthly | PCR up · put writing · walls same · near call wall | 11 | 50% | +0.18% | -0.40 to +0.93% | 50% of 2 | no clear direction |
| monthly | PCR down · call writing · walls same · mid walls | 11 | 40% | -0.04% | -0.51 to +0.49% | 50% of 2 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 11 | 64% | +0.02% | -1.01 to +1.12% | 100% of 1 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · mid walls | 10 | 57% | +0.11% | -0.16 to +0.71% | 50% of 2 | too few (7/10) |
| weekly | PCR up · put writing · walls up · near put wall | 10 | 60% | +0.38% | -0.13 to +1.65% | 20% of 5 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near put wall | 10 | 40% | +0.04% | -0.89 to +1.17% | 50% of 4 | no clear direction |
| monthly | PCR down · put and call writing · walls same · mid walls | 10 | 80% | +0.28% | -0.21 to +1.13% | 50% of 2 | no clear direction |
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 67% | +0.24% | -0.14 to +0.91% | 0% of 1 | too few (6/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 8 | 75% | -0.02% | -1.07 to +0.28% | 100% of 1 | too few (8/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 8 | 86% | +0.35% | -0.05 to +1.06% | 75% of 4 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 8 | 33% | +0.01% | -0.29 to +0.43% | 25% of 4 | too few (6/10) |
| weekly | PCR down · call writing · walls down · near call wall | 8 | 75% | +0.53% | -0.35 to +1.68% | 75% of 4 | too few (8/10) |
| monthly | PCR down · call writing · walls same · near call wall | 8 | 83% | +0.27% | -0.78 to +1.18% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls same · near call wall | 8 | 62% | +0.33% | -0.21 to +0.91% | 25% of 4 | too few (8/10) |
| monthly | PCR up · put writing · walls same · mid walls | 8 | 75% | +0.42% | -0.29 to +0.85% | 50% of 2 | too few (8/10) |
| weekly | PCR up · put writing · walls up · mid walls | 8 | 62% | +0.31% | -0.26 to +1.40% | 33% of 3 | too few (8/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 7 | 86% | +0.50% | -0.37 to +1.25% | 50% of 2 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 7 | 86% | +0.29% | -0.11 to +0.62% | 50% of 4 | too few (7/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 7 | 71% | +0.53% | -1.02 to +1.82% | 40% of 5 | too few (7/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 7 | 43% | -0.02% | -0.74 to +0.62% | 50% of 2 | too few (7/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 6 | 100% | +0.24% | +0.02 to +0.59% | 0% of 5 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 6 | 33% | +0.01% | -0.37 to +0.53% | 50% of 2 | too few (6/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 6 | 100% | +0.54% | +0.47 to +0.61% | 67% of 3 | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 6 | 83% | +0.20% | -0.99 to +1.17% | 33% of 3 | too few (6/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 6 | 40% | +0.15% | -0.15 to +0.76% | 50% of 2 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 6 | 67% | +0.37% | -1.11 to +1.69% | 0% of 3 | too few (6/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 6 | 67% | +0.12% | -0.32 to +0.68% | 50% of 6 | too few (6/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 5 | 100% | +0.17% | +0.07 to +0.30% | 50% of 2 | too few (5/10) |
| monthly | PCR up · quiet OI · walls same · near put wall | 5 | 50% | -0.00% | -0.29 to +0.31% | 0% of 1 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 5 | 60% | +0.15% | -0.07 to +0.33% | 100% of 1 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 5 | 20% | -0.12% | -0.69 to +0.99% | 50% of 2 | too few (5/10) |
| weekly | PCR down · call writing · walls down · near put wall | 5 | 60% | +0.09% | -0.51 to +0.73% | 0% of 2 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 5 | 40% | +0.06% | -0.68 to +0.75% | 50% of 2 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 80% | +0.26% | -0.02 to +0.90% | 33% of 3 | too few (5/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 5 | 75% | +0.20% | -0.02 to +0.37% | 100% of 2 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 5 | 100% | +0.19% | +0.16 to +0.25% | 67% of 3 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · near call wall | 4 | 100% | +0.61% | +0.01 to +1.22% | 67% of 3 | too few (2/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 4 |  |  |  | 100% of 4 | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 100% | +0.60% | +0.23 to +0.85% | 0% of 2 | too few (4/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 4 | 0% | -0.25% | -0.61 to -0.05% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put writing · walls same · mid walls | 4 | 75% | +0.17% | -0.05 to +0.50% | 50% of 2 | too few (4/10) |
| monthly | PCR down · quiet OI · walls same · near call wall | 4 | 50% | +0.06% | -0.15 to +0.26% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.15% | +0.06 to +0.25% | 100% of 1 | too few (4/10) |
| monthly | PCR down · quiet OI · walls same · near put wall | 4 | 25% | -0.05% | -0.37 to +0.57% | 0% of 1 | too few (4/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 4 | 100% | +0.79% | +0.14 to +1.65% | 0% of 1 | too few (4/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 4 | 100% | +0.50% | +0.37 to +0.62% | 0% of 1 | too few (4/10) |
| monthly | PCR up · call writing · walls same · near call wall | 4 | 25% | -0.26% | -0.51 to +0.29% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 4 | 33% | -0.12% | -0.33 to +0.03% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 50% | +0.04% | -0.08 to +0.18% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 4 | 50% | +0.06% | -0.63 to +0.58% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls down · near call wall | 4 | 100% | +0.76% | +0.15 to +1.56% | 33% of 3 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 4 | 67% | +0.11% | -0.19 to +0.32% | 0% of 2 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 4 | 100% | +0.53% | +0.02 to +1.21% | 100% of 1 | too few (4/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.09% | +0.08 to +0.11% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · call writing · walls down · mid walls | 3 | 67% | +0.04% | -0.25 to +0.31% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls down · near put wall | 3 | 100% | +0.06% | +0.01 to +0.12% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 3 | 33% | -0.22% | -0.37 to +0.01% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 3 | 50% | -0.03% | -0.43 to +0.37% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 3 | 67% | -0.03% | -0.44 to +0.19% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 3 | 100% | +0.10% | +0.02 to +0.21% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls up · near put wall | 3 | 67% | +0.13% | -0.39 to +0.52% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 3 | 67% | -0.09% | -1.22 to +0.65% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 3 | 100% | +0.28% | +0.07 to +0.50% | 100% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls down · mid walls | 3 | 67% | +0.18% | -0.61 to +0.64% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 100% | +0.43% | +0.17 to +0.78% | 0% of 3 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · near put wall | 3 | 67% | +0.38% | -0.18 to +0.91% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | -0.11% | -0.96 to +0.40% | 0% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 3 | 67% | +0.08% | -0.07 to +0.27% | 100% of 1 | too few (3/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 3 | 100% | +0.12% | +0.05 to +0.16% | 100% of 2 | too few (3/10) |
| monthly | PCR down · call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.03 to +0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 2 | 100% | +0.36% | +0.35 to +0.38% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls same · near put wall | 2 | 0% | -0.07% | -0.07 to -0.07% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 2 | 100% | +0.30% | +0.22 to +0.38% | 0% of 1 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 2 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.20% | +0.20 to +0.20% | 100% of 2 | too few (1/10) |
| weekly | PCR flat · put writing · walls down · near call wall | 2 | 50% | -0.01% | -0.24 to +0.21% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 2 | 50% | -0.57% | -1.32 to +0.18% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.38% | +0.14 to +0.63% | 0% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 100% | +0.30% | +0.29 to +0.31% | 100% of 2 | too few (2/10) |
| weekly | PCR up · put writing · walls down · mid walls | 2 | 100% | +0.30% | +0.12 to +0.48% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 2 | 100% | +0.43% | +0.31 to +0.56% | 0% of 1 | too few (2/10) |
| weekly | PCR down · quiet OI · walls same · mid walls | 2 | 100% | +0.49% | +0.49 to +0.49% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.01% | -0.15 to +0.16% |  | too few (2/10) |
| monthly | PCR up · call writing · walls same · near put wall | 2 | 100% | +0.21% | +0.18 to +0.24% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 50% | -0.08% | -0.49 to +0.34% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 2 | 100% | +0.34% | +0.16 to +0.52% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 100% | +0.23% | +0.23 to +0.23% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 2 | 100% | +0.83% | +0.69 to +0.98% |  | too few (2/10) |
| monthly | PCR up · call writing · walls same · mid walls | 2 | 50% | +0.04% | -0.19 to +0.28% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 100% | +0.29% | +0.19 to +0.40% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near put wall | 2 | 100% | +0.54% | +0.36 to +0.72% | 50% of 2 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 100% | +0.73% | +0.62 to +0.85% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls up · near put wall | 2 | 50% | +0.24% | -0.55 to +1.02% | 0% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 100% | +0.90% | +0.90 to +0.90% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.14% | +1.14 to +1.14% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near call wall | 1 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +1.21% | +1.21 to +1.21% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.35% | +0.35 to +0.35% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · near put wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -1.13% | -1.13 to -1.13% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 0% | -0.11% | -0.11 to -0.11% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +1.86% | +1.86 to +1.86% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.23% | -0.23 to -0.23% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.59% | +0.59 to +0.59% | 0% of 1 | too few (1/10) |
| weekly | PCR down · quiet OI · walls up · mid walls | 1 | 100% | +0.18% | +0.18 to +0.18% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · near put wall | 1 | 100% | +0.21% | +0.21 to +0.21% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.08% | -0.08 to -0.08% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls up · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 1 | 0% | -0.19% | -0.19 to -0.19% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 100% | +0.40% | +0.40 to +0.40% | 100% of 1 | too few (1/10) |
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
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.61 to +1.12% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 3 | 67% | +0.72% | -0.63 to +2.12% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.73% | -0.39 to +2.40% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 33% | +0.16% | -0.34 to +1.05% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 3 | 100% | +0.61% | +0.06 to +1.12% | 100% of 3 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 2 | 100% | +0.34% | +0.06 to +0.63% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls up · mid walls | 2 | 0% | -0.50% | -0.98 to -0.02% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls same · mid walls | 2 | 100% | +0.45% | +0.25 to +0.65% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | +0.53% | -0.63 to +1.68% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.55% | +0.51 to +0.58% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 0% | -1.15% | -1.75 to -0.54% | 100% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.51% | +0.51 to +0.51% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.75% | -1.75 to -1.75% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +1.58% | +1.58 to +1.58% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 100% | +0.68% | +0.68 to +0.68% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.58% | +0.58 to +0.58% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +1.68% | +1.68 to +1.68% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -1.03% | -1.03 to -1.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · near put wall | 1 | 100% | +2.12% | +2.12 to +2.12% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 0% | -1.03% | -1.03 to -1.03% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near call wall | 1 | 0% | -0.34% | -0.34 to -0.34% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +1.14% | +1.14 to +1.14% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.38% | +0.38 to +0.38% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +1.58% | +1.58 to +1.58% | 100% of 1 | too few (1/10) |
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
| intraday | monthly | writers even · few weak writers | 232 | 61% | +0.15% | up |
| intraday | weekly | writers even · few weak writers | 156 | 57% | +0.10% | no clear direction |
| intraday | monthly | writers even · weak calls | 104 | 73% | +0.14% | up |
| intraday | weekly | put writers stronger · weak calls | 80 | 76% | +0.32% | up |
| intraday | monthly | put writers stronger · weak calls | 63 | 85% | +0.57% | up |
| intraday | weekly | call writers stronger · few weak writers | 54 | 64% | +0.15% | up |
| intraday | weekly | call writers stronger · weak puts | 46 | 79% | +0.31% | up |
| intraday | weekly | put writers stronger · few weak writers | 44 | 83% | +0.36% | up |
| intraday | weekly | writers even · weak calls | 29 | 74% | +0.33% | up |
| intraday | monthly | writers even · weak puts | 23 | 82% | +0.41% | up |
| intraday | weekly | writers even · weak puts | 23 | 74% | +0.22% | up |
| intraday | monthly | call writers stronger · few weak writers | 15 | 62% | +0.06% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 67% | +0.16% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 7 | 29% | -0.51% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts | 5 | 100% | +0.66% | too few (5/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides | 1 | 0% | -0.29% | too few (1/10) |
| day | monthly | writers even · few weak writers | 18 | 53% | +0.19% | no clear direction |
| day | weekly | writers even · few weak writers | 9 | 67% | +0.41% | too few (9/10) |
| day | monthly | writers even · weak calls | 8 | 62% | +0.34% | too few (8/10) |
| day | weekly | put writers stronger · weak calls | 8 | 62% | +0.05% | too few (8/10) |
| day | monthly | put writers stronger · weak calls | 4 | 100% | +0.88% | too few (4/10) |
| day | weekly | call writers stronger · few weak writers | 4 | 100% | +1.32% | too few (3/10) |
| day | weekly | writers even · weak puts | 4 | 25% | -0.30% | too few (4/10) |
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
| intraday | monthly | writers even · weak calls · weekly bearish · 125m up | 45 | 93% | +0.31% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 44 | 52% | +0.23% | no clear direction |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m up | 42 | 46% | -0.03% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m up | 38 | 79% | +0.23% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 37 | 61% | +0.14% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 28 | 92% | +0.34% | up |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m up | 28 | 77% | +0.29% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 27 | 68% | +0.36% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 24 | 68% | +0.16% | no clear direction |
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
| intraday | weekly | writers even · weak puts · weekly bearish · 125m down | 9 | 88% | +0.37% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m sideways | 8 | 88% | +0.31% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 7 | 33% | -0.11% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 7 | 86% | +0.37% | too few (7/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 6 | 33% | -0.03% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m up | 5 | 40% | +0.15% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m down | 5 | 50% | -0.20% | too few (4/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 4 | 67% | +0.09% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 4 | 67% | +0.15% | too few (3/10) |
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
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m down | 1 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides · weekly sideways · 125m up | 1 | 0% | -0.29% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m down | 1 | 100% | +0.36% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m up | 1 | 100% | +0.91% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 6 | 50% | -0.28% | too few (6/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 5 | 60% | -0.14% | too few (5/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m up | 4 | 75% | +0.75% | too few (4/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 67% | +0.74% | too few (3/10) |
| day | monthly | writers even · weak calls · weekly bearish · 125m up | 4 | 75% | +0.88% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.26% | too few (4/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m down | 3 | 33% | -0.08% | too few (3/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m up | 3 | 33% | -0.47% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 100% | +0.95% | too few (3/10) |
| day | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 3 | 67% | +0.37% | too few (3/10) |
| day | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 2 | 100% | +1.32% | too few (2/10) |
| day | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 2 | 100% | +0.45% | too few (2/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +2.12% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m up | 2 | 100% | +1.73% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +0.86% | too few (2/10) |
| day | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.58% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.18% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 1 | 0% | -0.54% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m down | 1 | 0% | -0.39% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m up | 1 | 100% | +2.01% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly bearish · 125m down | 1 | 100% | +0.68% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly bearish · 125m up | 1 | 0% | -0.22% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -1.03% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
