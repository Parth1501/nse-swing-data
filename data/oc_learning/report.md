# Nifty option chain pattern log
Updated 2026-12-14 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 989 snapshots over 40 trading days
- 1086 patterns logged; 220 different patterns so far

## Latest read (2026-12-14 12:44:59)

Nifty trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-15 (weekly) | 1.1 | 25886 | 0.699 | 25900 | 25800 | 26000 | ±0.77% (25687-26084) | 18.59 |
| 2026-12-29 (monthly) | 15.1 | 25886 | 0.884 | 25700 | 25500 | 26000 | ±2.33% (25283-26488) | 14.41 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls same · mid walls`. Seen 7 times before; Nifty was up after it 43% of the time, average -0.06%. Too few outcomes (7/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 86 times before; Nifty was up after it 65% of the time, average +0.11%. History points to a bull put spread, short put at or below the put wall 25800.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 43 times before; Nifty was up after it 61% of the time, average +0.06%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · few weak writers`. Seen 5 times before; Nifty was up after it 80% of the time, average +0.93%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Nifty was up after it 100% of the time, average +1.45%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR down · quiet OI · walls same · near call wall`. Seen 7 times before; Nifty was up after it 60% of the time, average -0.08%. Too few outcomes (5/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 321 times before; Nifty was up after it 61% of the time, average +0.14%. History points to a bull call debit spread, ATM to about the call wall 26000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 99 times before; Nifty was up after it 59% of the time, average +0.17%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls same · near call wall`. Seen 3 times before; Nifty was up after it 67% of the time, average +0.73%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 24 times before; Nifty was up after it 54% of the time, average +0.18%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 6 times before; Nifty was up after it 50% of the time, average +0.35%. Too few outcomes (6/20) to trade on.

## Strong vs weak writers, weekly 2026-12-15

Strongest call writers at 26000, strongest put writers at 25800; weakest call writers at 25800, weakest put writers at 26000. Covers 90% of near-money call OI and 88% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25500 | 10390 | 6277 | 331.5 | 25758 | 406.2 | 25832 | -54 | -74.7 | weak |
| Call | 25550 | 3462 | 3239 | 275.7 | 25725 | 360.1 | 25826 | -60 | -84.4 | weak |
| Call | 25600 | 19378 | 18145 | 237.7 | 25736 | 315.7 | 25838 | -48 | -78.0 | weak |
| Call | 25650 | 14039 | 13843 | 192.6 | 25709 | 270.9 | 25843 | -43 | -78.2 | weak |
| Call | 25700 | 42335 | 40611 | 175.2 | 25744 | 229.2 | 25875 | -10 | -54.0 | weak |
| Call | 25750 | 32157 | 31500 | 158.8 | 25770 | 191.0 | 25909 | +23 | -32.2 | weak |
| Call | 25800 | 122773 | 116033 | 136.0 | 25787 | 155.8 | 25936 | +50 | -19.8 | weak |
| Call | 25850 | 151087 | 150605 | 115.3 | 25842 | 124.5 | 25965 | +80 | -9.2 | medium |
| Call | 25900 | 348044 | 340495 | 119.7 | 25884 | 97.7 | 26020 | +134 | +21.9 | strong |
| Call | 25950 | 252740 | 246325 | 100.9 | 25906 | 76.1 | 26051 | +165 | +24.8 | strong |
| Call | 26000 | 515952 | 474071 | 81.3 | 25895 | 59.0 | 26081 | +196 | +22.3 | strong |
| Call | 26050 | 165949 | 155144 | 62.8 | 25901 | 44.8 | 26113 | +227 | +18.1 | strong |
| Call | 26100 | 263100 | 232802 | 54.0 | 25904 | 33.5 | 26154 | +268 | +20.5 | strong |
| Call | 26150 | 129186 | 124015 | 41.6 | 25897 | 24.7 | 26192 | +306 | +16.9 | strong |
| Call | 26200 | 245710 | 211338 | 33.2 | 25886 | 18.1 | 26233 | +348 | +15.1 | strong |
| Call | 26250 | 127239 | 122250 | 20.0 | 25861 | 13.1 | 26270 | +384 | +6.9 | strong |
| Put | 25500 | 227251 | 190078 | 47.1 | 25796 | 9.1 | 25453 | +433 | +38.1 | strong |
| Put | 25550 | 88212 | 82174 | 63.6 | 25780 | 12.3 | 25486 | +399 | +51.3 | strong |
| Put | 25600 | 175758 | 163451 | 75.7 | 25781 | 17.0 | 25524 | +361 | +58.7 | strong |
| Put | 25650 | 99473 | 92808 | 93.1 | 25771 | 23.1 | 25557 | +329 | +70.0 | strong |
| Put | 25700 | 195800 | 169516 | 100.6 | 25791 | 31.7 | 25599 | +286 | +68.9 | strong |
| Put | 25750 | 163953 | 158418 | 87.6 | 25843 | 42.8 | 25662 | +223 | +44.9 | strong |
| Put | 25800 | 250933 | 228418 | 82.3 | 25879 | 58.2 | 25718 | +168 | +24.1 | strong |
| Put | 25850 | 162177 | 161184 | 84.8 | 25898 | 77.2 | 25765 | +120 | +7.5 | strong |
| Put | 25900 | 211395 | 206060 | 107.6 | 25907 | 100.7 | 25792 | +93 | +6.9 | medium |
| Put | 25950 | 75603 | 73051 | 126.2 | 25917 | 129.2 | 25824 | +62 | -3.0 | medium |
| Put | 26000 | 104822 | 82918 | 163.2 | 25907 | 161.3 | 25837 | +49 | +1.9 | weak |
| Put | 26050 | 21008 | 18341 | 185.3 | 25923 | 197.7 | 25865 | +21 | -12.3 | weak |
| Put | 26100 | 30943 | 22702 | 221.0 | 25917 | 236.1 | 25879 | +7 | -15.1 | weak |
| Put | 26150 | 5976 | 3458 | 258.1 | 25924 | 277.9 | 25892 | -6 | -19.8 | weak |
| Put | 26200 | 11806 | 6057 | 316.6 | 25895 | 321.6 | 25883 | +2 | -4.9 | weak |
| Put | 26250 | 2532 | 1836 | 353.7 | 25907 | 364.2 | 25896 | -11 | -10.5 | weak |

## Strong vs weak writers, monthly 2026-12-29

Strongest call writers at 26000, strongest put writers at 26000; weakest call writers at 25300, weakest put writers at 26300. Covers 83% of near-money call OI and 80% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25500 | 57393 | 35681 | 541.8 | 25559 | 588.4 | 26042 | +156 | -46.5 | strong |
| Call | 25550 | 584 | 556 | 508.9 | 25657 | 551.9 | 26059 | +173 | -43.0 | strong |
| Call | 25600 | 14657 | 13321 | 487.9 | 25592 | 514.8 | 26088 | +202 | -26.9 | strong |
| Call | 25650 | 875 | 850 | 434.5 | 25667 | 486.5 | 26085 | +199 | -52.0 | strong |
| Call | 25700 | 13033 | 12694 | 432.9 | 25687 | 448.1 | 26133 | +247 | -15.2 | strong |
| Call | 25750 | 2482 | 2457 | 401.5 | 25674 | 417.4 | 26151 | +266 | -16.0 | strong |
| Call | 25800 | 28796 | 28033 | 381.3 | 25649 | 385.9 | 26181 | +296 | -4.6 | strong |
| Call | 25850 | 2437 | 2422 | 367.8 | 25793 | 356.4 | 26218 | +332 | +11.3 | strong |
| Call | 25900 | 25401 | 25030 | 367.9 | 25794 | 329.4 | 26268 | +382 | +38.5 | strong |
| Call | 25950 | 3797 | 3774 | 346.7 | 25859 | 302.6 | 26297 | +411 | +44.1 | strong |
| Call | 26000 | 147278 | 114015 | 319.6 | 25764 | 277.0 | 26320 | +434 | +42.6 | strong |
| Call | 26050 | 2242 | 2214 | 308.1 | 25843 | 255.3 | 26358 | +473 | +52.8 | strong |
| Call | 26100 | 26442 | 25117 | 305.1 | 25854 | 231.5 | 26405 | +520 | +73.6 | strong |
| Call | 26150 | 2525 | 2500 | 280.8 | 25911 | 212.3 | 26431 | +545 | +68.4 | strong |
| Call | 26200 | 27601 | 25715 | 245.7 | 25797 | 190.9 | 26446 | +560 | +54.8 | strong |
| Call | 26250 | 2732 | 2613 | 227.4 | 25852 | 172.9 | 26477 | +592 | +54.5 | strong |
| Put | 25500 | 107017 | 71537 | 324.9 | 25625 | 132.4 | 25175 | +710 | +192.4 | strong |
| Put | 25550 | 1375 | 1343 | 249.9 | 25731 | 145.1 | 25300 | +585 | +104.8 | strong |
| Put | 25600 | 21159 | 19598 | 341.1 | 25662 | 159.8 | 25259 | +627 | +181.3 | strong |
| Put | 25650 | 2113 | 2106 | 255.6 | 25786 | 175.2 | 25394 | +491 | +80.4 | strong |
| Put | 25700 | 16163 | 15993 | 330.0 | 25710 | 192.7 | 25370 | +515 | +137.3 | strong |
| Put | 25750 | 3011 | 3001 | 295.6 | 25763 | 210.7 | 25454 | +431 | +84.9 | strong |
| Put | 25800 | 32489 | 32136 | 368.5 | 25751 | 230.9 | 25431 | +454 | +137.6 | strong |
| Put | 25850 | 2263 | 2201 | 289.1 | 25859 | 250.3 | 25561 | +325 | +38.8 | strong |
| Put | 25900 | 23633 | 23530 | 356.5 | 25825 | 272.9 | 25544 | +342 | +83.6 | strong |
| Put | 25950 | 4177 | 4107 | 296.9 | 25903 | 293.2 | 25653 | +232 | +3.6 | strong |
| Put | 26000 | 108827 | 74656 | 389.3 | 25858 | 321.0 | 25611 | +275 | +68.3 | strong |
| Put | 26050 | 1431 | 1425 | 330.0 | 25938 | 346.1 | 25720 | +166 | -16.1 | strong |
| Put | 26100 | 16567 | 16408 | 398.7 | 25903 | 374.7 | 25701 | +184 | +24.0 | strong |
| Put | 26150 | 853 | 848 | 356.2 | 26002 | 401.1 | 25794 | +92 | -44.9 | medium |
| Put | 26200 | 12991 | 12753 | 423.4 | 25943 | 430.8 | 25777 | +109 | -7.4 | medium |
| Put | 26250 | 586 | 559 | 439.4 | 25980 | 451.9 | 25811 | +75 | -12.5 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 61 | 66% | +0.26% | -0.44 to +1.38% | 50% of 2 | up |
| monthly | PCR flat · quiet OI · walls same · near call wall | 50 | 67% | +0.21% | -0.97 to +1.68% | 0% of 1 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 34 | 68% | +0.16% | -0.28 to +1.09% | 0% of 1 | up |
| weekly | PCR up · put writing · walls same · near call wall | 29 | 78% | +0.28% | -0.36 to +0.92% | 20% of 5 | up |
| monthly | PCR flat · put writing · walls same · mid walls | 23 | 68% | +0.20% | -0.67 to +1.02% | 50% of 2 | no clear direction |
| weekly | PCR down · call writing · walls same · near put wall | 23 | 65% | +0.20% | -1.00 to +1.08% | 50% of 6 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 21 | 76% | +0.20% | -0.43 to +0.83% | 43% of 7 | up |
| weekly | PCR up · put writing · walls same · near put wall | 21 | 62% | +0.12% | -0.61 to +1.21% | 71% of 7 | no clear direction |
| weekly | PCR up · put writing · walls same · mid walls | 19 | 68% | +0.19% | -0.68 to +0.89% | 67% of 6 | no clear direction |
| monthly | PCR down · quiet OI · walls same · mid walls | 18 | 87% | +0.37% | -0.19 to +0.86% | 0% of 1 | up |
| weekly | PCR down · unwinding · walls same · mid walls | 18 | 64% | +0.09% | -0.40 to +0.90% | 71% of 7 | no clear direction |
| monthly | PCR up · quiet OI · walls same · mid walls | 17 | 65% | +0.18% | -0.39 to +0.91% | 50% of 2 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 16 | 56% | +0.28% | -0.71 to +1.70% | 50% of 2 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 16 | 71% | +0.33% | -0.07 to +1.52% | 33% of 6 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 14 | 50% | +0.18% | -0.78 to +0.99% | 75% of 4 | no clear direction |
| monthly | PCR flat · put writing · walls same · near call wall | 14 | 67% | +0.32% | -0.50 to +1.56% | 0% of 1 | no clear direction |
| monthly | PCR flat · put writing · walls same · near put wall | 13 | 82% | +0.14% | -0.83 to +0.98% | 0% of 1 | up |
| weekly | PCR up · put and call writing · walls same · near put wall | 13 | 69% | +0.28% | -1.22 to +1.24% | 40% of 5 | no clear direction |
| weekly | PCR down · call writing · walls down · mid walls | 12 | 58% | +0.10% | -0.70 to +0.54% | 50% of 4 | no clear direction |
| weekly | PCR down · call writing · walls same · near call wall | 12 | 50% | +0.14% | -0.66 to +0.91% | 20% of 5 | no clear direction |
| monthly | PCR up · put and call writing · walls same · mid walls | 12 | 75% | +0.18% | -0.24 to +0.63% | 50% of 2 | no clear direction |
| monthly | PCR down · call writing · walls same · mid walls | 12 | 45% | +0.04% | -0.51 to +0.82% | 50% of 2 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 11 | 64% | +0.04% | -1.01 to +1.12% | 100% of 1 | no clear direction |
| weekly | PCR up · put writing · walls up · near put wall | 11 | 64% | +0.36% | -0.13 to +1.65% | 33% of 6 | no clear direction |
| monthly | PCR up · quiet OI · walls same · near call wall | 11 | 73% | +0.17% | -0.49 to +0.62% | 0% of 1 | no clear direction |
| monthly | PCR up · put writing · walls same · near call wall | 11 | 50% | +0.18% | -0.40 to +0.93% | 50% of 2 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near put wall | 10 | 40% | +0.04% | -0.89 to +1.17% | 50% of 4 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · mid walls | 10 | 57% | +0.11% | -0.16 to +0.71% | 50% of 2 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 10 | 50% | +0.04% | -0.29 to +0.43% | 40% of 5 | too few (8/10) |
| weekly | PCR up · put writing · walls up · mid walls | 10 | 60% | +0.24% | -0.47 to +1.40% | 33% of 3 | no clear direction |
| monthly | PCR down · put and call writing · walls same · mid walls | 10 | 80% | +0.28% | -0.21 to +1.13% | 50% of 2 | no clear direction |
| monthly | PCR up · put writing · walls same · mid walls | 9 | 78% | +0.45% | -0.29 to +0.85% | 50% of 2 | too few (9/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 9 | 88% | +0.34% | -0.05 to +1.06% | 80% of 5 | too few (8/10) |
| monthly | PCR down · call writing · walls same · near call wall | 9 | 71% | +0.22% | -0.78 to +1.18% | 50% of 2 | too few (7/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 8 | 75% | +0.03% | -1.07 to +0.39% | 100% of 1 | too few (8/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 8 | 75% | +0.40% | -0.37 to +1.25% | 50% of 2 | too few (8/10) |
| monthly | PCR down · quiet OI · walls same · near call wall | 8 | 60% | -0.08% | -0.61 to +0.26% | 0% of 1 | too few (5/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 67% | +0.24% | -0.14 to +0.91% | 0% of 1 | too few (6/10) |
| weekly | PCR down · call writing · walls down · near call wall | 8 | 75% | +0.53% | -0.35 to +1.68% | 75% of 4 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 8 | 75% | +0.23% | -0.16 to +0.62% | 50% of 4 | too few (8/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 8 | 75% | +0.50% | -1.02 to +1.82% | 40% of 5 | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 8 | 43% | -0.06% | -0.83 to +0.75% | 50% of 2 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 57% | +0.29% | -1.11 to +1.69% | 0% of 3 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 7 | 14% | -0.22% | -0.77 to +0.99% | 50% of 2 | too few (7/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 7 | 83% | +0.24% | -0.02 to +0.90% | 50% of 4 | too few (6/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 7 | 100% | +0.38% | +0.16 to +0.69% | 50% of 4 | too few (5/10) |
| weekly | PCR down · call writing · walls down · near put wall | 7 | 57% | +0.06% | -0.51 to +0.73% | 0% of 2 | too few (7/10) |
| monthly | PCR up · quiet OI · walls same · near put wall | 7 | 67% | +0.10% | -0.29 to +0.48% | 0% of 1 | too few (6/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 7 | 86% | +0.21% | -0.99 to +1.17% | 50% of 4 | too few (7/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 7 | 43% | -0.02% | -0.74 to +0.62% | 50% of 2 | too few (7/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 6 | 40% | +0.15% | -0.15 to +0.76% | 50% of 2 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 6 | 33% | +0.04% | -0.37 to +0.53% | 67% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.17% | -0.57 to +0.78% | 0% of 4 | too few (6/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 6 | 100% | +0.54% | +0.47 to +0.61% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 6 | 67% | +0.12% | -0.32 to +0.68% | 50% of 6 | too few (6/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 6 | 100% | +0.24% | +0.02 to +0.59% | 0% of 5 | too few (6/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 6 | 83% | +0.11% | -0.20 to +0.30% | 50% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 6 | 75% | +0.20% | -0.02 to +0.37% | 100% of 2 | too few (4/10) |
| monthly | PCR down · quiet OI · walls same · near put wall | 6 | 40% | -0.02% | -0.37 to +0.57% | 0% of 1 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.08 to +0.25% | 50% of 4 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · near call wall | 5 | 67% | +0.41% | -0.01 to +1.22% | 67% of 3 | too few (3/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 5 |  |  |  | 100% of 5 | too few (0/10) |
| monthly | PCR up · call writing · walls same · mid walls | 5 | 50% | +0.08% | -0.19 to +0.31% | 100% of 2 | too few (4/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 5 | 0% | -0.23% | -0.61 to -0.05% | 100% of 1 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 5 | 60% | +0.15% | -0.07 to +0.33% | 100% of 1 | too few (5/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 5 | 80% | +0.52% | -0.57 to +1.65% | 0% of 1 | too few (5/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 5 | 33% | -0.12% | -0.33 to +0.03% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 5 | 60% | +0.21% | -0.63 to +0.83% | 50% of 2 | too few (5/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 5 | 40% | -0.33% | -0.96 to +0.40% | 0% of 1 | too few (5/10) |
| weekly | PCR flat · call writing · walls down · mid walls | 5 | 80% | +0.15% | -0.25 to +0.48% | 67% of 3 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 5 | 67% | +0.16% | -0.09 to +0.50% | 100% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 60% | -0.06% | -0.37 to +0.21% | 0% of 2 | too few (5/10) |
| monthly | PCR down · put writing · walls same · mid walls | 4 | 75% | +0.17% | -0.05 to +0.50% | 50% of 2 | too few (4/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.15% | +0.06 to +0.25% | 100% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 100% | +0.60% | +0.23 to +0.85% | 0% of 2 | too few (4/10) |
| monthly | PCR up · call writing · walls same · near call wall | 4 | 25% | -0.26% | -0.51 to +0.29% | 50% of 2 | too few (4/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 4 | 100% | +0.53% | +0.02 to +1.21% | 100% of 1 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 4 | 67% | +0.11% | -0.19 to +0.32% | 0% of 2 | too few (3/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 4 | 50% | +0.03% | -0.38 to +0.40% | 0% of 1 | too few (4/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 4 | 100% | +0.26% | +0.05 to +0.66% | 100% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls down · near call wall | 4 | 100% | +0.76% | +0.15 to +1.56% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 100% | +0.38% | +0.12 to +0.65% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 3 | 100% | +0.42% | +0.23 to +0.56% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 3 | 67% | -0.03% | -0.44 to +0.19% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 3 | 50% | -0.03% | -0.43 to +0.37% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 3 | 100% | +0.10% | +0.02 to +0.21% | 0% of 1 | too few (3/10) |
| weekly | PCR up · call writing · walls same · near call wall | 3 | 67% | +0.05% | -0.51 to +0.62% | 100% of 1 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · near put wall | 3 | 67% | +0.38% | -0.18 to +0.91% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls down · near put wall | 3 | 100% | +0.06% | +0.01 to +0.12% | 0% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls down · mid walls | 3 | 67% | +0.18% | -0.61 to +0.64% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls up · near put wall | 3 | 67% | +0.13% | -0.39 to +0.52% | 50% of 2 | too few (3/10) |
| monthly | PCR up · call writing · walls same · near put wall | 3 | 100% | +0.30% | +0.18 to +0.48% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 3 | 67% | -0.09% | -1.22 to +0.65% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 3 | 67% | +0.12% | -0.31 to +0.52% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 3 | 67% | +0.48% | -0.40 to +1.05% | 0% of 2 | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.42% | +0.35 to +0.54% | 50% of 2 | too few (3/10) |
| monthly | PCR down · unwinding · walls same · near call wall | 3 | 100% | +0.33% | +0.33 to +0.33% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 3 | 67% | +0.08% | -0.07 to +0.27% | 100% of 1 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.15% | +0.08 to +0.25% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · call writing · walls up · near put wall | 3 | 33% | +0.13% | -0.55 to +1.02% | 0% of 2 | too few (3/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 2 | 50% | +0.14% | -0.35 to +0.63% |  | too few (2/10) |
| monthly | PCR down · put writing · walls same · near call wall | 2 | 100% | +0.35% | +0.35 to +0.35% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 2 | 100% | +0.30% | +0.22 to +0.38% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.03 to +0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls same · near put wall | 2 | 0% | -0.07% | -0.07 to -0.07% | 100% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 2 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 100% | +0.33% | +0.26 to +0.40% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.01% | -0.08 to +0.11% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.17% | +0.02 to +0.33% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 100% | +0.73% | +0.62 to +0.85% | 0% of 2 | too few (2/10) |
| weekly | PCR down · put writing · walls same · near put wall | 2 | 100% | +0.12% | +0.04 to +0.21% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 100% | +1.01% | +0.17 to +1.86% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 2 | 100% | +0.83% | +0.69 to +0.98% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 100% | +0.20% | +0.17 to +0.23% | 100% of 1 | too few (2/10) |
| weekly | PCR down · quiet OI · walls same · mid walls | 2 | 100% | +0.33% | +0.17 to +0.49% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.20% | +0.20 to +0.20% | 100% of 2 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 2 | 50% | -0.57% | -1.32 to +0.18% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 2 | 50% | +0.08% | -0.57 to +0.72% |  | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near put wall | 2 | 100% | +0.54% | +0.36 to +0.72% | 50% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 100% | +0.30% | +0.29 to +0.31% | 100% of 2 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 2 | 100% | +0.25% | +0.18 to +0.32% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls down · near call wall | 2 | 50% | -0.01% | -0.24 to +0.21% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.38% | +0.14 to +0.63% | 0% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 50% | -0.08% | -0.49 to +0.34% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.23% | -0.23 to -0.23% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.14% | +1.14 to +1.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 100% | +0.90% | +0.90 to +0.90% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · near put wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -1.13% | -1.13 to -1.13% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% | 100% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +1.21% | +1.21 to +1.21% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| weekly | PCR down · quiet OI · walls up · mid walls | 1 | 100% | +0.18% | +0.18 to +0.18% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls up · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 1 | 0% | -0.19% | -0.19 to -0.19% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls up · mid walls | 1 | 100% | +0.78% | +0.78 to +0.78% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.61% | -0.61 to -0.61% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.59% | +0.59 to +0.59% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -1.33% | -1.33 to -1.33% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.55% | +0.55 to +0.55% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · near call wall | 1 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR flat · quiet OI · walls down · near call wall | 1 | 0% | -0.14% | -0.14 to -0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near call wall | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near put wall | 1 | 0% | -0.29% | -0.29 to -0.29% | 100% of 1 | too few (1/10) |
| weekly | PCR up · quiet OI · walls same · near put wall | 1 | 0% | -0.83% | -0.83 to -0.83% |  | too few (1/10) |
| weekly | PCR up · quiet OI · walls down · mid walls | 1 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.23% | +0.23 to +0.23% |  | too few (1/10) |
| weekly | PCR up · quiet OI · walls same · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| weekly | PCR up · quiet OI · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · put and call writing · walls same · near call wall | 4 | 67% | +0.73% | -0.39 to +2.40% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 4 | 75% | +0.74% | -0.63 to +2.12% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 75% | +0.42% | -0.14 to +1.12% | 100% of 3 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.61 to +1.12% | 100% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.50% | -1.75 to +0.79% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 33% | +0.16% | -0.34 to +1.05% | 50% of 2 | too few (3/10) |
| monthly | PCR down · put writing · walls up · mid walls | 2 | 0% | -0.50% | -0.98 to -0.02% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | +0.53% | -0.63 to +1.68% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls same · mid walls | 2 | 100% | +0.45% | +0.25 to +0.65% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 2 | 100% | +0.34% | +0.06 to +0.63% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.55% | +0.51 to +0.58% | 50% of 2 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.51% | +0.51 to +0.51% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 1 | 0% | -0.94% | -0.94 to -0.94% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +1.58% | +1.58 to +1.58% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.75% | -1.75 to -1.75% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.58% | +0.58 to +0.58% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +1.68% | +1.68 to +1.68% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near call wall | 1 | 0% | -0.34% | -0.34 to -0.34% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · near put wall | 1 | 100% | +2.12% | +2.12 to +2.12% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 100% | +0.68% | +0.68 to +0.68% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls same · near put wall | 1 | 100% | +1.06% | +1.06 to +1.06% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +1.58% | +1.58 to +1.58% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.38% | +0.38 to +0.38% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +1.14% | +1.14 to +1.14% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.06% | +1.06 to +1.06% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.61% | -0.61 to -0.61% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.39% | -0.39 to -0.39% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +0.84% | +0.84 to +0.84% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 100% | +0.63% | +0.63 to +0.63% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.98% | -0.98 to -0.98% | 100% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 322 | 61% | +0.14% | up |
| intraday | weekly | writers even · few weak writers | 195 | 61% | +0.15% | up |
| intraday | monthly | writers even · weak calls | 106 | 71% | +0.12% | up |
| intraday | weekly | put writers stronger · weak calls | 88 | 71% | +0.26% | up |
| intraday | weekly | call writers stronger · few weak writers | 87 | 65% | +0.11% | up |
| intraday | monthly | put writers stronger · weak calls | 63 | 85% | +0.57% | up |
| intraday | weekly | call writers stronger · weak puts | 50 | 79% | +0.33% | up |
| intraday | weekly | put writers stronger · few weak writers | 47 | 82% | +0.34% | up |
| intraday | weekly | writers even · weak calls | 32 | 67% | +0.27% | no clear direction |
| intraday | monthly | writers even · weak puts | 27 | 85% | +0.52% | up |
| intraday | weekly | writers even · weak puts | 25 | 67% | +0.18% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers | 15 | 62% | +0.06% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 15 | 57% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 7 | 29% | -0.51% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts | 5 | 100% | +0.66% | too few (5/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides | 1 | 0% | -0.29% | too few (1/10) |
| day | monthly | writers even · few weak writers | 25 | 54% | +0.18% | no clear direction |
| day | weekly | writers even · few weak writers | 12 | 58% | +0.31% | no clear direction |
| day | weekly | put writers stronger · weak calls | 9 | 67% | +0.05% | too few (9/10) |
| day | monthly | writers even · weak calls | 8 | 62% | +0.34% | too few (8/10) |
| day | weekly | call writers stronger · few weak writers | 6 | 80% | +0.93% | too few (5/10) |
| day | monthly | put writers stronger · weak calls | 4 | 100% | +0.88% | too few (4/10) |
| day | weekly | writers even · weak puts | 4 | 25% | -0.26% | too few (4/10) |
| day | weekly | call writers stronger · weak puts | 3 | 33% | +0.32% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 100% | +0.95% | too few (3/10) |
| day | monthly | call writers stronger · few weak writers | 2 | 50% | +0.66% | too few (2/10) |
| day | weekly | writers even · weak calls | 2 | 50% | +1.00% | too few (2/10) |
| day | monthly | writers even · weak puts | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 100% | +0.11% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 110 | 51% | +0.07% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 100 | 59% | +0.17% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 78 | 53% | +0.01% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 60 | 73% | +0.35% | up |
| intraday | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 57 | 78% | +0.39% | up |
| intraday | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 49 | 85% | +0.68% | up |
| intraday | monthly | writers even · weak calls · weekly bearish · 125m up | 45 | 93% | +0.31% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m up | 44 | 44% | -0.06% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 44 | 61% | +0.06% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m up | 38 | 79% | +0.23% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 37 | 61% | +0.14% | no clear direction |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 30 | 58% | +0.01% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 28 | 92% | +0.34% | up |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m up | 28 | 77% | +0.29% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m down | 19 | 69% | +0.09% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m sideways | 19 | 37% | -0.11% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 18 | 88% | +0.23% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 18 | 94% | +0.48% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m sideways | 17 | 88% | +0.14% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 16 | 80% | +0.42% | up |
| intraday | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 14 | 83% | +0.16% | up |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m up | 14 | 100% | +0.73% | up |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 14 | 43% | -0.08% | no clear direction |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m down | 12 | 100% | +0.55% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 12 | 91% | +0.16% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 12 | 45% | -0.07% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 12 | 91% | +0.33% | up |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 12 | 75% | +0.52% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 10 | 56% | +0.05% | too few (9/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 44% | +0.10% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 9 | 25% | -0.10% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m down | 9 | 88% | +0.37% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m sideways | 8 | 88% | +0.31% | too few (8/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 83% | +0.72% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 7 | 86% | +0.37% | too few (7/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 6 | 50% | +0.02% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m up | 5 | 40% | +0.15% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m down | 5 | 50% | -0.20% | too few (4/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 5 | 75% | +0.48% | too few (4/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 5 | 0% | -0.34% | too few (4/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m sideways | 4 | 33% | -0.06% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m sideways | 4 | 100% | +0.22% | too few (4/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bearish · 125m down | 3 | 100% | +0.84% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly bearish · 125m sideways | 3 | 0% | -0.83% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 67% | +0.09% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bearish · 125m sideways | 2 | 100% | +0.39% | too few (2/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m sideways | 2 | 100% | +0.59% | too few (2/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 2 | 0% | -0.49% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m up | 2 | 0% | -0.16% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m up | 2 | 0% | -0.27% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.02% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -1.33% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 1 | 100% | +0.63% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m down | 1 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.48% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.18% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.58% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides · weekly sideways · 125m up | 1 | 0% | -0.29% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m down | 1 | 100% | +0.36% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m up | 1 | 100% | +0.91% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 7 | 50% | +0.35% | too few (6/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 6 | 67% | -0.11% | too few (6/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m up | 4 | 75% | +0.75% | too few (4/10) |
| day | monthly | writers even · weak calls · weekly bearish · 125m up | 4 | 75% | +0.88% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 50% | +0.16% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.26% | too few (4/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m down | 3 | 33% | -0.08% | too few (3/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m up | 3 | 33% | -0.47% | too few (3/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 3 | 100% | +1.45% | too few (2/10) |
| day | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 100% | +0.95% | too few (3/10) |
| day | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 3 | 67% | +0.37% | too few (3/10) |
| day | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 2 | 100% | +1.32% | too few (2/10) |
| day | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 2 | 100% | +0.45% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 2 | 50% | +0.49% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m up | 2 | 100% | +1.73% | too few (2/10) |
| day | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.58% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.18% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 1 | 0% | -0.54% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m down | 1 | 0% | -0.39% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 100% | +1.06% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m up | 1 | 100% | +2.01% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 100% | +0.11% | too few (1/10) |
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
