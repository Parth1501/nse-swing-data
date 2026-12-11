# Nifty option chain pattern log
Updated 2026-12-11 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 951 snapshots over 39 trading days
- 1046 patterns logged; 218 different patterns so far

## Latest read (2026-12-11 09:45:31)

Nifty trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-15 (weekly) | 4.2 | 25709 | 1.141 | 25800 | 25500 | 26000 | ±1.24% (25389-26029) | 14.8 |
| 2026-12-29 (monthly) | 18.2 | 25711 | 1.219 | 25650 | 25500 | 26000 | ±2.63% (25035-26387) | 14.71 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls up · mid walls`. Seen 4 times before; Nifty was up after it 50% of the time, average +0.06%. Too few outcomes (4/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 181 times before; Nifty was up after it 61% of the time, average +0.13%. History points to a bull put spread, short put at or below the put wall 25500.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 49 times before; Nifty was up after it 76% of the time, average +0.35%. History points to a bull call debit spread, ATM to about the call wall 26000.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls up · mid walls`. Seen 1 times before; Nifty was up after it 0% of the time, average -0.39%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 11 times before; Nifty was up after it 64% of the time, average +0.35%. Too few outcomes (11/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Nifty was up after it 67% of the time, average +0.26%. Too few outcomes (3/20) to trade on.
- **Monthly, last 30 min**: `PCR down · call writing · walls same · mid walls`. Seen 11 times before; Nifty was up after it 40% of the time, average -0.04%. Too few outcomes (10/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 303 times before; Nifty was up after it 61% of the time, average +0.13%. History points to a bull call debit spread, ATM to about the call wall 26000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 85 times before; Nifty was up after it 61% of the time, average +0.19%. History points to a bull call debit spread, ATM to about the call wall 26000.
- **Monthly, today vs previous day**: `PCR flat · call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 23 times before; Nifty was up after it 52% of the time, average +0.16%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 5 times before; Nifty was up after it 40% of the time, average +0.28%. Too few outcomes (5/20) to trade on.

## Strong vs weak writers, weekly 2026-12-15

Strongest call writers at 26000, strongest put writers at 25600; weakest call writers at 25000, weakest put writers at 25800. Covers 76% of near-money call OI and 71% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25350 | 1026 | 668 | 431.2 | 25722 | 417.0 | 25781 | +72 | +14.2 | medium |
| Call | 25400 | 4613 | 3160 | 394.9 | 25728 | 375.9 | 25795 | +86 | +18.9 | medium |
| Call | 25450 | 3008 | 2717 | 356.5 | 25726 | 339.4 | 25806 | +98 | +17.1 | medium |
| Call | 25500 | 23183 | 11567 | 347.1 | 25759 | 303.1 | 25847 | +138 | +44.0 | strong |
| Call | 25550 | 13121 | 11986 | 281.1 | 25723 | 267.7 | 25831 | +122 | +13.4 | strong |
| Call | 25600 | 55559 | 49736 | 242.9 | 25719 | 234.7 | 25843 | +134 | +8.3 | strong |
| Call | 25650 | 46421 | 45107 | 210.0 | 25718 | 203.3 | 25860 | +151 | +6.7 | strong |
| Call | 25700 | 111222 | 100260 | 191.3 | 25731 | 175.0 | 25891 | +182 | +16.3 | strong |
| Call | 25750 | 79294 | 75375 | 172.3 | 25744 | 148.6 | 25922 | +213 | +23.7 | strong |
| Call | 25800 | 155466 | 135026 | 171.6 | 25782 | 125.8 | 25972 | +263 | +45.8 | strong |
| Call | 25850 | 77304 | 75574 | 162.5 | 25813 | 104.5 | 26012 | +304 | +57.9 | strong |
| Call | 25900 | 187642 | 168723 | 163.0 | 25855 | 86.7 | 26063 | +354 | +76.3 | strong |
| Call | 25950 | 87851 | 71742 | 152.2 | 25879 | 70.8 | 26102 | +393 | +81.4 | strong |
| Call | 26000 | 279936 | 190790 | 118.4 | 25854 | 57.4 | 26118 | +409 | +61.0 | strong |
| Call | 26050 | 79344 | 54487 | 95.8 | 25856 | 46.0 | 26146 | +437 | +49.7 | strong |
| Put | 25350 | 53020 | 43400 | 32.9 | 25769 | 39.1 | 25317 | +392 | -6.2 | strong |
| Put | 25400 | 144443 | 110366 | 39.2 | 25784 | 48.4 | 25361 | +348 | -9.2 | strong |
| Put | 25450 | 67117 | 59200 | 52.4 | 25757 | 59.5 | 25398 | +311 | -7.1 | strong |
| Put | 25500 | 231715 | 169464 | 65.9 | 25746 | 72.9 | 25434 | +275 | -7.0 | strong |
| Put | 25550 | 111313 | 99885 | 81.6 | 25735 | 87.0 | 25468 | +241 | -5.4 | strong |
| Put | 25600 | 214969 | 191388 | 95.9 | 25742 | 103.8 | 25504 | +205 | -7.8 | strong |
| Put | 25650 | 120250 | 104932 | 117.4 | 25728 | 122.8 | 25533 | +176 | -5.4 | strong |
| Put | 25700 | 189503 | 138228 | 131.2 | 25749 | 144.7 | 25569 | +140 | -13.5 | strong |
| Put | 25750 | 61359 | 48478 | 138.3 | 25783 | 168.6 | 25612 | +97 | -30.3 | medium |
| Put | 25800 | 101781 | 46860 | 131.9 | 25844 | 194.9 | 25668 | +41 | -63.0 | weak |
| Put | 25850 | 24735 | 20339 | 140.9 | 25881 | 224.2 | 25709 | -0 | -83.3 | weak |
| Put | 25900 | 52807 | 37620 | 149.2 | 25919 | 256.0 | 25751 | -42 | -106.8 | weak |
| Put | 25950 | 21644 | 13092 | 166.1 | 25929 | 290.3 | 25784 | -75 | -124.2 | weak |
| Put | 26000 | 75904 | 21118 | 194.3 | 25922 | 326.0 | 25806 | -97 | -131.7 | weak |
| Put | 26050 | 10514 | 4751 | 219.9 | 25924 | 364.7 | 25830 | -121 | -144.8 | weak |

## Strong vs weak writers, monthly 2026-12-29

Strongest call writers at 26000, strongest put writers at 25500; weakest call writers at -, weakest put writers at 26100. Covers 76% of near-money call OI and 76% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25350 | 400 | 297 | 586.4 | 25486 | 620.3 | 25936 | +226 | -33.9 | strong |
| Call | 25400 | 6380 | 4692 | 553.0 | 25450 | 580.0 | 25953 | +242 | -27.0 | strong |
| Call | 25450 | 473 | 353 | 520.1 | 25472 | 544.6 | 25970 | +259 | -24.5 | strong |
| Call | 25500 | 57843 | 35451 | 541.9 | 25550 | 513.0 | 26042 | +331 | +28.9 | strong |
| Call | 25550 | 667 | 633 | 502.9 | 25637 | 476.0 | 26053 | +342 | +26.9 | strong |
| Call | 25600 | 15956 | 14436 | 489.0 | 25584 | 449.8 | 26089 | +378 | +39.2 | strong |
| Call | 25650 | 954 | 917 | 452.9 | 25668 | 415.6 | 26103 | +392 | +37.3 | strong |
| Call | 25700 | 15225 | 14726 | 445.9 | 25683 | 390.0 | 26146 | +435 | +55.9 | strong |
| Call | 25750 | 2699 | 2669 | 404.9 | 25666 | 360.2 | 26155 | +444 | +44.6 | strong |
| Call | 25800 | 31551 | 30667 | 383.6 | 25641 | 333.4 | 26184 | +473 | +50.1 | strong |
| Call | 25850 | 2257 | 2233 | 391.2 | 25787 | 307.9 | 26241 | +531 | +83.4 | strong |
| Call | 25900 | 25486 | 25041 | 379.9 | 25787 | 286.2 | 26280 | +569 | +93.7 | strong |
| Call | 25950 | 3026 | 3008 | 367.2 | 25824 | 258.5 | 26317 | +607 | +108.7 | strong |
| Call | 26000 | 131802 | 96472 | 327.2 | 25736 | 241.4 | 26327 | +616 | +85.7 | strong |
| Call | 26050 | 2237 | 2212 | 317.1 | 25831 | 219.0 | 26367 | +656 | +98.1 | strong |
| Put | 25350 | 943 | 881 | 205.0 | 25726 | 162.9 | 25145 | +566 | +42.1 | strong |
| Put | 25400 | 20905 | 16228 | 282.8 | 25622 | 175.9 | 25117 | +594 | +106.9 | strong |
| Put | 25450 | 1430 | 1349 | 229.9 | 25744 | 192.2 | 25220 | +491 | +37.7 | strong |
| Put | 25500 | 113603 | 75374 | 328.0 | 25622 | 207.8 | 25172 | +539 | +120.2 | strong |
| Put | 25550 | 1612 | 1570 | 256.4 | 25727 | 226.3 | 25294 | +417 | +30.1 | strong |
| Put | 25600 | 22678 | 20863 | 355.9 | 25645 | 243.8 | 25244 | +467 | +112.1 | strong |
| Put | 25650 | 1989 | 1978 | 269.8 | 25789 | 264.9 | 25380 | +330 | +4.9 | strong |
| Put | 25700 | 17761 | 17512 | 358.0 | 25694 | 286.1 | 25342 | +369 | +71.9 | strong |
| Put | 25750 | 4611 | 4592 | 308.2 | 25746 | 307.9 | 25442 | +269 | +0.3 | strong |
| Put | 25800 | 33392 | 32999 | 378.3 | 25742 | 329.1 | 25422 | +289 | +49.3 | strong |
| Put | 25850 | 1706 | 1627 | 308.5 | 25844 | 356.4 | 25541 | +169 | -47.9 | strong |
| Put | 25900 | 20613 | 20503 | 371.7 | 25816 | 379.9 | 25528 | +182 | -8.3 | strong |
| Put | 25950 | 2255 | 2157 | 316.3 | 25872 | 407.0 | 25634 | +77 | -90.7 | medium |
| Put | 26000 | 102345 | 65529 | 402.5 | 25852 | 434.9 | 25598 | +113 | -32.4 | medium |
| Put | 26050 | 1136 | 1130 | 327.7 | 25948 | 458.1 | 25722 | -12 | -130.3 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 59 | 65% | +0.24% | -0.44 to +1.38% | 50% of 2 | up |
| monthly | PCR flat · quiet OI · walls same · near call wall | 44 | 70% | +0.23% | -0.97 to +1.68% | 0% of 1 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 66% | +0.09% | -0.28 to +0.90% | 0% of 1 | no clear direction |
| weekly | PCR up · put writing · walls same · near call wall | 29 | 78% | +0.28% | -0.36 to +0.92% | 20% of 5 | up |
| monthly | PCR flat · put writing · walls same · mid walls | 23 | 68% | +0.20% | -0.67 to +1.02% | 50% of 2 | no clear direction |
| weekly | PCR down · call writing · walls same · near put wall | 22 | 64% | +0.16% | -1.00 to +0.85% | 50% of 6 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 21 | 62% | +0.12% | -0.61 to +1.21% | 71% of 7 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 19 | 79% | +0.17% | -0.43 to +0.75% | 43% of 7 | up |
| weekly | PCR down · unwinding · walls same · mid walls | 18 | 64% | +0.09% | -0.40 to +0.90% | 71% of 7 | no clear direction |
| weekly | PCR up · put writing · walls same · mid walls | 17 | 65% | +0.15% | -0.68 to +0.89% | 67% of 6 | no clear direction |
| monthly | PCR up · quiet OI · walls same · mid walls | 17 | 65% | +0.18% | -0.39 to +0.91% | 50% of 2 | no clear direction |
| monthly | PCR down · quiet OI · walls same · mid walls | 16 | 85% | +0.33% | -0.19 to +0.74% | 0% of 1 | up |
| monthly | PCR flat · put and call writing · walls same · near call wall | 16 | 56% | +0.28% | -0.71 to +1.70% | 50% of 2 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 15 | 77% | +0.37% | -0.07 to +1.52% | 33% of 6 | no clear direction |
| monthly | PCR flat · put writing · walls same · near call wall | 14 | 67% | +0.32% | -0.50 to +1.56% | 0% of 1 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 13 | 46% | +0.13% | -0.78 to +0.99% | 75% of 4 | no clear direction |
| monthly | PCR flat · put writing · walls same · near put wall | 13 | 82% | +0.14% | -0.83 to +0.98% | 0% of 1 | up |
| weekly | PCR up · put and call writing · walls same · near put wall | 12 | 75% | +0.32% | -1.22 to +1.24% | 40% of 5 | no clear direction |
| weekly | PCR down · call writing · walls same · near call wall | 12 | 50% | +0.14% | -0.66 to +0.91% | 20% of 5 | no clear direction |
| weekly | PCR down · call writing · walls down · mid walls | 12 | 58% | +0.10% | -0.70 to +0.54% | 50% of 4 | no clear direction |
| monthly | PCR up · put and call writing · walls same · mid walls | 12 | 75% | +0.18% | -0.24 to +0.63% | 50% of 2 | no clear direction |
| monthly | PCR down · call writing · walls same · mid walls | 12 | 40% | -0.04% | -0.51 to +0.49% | 50% of 2 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 11 | 64% | +0.04% | -1.01 to +1.12% | 100% of 1 | no clear direction |
| monthly | PCR up · put writing · walls same · near call wall | 11 | 50% | +0.18% | -0.40 to +0.93% | 50% of 2 | no clear direction |
| weekly | PCR up · put writing · walls up · near put wall | 11 | 64% | +0.36% | -0.13 to +1.65% | 33% of 6 | no clear direction |
| monthly | PCR down · put and call writing · walls same · mid walls | 10 | 80% | +0.28% | -0.21 to +1.13% | 50% of 2 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near put wall | 10 | 40% | +0.04% | -0.89 to +1.17% | 50% of 4 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · mid walls | 10 | 57% | +0.11% | -0.16 to +0.71% | 50% of 2 | too few (7/10) |
| weekly | PCR up · put writing · walls up · mid walls | 9 | 56% | +0.22% | -0.47 to +1.40% | 33% of 3 | too few (9/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 9 | 43% | +0.04% | -0.29 to +0.43% | 40% of 5 | too few (7/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 9 | 88% | +0.34% | -0.05 to +1.06% | 80% of 5 | too few (8/10) |
| monthly | PCR up · put writing · walls same · mid walls | 9 | 78% | +0.45% | -0.29 to +0.85% | 50% of 2 | too few (9/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 8 | 75% | +0.40% | -0.37 to +1.25% | 50% of 2 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 8 | 75% | +0.23% | -0.16 to +0.62% | 50% of 4 | too few (8/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 8 | 75% | +0.03% | -1.07 to +0.39% | 100% of 1 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 67% | +0.24% | -0.14 to +0.91% | 0% of 1 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near call wall | 8 | 83% | +0.27% | -0.78 to +1.18% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 8 | 75% | +0.50% | -1.02 to +1.82% | 40% of 5 | too few (8/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 8 | 88% | +0.26% | -0.49 to +0.62% | 0% of 1 | too few (8/10) |
| weekly | PCR down · call writing · walls down · near call wall | 8 | 75% | +0.53% | -0.35 to +1.68% | 75% of 4 | too few (8/10) |
| monthly | PCR down · quiet OI · walls same · near call wall | 7 | 60% | -0.08% | -0.61 to +0.26% | 0% of 1 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 7 | 83% | +0.24% | -0.02 to +0.90% | 50% of 4 | too few (6/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 7 | 43% | -0.02% | -0.74 to +0.62% | 50% of 2 | too few (7/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 7 | 86% | +0.21% | -0.99 to +1.17% | 50% of 4 | too few (7/10) |
| monthly | PCR up · quiet OI · walls same · near put wall | 7 | 67% | +0.10% | -0.29 to +0.48% | 0% of 1 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 57% | +0.29% | -1.11 to +1.69% | 0% of 3 | too few (7/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 7 | 100% | +0.38% | +0.16 to +0.69% | 50% of 4 | too few (5/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 6 | 67% | +0.12% | -0.32 to +0.68% | 50% of 6 | too few (6/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 6 | 100% | +0.24% | +0.02 to +0.59% | 0% of 5 | too few (6/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 6 | 40% | +0.15% | -0.15 to +0.76% | 50% of 2 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 6 | 33% | +0.04% | -0.37 to +0.53% | 67% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.17% | -0.57 to +0.78% | 0% of 4 | too few (6/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 6 | 83% | +0.11% | -0.20 to +0.30% | 50% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 6 | 75% | +0.20% | -0.02 to +0.37% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 33% | -0.09% | -0.83 to +0.75% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · near put wall | 6 | 50% | +0.02% | -0.51 to +0.73% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.23% | -0.77 to +0.99% | 50% of 2 | too few (6/10) |
| monthly | PCR down · quiet OI · walls same · near put wall | 6 | 40% | -0.02% | -0.37 to +0.57% | 0% of 1 | too few (5/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 6 | 100% | +0.54% | +0.47 to +0.61% | 67% of 3 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.08 to +0.25% | 50% of 4 | too few (5/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 5 | 0% | -0.23% | -0.61 to -0.05% | 100% of 1 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 5 | 60% | +0.15% | -0.07 to +0.33% | 100% of 1 | too few (5/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 5 | 80% | +0.52% | -0.57 to +1.65% | 0% of 1 | too few (5/10) |
| weekly | PCR flat · call writing · walls down · mid walls | 5 | 80% | +0.15% | -0.25 to +0.48% | 67% of 3 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 60% | -0.06% | -0.37 to +0.21% | 0% of 2 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 5 | 67% | +0.16% | -0.09 to +0.50% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 5 | 40% | -0.33% | -0.96 to +0.40% | 0% of 1 | too few (5/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 5 |  |  |  | 100% of 5 | too few (0/10) |
| weekly | PCR down · unwinding · walls down · near call wall | 5 | 67% | +0.41% | -0.01 to +1.22% | 67% of 3 | too few (3/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 5 | 50% | +0.06% | -0.63 to +0.58% | 50% of 2 | too few (4/10) |
| monthly | PCR down · put writing · walls same · mid walls | 4 | 75% | +0.17% | -0.05 to +0.50% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls down · near call wall | 4 | 100% | +0.76% | +0.15 to +1.56% | 33% of 3 | too few (4/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.15% | +0.06 to +0.25% | 100% of 1 | too few (4/10) |
| monthly | PCR up · call writing · walls same · mid walls | 4 | 33% | -0.00% | -0.19 to +0.28% | 100% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 100% | +0.60% | +0.23 to +0.85% | 0% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 4 | 67% | +0.11% | -0.19 to +0.32% | 0% of 2 | too few (3/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 4 | 50% | +0.03% | -0.38 to +0.40% | 0% of 1 | too few (4/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 4 | 100% | +0.26% | +0.05 to +0.66% | 100% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 4 | 33% | -0.12% | -0.33 to +0.03% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 4 | 100% | +0.53% | +0.02 to +1.21% | 100% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 100% | +0.38% | +0.12 to +0.65% | 50% of 2 | too few (4/10) |
| monthly | PCR up · call writing · walls same · near call wall | 4 | 25% | -0.26% | -0.51 to +0.29% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 3 | 100% | +0.42% | +0.23 to +0.56% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 3 | 50% | -0.03% | -0.43 to +0.37% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 3 | 67% | -0.03% | -0.44 to +0.19% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · unwinding · walls down · near put wall | 3 | 100% | +0.06% | +0.01 to +0.12% | 0% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls down · mid walls | 3 | 67% | +0.18% | -0.61 to +0.64% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.15% | +0.08 to +0.25% | 67% of 3 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 3 | 100% | +0.10% | +0.02 to +0.21% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 3 | 67% | -0.09% | -1.22 to +0.65% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls up · near put wall | 3 | 67% | +0.13% | -0.39 to +0.52% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 3 | 67% | +0.12% | -0.31 to +0.52% | 0% of 1 | too few (3/10) |
| monthly | PCR up · call writing · walls same · near put wall | 3 | 100% | +0.30% | +0.18 to +0.48% | 100% of 1 | too few (3/10) |
| monthly | PCR down · unwinding · walls same · near call wall | 3 | 100% | +0.33% | +0.33 to +0.33% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.42% | +0.35 to +0.54% | 50% of 2 | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 3 | 67% | +0.08% | -0.07 to +0.27% | 100% of 1 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · near put wall | 3 | 67% | +0.38% | -0.18 to +0.91% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 2 | 50% | +0.14% | -0.35 to +0.63% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.03 to +0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls same · near put wall | 2 | 0% | -0.07% | -0.07 to -0.07% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 2 | 100% | +0.35% | +0.35 to +0.35% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 2 | 50% | -0.57% | -1.32 to +0.18% | 0% of 1 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 2 | 100% | +0.25% | +0.18 to +0.32% | 0% of 1 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 2 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 2 | 100% | +0.30% | +0.22 to +0.38% | 0% of 1 | too few (2/10) |
| weekly | PCR down · quiet OI · walls same · mid walls | 2 | 100% | +0.33% | +0.17 to +0.49% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.01% | -0.08 to +0.11% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 50% | -0.08% | -0.49 to +0.34% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.17% | +0.02 to +0.33% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 100% | +0.73% | +0.62 to +0.85% | 0% of 2 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 2 | 100% | +0.83% | +0.69 to +0.98% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 100% | +0.20% | +0.17 to +0.23% | 100% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 100% | +0.33% | +0.26 to +0.40% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near put wall | 2 | 100% | +0.54% | +0.36 to +0.72% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put writing · walls same · near put wall | 2 | 100% | +0.12% | +0.04 to +0.21% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls up · near put wall | 2 | 50% | +0.24% | -0.55 to +1.02% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 2 | 50% | +0.08% | -0.57 to +0.72% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.38% | +0.14 to +0.63% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 50% | +0.19% | -0.40 to +0.79% | 0% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · near call wall | 2 | 50% | +0.05% | -0.51 to +0.62% | 100% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 100% | +0.30% | +0.29 to +0.31% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.20% | +0.20 to +0.20% | 100% of 2 | too few (1/10) |
| weekly | PCR flat · put writing · walls down · near call wall | 2 | 50% | -0.01% | -0.24 to +0.21% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +1.21% | +1.21 to +1.21% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.14% | +1.14 to +1.14% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls up · near put wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -1.13% | -1.13 to -1.13% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 100% | +0.90% | +0.90 to +0.90% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · unwinding · walls up · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| weekly | PCR down · quiet OI · walls up · mid walls | 1 | 100% | +0.18% | +0.18 to +0.18% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls up · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 1 | 0% | -0.19% | -0.19 to -0.19% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.61% | -0.61 to -0.61% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +1.86% | +1.86 to +1.86% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.23% | -0.23 to -0.23% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -1.33% | -1.33 to -1.33% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls up · mid walls | 1 | 100% | +0.78% | +0.78 to +0.78% | 100% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.59% | +0.59 to +0.59% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.55% | +0.55 to +0.55% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · near call wall | 1 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR flat · quiet OI · walls down · near call wall | 1 | 0% | -0.14% | -0.14 to -0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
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
| monthly | PCR up · put and call writing · walls same · mid walls | 4 | 50% | +0.53% | -0.63 to +2.12% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 33% | +0.16% | -0.34 to +1.05% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.73% | -0.39 to +2.40% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 0% | -0.77% | -1.75 to -0.03% | 100% of 2 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.61 to +1.12% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 3 | 100% | +0.61% | +0.06 to +1.12% | 100% of 3 | too few (3/10) |
| monthly | PCR down · put writing · walls up · mid walls | 2 | 0% | -0.50% | -0.98 to -0.02% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls same · mid walls | 2 | 100% | +0.45% | +0.25 to +0.65% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 2 | 100% | +0.34% | +0.06 to +0.63% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | +0.53% | -0.63 to +1.68% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 2 | 0% | -0.39% | -0.39 to -0.39% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.55% | +0.51 to +0.58% | 50% of 2 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.51% | +0.51 to +0.51% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 1 | 0% | -0.94% | -0.94 to -0.94% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +1.58% | +1.58 to +1.58% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.75% | -1.75 to -1.75% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.58% | +0.58 to +0.58% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +1.68% | +1.68 to +1.68% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 100% | +0.68% | +0.68 to +0.68% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near call wall | 1 | 0% | -0.34% | -0.34 to -0.34% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · near put wall | 1 | 100% | +1.06% | +1.06 to +1.06% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +1.58% | +1.58 to +1.58% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · near put wall | 1 | 100% | +2.12% | +2.12 to +2.12% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.38% | +0.38 to +0.38% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +1.14% | +1.14 to +1.14% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.06% | +1.06 to +1.06% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.61% | -0.61 to -0.61% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +0.84% | +0.84 to +0.84% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 100% | +0.63% | +0.63 to +0.63% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.98% | -0.98 to -0.98% | 100% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 304 | 61% | +0.13% | up |
| intraday | weekly | writers even · few weak writers | 182 | 61% | +0.13% | up |
| intraday | monthly | writers even · weak calls | 106 | 71% | +0.12% | up |
| intraday | weekly | put writers stronger · weak calls | 87 | 72% | +0.27% | up |
| intraday | weekly | call writers stronger · few weak writers | 85 | 66% | +0.11% | up |
| intraday | monthly | put writers stronger · weak calls | 63 | 85% | +0.57% | up |
| intraday | weekly | call writers stronger · weak puts | 49 | 78% | +0.31% | up |
| intraday | weekly | put writers stronger · few weak writers | 44 | 83% | +0.36% | up |
| intraday | weekly | writers even · weak calls | 32 | 67% | +0.27% | no clear direction |
| intraday | monthly | writers even · weak puts | 25 | 83% | +0.44% | up |
| intraday | weekly | writers even · weak puts | 25 | 67% | +0.18% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers | 15 | 62% | +0.06% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 15 | 57% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 7 | 29% | -0.51% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts | 5 | 100% | +0.66% | too few (5/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides | 1 | 0% | -0.29% | too few (1/10) |
| day | monthly | writers even · few weak writers | 24 | 52% | +0.16% | no clear direction |
| day | weekly | writers even · few weak writers | 12 | 64% | +0.35% | no clear direction |
| day | weekly | put writers stronger · weak calls | 9 | 67% | +0.05% | too few (9/10) |
| day | monthly | writers even · weak calls | 8 | 62% | +0.34% | too few (8/10) |
| day | weekly | call writers stronger · few weak writers | 5 | 60% | +0.77% | too few (5/10) |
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
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 86 | 61% | +0.19% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 78 | 53% | +0.01% | no clear direction |
| intraday | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 57 | 78% | +0.39% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 50 | 76% | +0.35% | up |
| intraday | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 49 | 85% | +0.68% | up |
| intraday | monthly | writers even · weak calls · weekly bearish · 125m up | 45 | 93% | +0.31% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m up | 44 | 44% | -0.06% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 42 | 62% | +0.06% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m up | 38 | 79% | +0.23% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 37 | 61% | +0.14% | no clear direction |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 30 | 58% | +0.01% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 28 | 92% | +0.34% | up |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m up | 28 | 77% | +0.29% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m down | 19 | 69% | +0.09% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m sideways | 19 | 37% | -0.11% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 18 | 94% | +0.48% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m sideways | 17 | 88% | +0.14% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 16 | 80% | +0.42% | up |
| intraday | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 14 | 83% | +0.16% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 14 | 83% | +0.12% | up |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m up | 14 | 100% | +0.73% | up |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 14 | 43% | -0.08% | no clear direction |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m down | 12 | 100% | +0.55% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 12 | 91% | +0.16% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 12 | 45% | -0.07% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 12 | 91% | +0.33% | up |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 12 | 75% | +0.52% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 10 | 56% | +0.05% | too few (9/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 9 | 38% | -0.03% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 9 | 25% | -0.10% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m down | 9 | 88% | +0.37% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m sideways | 8 | 88% | +0.31% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 7 | 86% | +0.37% | too few (7/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m up | 5 | 40% | +0.15% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 5 | 75% | +0.32% | too few (4/10) |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m down | 5 | 50% | -0.20% | too few (4/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 5 | 0% | -0.34% | too few (4/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 50% | +0.01% | too few (4/10) |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m sideways | 4 | 33% | -0.06% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m sideways | 4 | 100% | +0.22% | too few (4/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bearish · 125m down | 3 | 100% | +0.84% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly bearish · 125m sideways | 3 | 0% | -0.83% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 67% | +0.09% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bearish · 125m sideways | 2 | 100% | +0.39% | too few (2/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m sideways | 2 | 100% | +0.59% | too few (2/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 2 | 0% | -0.49% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m up | 2 | 0% | -0.16% | too few (2/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 2 | 0% | -0.17% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m up | 2 | 0% | -0.27% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.02% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -1.33% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 1 | 100% | +0.63% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m down | 1 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.48% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides · weekly sideways · 125m up | 1 | 0% | -0.29% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m down | 1 | 100% | +0.36% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m up | 1 | 100% | +0.91% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 40% | +0.28% | too few (5/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 6 | 67% | -0.11% | too few (6/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m up | 4 | 75% | +0.75% | too few (4/10) |
| day | monthly | writers even · weak calls · weekly bearish · 125m up | 4 | 75% | +0.88% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 67% | +0.26% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.26% | too few (4/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m down | 3 | 33% | -0.08% | too few (3/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m up | 3 | 33% | -0.47% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 100% | +0.95% | too few (3/10) |
| day | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 3 | 67% | +0.37% | too few (3/10) |
| day | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 2 | 100% | +1.32% | too few (2/10) |
| day | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 2 | 100% | +0.45% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 2 | 50% | +0.49% | too few (2/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +1.04% | too few (2/10) |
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
