# Nifty option chain pattern log
Updated 2026-12-11 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 974 snapshots over 39 trading days
- 1070 patterns logged; 218 different patterns so far

## Latest read (2026-12-11 15:45:00)

Nifty trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-15 (weekly) | 4.0 | 25922 | 1.199 | 25900 | 25000 | 27000 | ±1.07% (25644-26199) | 12.87 |
| 2026-12-29 (monthly) | 18.0 | 25922 | 0.908 | 25650 | 25500 | 26000 | ±2.47% (25281-26563) | 13.89 |

- **Weekly, last 30 min**: `PCR flat · unwinding · walls down · mid walls`. Seen 4 times before; Nifty was up after it 33% of the time, average -0.12%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 190 times before; Nifty was up after it 63% of the time, average +0.15%. History points to a bull put spread, short put at or below the put wall 25000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 55 times before; Nifty was up after it 79% of the time, average +0.38%. History points to a bull call debit spread, ATM to about the call wall 27000.
- **Weekly, today vs previous day**: `PCR up · put writing · walls up · mid walls`. Seen 3 times before; Nifty was up after it 100% of the time, average +0.61%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 11 times before; Nifty was up after it 64% of the time, average +0.35%. Too few outcomes (11/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Nifty was up after it 67% of the time, average +0.26%. Too few outcomes (3/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near call wall`. Seen 46 times before; Nifty was up after it 71% of the time, average +0.23%. History points to a bull call debit spread, ATM to about the call wall 26000.
  - Writers: `writers even · few weak writers`. Seen 313 times before; Nifty was up after it 62% of the time, average +0.14%. History points to a bull call debit spread, ATM to about the call wall 26000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 91 times before; Nifty was up after it 63% of the time, average +0.19%. History points to a bull call debit spread, ATM to about the call wall 26000.
- **Monthly, today vs previous day**: `PCR down · call writing · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 23 times before; Nifty was up after it 57% of the time, average +0.19%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 5 times before; Nifty was up after it 60% of the time, average +0.45%. Too few outcomes (5/20) to trade on.

## Strong vs weak writers, weekly 2026-12-15

Strongest call writers at 26000, strongest put writers at 25500; weakest call writers at 25800, weakest put writers at 26200. Covers 76% of near-money call OI and 81% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25550 | 3575 | 3321 | 268.4 | 25709 | 421.8 | 25818 | -103 | -153.4 | weak |
| Call | 25600 | 18316 | 16793 | 231.9 | 25707 | 379.1 | 25832 | -90 | -147.2 | weak |
| Call | 25650 | 15144 | 14907 | 191.3 | 25696 | 336.8 | 25841 | -81 | -145.5 | weak |
| Call | 25700 | 42096 | 39654 | 171.1 | 25706 | 297.4 | 25871 | -51 | -126.4 | weak |
| Call | 25750 | 28060 | 27135 | 160.6 | 25727 | 260.6 | 25911 | -11 | -100.1 | weak |
| Call | 25800 | 81000 | 72860 | 153.5 | 25754 | 224.3 | 25954 | +32 | -70.8 | weak |
| Call | 25850 | 27806 | 27284 | 150.4 | 25791 | 192.6 | 26000 | +79 | -42.2 | medium |
| Call | 25900 | 104448 | 96303 | 146.8 | 25828 | 163.5 | 26047 | +125 | -16.7 | strong |
| Call | 25950 | 58324 | 51022 | 137.3 | 25860 | 135.6 | 26087 | +166 | +1.8 | strong |
| Call | 26000 | 162278 | 119047 | 103.6 | 25820 | 111.1 | 26104 | +182 | -7.5 | strong |
| Call | 26050 | 48926 | 37221 | 83.4 | 25826 | 90.1 | 26133 | +212 | -6.7 | strong |
| Call | 26100 | 111544 | 77285 | 78.6 | 25856 | 72.2 | 26179 | +257 | +6.4 | strong |
| Call | 26150 | 46162 | 40760 | 61.5 | 25837 | 56.6 | 26211 | +290 | +4.9 | strong |
| Call | 26200 | 118298 | 81570 | 50.3 | 25820 | 44.0 | 26250 | +329 | +6.4 | strong |
| Call | 26250 | 41178 | 35947 | 33.4 | 25787 | 33.2 | 26283 | +362 | +0.2 | strong |
| Call | 26300 | 118528 | 85561 | 27.6 | 25810 | 24.4 | 26328 | +406 | +3.2 | strong |
| Put | 25550 | 79911 | 73048 | 77.7 | 25744 | 26.1 | 25472 | +450 | +51.7 | strong |
| Put | 25600 | 148179 | 134590 | 95.7 | 25734 | 32.0 | 25504 | +418 | +63.7 | strong |
| Put | 25650 | 89802 | 82136 | 114.3 | 25725 | 40.7 | 25536 | +386 | +73.6 | strong |
| Put | 25700 | 164393 | 134485 | 131.3 | 25734 | 50.4 | 25569 | +353 | +80.9 | strong |
| Put | 25750 | 108408 | 102744 | 113.1 | 25809 | 61.9 | 25637 | +285 | +51.3 | strong |
| Put | 25800 | 140564 | 113774 | 121.7 | 25831 | 76.5 | 25678 | +243 | +45.2 | strong |
| Put | 25850 | 53708 | 52253 | 128.3 | 25857 | 94.5 | 25722 | +200 | +33.9 | strong |
| Put | 25900 | 108133 | 99944 | 139.8 | 25885 | 113.9 | 25760 | +162 | +25.9 | strong |
| Put | 25950 | 43157 | 38144 | 152.0 | 25910 | 136.2 | 25798 | +124 | +15.7 | strong |
| Put | 26000 | 86910 | 48513 | 194.0 | 25888 | 163.0 | 25806 | +116 | +31.0 | medium |
| Put | 26050 | 10722 | 6925 | 215.3 | 25906 | 191.8 | 25835 | +87 | +23.5 | medium |
| Put | 26100 | 19855 | 7803 | 250.0 | 25889 | 222.8 | 25850 | +72 | +27.3 | medium |
| Put | 26150 | 5234 | 1980 | 271.4 | 25917 | 256.4 | 25879 | +43 | +14.9 | weak |
| Put | 26200 | 10999 | 3319 | 335.0 | 25874 | 292.8 | 25865 | +57 | +42.2 | weak |
| Put | 26250 | 1888 | 1084 | 356.6 | 25909 | 332.6 | 25893 | +28 | +24.0 | weak |
| Put | 26300 | 5984 | 1709 | 395.3 | 25906 | 374.3 | 25905 | +17 | +21.0 | weak |

## Strong vs weak writers, monthly 2026-12-29

Strongest call writers at 26000, strongest put writers at 25500; weakest call writers at 25400, weakest put writers at 26600. Covers 82% of near-money call OI and 79% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25550 | 593 | 563 | 505.6 | 25644 | 601.8 | 26056 | +134 | -96.2 | strong |
| Call | 25600 | 16135 | 14663 | 487.9 | 25592 | 565.6 | 26088 | +166 | -77.7 | strong |
| Call | 25650 | 967 | 939 | 434.3 | 25667 | 532.2 | 26084 | +162 | -98.0 | strong |
| Call | 25700 | 14732 | 14347 | 432.8 | 25686 | 498.3 | 26133 | +211 | -65.5 | strong |
| Call | 25750 | 2437 | 2412 | 400.6 | 25667 | 461.9 | 26151 | +229 | -61.3 | strong |
| Call | 25800 | 28201 | 27424 | 382.5 | 25642 | 432.8 | 26183 | +261 | -50.2 | strong |
| Call | 25850 | 2299 | 2282 | 371.7 | 25781 | 407.2 | 26222 | +300 | -35.5 | strong |
| Call | 25900 | 23539 | 23137 | 377.4 | 25784 | 376.1 | 26277 | +356 | +1.2 | strong |
| Call | 25950 | 2506 | 2491 | 365.4 | 25824 | 347.4 | 26315 | +394 | +18.0 | strong |
| Call | 26000 | 137227 | 103837 | 324.2 | 25753 | 319.0 | 26324 | +402 | +5.2 | strong |
| Call | 26050 | 2130 | 2107 | 315.4 | 25833 | 295.1 | 26365 | +444 | +20.3 | strong |
| Call | 26100 | 23264 | 21895 | 316.8 | 25844 | 270.7 | 26417 | +495 | +46.1 | strong |
| Call | 26150 | 2701 | 2670 | 290.4 | 25914 | 247.9 | 26440 | +519 | +42.4 | strong |
| Call | 26200 | 26756 | 24852 | 248.0 | 25793 | 224.8 | 26448 | +526 | +23.1 | strong |
| Call | 26250 | 2318 | 2196 | 239.4 | 25844 | 206.7 | 26489 | +568 | +32.8 | strong |
| Call | 26300 | 14104 | 13276 | 216.9 | 25769 | 187.6 | 26517 | +595 | +29.4 | strong |
| Put | 25550 | 1653 | 1614 | 250.4 | 25731 | 147.7 | 25300 | +622 | +102.7 | strong |
| Put | 25600 | 22886 | 21110 | 351.3 | 25649 | 159.4 | 25249 | +673 | +191.9 | strong |
| Put | 25650 | 2166 | 2158 | 258.7 | 25783 | 176.3 | 25391 | +530 | +82.3 | strong |
| Put | 25700 | 18011 | 17827 | 331.0 | 25709 | 190.9 | 25369 | +553 | +140.0 | strong |
| Put | 25750 | 4088 | 4073 | 300.6 | 25755 | 208.9 | 25449 | +472 | +91.7 | strong |
| Put | 25800 | 31616 | 31256 | 375.3 | 25744 | 225.7 | 25425 | +497 | +149.6 | strong |
| Put | 25850 | 2244 | 2175 | 294.9 | 25851 | 245.9 | 25555 | +367 | +49.0 | strong |
| Put | 25900 | 19586 | 19483 | 370.8 | 25817 | 264.9 | 25529 | +393 | +105.8 | strong |
| Put | 25950 | 2065 | 1987 | 312.6 | 25878 | 288.6 | 25637 | +284 | +23.9 | strong |
| Put | 26000 | 102746 | 67935 | 395.7 | 25858 | 308.1 | 25604 | +318 | +87.6 | strong |
| Put | 26050 | 1412 | 1406 | 330.3 | 25940 | 333.9 | 25720 | +202 | -3.6 | strong |
| Put | 26100 | 15583 | 15422 | 401.4 | 25902 | 360.6 | 25699 | +223 | +40.8 | strong |
| Put | 26150 | 880 | 875 | 354.6 | 26005 | 385.7 | 25795 | +126 | -31.1 | strong |
| Put | 26200 | 12440 | 12201 | 423.6 | 25945 | 411.4 | 25776 | +145 | +12.2 | strong |
| Put | 26250 | 626 | 611 | 439.3 | 25980 | 443.0 | 25811 | +111 | -3.7 | medium |
| Put | 26300 | 4167 | 4093 | 471.0 | 25963 | 475.3 | 25829 | +93 | -4.3 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 61 | 66% | +0.26% | -0.44 to +1.38% | 50% of 2 | up |
| monthly | PCR flat · quiet OI · walls same · near call wall | 47 | 71% | +0.23% | -0.97 to +1.68% | 0% of 1 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 34 | 68% | +0.16% | -0.28 to +1.09% | 0% of 1 | up |
| weekly | PCR up · put writing · walls same · near call wall | 29 | 78% | +0.28% | -0.36 to +0.92% | 20% of 5 | up |
| weekly | PCR down · call writing · walls same · near put wall | 23 | 65% | +0.20% | -1.00 to +1.08% | 50% of 6 | no clear direction |
| monthly | PCR flat · put writing · walls same · mid walls | 23 | 68% | +0.20% | -0.67 to +1.02% | 50% of 2 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 21 | 62% | +0.12% | -0.61 to +1.21% | 71% of 7 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 20 | 80% | +0.21% | -0.43 to +0.83% | 43% of 7 | up |
| weekly | PCR up · put writing · walls same · mid walls | 19 | 68% | +0.19% | -0.68 to +0.89% | 67% of 6 | no clear direction |
| monthly | PCR down · quiet OI · walls same · mid walls | 18 | 87% | +0.37% | -0.19 to +0.86% | 0% of 1 | up |
| weekly | PCR down · unwinding · walls same · mid walls | 18 | 64% | +0.09% | -0.40 to +0.90% | 71% of 7 | no clear direction |
| monthly | PCR up · quiet OI · walls same · mid walls | 17 | 65% | +0.18% | -0.39 to +0.91% | 50% of 2 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 16 | 56% | +0.28% | -0.71 to +1.70% | 50% of 2 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 16 | 71% | +0.33% | -0.07 to +1.52% | 33% of 6 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 14 | 50% | +0.18% | -0.78 to +0.99% | 75% of 4 | no clear direction |
| monthly | PCR flat · put writing · walls same · near call wall | 14 | 67% | +0.32% | -0.50 to +1.56% | 0% of 1 | no clear direction |
| monthly | PCR flat · put writing · walls same · near put wall | 13 | 82% | +0.14% | -0.83 to +0.98% | 0% of 1 | up |
| weekly | PCR up · put and call writing · walls same · near put wall | 12 | 75% | +0.32% | -1.22 to +1.24% | 40% of 5 | no clear direction |
| weekly | PCR down · call writing · walls same · near call wall | 12 | 50% | +0.14% | -0.66 to +0.91% | 20% of 5 | no clear direction |
| weekly | PCR down · call writing · walls down · mid walls | 12 | 58% | +0.10% | -0.70 to +0.54% | 50% of 4 | no clear direction |
| monthly | PCR up · put and call writing · walls same · mid walls | 12 | 75% | +0.18% | -0.24 to +0.63% | 50% of 2 | no clear direction |
| monthly | PCR down · call writing · walls same · mid walls | 12 | 45% | +0.04% | -0.51 to +0.82% | 50% of 2 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 11 | 64% | +0.04% | -1.01 to +1.12% | 100% of 1 | no clear direction |
| monthly | PCR up · put writing · walls same · near call wall | 11 | 50% | +0.18% | -0.40 to +0.93% | 50% of 2 | no clear direction |
| weekly | PCR up · put writing · walls up · near put wall | 11 | 64% | +0.36% | -0.13 to +1.65% | 33% of 6 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near put wall | 10 | 40% | +0.04% | -0.89 to +1.17% | 50% of 4 | no clear direction |
| weekly | PCR up · put writing · walls up · mid walls | 10 | 60% | +0.24% | -0.47 to +1.40% | 33% of 3 | no clear direction |
| monthly | PCR down · put and call writing · walls same · mid walls | 10 | 80% | +0.28% | -0.21 to +1.13% | 50% of 2 | no clear direction |
| weekly | PCR down · unwinding · walls same · near put wall | 10 | 50% | +0.04% | -0.29 to +0.43% | 40% of 5 | too few (8/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 10 | 57% | +0.11% | -0.16 to +0.71% | 50% of 2 | too few (7/10) |
| monthly | PCR down · call writing · walls same · near call wall | 9 | 71% | +0.22% | -0.78 to +1.18% | 50% of 2 | too few (7/10) |
| monthly | PCR up · put writing · walls same · mid walls | 9 | 78% | +0.45% | -0.29 to +0.85% | 50% of 2 | too few (9/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 9 | 89% | +0.23% | -0.49 to +0.62% | 0% of 1 | too few (9/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 9 | 88% | +0.34% | -0.05 to +1.06% | 80% of 5 | too few (8/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 8 | 75% | +0.40% | -0.37 to +1.25% | 50% of 2 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 67% | +0.24% | -0.14 to +0.91% | 0% of 1 | too few (6/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 8 | 75% | +0.03% | -1.07 to +0.39% | 100% of 1 | too few (8/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 8 | 75% | +0.50% | -1.02 to +1.82% | 40% of 5 | too few (8/10) |
| weekly | PCR down · call writing · walls down · near call wall | 8 | 75% | +0.53% | -0.35 to +1.68% | 75% of 4 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 8 | 75% | +0.23% | -0.16 to +0.62% | 50% of 4 | too few (8/10) |
| monthly | PCR down · quiet OI · walls same · near call wall | 7 | 60% | -0.08% | -0.61 to +0.26% | 0% of 1 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 7 | 83% | +0.24% | -0.02 to +0.90% | 50% of 4 | too few (6/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 7 | 100% | +0.38% | +0.16 to +0.69% | 50% of 4 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 7 | 43% | -0.06% | -0.83 to +0.75% | 50% of 2 | too few (7/10) |
| monthly | PCR up · quiet OI · walls same · near put wall | 7 | 67% | +0.10% | -0.29 to +0.48% | 0% of 1 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 57% | +0.29% | -1.11 to +1.69% | 0% of 3 | too few (7/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 7 | 43% | -0.02% | -0.74 to +0.62% | 50% of 2 | too few (7/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 7 | 86% | +0.21% | -0.99 to +1.17% | 50% of 4 | too few (7/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 6 | 67% | +0.12% | -0.32 to +0.68% | 50% of 6 | too few (6/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 6 | 40% | +0.15% | -0.15 to +0.76% | 50% of 2 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 6 | 33% | +0.04% | -0.37 to +0.53% | 67% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.17% | -0.57 to +0.78% | 0% of 4 | too few (6/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 6 | 100% | +0.24% | +0.02 to +0.59% | 0% of 5 | too few (6/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 6 | 75% | +0.20% | -0.02 to +0.37% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.23% | -0.77 to +0.99% | 50% of 2 | too few (6/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 6 | 83% | +0.11% | -0.20 to +0.30% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · near put wall | 6 | 50% | +0.02% | -0.51 to +0.73% | 0% of 2 | too few (6/10) |
| monthly | PCR down · quiet OI · walls same · near put wall | 6 | 40% | -0.02% | -0.37 to +0.57% | 0% of 1 | too few (5/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 6 | 100% | +0.54% | +0.47 to +0.61% | 67% of 3 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.08 to +0.25% | 50% of 4 | too few (5/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 5 | 0% | -0.23% | -0.61 to -0.05% | 100% of 1 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 5 | 60% | +0.15% | -0.07 to +0.33% | 100% of 1 | too few (5/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 5 | 80% | +0.52% | -0.57 to +1.65% | 0% of 1 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 5 | 67% | +0.16% | -0.09 to +0.50% | 100% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 60% | -0.06% | -0.37 to +0.21% | 0% of 2 | too few (5/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 5 | 33% | -0.12% | -0.33 to +0.03% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 5 | 40% | -0.33% | -0.96 to +0.40% | 0% of 1 | too few (5/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 5 |  |  |  | 100% of 5 | too few (0/10) |
| weekly | PCR down · unwinding · walls down · near call wall | 5 | 67% | +0.41% | -0.01 to +1.22% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · call writing · walls down · mid walls | 5 | 80% | +0.15% | -0.25 to +0.48% | 67% of 3 | too few (5/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 5 | 60% | +0.21% | -0.63 to +0.83% | 50% of 2 | too few (5/10) |
| monthly | PCR down · put writing · walls same · mid walls | 4 | 75% | +0.17% | -0.05 to +0.50% | 50% of 2 | too few (4/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.15% | +0.06 to +0.25% | 100% of 1 | too few (4/10) |
| monthly | PCR up · call writing · walls same · mid walls | 4 | 33% | -0.00% | -0.19 to +0.28% | 100% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 100% | +0.60% | +0.23 to +0.85% | 0% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 4 | 67% | +0.11% | -0.19 to +0.32% | 0% of 2 | too few (3/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 4 | 50% | +0.03% | -0.38 to +0.40% | 0% of 1 | too few (4/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 4 | 100% | +0.26% | +0.05 to +0.66% | 100% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 100% | +0.38% | +0.12 to +0.65% | 50% of 2 | too few (4/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 4 | 100% | +0.53% | +0.02 to +1.21% | 100% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls down · near call wall | 4 | 100% | +0.76% | +0.15 to +1.56% | 33% of 3 | too few (4/10) |
| monthly | PCR up · call writing · walls same · near call wall | 4 | 25% | -0.26% | -0.51 to +0.29% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 3 | 100% | +0.42% | +0.23 to +0.56% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 3 | 50% | -0.03% | -0.43 to +0.37% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 3 | 67% | -0.03% | -0.44 to +0.19% | 0% of 1 | too few (3/10) |
| weekly | PCR up · call writing · walls same · near call wall | 3 | 67% | +0.05% | -0.51 to +0.62% | 100% of 1 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · near put wall | 3 | 67% | +0.38% | -0.18 to +0.91% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls down · near put wall | 3 | 100% | +0.06% | +0.01 to +0.12% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 3 | 100% | +0.10% | +0.02 to +0.21% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 3 | 67% | -0.09% | -1.22 to +0.65% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls up · near put wall | 3 | 67% | +0.13% | -0.39 to +0.52% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 3 | 67% | +0.12% | -0.31 to +0.52% | 0% of 1 | too few (3/10) |
| monthly | PCR up · call writing · walls same · near put wall | 3 | 100% | +0.30% | +0.18 to +0.48% | 100% of 1 | too few (3/10) |
| monthly | PCR down · unwinding · walls same · near call wall | 3 | 100% | +0.33% | +0.33 to +0.33% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.42% | +0.35 to +0.54% | 50% of 2 | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 3 | 67% | +0.08% | -0.07 to +0.27% | 100% of 1 | too few (3/10) |
| weekly | PCR up · call writing · walls down · mid walls | 3 | 67% | +0.18% | -0.61 to +0.64% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 3 | 67% | +0.48% | -0.40 to +1.05% | 0% of 2 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.15% | +0.08 to +0.25% | 67% of 3 | too few (3/10) |
| monthly | PCR down · call writing · walls same · near put wall | 2 | 0% | -0.07% | -0.07 to -0.07% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 2 | 100% | +0.35% | +0.35 to +0.35% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 2 | 50% | +0.14% | -0.35 to +0.63% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.03 to +0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 2 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 2 | 100% | +0.30% | +0.22 to +0.38% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.01% | -0.08 to +0.11% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.17% | +0.02 to +0.33% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 50% | -0.08% | -0.49 to +0.34% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 100% | +0.33% | +0.26 to +0.40% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 100% | +0.73% | +0.62 to +0.85% | 0% of 2 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 2 | 100% | +0.83% | +0.69 to +0.98% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 100% | +1.01% | +0.17 to +1.86% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 100% | +0.20% | +0.17 to +0.23% | 100% of 1 | too few (2/10) |
| weekly | PCR down · quiet OI · walls same · mid walls | 2 | 100% | +0.33% | +0.17 to +0.49% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put writing · walls same · near put wall | 2 | 100% | +0.12% | +0.04 to +0.21% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls up · near put wall | 2 | 50% | +0.24% | -0.55 to +1.02% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 2 | 50% | +0.08% | -0.57 to +0.72% |  | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near put wall | 2 | 100% | +0.54% | +0.36 to +0.72% | 50% of 2 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 2 | 100% | +0.25% | +0.18 to +0.32% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 2 | 50% | -0.57% | -1.32 to +0.18% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls down · near call wall | 2 | 50% | -0.01% | -0.24 to +0.21% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.38% | +0.14 to +0.63% | 0% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 100% | +0.30% | +0.29 to +0.31% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.20% | +0.20 to +0.20% | 100% of 2 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +1.21% | +1.21 to +1.21% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls up · near put wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -1.13% | -1.13 to -1.13% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 100% | +0.90% | +0.90 to +0.90% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.14% | +1.14 to +1.14% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| weekly | PCR down · quiet OI · walls up · mid walls | 1 | 100% | +0.18% | +0.18 to +0.18% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls up · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 1 | 0% | -0.19% | -0.19 to -0.19% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.61% | -0.61 to -0.61% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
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
| monthly | PCR up · put and call writing · walls same · mid walls | 4 | 75% | +0.74% | -0.63 to +2.12% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 100% | +0.61% | +0.06 to +1.12% | 100% of 3 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.73% | -0.39 to +2.40% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 33% | +0.16% | -0.34 to +1.05% | 50% of 2 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.61 to +1.12% | 100% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.50% | -1.75 to +0.79% | 100% of 2 | too few (3/10) |
| monthly | PCR down · put writing · walls same · mid walls | 2 | 100% | +0.45% | +0.25 to +0.65% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls up · mid walls | 2 | 0% | -0.50% | -0.98 to -0.02% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 2 | 100% | +0.34% | +0.06 to +0.63% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | +0.53% | -0.63 to +1.68% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.55% | +0.51 to +0.58% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.51% | +0.51 to +0.51% | 0% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +1.58% | +1.58 to +1.58% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.75% | -1.75 to -1.75% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.58% | +0.58 to +0.58% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +1.68% | +1.68 to +1.68% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 1 | 0% | -0.94% | -0.94 to -0.94% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · near put wall | 1 | 100% | +1.06% | +1.06 to +1.06% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 100% | +0.68% | +0.68 to +0.68% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near call wall | 1 | 0% | -0.34% | -0.34 to -0.34% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · near put wall | 1 | 100% | +2.12% | +2.12 to +2.12% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +1.58% | +1.58 to +1.58% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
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
| intraday | monthly | writers even · few weak writers | 314 | 62% | +0.14% | up |
| intraday | weekly | writers even · few weak writers | 191 | 63% | +0.15% | up |
| intraday | monthly | writers even · weak calls | 106 | 71% | +0.12% | up |
| intraday | weekly | put writers stronger · weak calls | 87 | 72% | +0.27% | up |
| intraday | weekly | call writers stronger · few weak writers | 85 | 66% | +0.11% | up |
| intraday | monthly | put writers stronger · weak calls | 63 | 85% | +0.57% | up |
| intraday | weekly | call writers stronger · weak puts | 49 | 78% | +0.33% | up |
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
| day | monthly | writers even · few weak writers | 24 | 57% | +0.19% | no clear direction |
| day | weekly | writers even · few weak writers | 12 | 64% | +0.35% | no clear direction |
| day | weekly | put writers stronger · weak calls | 9 | 67% | +0.05% | too few (9/10) |
| day | monthly | writers even · weak calls | 8 | 62% | +0.34% | too few (8/10) |
| day | weekly | call writers stronger · few weak writers | 5 | 80% | +0.93% | too few (5/10) |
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
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 92 | 63% | +0.19% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 78 | 53% | +0.01% | no clear direction |
| intraday | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 57 | 78% | +0.39% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 56 | 79% | +0.38% | up |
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
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 9 | 38% | +0.07% | too few (8/10) |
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
| intraday | weekly | put writers stronger · weak on both sides · weekly sideways · 125m up | 1 | 0% | -0.29% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m down | 1 | 100% | +0.36% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m up | 1 | 100% | +0.91% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 60% | +0.45% | too few (5/10) |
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
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.45% | too few (2/10) |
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
