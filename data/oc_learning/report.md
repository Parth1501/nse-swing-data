# Nifty option chain pattern log
Updated 2026-12-17 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 1069 snapshots over 43 trading days
- 1177 patterns logged; 223 different patterns so far

## Latest read (2026-12-17 14:45:08)

Nifty trend: weekly **sideways**, 125-min **down**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-22 (weekly) | 5.0 | 25651 | 0.855 | 25700 | 25500 | 27000 | ±1.13% (25361-25941) | 12.09 |
| 2026-12-29 (monthly) | 12.0 | 25650 | 1.069 | 25700 | 25500 | 26000 | ±1.82% (25184-26117) | 12.5 |

- **Weekly, last 30 min**: `PCR flat · quiet OI · walls same · near put wall`. Seen 2 times before; Nifty was up after it 100% of the time, average +0.54%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 201 times before; Nifty was up after it 62% of the time, average +0.14%. History points to a bull put spread, short put at or below the put wall 25500.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 6 times before; Nifty was up after it 60% of the time, average +0.38%. Too few outcomes (5/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · near put wall`. Seen 1 times before; Nifty was up after it 100% of the time, average +1.06%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 13 times before; Nifty was up after it 62% of the time, average +0.29%. Too few outcomes (13/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Nifty was up after it 100% of the time, average +1.06%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near put wall`. Seen 39 times before; Nifty was up after it 72% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 26000.
  - Writers: `writers even · weak puts`. Seen 41 times before; Nifty was up after it 87% of the time, average +0.40%. History points to a bull call debit spread, ATM to about the call wall 26000.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 12 times before; Nifty was up after it 91% of the time, average +0.25%. Too few outcomes (11/20) to trade on.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls same · near put wall`. Seen 1 times before; Nifty was up after it 0% of the time, average -1.75%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · weak puts`. Seen 2 times before; Nifty was up after it 50% of the time, average +0.89%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Nifty was up after it 0% of the time, average -0.06%. Too few outcomes (1/20) to trade on.

## Strong vs weak writers, weekly 2026-12-22

Strongest call writers at 25800, strongest put writers at 25500; weakest call writers at 25500, weakest put writers at 25800. Covers 79% of near-money call OI and 64% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25300 | 4283 | 3316 | 338.3 | 25546 | 419.5 | 25638 | -12 | -81.2 | weak |
| Call | 25350 | 2238 | 2093 | 288.6 | 25529 | 375.4 | 25639 | -12 | -86.8 | weak |
| Call | 25400 | 8340 | 7803 | 261.0 | 25537 | 333.6 | 25661 | +10 | -72.5 | weak |
| Call | 25450 | 7722 | 7597 | 219.9 | 25523 | 294.4 | 25670 | +19 | -74.5 | weak |
| Call | 25500 | 47832 | 42313 | 194.8 | 25526 | 258.9 | 25695 | +44 | -64.1 | weak |
| Call | 25550 | 27245 | 26978 | 168.2 | 25528 | 226.8 | 25718 | +67 | -58.6 | medium |
| Call | 25600 | 78563 | 76372 | 164.8 | 25563 | 195.1 | 25765 | +114 | -30.3 | medium |
| Call | 25650 | 61520 | 60545 | 164.2 | 25611 | 165.5 | 25814 | +163 | -1.3 | strong |
| Call | 25700 | 117189 | 112166 | 161.3 | 25636 | 140.3 | 25861 | +211 | +21.1 | strong |
| Call | 25750 | 59516 | 57737 | 150.9 | 25656 | 117.5 | 25901 | +250 | +33.4 | strong |
| Call | 25800 | 188664 | 171433 | 143.3 | 25675 | 96.7 | 25943 | +292 | +46.6 | strong |
| Call | 25850 | 76725 | 70734 | 127.8 | 25684 | 80.5 | 25978 | +327 | +47.3 | strong |
| Call | 25900 | 144185 | 114024 | 102.2 | 25671 | 65.4 | 26002 | +351 | +36.8 | strong |
| Call | 25950 | 53406 | 37294 | 93.6 | 25684 | 53.0 | 26044 | +393 | +40.6 | strong |
| Call | 26000 | 208083 | 135043 | 65.1 | 25639 | 42.2 | 26065 | +414 | +22.8 | strong |
| Put | 25300 | 76744 | 29169 | 44.1 | 25638 | 28.1 | 25256 | +395 | +15.9 | strong |
| Put | 25350 | 34038 | 25390 | 51.1 | 25709 | 35.6 | 25299 | +352 | +15.5 | strong |
| Put | 25400 | 78693 | 52342 | 85.8 | 25582 | 44.4 | 25314 | +337 | +41.4 | strong |
| Put | 25450 | 45114 | 35489 | 102.6 | 25580 | 55.4 | 25347 | +303 | +47.2 | strong |
| Put | 25500 | 164259 | 112083 | 107.8 | 25606 | 68.5 | 25392 | +259 | +39.4 | strong |
| Put | 25550 | 62327 | 56077 | 127.7 | 25628 | 84.5 | 25422 | +228 | +43.1 | strong |
| Put | 25600 | 125781 | 101327 | 144.0 | 25616 | 103.5 | 25456 | +195 | +40.5 | strong |
| Put | 25650 | 54498 | 43934 | 139.1 | 25657 | 124.8 | 25511 | +140 | +14.4 | strong |
| Put | 25700 | 75373 | 49741 | 158.8 | 25698 | 148.6 | 25541 | +110 | +10.3 | medium |
| Put | 25750 | 20194 | 17544 | 172.8 | 25730 | 177.1 | 25577 | +74 | -4.2 | medium |
| Put | 25800 | 61955 | 42313 | 193.6 | 25749 | 205.7 | 25606 | +44 | -12.0 | weak |
| Put | 25850 | 10459 | 7243 | 214.9 | 25758 | 238.4 | 25635 | +16 | -23.6 | weak |
| Put | 25900 | 29973 | 7569 | 255.9 | 25728 | 273.0 | 25644 | +7 | -17.1 | weak |
| Put | 25950 | 6880 | 29 | 298.6 | 25725 | 310.0 | 25651 | -1 | -11.3 | weak |
| Put | 26000 | 42573 | 486 | 372.8 | 25650 | 351.7 | 25627 | +24 | +21.1 | weak |

## Strong vs weak writers, monthly 2026-12-29

Strongest call writers at 26000, strongest put writers at 25500; weakest call writers at -, weakest put writers at 26000. Covers 86% of near-money call OI and 84% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25300 | 5605 | 3736 | 586.1 | 25495 | 503.9 | 25886 | +236 | +82.2 | strong |
| Call | 25350 | 570 | 483 | 538.3 | 25568 | 463.8 | 25888 | +238 | +74.5 | strong |
| Call | 25400 | 9095 | 7626 | 486.5 | 25520 | 429.0 | 25886 | +236 | +57.5 | strong |
| Call | 25450 | 1105 | 1024 | 414.0 | 25566 | 393.0 | 25864 | +214 | +21.0 | strong |
| Call | 25500 | 75735 | 56674 | 433.6 | 25546 | 360.4 | 25934 | +284 | +73.2 | strong |
| Call | 25550 | 2711 | 2697 | 296.9 | 25544 | 327.1 | 25847 | +197 | -30.1 | strong |
| Call | 25600 | 26791 | 25637 | 367.9 | 25578 | 296.6 | 25968 | +318 | +71.2 | strong |
| Call | 25650 | 5138 | 5119 | 297.8 | 25636 | 268.6 | 25948 | +298 | +29.2 | strong |
| Call | 25700 | 32788 | 32521 | 325.4 | 25672 | 241.0 | 26025 | +375 | +84.4 | strong |
| Call | 25750 | 10918 | 10896 | 282.8 | 25665 | 215.4 | 26033 | +383 | +67.4 | strong |
| Call | 25800 | 50663 | 50094 | 311.6 | 25690 | 192.4 | 26112 | +462 | +119.2 | strong |
| Call | 25850 | 6849 | 6840 | 259.7 | 25724 | 171.8 | 26110 | +460 | +87.9 | strong |
| Call | 25900 | 37536 | 37271 | 293.7 | 25765 | 151.0 | 26194 | +544 | +142.7 | strong |
| Call | 25950 | 5400 | 5384 | 277.8 | 25806 | 132.8 | 26228 | +578 | +144.9 | strong |
| Call | 26000 | 151725 | 124934 | 279.5 | 25747 | 116.8 | 26280 | +629 | +162.8 | strong |
| Put | 25300 | 25680 | 22601 | 139.1 | 25785 | 84.4 | 25161 | +489 | +54.7 | strong |
| Put | 25350 | 2785 | 2716 | 130.8 | 25751 | 95.2 | 25219 | +431 | +35.6 | strong |
| Put | 25400 | 20509 | 17925 | 200.1 | 25690 | 109.6 | 25200 | +450 | +90.5 | strong |
| Put | 25450 | 6222 | 6162 | 169.5 | 25634 | 122.7 | 25280 | +370 | +46.8 | strong |
| Put | 25500 | 125230 | 92501 | 281.6 | 25635 | 141.0 | 25218 | +432 | +140.6 | strong |
| Put | 25550 | 4400 | 4375 | 201.1 | 25678 | 157.0 | 25349 | +301 | +44.1 | strong |
| Put | 25600 | 33261 | 31988 | 281.2 | 25656 | 177.8 | 25319 | +331 | +103.5 | strong |
| Put | 25650 | 5062 | 5056 | 220.8 | 25725 | 197.9 | 25429 | +221 | +22.9 | strong |
| Put | 25700 | 34560 | 34411 | 253.3 | 25752 | 221.1 | 25447 | +203 | +32.2 | strong |
| Put | 25750 | 9548 | 9538 | 262.6 | 25713 | 245.2 | 25487 | +163 | +17.3 | strong |
| Put | 25800 | 47561 | 47285 | 317.3 | 25752 | 272.9 | 25483 | +167 | +44.4 | strong |
| Put | 25850 | 3403 | 3359 | 263.6 | 25846 | 299.4 | 25586 | +64 | -35.8 | medium |
| Put | 25900 | 29491 | 29413 | 333.2 | 25812 | 330.3 | 25567 | +83 | +3.0 | medium |
| Put | 25950 | 2123 | 2100 | 282.1 | 25909 | 361.2 | 25668 | -18 | -79.1 | weak |
| Put | 26000 | 102912 | 74516 | 379.2 | 25855 | 397.4 | 25621 | +29 | -18.2 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 64 | 65% | +0.24% | -0.44 to +1.38% | 50% of 2 | up |
| monthly | PCR flat · quiet OI · walls same · near call wall | 57 | 73% | +0.20% | -0.97 to +1.68% | 0% of 1 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 40 | 72% | +0.15% | -0.28 to +1.09% | 0% of 1 | up |
| weekly | PCR up · put writing · walls same · near call wall | 29 | 78% | +0.28% | -0.36 to +0.92% | 33% of 6 | up |
| weekly | PCR down · call writing · walls same · near put wall | 25 | 68% | +0.21% | -1.00 to +1.08% | 43% of 7 | no clear direction |
| monthly | PCR flat · put writing · walls same · mid walls | 23 | 68% | +0.20% | -0.67 to +1.02% | 50% of 2 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 23 | 78% | +0.19% | -0.43 to +0.83% | 38% of 8 | up |
| weekly | PCR up · put writing · walls same · near put wall | 22 | 64% | +0.13% | -0.61 to +1.21% | 62% of 8 | no clear direction |
| weekly | PCR up · put writing · walls same · mid walls | 21 | 67% | +0.16% | -0.68 to +0.89% | 71% of 7 | no clear direction |
| monthly | PCR down · quiet OI · walls same · mid walls | 19 | 81% | +0.31% | -0.57 to +0.86% | 0% of 1 | up |
| monthly | PCR up · quiet OI · walls same · mid walls | 19 | 63% | +0.17% | -0.39 to +0.91% | 50% of 2 | no clear direction |
| weekly | PCR down · unwinding · walls same · mid walls | 18 | 64% | +0.09% | -0.40 to +0.90% | 71% of 7 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 17 | 71% | +0.33% | -0.07 to +1.52% | 43% of 7 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 16 | 56% | +0.28% | -0.71 to +1.70% | 50% of 2 | no clear direction |
| monthly | PCR down · call writing · walls same · mid walls | 15 | 36% | -0.02% | -0.51 to +0.82% | 50% of 2 | no clear direction |
| monthly | PCR flat · put writing · walls same · near call wall | 14 | 67% | +0.32% | -0.50 to +1.56% | 0% of 1 | no clear direction |
| weekly | PCR down · call writing · walls same · near call wall | 14 | 43% | +0.08% | -0.66 to +0.91% | 33% of 6 | no clear direction |
| weekly | PCR up · put and call writing · walls same · near put wall | 14 | 79% | +0.29% | -1.22 to +1.24% | 50% of 6 | up |
| weekly | PCR up · put and call writing · walls same · mid walls | 14 | 50% | +0.18% | -0.78 to +0.99% | 80% of 5 | no clear direction |
| weekly | PCR down · unwinding · walls same · near put wall | 13 | 64% | +0.13% | -0.29 to +0.56% | 50% of 6 | no clear direction |
| monthly | PCR up · put and call writing · walls same · mid walls | 13 | 69% | +0.15% | -0.24 to +0.63% | 50% of 2 | no clear direction |
| monthly | PCR flat · put writing · walls same · near put wall | 13 | 82% | +0.14% | -0.83 to +0.98% | 0% of 1 | up |
| weekly | PCR up · put writing · walls up · near put wall | 13 | 62% | +0.32% | -0.17 to +1.65% | 33% of 6 | no clear direction |
| monthly | PCR down · quiet OI · walls same · near call wall | 12 | 56% | -0.05% | -0.61 to +0.26% | 0% of 1 | too few (9/10) |
| weekly | PCR down · call writing · walls down · mid walls | 12 | 58% | +0.10% | -0.70 to +0.54% | 50% of 4 | no clear direction |
| weekly | PCR up · put writing · walls up · mid walls | 11 | 55% | +0.20% | -0.47 to +1.40% | 50% of 4 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near put wall | 11 | 36% | +0.03% | -0.89 to +1.17% | 50% of 4 | no clear direction |
| monthly | PCR up · quiet OI · walls same · near call wall | 11 | 82% | +0.20% | -0.49 to +0.62% | 0% of 1 | up |
| monthly | PCR up · put writing · walls same · near call wall | 11 | 50% | +0.18% | -0.40 to +0.93% | 50% of 2 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 11 | 64% | +0.04% | -1.01 to +1.12% | 100% of 1 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · mid walls | 10 | 57% | +0.11% | -0.16 to +0.71% | 50% of 2 | too few (7/10) |
| monthly | PCR up · put writing · walls same · mid walls | 10 | 70% | +0.38% | -0.29 to +0.85% | 50% of 2 | no clear direction |
| monthly | PCR down · put and call writing · walls same · mid walls | 10 | 80% | +0.28% | -0.21 to +1.13% | 50% of 2 | no clear direction |
| weekly | PCR up · unwinding · walls same · mid walls | 9 | 88% | +0.34% | -0.05 to +1.06% | 80% of 5 | too few (8/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 9 | 100% | +0.28% | +0.01 to +0.69% | 50% of 4 | too few (7/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 9 | 71% | +0.19% | -0.11 to +0.90% | 50% of 4 | too few (7/10) |
| monthly | PCR up · quiet OI · walls same · near put wall | 9 | 75% | +0.09% | -0.29 to +0.48% | 0% of 1 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 9 | 78% | +0.21% | -0.16 to +0.62% | 50% of 4 | too few (9/10) |
| monthly | PCR down · call writing · walls same · near call wall | 9 | 71% | +0.22% | -0.78 to +1.18% | 50% of 2 | too few (7/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 9 | 75% | +0.40% | -0.37 to +1.25% | 50% of 2 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 67% | +0.24% | -0.14 to +0.91% | 0% of 1 | too few (6/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 8 | 75% | +0.03% | -1.07 to +0.39% | 100% of 1 | too few (8/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 8 | 62% | -0.14% | -0.96 to +0.40% | 0% of 1 | too few (8/10) |
| monthly | PCR down · quiet OI · walls same · near put wall | 8 | 43% | +0.02% | -0.37 to +0.57% | 0% of 1 | too few (7/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 8 | 75% | +0.50% | -1.02 to +1.82% | 33% of 6 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 8 | 50% | +0.23% | -1.11 to +1.69% | 25% of 4 | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 8 | 50% | -0.03% | -0.83 to +0.75% | 67% of 3 | too few (8/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 8 | 75% | +0.11% | -0.99 to +1.17% | 50% of 4 | too few (8/10) |
| weekly | PCR down · call writing · walls down · near call wall | 8 | 75% | +0.53% | -0.35 to +1.68% | 75% of 4 | too few (8/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 8 | 38% | -0.02% | -0.74 to +0.62% | 50% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls down · near put wall | 7 | 57% | +0.08% | -0.51 to +0.73% | 33% of 3 | too few (7/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 7 | 86% | +0.16% | -0.34 to +0.59% | 0% of 5 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 7 | 29% | -0.20% | -0.77 to +0.99% | 67% of 3 | too few (7/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 6 | 83% | +0.11% | -0.20 to +0.30% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.17% | -0.57 to +0.78% | 20% of 5 | too few (6/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 6 | 50% | +0.06% | -0.08 to +0.25% | 50% of 4 | too few (6/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 6 | 40% | +0.15% | -0.15 to +0.76% | 50% of 2 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 6 | 33% | +0.04% | -0.37 to +0.53% | 67% of 3 | too few (6/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 6 | 67% | +0.39% | -0.57 to +1.65% | 0% of 1 | too few (6/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 6 | 75% | +0.20% | -0.02 to +0.37% | 100% of 3 | too few (4/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 6 | 67% | +0.12% | -0.32 to +0.68% | 50% of 6 | too few (6/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 6 | 100% | +0.54% | +0.47 to +0.61% | 67% of 3 | too few (3/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 6 | 100% | +0.20% | +0.06 to +0.55% | 100% of 1 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.41% | -0.31 to +0.85% | 0% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 5 |  |  |  | 100% of 5 | too few (0/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 5 | 60% | +0.21% | -0.63 to +0.83% | 67% of 3 | too few (5/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 5 | 100% | +0.26% | +0.05 to +0.66% | 100% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 5 | 67% | +0.16% | -0.09 to +0.50% | 100% of 3 | too few (3/10) |
| weekly | PCR up · put writing · walls down · near call wall | 5 | 80% | +0.52% | -0.42 to +1.56% | 33% of 3 | too few (5/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 5 | 60% | +0.15% | -0.07 to +0.33% | 100% of 1 | too few (5/10) |
| monthly | PCR up · call writing · walls same · mid walls | 5 | 50% | +0.12% | -0.19 to +0.49% | 100% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls down · near call wall | 5 | 67% | +0.41% | -0.01 to +1.22% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · call writing · walls down · mid walls | 5 | 80% | +0.15% | -0.25 to +0.48% | 67% of 3 | too few (5/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 5 | 0% | -0.23% | -0.61 to -0.05% | 100% of 1 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 60% | -0.06% | -0.37 to +0.21% | 33% of 3 | too few (5/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 5 | 33% | -0.12% | -0.33 to +0.03% | 67% of 3 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 4 | 67% | +0.11% | -0.19 to +0.32% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 100% | +0.38% | +0.12 to +0.65% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.13% | +0.08 to +0.25% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 4 | 50% | +0.03% | -0.38 to +0.40% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · put writing · walls same · near put wall | 4 | 75% | +0.31% | -0.18 to +0.91% | 50% of 2 | too few (4/10) |
| weekly | PCR up · call writing · walls same · near call wall | 4 | 50% | -0.01% | -0.51 to +0.62% | 100% of 2 | too few (4/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 4 | 75% | +0.37% | -0.40 to +1.05% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls down · near put wall | 4 | 67% | +0.03% | -0.05 to +0.12% | 0% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 4 | 75% | +0.20% | -0.07 to +0.55% | 100% of 1 | too few (4/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 4 | 100% | +0.53% | +0.02 to +1.21% | 100% of 1 | too few (4/10) |
| monthly | PCR down · put writing · walls same · mid walls | 4 | 75% | +0.17% | -0.05 to +0.50% | 50% of 2 | too few (4/10) |
| monthly | PCR up · call writing · walls same · near call wall | 4 | 25% | -0.26% | -0.51 to +0.29% | 50% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 3 | 50% | -0.03% | -0.43 to +0.37% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 3 | 67% | -0.03% | -0.44 to +0.19% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 3 | 100% | +0.10% | +0.02 to +0.21% | 0% of 1 | too few (3/10) |
| weekly | PCR up · quiet OI · walls same · near put wall | 3 | 67% | -0.10% | -0.83 to +0.41% | 100% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.14% | -0.49 to +0.34% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 3 | 67% | -0.09% | -1.22 to +0.65% | 0% of 1 | too few (3/10) |
| monthly | PCR up · call writing · walls same · near put wall | 3 | 100% | +0.30% | +0.18 to +0.48% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 3 | 67% | +0.12% | -0.31 to +0.52% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put writing · walls same · near put wall | 3 | 100% | +0.15% | +0.04 to +0.21% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls up · near put wall | 3 | 67% | +0.13% | -0.39 to +0.52% | 50% of 2 | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.42% | +0.35 to +0.54% | 50% of 2 | too few (3/10) |
| monthly | PCR down · unwinding · walls same · near call wall | 3 | 100% | +0.33% | +0.33 to +0.33% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · near put wall | 3 | 67% | +0.19% | -0.55 to +1.02% | 33% of 3 | too few (3/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 3 | 100% | +0.42% | +0.23 to +0.56% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 100% | +1.01% | +0.17 to +1.86% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near put wall | 3 | 100% | +0.54% | +0.36 to +0.72% | 50% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls down · mid walls | 3 | 67% | +0.18% | -0.61 to +0.64% | 50% of 2 | too few (3/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 2 | 100% | +0.25% | +0.18 to +0.32% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 2 | 50% | +0.14% | -0.35 to +0.63% |  | too few (2/10) |
| monthly | PCR down · put writing · walls same · near call wall | 2 | 100% | +0.35% | +0.35 to +0.35% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.38% | +0.14 to +0.63% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls down · near call wall | 2 | 100% | +0.30% | +0.30 to +0.30% | 50% of 2 | too few (1/10) |
| monthly | PCR down · call writing · walls same · near put wall | 2 | 0% | -0.07% | -0.07 to -0.07% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.01% | -0.08 to +0.11% | 100% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 100% | +0.33% | +0.26 to +0.40% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 2 | 100% | +0.83% | +0.69 to +0.98% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 100% | +0.20% | +0.17 to +0.23% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 100% | +0.73% | +0.62 to +0.85% | 0% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 2 | 50% | +0.02% | -0.19 to +0.23% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.17% | +0.02 to +0.33% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 2 | 50% | -0.57% | -1.32 to +0.18% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 2 | 50% | +0.08% | -0.57 to +0.72% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls down · near call wall | 2 | 50% | -0.01% | -0.24 to +0.21% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.20% | +0.20 to +0.20% | 100% of 2 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 100% | +0.30% | +0.29 to +0.31% | 100% of 2 | too few (2/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 2 | 100% | +0.30% | +0.22 to +0.38% | 0% of 1 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 2 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.03 to +0.03% | 0% of 1 | too few (1/10) |
| weekly | PCR down · quiet OI · walls same · mid walls | 2 | 100% | +0.33% | +0.17 to +0.49% | 100% of 2 | too few (2/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.14% | +1.14 to +1.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 100% | +0.90% | +0.90 to +0.90% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -1.13% | -1.13 to -1.13% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · near put wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +1.21% | +1.21 to +1.21% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.23% | -0.23 to -0.23% | 100% of 1 | too few (1/10) |
| weekly | PCR down · quiet OI · walls up · mid walls | 1 | 100% | +0.18% | +0.18 to +0.18% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -1.33% | -1.33 to -1.33% |  | too few (1/10) |
| monthly | PCR up · call writing · walls up · mid walls | 1 | 100% | +0.78% | +0.78 to +0.78% | 100% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.61% | -0.61 to -0.61% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.59% | +0.59 to +0.59% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls up · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls down · near call wall | 1 | 0% | -0.14% | -0.14 to -0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.55% | +0.55 to +0.55% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near call wall | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near put wall | 1 | 0% | -0.29% | -0.29 to -0.29% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR up · quiet OI · walls down · mid walls | 1 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · quiet OI · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR up · quiet OI · walls same · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.23% | +0.23 to +0.23% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls same · mid walls | 5 | 60% | +0.58% | -0.63 to +2.12% | 0% of 1 | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 100% | +0.47% | +0.04 to +1.12% | 100% of 4 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.61 to +1.12% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.73% | -0.39 to +2.40% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 33% | +0.16% | -0.34 to +1.05% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.50% | -1.75 to +0.79% | 100% of 3 | too few (3/10) |
| monthly | PCR down · put writing · walls same · mid walls | 2 | 100% | +0.45% | +0.25 to +0.65% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls up · mid walls | 2 | 0% | -0.50% | -0.98 to -0.02% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 2 | 100% | +0.34% | +0.06 to +0.63% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.73% | -0.12 to +1.58% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 2 | 0% | -1.75% | -1.75 to -1.75% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near call wall | 2 | 0% | -0.23% | -0.34 to -0.12% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | +0.53% | -0.63 to +1.68% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.55% | +0.51 to +0.58% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 2 | 100% | +1.06% | +1.06 to +1.06% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 1 | 0% | -0.94% | -0.94 to -0.94% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -0.90% | -0.90 to -0.90% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.58% | +0.58 to +0.58% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +1.68% | +1.68 to +1.68% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.51% | +0.51 to +0.51% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 100% | +0.68% | +0.68 to +0.68% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · near put wall | 1 | 100% | +2.12% | +2.12 to +2.12% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls same · near put wall | 1 | 100% | +1.06% | +1.06 to +1.06% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.38% | +0.38 to +0.38% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +1.58% | +1.58 to +1.58% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.61% | -0.61 to -0.61% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +1.14% | +1.14 to +1.14% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.39% | -0.39 to -0.39% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.90% | -0.90 to -0.90% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +0.84% | +0.84 to +0.84% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 100% | +0.63% | +0.63 to +0.63% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.98% | -0.98 to -0.98% | 100% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 352 | 60% | +0.12% | up |
| intraday | weekly | writers even · few weak writers | 202 | 62% | +0.14% | up |
| intraday | weekly | call writers stronger · few weak writers | 114 | 69% | +0.11% | up |
| intraday | monthly | writers even · weak calls | 106 | 71% | +0.12% | up |
| intraday | weekly | put writers stronger · weak calls | 88 | 71% | +0.26% | up |
| intraday | monthly | put writers stronger · weak calls | 63 | 85% | +0.57% | up |
| intraday | weekly | call writers stronger · weak puts | 52 | 80% | +0.33% | up |
| intraday | weekly | put writers stronger · few weak writers | 47 | 82% | +0.34% | up |
| intraday | monthly | writers even · weak puts | 42 | 87% | +0.40% | up |
| intraday | weekly | writers even · weak calls | 36 | 59% | +0.21% | no clear direction |
| intraday | weekly | writers even · weak puts | 28 | 61% | +0.16% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 16 | 53% | +0.08% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers | 15 | 62% | +0.06% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 7 | 29% | -0.51% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts | 6 | 100% | +0.64% | too few (6/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides | 1 | 100% | +0.10% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides | 1 | 0% | -0.29% | too few (1/10) |
| day | monthly | writers even · few weak writers | 26 | 54% | +0.13% | no clear direction |
| day | weekly | writers even · few weak writers | 14 | 62% | +0.29% | no clear direction |
| day | weekly | put writers stronger · weak calls | 9 | 67% | +0.05% | too few (9/10) |
| day | monthly | writers even · weak calls | 8 | 62% | +0.34% | too few (8/10) |
| day | weekly | call writers stronger · few weak writers | 6 | 67% | +0.77% | too few (6/10) |
| day | weekly | writers even · weak puts | 5 | 20% | -0.39% | too few (5/10) |
| day | monthly | put writers stronger · weak calls | 4 | 100% | +0.88% | too few (4/10) |
| day | monthly | writers even · weak puts | 3 | 50% | +0.89% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 3 | 33% | +0.32% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 100% | +0.95% | too few (3/10) |
| day | monthly | call writers stronger · few weak writers | 2 | 50% | +0.66% | too few (2/10) |
| day | weekly | writers even · weak calls | 2 | 50% | +1.00% | too few (2/10) |
| day | weekly | writers even · weak on both sides | 1 | 100% | +0.11% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 124 | 47% | +0.03% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 116 | 63% | +0.17% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 81 | 52% | -0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 62 | 79% | +0.35% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 59 | 65% | +0.07% | up |
| intraday | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 57 | 78% | +0.39% | up |
| intraday | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 49 | 85% | +0.68% | up |
| intraday | monthly | writers even · weak calls · weekly bearish · 125m up | 45 | 93% | +0.31% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m up | 44 | 44% | -0.06% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m up | 38 | 79% | +0.23% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 37 | 61% | +0.14% | no clear direction |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 30 | 58% | +0.01% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 28 | 92% | +0.34% | up |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m up | 28 | 77% | +0.29% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 22 | 95% | +0.20% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m down | 19 | 69% | +0.09% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m sideways | 19 | 37% | -0.11% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 18 | 88% | +0.23% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 18 | 94% | +0.48% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m sideways | 17 | 88% | +0.14% | up |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 17 | 35% | -0.11% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 16 | 80% | +0.42% | up |
| intraday | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 14 | 83% | +0.16% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 14 | 38% | -0.10% | no clear direction |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m up | 14 | 100% | +0.73% | up |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 13 | 91% | +0.25% | up |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m down | 12 | 100% | +0.55% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 12 | 91% | +0.33% | up |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 12 | 75% | +0.52% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 10 | 56% | +0.05% | too few (9/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 10 | 89% | +0.48% | too few (9/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 44% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 10 | 22% | -0.10% | too few (9/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m down | 9 | 88% | +0.37% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 8 | 88% | +0.33% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m sideways | 8 | 88% | +0.31% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 8 | 0% | -0.26% | too few (6/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 7 | 60% | +0.38% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 6 | 50% | +0.02% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m up | 5 | 40% | +0.15% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m down | 5 | 50% | -0.20% | too few (4/10) |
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
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 2 | 100% | +0.49% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m up | 2 | 0% | -0.27% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.02% | too few (1/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.55% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -1.33% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m down | 1 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 1 | 100% | +0.10% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.18% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.40% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides · weekly sideways · 125m up | 1 | 0% | -0.29% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.42% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m down | 1 | 100% | +0.36% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m up | 1 | 100% | +0.91% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 9 | 56% | -0.27% | too few (9/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 7 | 57% | +0.31% | too few (7/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 6 | 67% | -0.11% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 60% | +0.14% | too few (5/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m up | 4 | 75% | +0.75% | too few (4/10) |
| day | monthly | writers even · weak calls · weekly bearish · 125m up | 4 | 75% | +0.88% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.26% | too few (4/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m down | 3 | 33% | -0.08% | too few (3/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m up | 3 | 33% | -0.47% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 100% | +0.95% | too few (3/10) |
| day | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 3 | 67% | +0.37% | too few (3/10) |
| day | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 2 | 100% | +1.32% | too few (2/10) |
| day | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 2 | 100% | +0.45% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 2 | 50% | +0.49% | too few (2/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m down | 2 | 0% | -0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 2 | 0% | -0.07% | too few (2/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.45% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m up | 2 | 100% | +1.73% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 2 | 100% | +1.06% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 0% | -0.77% | too few (2/10) |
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
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 100% | +0.11% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly bearish · 125m down | 1 | 100% | +0.68% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly bearish · 125m up | 1 | 0% | -0.22% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.86% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
