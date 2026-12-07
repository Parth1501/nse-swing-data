# Nifty option chain pattern log
Updated 2026-12-07 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 860 snapshots over 35 trading days
- 947 patterns logged; 209 different patterns so far

## Latest read (2026-12-07 11:45:29)

Nifty trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-08 (weekly) | 1.2 | 25753 | 0.997 | 25750 | 25700 | 25800 | ±0.76% (25558-25948) | 18.29 |
| 2026-12-29 (monthly) | 22.2 | 25753 | 1.137 | 25500 | 25500 | 26000 | ±2.79% (25033-26472) | 14.2 |

- **Weekly, last 30 min**: `PCR up · put writing · walls down · mid walls`. Seen 2 times before; Nifty was up after it 100% of the time, average +0.30%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 163 times before; Nifty was up after it 56% of the time, average +0.09%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 32 times before; Nifty was up after it 63% of the time, average +0.30%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls same · mid walls`. Seen 2 times before; Nifty was up after it 100% of the time, average +0.55%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 10 times before; Nifty was up after it 70% of the time, average +0.41%. Too few outcomes (10/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Nifty was up after it 100% of the time, average +0.86%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR up · put writing · walls same · mid walls`. Seen 8 times before; Nifty was up after it 75% of the time, average +0.42%. Too few outcomes (8/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 256 times before; Nifty was up after it 63% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 26000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 54 times before; Nifty was up after it 61% of the time, average +0.22%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR down · put writing · walls same · mid walls`. Seen 2 times before; Nifty was up after it 100% of the time, average +0.45%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 19 times before; Nifty was up after it 53% of the time, average +0.20%. Too few outcomes (19/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Nifty was up after it 67% of the time, average +0.80%. Too few outcomes (3/20) to trade on.

## Strong vs weak writers, weekly 2026-12-08

Strongest call writers at 25800, strongest put writers at 25700; weakest call writers at 25600, weakest put writers at 25850. Covers 88% of near-money call OI and 87% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25400 | 5626 | 4836 | 325.8 | 25587 | 395.2 | 25726 | -27 | -69.4 | weak |
| Call | 25450 | 2794 | 2701 | 296.7 | 25596 | 349.2 | 25747 | -6 | -52.5 | weak |
| Call | 25500 | 26709 | 22574 | 247.0 | 25555 | 304.5 | 25747 | -6 | -57.5 | weak |
| Call | 25550 | 11724 | 11692 | 220.2 | 25576 | 261.0 | 25770 | +17 | -40.8 | weak |
| Call | 25600 | 47167 | 46493 | 206.4 | 25617 | 220.4 | 25806 | +54 | -14.0 | weak |
| Call | 25650 | 29858 | 29685 | 190.5 | 25658 | 181.4 | 25841 | +88 | +9.1 | medium |
| Call | 25700 | 162479 | 159441 | 166.9 | 25683 | 145.8 | 25867 | +114 | +21.1 | medium |
| Call | 25750 | 188256 | 187662 | 131.7 | 25736 | 114.6 | 25882 | +129 | +17.1 | strong |
| Call | 25800 | 373738 | 366797 | 112.2 | 25731 | 87.1 | 25912 | +159 | +25.1 | strong |
| Call | 25850 | 148162 | 146267 | 91.0 | 25738 | 65.2 | 25941 | +188 | +25.8 | strong |
| Call | 25900 | 212620 | 197102 | 75.0 | 25733 | 47.9 | 25975 | +222 | +27.2 | strong |
| Call | 25950 | 102073 | 94448 | 54.2 | 25731 | 34.4 | 26004 | +251 | +19.8 | strong |
| Call | 26000 | 354104 | 295520 | 52.2 | 25689 | 24.9 | 26052 | +299 | +27.3 | strong |
| Call | 26050 | 83233 | 71113 | 36.8 | 25731 | 17.6 | 26087 | +334 | +19.2 | strong |
| Call | 26100 | 148892 | 124404 | 32.5 | 25723 | 12.3 | 26133 | +380 | +20.2 | strong |
| Put | 25400 | 142080 | 118816 | 45.7 | 25704 | 11.9 | 25354 | +398 | +33.8 | strong |
| Put | 25450 | 84375 | 74197 | 55.0 | 25713 | 15.8 | 25395 | +358 | +39.2 | strong |
| Put | 25500 | 267760 | 235429 | 49.9 | 25741 | 20.8 | 25450 | +303 | +29.1 | strong |
| Put | 25550 | 106429 | 99220 | 66.3 | 25725 | 27.2 | 25484 | +269 | +39.1 | strong |
| Put | 25600 | 235450 | 224236 | 75.8 | 25734 | 36.2 | 25524 | +229 | +39.6 | strong |
| Put | 25650 | 155468 | 153817 | 79.6 | 25748 | 47.2 | 25570 | +182 | +32.4 | strong |
| Put | 25700 | 369441 | 352092 | 99.0 | 25748 | 62.5 | 25601 | +152 | +36.6 | strong |
| Put | 25750 | 241932 | 240221 | 93.0 | 25772 | 80.5 | 25657 | +96 | +12.5 | medium |
| Put | 25800 | 256135 | 249232 | 121.1 | 25764 | 104.0 | 25679 | +74 | +17.2 | medium |
| Put | 25850 | 56190 | 53787 | 138.9 | 25771 | 131.8 | 25711 | +42 | +7.0 | weak |
| Put | 25900 | 53743 | 42187 | 197.3 | 25747 | 164.2 | 25703 | +50 | +33.0 | weak |
| Put | 25950 | 12153 | 6675 | 191.0 | 25780 | 201.2 | 25759 | -6 | -10.3 | weak |
| Put | 26000 | 41684 | 8991 | 277.2 | 25741 | 240.9 | 25723 | +30 | +36.3 | weak |
| Put | 26050 | 3563 | 1162 | 324.0 | 25728 | 283.7 | 25726 | +27 | +40.3 | weak |
| Put | 26100 | 7650 | 3003 | 316.7 | 25773 | 328.1 | 25783 | -30 | -11.4 | weak |

## Strong vs weak writers, monthly 2026-12-29

Strongest call writers at 26000, strongest put writers at 25500; weakest call writers at 25050, weakest put writers at 26300. Covers 70% of near-money call OI and 70% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25400 | 6674 | 4816 | 542.2 | 25422 | 666.1 | 25942 | +189 | -123.9 | strong |
| Call | 25450 | 633 | 457 | 507.6 | 25427 | 602.4 | 25958 | +205 | -94.8 | strong |
| Call | 25500 | 61188 | 35803 | 534.4 | 25518 | 592.8 | 26034 | +282 | -58.4 | strong |
| Call | 25550 | 602 | 555 | 486.0 | 25548 | 560.3 | 26036 | +283 | -74.3 | strong |
| Call | 25600 | 17188 | 15369 | 490.7 | 25564 | 526.5 | 26091 | +338 | -35.8 | strong |
| Call | 25650 | 992 | 934 | 457.5 | 25623 | 493.5 | 26107 | +355 | -36.0 | strong |
| Call | 25700 | 18095 | 17231 | 446.3 | 25625 | 463.2 | 26146 | +394 | -16.9 | strong |
| Call | 25750 | 2857 | 2814 | 406.1 | 25628 | 432.4 | 26156 | +403 | -26.3 | strong |
| Call | 25800 | 33656 | 32448 | 389.7 | 25604 | 404.1 | 26190 | +437 | -14.4 | strong |
| Call | 25850 | 1708 | 1676 | 411.1 | 25724 | 375.6 | 26261 | +508 | +35.5 | strong |
| Call | 25900 | 16347 | 15760 | 396.9 | 25712 | 349.6 | 26297 | +544 | +47.2 | strong |
| Call | 25950 | 2016 | 1987 | 399.9 | 25781 | 325.2 | 26350 | +597 | +74.7 | strong |
| Call | 26000 | 107336 | 67326 | 334.1 | 25655 | 299.0 | 26334 | +581 | +35.1 | strong |
| Call | 26050 | 1790 | 1745 | 332.2 | 25754 | 273.4 | 26382 | +629 | +58.7 | strong |
| Call | 26100 | 15709 | 13827 | 330.9 | 25758 | 254.9 | 26431 | +678 | +76.0 | strong |
| Put | 25400 | 21740 | 15987 | 316.3 | 25578 | 173.0 | 25084 | +669 | +143.3 | strong |
| Put | 25450 | 1371 | 1258 | 290.8 | 25647 | 187.6 | 25159 | +594 | +103.3 | strong |
| Put | 25500 | 119435 | 76354 | 350.3 | 25584 | 201.3 | 25150 | +603 | +149.0 | strong |
| Put | 25550 | 1424 | 1368 | 312.0 | 25642 | 216.1 | 25238 | +515 | +96.0 | strong |
| Put | 25600 | 26135 | 23671 | 386.3 | 25612 | 233.0 | 25214 | +539 | +153.3 | strong |
| Put | 25650 | 1835 | 1818 | 330.3 | 25712 | 251.2 | 25320 | +433 | +79.1 | strong |
| Put | 25700 | 20879 | 20527 | 386.6 | 25665 | 267.8 | 25313 | +439 | +118.8 | strong |
| Put | 25750 | 2761 | 2746 | 367.8 | 25711 | 287.3 | 25382 | +371 | +80.5 | strong |
| Put | 25800 | 30313 | 29830 | 420.0 | 25706 | 308.9 | 25380 | +373 | +111.1 | strong |
| Put | 25850 | 1197 | 1067 | 388.7 | 25759 | 330.2 | 25461 | +292 | +58.5 | strong |
| Put | 25900 | 15584 | 15444 | 436.6 | 25762 | 352.3 | 25463 | +289 | +84.3 | strong |
| Put | 25950 | 1338 | 1047 | 401.2 | 25845 | 374.9 | 25549 | +204 | +26.4 | strong |
| Put | 26000 | 79196 | 38953 | 482.8 | 25793 | 400.3 | 25517 | +236 | +82.5 | strong |
| Put | 26050 | 584 | 570 | 430.3 | 25889 | 427.1 | 25620 | +133 | +3.1 | strong |
| Put | 26100 | 9646 | 9393 | 500.9 | 25841 | 460.0 | 25599 | +154 | +40.9 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 51 | 67% | +0.25% | -0.44 to +1.38% | 50% of 2 | up |
| monthly | PCR flat · quiet OI · walls same · near call wall | 37 | 69% | +0.28% | -0.97 to +1.68% | 0% of 1 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 30 | 68% | +0.10% | -0.28 to +0.90% | 0% of 1 | no clear direction |
| weekly | PCR up · put writing · walls same · near call wall | 28 | 78% | +0.28% | -0.36 to +0.92% | 20% of 5 | up |
| weekly | PCR down · call writing · walls same · near put wall | 21 | 62% | +0.13% | -1.00 to +0.85% | 60% of 5 | no clear direction |
| monthly | PCR flat · put writing · walls same · mid walls | 20 | 79% | +0.33% | -0.49 to +1.02% | 50% of 2 | up |
| weekly | PCR up · put writing · walls same · near put wall | 20 | 60% | +0.12% | -0.61 to +1.21% | 67% of 6 | no clear direction |
| weekly | PCR down · unwinding · walls same · mid walls | 16 | 75% | +0.15% | -0.40 to +0.90% | 67% of 6 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 16 | 56% | +0.28% | -0.71 to +1.70% | 50% of 2 | no clear direction |
| monthly | PCR down · quiet OI · walls same · mid walls | 15 | 75% | +0.20% | -0.19 to +0.70% | 0% of 1 | no clear direction |
| weekly | PCR up · put writing · walls same · mid walls | 14 | 64% | +0.16% | -0.57 to +0.89% | 60% of 5 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 14 | 77% | +0.37% | -0.07 to +1.52% | 20% of 5 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 14 | 79% | +0.20% | -0.43 to +0.75% | 33% of 6 | up |
| monthly | PCR flat · put writing · walls same · near put wall | 13 | 82% | +0.14% | -0.83 to +0.98% | 0% of 1 | up |
| monthly | PCR flat · put writing · walls same · near call wall | 13 | 73% | +0.36% | -0.50 to +1.56% | 0% of 1 | no clear direction |
| monthly | PCR up · quiet OI · walls same · mid walls | 13 | 77% | +0.20% | -0.39 to +0.91% | 50% of 2 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 13 | 46% | +0.13% | -0.78 to +0.99% | 67% of 3 | no clear direction |
| monthly | PCR up · put and call writing · walls same · mid walls | 12 | 75% | +0.18% | -0.24 to +0.63% | 50% of 2 | no clear direction |
| weekly | PCR up · put and call writing · walls same · near put wall | 12 | 75% | +0.26% | -1.22 to +1.24% | 50% of 4 | no clear direction |
| weekly | PCR down · call writing · walls down · mid walls | 11 | 64% | +0.13% | -0.70 to +0.54% | 50% of 4 | no clear direction |
| monthly | PCR up · put writing · walls same · near call wall | 11 | 50% | +0.18% | -0.40 to +0.93% | 50% of 2 | no clear direction |
| weekly | PCR up · put writing · walls up · near put wall | 11 | 64% | +0.36% | -0.13 to +1.65% | 20% of 5 | no clear direction |
| monthly | PCR down · call writing · walls same · mid walls | 11 | 40% | -0.04% | -0.51 to +0.49% | 50% of 2 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 11 | 64% | +0.04% | -1.01 to +1.12% | 100% of 1 | no clear direction |
| monthly | PCR down · put and call writing · walls same · mid walls | 10 | 80% | +0.28% | -0.21 to +1.13% | 50% of 2 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near put wall | 10 | 40% | +0.04% | -0.89 to +1.17% | 50% of 4 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · mid walls | 10 | 57% | +0.11% | -0.16 to +0.71% | 50% of 2 | too few (7/10) |
| monthly | PCR up · put writing · walls same · mid walls | 9 | 75% | +0.42% | -0.29 to +0.85% | 50% of 2 | too few (8/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 9 | 88% | +0.34% | -0.05 to +1.06% | 75% of 4 | too few (8/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 9 | 43% | +0.04% | -0.29 to +0.43% | 25% of 4 | too few (7/10) |
| monthly | PCR down · call writing · walls same · near call wall | 8 | 83% | +0.27% | -0.78 to +1.18% | 50% of 2 | too few (6/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 8 | 75% | +0.03% | -1.07 to +0.39% | 100% of 1 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 67% | +0.24% | -0.14 to +0.91% | 0% of 1 | too few (6/10) |
| weekly | PCR down · call writing · walls down · near call wall | 8 | 75% | +0.53% | -0.35 to +1.68% | 75% of 4 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near call wall | 8 | 62% | +0.33% | -0.21 to +0.91% | 25% of 4 | too few (8/10) |
| weekly | PCR up · put writing · walls up · mid walls | 8 | 62% | +0.31% | -0.26 to +1.40% | 33% of 3 | too few (8/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 7 | 43% | -0.02% | -0.74 to +0.62% | 50% of 2 | too few (7/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 7 | 86% | +0.50% | -0.37 to +1.25% | 50% of 2 | too few (7/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 7 | 71% | +0.53% | -1.02 to +1.82% | 40% of 5 | too few (7/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 7 | 83% | +0.24% | -0.02 to +0.90% | 33% of 3 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 7 | 86% | +0.29% | -0.11 to +0.62% | 50% of 4 | too few (7/10) |
| monthly | PCR up · quiet OI · walls same · near put wall | 7 | 67% | +0.10% | -0.29 to +0.48% | 0% of 1 | too few (6/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 7 | 86% | +0.21% | -0.99 to +1.17% | 33% of 3 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 6 | 67% | +0.37% | -1.11 to +1.69% | 0% of 3 | too few (6/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 6 | 67% | +0.12% | -0.32 to +0.68% | 50% of 6 | too few (6/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 6 | 100% | +0.24% | +0.02 to +0.59% | 0% of 5 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 6 | 33% | +0.04% | -0.37 to +0.53% | 50% of 2 | too few (6/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 6 | 40% | +0.15% | -0.15 to +0.76% | 50% of 2 | too few (5/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 6 | 83% | +0.11% | -0.20 to +0.30% | 50% of 2 | too few (6/10) |
| monthly | PCR down · quiet OI · walls same · near put wall | 6 | 40% | -0.02% | -0.37 to +0.57% | 0% of 1 | too few (5/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 6 | 100% | +0.54% | +0.47 to +0.61% | 67% of 3 | too few (3/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 5 |  |  |  | 100% of 4 | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 5 | 40% | +0.06% | -0.68 to +0.75% | 50% of 2 | too few (5/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 5 | 60% | +0.15% | -0.07 to +0.33% | 100% of 1 | too few (5/10) |
| weekly | PCR down · call writing · walls down · near put wall | 5 | 60% | +0.09% | -0.51 to +0.73% | 0% of 2 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 5 | 100% | +0.19% | +0.16 to +0.25% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · call writing · walls down · mid walls | 5 | 80% | +0.15% | -0.25 to +0.48% | 50% of 2 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.08 to +0.25% | 33% of 3 | too few (5/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 5 | 75% | +0.20% | -0.02 to +0.37% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 5 | 20% | -0.12% | -0.69 to +0.99% | 50% of 2 | too few (5/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 4 | 100% | +0.79% | +0.14 to +1.65% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls down · near call wall | 4 | 100% | +0.61% | +0.01 to +1.22% | 67% of 3 | too few (2/10) |
| monthly | PCR down · quiet OI · walls same · near call wall | 4 | 50% | +0.06% | -0.15 to +0.26% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.15% | +0.06 to +0.25% | 100% of 1 | too few (4/10) |
| monthly | PCR down · put writing · walls same · mid walls | 4 | 75% | +0.17% | -0.05 to +0.50% | 50% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 100% | +0.60% | +0.23 to +0.85% | 0% of 2 | too few (4/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 4 | 100% | +0.50% | +0.37 to +0.62% | 0% of 1 | too few (4/10) |
| monthly | PCR up · call writing · walls same · near call wall | 4 | 25% | -0.26% | -0.51 to +0.29% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 4 | 50% | +0.06% | -0.63 to +0.58% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 4 | 33% | -0.12% | -0.33 to +0.03% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls down · near call wall | 4 | 100% | +0.76% | +0.15 to +1.56% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 4 | 75% | +0.29% | -0.12 to +0.78% | 0% of 3 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 4 | 67% | +0.11% | -0.19 to +0.32% | 0% of 2 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 4 | 100% | +0.53% | +0.02 to +1.21% | 100% of 1 | too few (4/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 4 | 0% | -0.25% | -0.61 to -0.05% | 100% of 1 | too few (3/10) |
| weekly | PCR up · call writing · walls down · mid walls | 3 | 67% | +0.18% | -0.61 to +0.64% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 3 | 100% | +0.42% | +0.23 to +0.56% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.15% | +0.08 to +0.25% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 3 | 50% | -0.03% | -0.43 to +0.37% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 3 | 67% | -0.03% | -0.44 to +0.19% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 3 | 100% | +0.10% | +0.02 to +0.21% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 3 | 33% | -0.22% | -0.37 to +0.01% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 100% | +0.30% | +0.12 to +0.48% | 100% of 1 | too few (2/10) |
| monthly | PCR up · call writing · walls same · near put wall | 3 | 100% | +0.30% | +0.18 to +0.48% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 3 | 67% | -0.09% | -1.22 to +0.65% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls up · near put wall | 3 | 67% | +0.13% | -0.39 to +0.52% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · near put wall | 3 | 67% | +0.38% | -0.18 to +0.91% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls down · near put wall | 3 | 100% | +0.06% | +0.01 to +0.12% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 3 | 100% | +0.12% | +0.05 to +0.16% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 3 | 100% | +0.28% | +0.07 to +0.50% | 100% of 2 | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | -0.11% | -0.96 to +0.40% | 0% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 3 | 67% | +0.08% | -0.07 to +0.27% | 100% of 1 | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 67% | +0.20% | -0.11 to +0.38% | 50% of 2 | too few (3/10) |
| monthly | PCR down · call writing · walls same · near put wall | 2 | 0% | -0.07% | -0.07 to -0.07% | 100% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 2 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.03 to +0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 2 | 50% | +0.14% | -0.35 to +0.63% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 2 | 100% | +0.30% | +0.22 to +0.38% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 100% | +0.29% | +0.19 to +0.40% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 2 | 50% | -0.57% | -1.32 to +0.18% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.38% | +0.14 to +0.63% | 0% of 2 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 2 | 100% | +0.25% | +0.18 to +0.32% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 50% | -0.08% | -0.49 to +0.34% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.17% | +0.02 to +0.33% |  | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 100% | +0.73% | +0.62 to +0.85% | 0% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 100% | +0.33% | +0.26 to +0.40% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 2 | 100% | +0.34% | +0.16 to +0.52% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 2 | 100% | +0.83% | +0.69 to +0.98% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 100% | +0.20% | +0.17 to +0.23% | 100% of 1 | too few (2/10) |
| monthly | PCR up · call writing · walls same · mid walls | 2 | 50% | +0.04% | -0.19 to +0.28% | 100% of 2 | too few (2/10) |
| weekly | PCR down · quiet OI · walls same · mid walls | 2 | 100% | +0.33% | +0.17 to +0.49% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.01% | -0.08 to +0.11% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls down · near call wall | 2 | 50% | -0.01% | -0.24 to +0.21% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls up · near put wall | 2 | 50% | +0.24% | -0.55 to +1.02% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.20% | +0.20 to +0.20% | 100% of 2 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near put wall | 2 | 100% | +0.54% | +0.36 to +0.72% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put writing · walls same · near put wall | 2 | 100% | +0.12% | +0.04 to +0.21% | 0% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 100% | +0.30% | +0.29 to +0.31% | 100% of 2 | too few (2/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +1.21% | +1.21 to +1.21% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near call wall | 1 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 100% | +0.90% | +0.90 to +0.90% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.35% | +0.35 to +0.35% | 0% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · near put wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.14% | +1.14 to +1.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -1.13% | -1.13 to -1.13% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · quiet OI · walls up · mid walls | 1 | 100% | +0.18% | +0.18 to +0.18% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 1 | 0% | -0.19% | -0.19 to -0.19% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls up · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.59% | +0.59 to +0.59% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.61% | -0.61 to -0.61% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +1.86% | +1.86 to +1.86% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.23% | -0.23 to -0.23% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -1.33% | -1.33 to -1.33% |  | too few (1/10) |
| monthly | PCR up · call writing · walls up · mid walls | 1 | 100% | +0.78% | +0.78 to +0.78% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.72% | +0.72 to +0.72% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · unwinding · walls down · near call wall | 1 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls down · near call wall | 1 | 0% | -0.14% | -0.14 to -0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 0% | -0.40% | -0.40 to -0.40% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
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
| monthly | PCR down · put writing · walls same · mid walls | 3 | 100% | +0.45% | +0.25 to +0.65% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.61 to +1.12% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 33% | +0.16% | -0.34 to +1.05% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 100% | +0.55% | +0.51 to +0.58% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put writing · walls up · mid walls | 3 | 100% | +0.61% | +0.06 to +1.12% | 100% of 3 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 3 | 67% | +0.72% | -0.63 to +2.12% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 0% | -1.15% | -1.75 to -0.54% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put writing · walls up · mid walls | 2 | 0% | -0.50% | -0.98 to -0.02% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 2 | 100% | +0.34% | +0.06 to +0.63% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | +0.53% | -0.63 to +1.68% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +1.68% | +1.68 to +1.68% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.51% | +0.51 to +0.51% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.75% | -1.75 to -1.75% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +1.58% | +1.58 to +1.58% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.58% | +0.58 to +0.58% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · near put wall | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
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
| weekly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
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
| intraday | monthly | writers even · few weak writers | 257 | 63% | +0.15% | up |
| intraday | weekly | writers even · few weak writers | 164 | 56% | +0.09% | no clear direction |
| intraday | monthly | writers even · weak calls | 104 | 73% | +0.14% | up |
| intraday | weekly | put writers stronger · weak calls | 80 | 76% | +0.32% | up |
| intraday | weekly | call writers stronger · few weak writers | 71 | 73% | +0.17% | up |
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
| day | monthly | writers even · few weak writers | 20 | 53% | +0.20% | no clear direction |
| day | weekly | writers even · few weak writers | 11 | 70% | +0.41% | no clear direction |
| day | monthly | writers even · weak calls | 8 | 62% | +0.34% | too few (8/10) |
| day | weekly | put writers stronger · weak calls | 8 | 62% | +0.05% | too few (8/10) |
| day | monthly | put writers stronger · weak calls | 4 | 100% | +0.88% | too few (4/10) |
| day | weekly | call writers stronger · few weak writers | 4 | 75% | +0.97% | too few (4/10) |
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
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 55 | 61% | +0.22% | no clear direction |
| intraday | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 49 | 85% | +0.68% | up |
| intraday | monthly | writers even · weak calls · weekly bearish · 125m up | 45 | 93% | +0.31% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m up | 42 | 46% | -0.03% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m up | 38 | 79% | +0.23% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 37 | 61% | +0.14% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 33 | 63% | +0.30% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 29 | 79% | +0.20% | up |
| intraday | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 28 | 92% | +0.34% | up |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m up | 28 | 77% | +0.29% | up |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 23 | 72% | +0.11% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m down | 19 | 69% | +0.09% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m sideways | 19 | 37% | -0.11% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 18 | 94% | +0.48% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m sideways | 17 | 88% | +0.14% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 16 | 80% | +0.42% | up |
| intraday | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 14 | 83% | +0.16% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 14 | 83% | +0.12% | up |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m up | 14 | 100% | +0.73% | up |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m down | 12 | 100% | +0.55% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 12 | 91% | +0.16% | up |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 6 | 50% | -0.28% | too few (6/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 5 | 60% | -0.14% | too few (5/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m up | 4 | 75% | +0.75% | too few (4/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 67% | +0.80% | too few (3/10) |
| day | monthly | writers even · weak calls · weekly bearish · 125m up | 4 | 75% | +0.88% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.26% | too few (4/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m down | 3 | 33% | -0.08% | too few (3/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m up | 3 | 33% | -0.47% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 100% | +0.95% | too few (3/10) |
| day | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 3 | 67% | +0.37% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 100% | +0.86% | too few (2/10) |
| day | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 2 | 100% | +1.32% | too few (2/10) |
| day | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 2 | 100% | +0.45% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 2 | 50% | +0.16% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m up | 2 | 100% | +1.73% | too few (2/10) |
| day | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.58% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.12% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.18% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 1 | 0% | -0.54% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m down | 1 | 0% | -0.39% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.41% | too few (1/10) |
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
