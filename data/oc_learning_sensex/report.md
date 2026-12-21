# Sensex option chain pattern log
Updated 2026-12-21 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 291 snapshots over 22 trading days
- 575 patterns logged; 175 different patterns so far

## Latest read (2026-12-21 14:46:00)

Sensex trend: weekly **bullish**, 125-min **down**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 (weekly) | 3.0 | 83166 | 0.848 | 83300 | 80000 | 83500 | ±1.06% (82287-84044) | 14.53 |
| 2026-12-31 (monthly) | 10.0 | 83166 | 0.976 | 84000 | 83000 | 85000 | ±1.68% (81770-84561) | 12.6 |

- **Weekly, last 30 min**: `PCR down · call writing · walls same · near call wall`. Seen 7 times before; Sensex was up after it 14% of the time, average -0.09%. Too few outcomes (7/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 51 times before; Sensex was up after it 41% of the time, average -0.08%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 4 times before; Sensex was up after it 0% of the time, average -0.06%. Too few outcomes (4/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · near call wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.17%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 2 times before; Sensex was up after it 100% of the time, average +1.04%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls same · near put wall`. Seen 17 times before; Sensex was up after it 60% of the time, average -0.14%. Too few outcomes (15/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 39 times before; Sensex was up after it 61% of the time, average +0.16%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 6 times before; Sensex was up after it 0% of the time, average -0.08%. Too few outcomes (6/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 3 times before; Sensex was up after it 100% of the time, average +0.49%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-24

Strongest call writers at 83500, strongest put writers at 83000; weakest call writers at -, weakest put writers at 84000. Covers 91% of near-money call OI and 85% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82000 | 15200 | 4597 | 1547.0 | 83365 | 1320.0 | 83547 | +381 | +227.0 | strong |
| Call | 82100 | 660 | 660 | 1448.1 | 83327 | 1235.0 | 83548 | +383 | +213.1 | strong |
| Call | 82200 | 1620 | 1389 | 1286.7 | 83321 | 1161.7 | 83487 | +321 | +125.1 | medium |
| Call | 82300 | 1840 | 1531 | 1170.0 | 83267 | 1082.0 | 83470 | +304 | +88.0 | medium |
| Call | 82400 | 4280 | 3899 | 1122.4 | 83291 | 999.6 | 83522 | +357 | +122.8 | medium |
| Call | 82500 | 25480 | 22844 | 1015.8 | 83263 | 913.2 | 83516 | +350 | +102.6 | medium |
| Call | 82600 | 12260 | 11222 | 921.5 | 83243 | 850.0 | 83522 | +356 | +71.5 | medium |
| Call | 82700 | 23520 | 21716 | 892.9 | 83290 | 771.0 | 83593 | +427 | +121.9 | strong |
| Call | 82800 | 37940 | 36712 | 787.0 | 83244 | 697.8 | 83587 | +421 | +89.2 | strong |
| Call | 82900 | 49600 | 46204 | 728.5 | 83243 | 632.2 | 83629 | +463 | +96.3 | strong |
| Call | 83000 | 253040 | 240953 | 672.8 | 83253 | 573.2 | 83673 | +507 | +99.6 | strong |
| Call | 83100 | 185960 | 183063 | 596.8 | 83245 | 513.5 | 83697 | +531 | +83.4 | strong |
| Call | 83200 | 781400 | 777632 | 543.6 | 83254 | 461.6 | 83744 | +578 | +82.1 | strong |
| Call | 83300 | 863000 | 857369 | 511.2 | 83271 | 410.4 | 83811 | +646 | +100.8 | strong |
| Call | 83400 | 818680 | 808582 | 481.7 | 83292 | 364.8 | 83882 | +716 | +116.9 | strong |
| Call | 83500 | 1536660 | 1383289 | 410.0 | 83270 | 319.0 | 83910 | +744 | +91.0 | strong |
| Call | 83600 | 395780 | 376955 | 389.4 | 83289 | 280.4 | 83989 | +824 | +109.1 | strong |
| Call | 83700 | 352480 | 330050 | 392.6 | 83349 | 245.6 | 84093 | +927 | +147.0 | strong |
| Call | 83800 | 357840 | 330747 | 380.3 | 83393 | 214.8 | 84180 | +1015 | +165.5 | strong |
| Call | 83900 | 301140 | 286676 | 408.1 | 83507 | 186.8 | 84308 | +1143 | +221.4 | strong |
| Call | 84000 | 922120 | 783896 | 293.5 | 83358 | 161.3 | 84293 | +1128 | +132.1 | strong |
| Call | 84100 | 220540 | 180574 | 279.6 | 83392 | 139.4 | 84380 | +1214 | +140.2 | strong |
| Call | 84200 | 217900 | 186136 | 217.7 | 83328 | 119.1 | 84418 | +1252 | +98.6 | strong |
| Call | 84300 | 210100 | 189463 | 199.8 | 83355 | 102.0 | 84500 | +1334 | +97.8 | strong |
| Call | 84400 | 220760 | 206988 | 149.0 | 83295 | 86.5 | 84549 | +1383 | +62.5 | strong |
| Put | 82000 | 499200 | 322696 | 92.7 | 83423 | 79.3 | 81907 | +1258 | +13.4 | strong |
| Put | 82100 | 133160 | 120076 | 122.8 | 83466 | 93.0 | 81977 | +1188 | +29.9 | strong |
| Put | 82200 | 145920 | 137693 | 134.1 | 83413 | 108.4 | 82066 | +1100 | +25.7 | strong |
| Put | 82300 | 131620 | 119499 | 147.5 | 83398 | 125.5 | 82153 | +1013 | +22.0 | strong |
| Put | 82400 | 148540 | 129190 | 191.0 | 83384 | 145.8 | 82209 | +957 | +45.1 | strong |
| Put | 82500 | 453360 | 363538 | 182.2 | 83397 | 168.4 | 82318 | +848 | +13.8 | strong |
| Put | 82600 | 145340 | 131003 | 212.0 | 83485 | 194.7 | 82388 | +778 | +17.4 | strong |
| Put | 82700 | 163420 | 152402 | 248.5 | 83376 | 223.5 | 82451 | +714 | +25.0 | strong |
| Put | 82800 | 178320 | 157937 | 275.9 | 83370 | 254.8 | 82524 | +642 | +21.1 | strong |
| Put | 82900 | 219980 | 209383 | 295.1 | 83350 | 288.4 | 82605 | +561 | +6.7 | strong |
| Put | 83000 | 909420 | 805491 | 325.0 | 83400 | 327.7 | 82675 | +491 | -2.7 | strong |
| Put | 83100 | 343080 | 310292 | 370.4 | 83338 | 370.7 | 82730 | +436 | -0.3 | strong |
| Put | 83200 | 587960 | 554104 | 416.9 | 83420 | 417.2 | 82783 | +382 | -0.3 | strong |
| Put | 83300 | 486520 | 465992 | 500.7 | 83344 | 465.1 | 82799 | +366 | +35.6 | medium |
| Put | 83400 | 410880 | 379284 | 527.6 | 83407 | 520.0 | 82872 | +293 | +7.5 | medium |
| Put | 83500 | 802560 | 612249 | 539.3 | 83377 | 578.3 | 82961 | +205 | -39.0 | medium |
| Put | 83600 | 134420 | 114682 | 515.5 | 83631 | 640.4 | 83085 | +81 | -124.9 | weak |
| Put | 83700 | 103500 | 94260 | 525.9 | 83714 | 703.7 | 83174 | -8 | -177.8 | weak |
| Put | 83800 | 100520 | 92964 | 539.7 | 83758 | 768.3 | 83260 | -95 | -228.6 | weak |
| Put | 83900 | 87220 | 83509 | 568.1 | 83804 | 845.3 | 83332 | -166 | -277.2 | weak |
| Put | 84000 | 229020 | 141595 | 658.5 | 83746 | 912.8 | 83342 | -176 | -254.3 | weak |
| Put | 84100 | 51780 | 47014 | 681.0 | 83792 | 992.4 | 83419 | -253 | -311.3 | weak |
| Put | 84200 | 37520 | 32006 | 736.1 | 83803 | 1062.7 | 83464 | -298 | -326.5 | weak |
| Put | 84300 | 25160 | 20219 | 865.8 | 83689 | 1148.3 | 83434 | -269 | -282.5 | weak |
| Put | 84400 | 10940 | 7918 | 880.4 | 83768 | 1225.0 | 83520 | -354 | -344.6 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 83500; weakest call writers at -, weakest put writers at 84000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82000 | 4740 | 4589 | 2249.7 | 83674 | 1611.0 | 84250 | +1084 | +638.7 | strong |
| Call | 82100 | 200 | 38 | 1889.5 | 83358 | 1575.0 | 83990 | +824 | +314.5 | strong |
| Call | 82200 | 240 | 200 | 1953.1 | 83061 | 1723.3 | 84153 | +987 | +229.7 | strong |
| Call | 82300 | 120 | 120 | 2138.9 | 83193 | 1641.4 | 84439 | +1273 | +497.5 | strong |
| Call | 82400 | 180 | 180 | 1979.0 | 83081 | 1974.8 | 84379 | +1213 | +4.2 | strong |
| Call | 82500 | 3080 | 3068 | 1549.4 | 83348 | 1250.0 | 84049 | +884 | +299.4 | strong |
| Call | 82600 | 360 | 360 | 1402.0 | 83072 | 1179.9 | 84002 | +836 | +222.1 | strong |
| Call | 82700 | 440 | 249 | 1651.6 | 83082 | 1163.6 | 84352 | +1186 | +488.0 | strong |
| Call | 82800 | 1920 | 1873 | 1926.9 | 83539 | 1050.0 | 84727 | +1561 | +877.0 | strong |
| Call | 82900 | 1880 | 1866 | 1155.7 | 83226 | 975.0 | 84056 | +890 | +180.7 | strong |
| Call | 83000 | 21800 | 21786 | 1190.5 | 83351 | 922.9 | 84191 | +1025 | +267.6 | strong |
| Call | 83100 | 4000 | 3994 | 1002.5 | 83317 | 866.0 | 84103 | +937 | +136.6 | strong |
| Call | 83200 | 10240 | 10224 | 911.4 | 83287 | 795.0 | 84111 | +946 | +116.4 | strong |
| Call | 83300 | 10100 | 10100 | 856.1 | 83261 | 754.8 | 84156 | +990 | +101.3 | strong |
| Call | 83400 | 11520 | 11518 | 815.7 | 83279 | 690.1 | 84216 | +1050 | +125.6 | strong |
| Call | 83500 | 68640 | 68621 | 892.5 | 83339 | 648.7 | 84392 | +1227 | +243.8 | strong |
| Call | 83600 | 5360 | 5360 | 900.4 | 83434 | 592.4 | 84500 | +1335 | +308.0 | strong |
| Call | 83700 | 8440 | 8440 | 846.0 | 83461 | 554.5 | 84546 | +1380 | +291.6 | strong |
| Call | 83800 | 9200 | 9200 | 771.5 | 83471 | 515.0 | 84572 | +1406 | +256.6 | strong |
| Call | 83900 | 7520 | 7518 | 831.3 | 83586 | 474.9 | 84731 | +1566 | +356.4 | strong |
| Call | 84000 | 104500 | 104500 | 949.4 | 83595 | 431.0 | 84949 | +1784 | +518.4 | strong |
| Call | 84100 | 5080 | 5080 | 905.4 | 83750 | 400.0 | 85005 | +1840 | +505.4 | strong |
| Call | 84200 | 5980 | 5978 | 865.1 | 83666 | 399.9 | 85065 | +1900 | +465.2 | strong |
| Call | 84300 | 3160 | 3160 | 740.9 | 83653 | 335.0 | 85041 | +1875 | +405.9 | strong |
| Call | 84400 | 4200 | 4200 | 690.4 | 83650 | 304.9 | 85090 | +1925 | +385.5 | strong |
| Put | 82000 | 39880 | 39776 | 266.5 | 83691 | 228.3 | 81733 | +1432 | +38.2 | strong |
| Put | 82100 | 2080 | 2080 | 332.5 | 83379 | 245.4 | 81767 | +1398 | +87.1 | strong |
| Put | 82200 | 2140 | 2140 | 379.9 | 83530 | 269.9 | 81820 | +1346 | +110.1 | strong |
| Put | 82300 | 2940 | 2940 | 399.1 | 83558 | 296.6 | 81901 | +1265 | +102.5 | strong |
| Put | 82400 | 2920 | 2920 | 453.3 | 83619 | 321.2 | 81947 | +1219 | +132.1 | strong |
| Put | 82500 | 40060 | 40052 | 359.7 | 83389 | 346.2 | 82140 | +1025 | +13.4 | strong |
| Put | 82600 | 2980 | 2980 | 432.6 | 83584 | 376.2 | 82167 | +998 | +56.5 | strong |
| Put | 82700 | 3260 | 3260 | 469.0 | 83563 | 407.9 | 82231 | +935 | +61.0 | strong |
| Put | 82800 | 2440 | 2440 | 489.2 | 83651 | 447.4 | 82311 | +855 | +41.7 | strong |
| Put | 82900 | 2160 | 2160 | 491.3 | 83597 | 481.2 | 82409 | +757 | +10.1 | strong |
| Put | 83000 | 45840 | 45761 | 562.7 | 83533 | 516.5 | 82437 | +728 | +46.2 | strong |
| Put | 83100 | 3800 | 3800 | 587.6 | 83495 | 565.5 | 82512 | +653 | +22.2 | strong |
| Put | 83200 | 6680 | 6680 | 605.1 | 83393 | 600.8 | 82595 | +571 | +4.4 | strong |
| Put | 83300 | 6880 | 6880 | 638.8 | 83414 | 655.0 | 82661 | +504 | -16.2 | strong |
| Put | 83400 | 4260 | 4260 | 687.1 | 83527 | 701.5 | 82713 | +453 | -14.4 | strong |
| Put | 83500 | 52680 | 52636 | 786.4 | 83423 | 750.0 | 82714 | +452 | +36.4 | strong |
| Put | 83600 | 3400 | 3400 | 728.0 | 83634 | 802.1 | 82872 | +294 | -74.2 | medium |
| Put | 83700 | 2760 | 2760 | 766.6 | 83583 | 859.2 | 82933 | +232 | -92.7 | medium |
| Put | 83800 | 2260 | 2260 | 764.0 | 83665 | 919.2 | 83036 | +130 | -155.3 | weak |
| Put | 83900 | 2580 | 2580 | 834.8 | 83658 | 976.2 | 83065 | +100 | -141.5 | weak |
| Put | 84000 | 83540 | 83540 | 975.1 | 83807 | 1040.0 | 83025 | +141 | -64.9 | weak |
| Put | 84100 | 2200 | 2200 | 946.3 | 83790 | 1090.2 | 83154 | +12 | -144.0 | weak |
| Put | 84200 | 3660 | 3660 | 1125.3 | 83291 | 1169.0 | 83075 | +91 | -43.7 | weak |
| Put | 84300 | 2740 | 2740 | 1107.0 | 83602 | 1260.0 | 83193 | -27 | -153.1 | weak |
| Put | 84400 | 2720 | 2720 | 1039.7 | 83902 | 1260.0 | 83360 | -195 | -220.4 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 30 | 68% | +0.17% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 20 | 47% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 18 | 60% | -0.14% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 18 | 44% | -0.08% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 17 | 41% | -0.12% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 14 | 0% | -0.10% | -0.10 to -0.10% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · mid walls | 13 | 54% | +0.06% | -0.64 to +0.97% | 75% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · put and call writing · walls same · mid walls | 10 | 40% | -0.13% | -0.63 to +0.24% | 67% of 3 | no clear direction |
| weekly | PCR down · call writing · walls same · near call wall | 8 | 14% | -0.09% | -0.52 to +1.23% | 0% of 2 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.35% | -0.94 to +0.61% | 0% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 8 | 29% | -0.18% | -0.53 to +0.26% |  | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 7 | 86% | +0.48% | -0.05 to +1.05% | 25% of 4 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 7 | 100% | +0.38% | +0.02 to +0.63% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 50% of 4 | too few (7/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 3 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 6 | 83% | +0.58% | -0.15 to +1.20% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near call wall | 5 | 0% | -0.31% | -0.52 to -0.03% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| weekly | PCR up · put writing · walls same · near call wall | 5 | 60% | +0.32% | -0.10 to +1.01% | 0% of 3 | too few (5/10) |
| weekly | PCR down · call writing · walls down · near call wall | 5 | 40% | -0.00% | -1.14 to +1.17% | 100% of 2 | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 5 | 20% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 5 | 60% | +0.13% | -0.12 to +0.54% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 4 | 50% | +0.22% | -0.28 to +1.00% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 3 | 50% | -0.05% | -0.37 to +0.27% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 3 | 33% | -0.05% | -0.32 to +0.24% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR up · put writing · walls same · mid walls | 3 | 67% | +0.02% | -0.22 to +0.15% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 2 | 50% | +0.04% | -0.25 to +0.32% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.56% | +0.56 to +0.56% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 2 | 0% | -0.13% | -0.21 to -0.05% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 0% | -0.18% | -0.21 to -0.15% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 2 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.08% | -0.21 to +0.06% | 0% of 1 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls up · near put wall | 1 | 0% | -0.09% | -0.09 to -0.09% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 1 | 0% | -0.20% | -0.20 to -0.20% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR up · put writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 0% | -0.17% | -0.17 to -0.17% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.58% | -0.58 to -0.58% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 200 | 53% | +0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 156 | 56% | +0.10% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers | 52 | 41% | -0.08% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 40 | 61% | +0.16% | no clear direction |
| intraday | monthly | writers even · weak puts | 19 | 42% | +0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 17 | 44% | +0.09% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 17 | 50% | -0.02% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak puts | 7 | 60% | +0.02% | too few (5/10) |
| intraday | monthly | call writers stronger · few weak writers | 2 | 50% | -0.09% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 16 | 31% | -0.19% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 33% | -0.30% | too few (9/10) |
| day | monthly | call writers stronger · weak puts | 4 | 100% | +0.49% | too few (3/10) |
| day | weekly | call writers stronger · few weak writers | 3 | 100% | +1.04% | too few (2/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.22% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak calls | 1 | 100% | +0.08% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 95 | 56% | +0.09% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 50% | -0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 72 | 72% | +0.27% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 48% | -0.04% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.24% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 9 | 38% | -0.12% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 7 | 0% | -0.08% | too few (6/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 80% | +0.54% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 5 | 0% | -0.06% | too few (4/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 5 | 0% | -0.20% | too few (5/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 4 | 0% | -0.14% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 3 | 67% | +0.14% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.18% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 2 | 0% | -0.12% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.26% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.49% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.58% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.58% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 100% | +0.08% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +1.08% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
