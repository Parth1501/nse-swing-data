# Sensex option chain pattern log
Updated 2026-12-24 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 335 snapshots over 25 trading days
- 663 patterns logged; 188 different patterns so far

## Latest read (2026-12-24 15:46:00)

Sensex trend: weekly **bullish**, 125-min **down**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 (weekly) | 0.0 | 82179 | 0.731 | 82200 | 82100 | 82200 | ±0.07% (82121-82238) | 125.0 |
| 2026-12-31 (monthly) | 7.0 | 82179 | 0.88 | 82500 | 80000 | 82500 | ±1.28% (81125-83234) | 11.58 |

- **Weekly, last 30 min**: `PCR down · unwinding · walls same · near call wall`. Seen 8 times before; Sensex was up after it 100% of the time, average +0.37%. Too few outcomes (5/20) to trade on.
  - Writers: `call writers stronger · weak on both sides`. Seen 6 times before; Sensex was up after it 0% of the time, average -0.16%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 4 times before; Sensex was up after it 0% of the time, average -0.11%. Too few outcomes (4/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak on both sides`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls same · near call wall`. Seen 10 times before; Sensex was up after it 44% of the time, average +0.07%. Too few outcomes (9/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 76 times before; Sensex was up after it 70% of the time, average +0.17%. History points to a bull call debit spread, ATM to about the call wall 82500.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 38 times before; Sensex was up after it 72% of the time, average +0.17%. History points to a bull call debit spread, ATM to about the call wall 82500.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls down · near call wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.08%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 5 times before; Sensex was up after it 80% of the time, average +0.22%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.19%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-24

Strongest call writers at 82500, strongest put writers at 81500; weakest call writers at 82200, weakest put writers at 82100. Covers 100% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81000 | 9220 | 8416 | 1471.3 | 82407 | 1138.7 | 82471 | +292 | +332.6 | medium |
| Call | 81100 | 6640 | 6640 | 1352.8 | 82411 | 1038.8 | 82453 | +274 | +314.1 | medium |
| Call | 81200 | 7920 | 7920 | 1261.9 | 82425 | 939.1 | 82462 | +283 | +322.8 | medium |
| Call | 81300 | 16140 | 16140 | 1024.7 | 82311 | 839.1 | 82325 | +145 | +185.5 | weak |
| Call | 81400 | 18720 | 18720 | 958.3 | 82330 | 739.7 | 82358 | +179 | +218.6 | weak |
| Call | 81500 | 58180 | 58157 | 755.9 | 82249 | 640.0 | 82256 | +77 | +115.9 | weak |
| Call | 81600 | 13880 | 13880 | 722.4 | 82284 | 541.0 | 82322 | +143 | +181.4 | weak |
| Call | 81700 | 48200 | 48200 | 613.4 | 82279 | 440.3 | 82313 | +134 | +173.1 | weak |
| Call | 81800 | 76500 | 76500 | 498.8 | 82269 | 341.6 | 82299 | +120 | +157.2 | weak |
| Call | 81900 | 136500 | 136500 | 389.2 | 82254 | 240.7 | 82289 | +110 | +148.5 | weak |
| Call | 82000 | 640060 | 639895 | 351.5 | 82296 | 140.9 | 82351 | +172 | +210.6 | weak |
| Call | 82100 | 2526740 | 2526740 | 146.9 | 82221 | 41.3 | 82247 | +68 | +105.6 | weak |
| Call | 82200 | 11061760 | 11061753 | 68.7 | 82215 | 0.1 | 82269 | +89 | +68.5 | weak |
| Call | 82300 | 5416280 | 5416273 | 113.2 | 82287 | 0.1 | 82413 | +234 | +113.1 | medium |
| Call | 82400 | 3565740 | 3565732 | 112.4 | 82323 | 0.1 | 82512 | +333 | +112.3 | medium |
| Call | 82500 | 4151420 | 4151319 | 115.7 | 82368 | 0.1 | 82616 | +436 | +115.6 | strong |
| Call | 82600 | 2301620 | 2301608 | 106.9 | 82422 | 0.1 | 82707 | +528 | +106.8 | strong |
| Call | 82700 | 1950560 | 1950540 | 102.9 | 82480 | 0.1 | 82803 | +624 | +102.8 | strong |
| Call | 82800 | 1916280 | 1916251 | 99.5 | 82535 | 0.1 | 82899 | +720 | +99.3 | strong |
| Call | 82900 | 1482460 | 1482382 | 96.5 | 82595 | 0.1 | 82996 | +817 | +96.3 | strong |
| Call | 83000 | 2866780 | 2866330 | 68.1 | 82548 | 0.1 | 83068 | +889 | +68.0 | strong |
| Call | 83100 | 1188380 | 1188269 | 59.5 | 82562 | 0.1 | 83160 | +980 | +59.5 | strong |
| Call | 83200 | 1403760 | 1403618 | 56.8 | 82599 | 0.1 | 83257 | +1078 | +56.6 | strong |
| Call | 83300 | 1140800 | 1140497 | 61.9 | 82617 | 0.1 | 83362 | +1183 | +61.8 | strong |
| Call | 83400 | 962880 | 962323 | 56.3 | 82573 | 0.1 | 83456 | +1277 | +56.1 | strong |
| Put | 81000 | 1865440 | 1820565 | 8.5 | 82655 | 0.1 | 80991 | +1188 | +8.5 | strong |
| Put | 81100 | 458100 | 456471 | 13.7 | 82576 | 0.1 | 81086 | +1093 | +13.7 | strong |
| Put | 81200 | 948580 | 945648 | 9.5 | 82589 | 0.1 | 81190 | +989 | +9.4 | strong |
| Put | 81300 | 841280 | 834168 | 12.9 | 82629 | 0.1 | 81287 | +892 | +12.8 | strong |
| Put | 81400 | 708300 | 705238 | 12.9 | 82590 | 0.1 | 81387 | +792 | +12.9 | strong |
| Put | 81500 | 2039440 | 1985736 | 17.8 | 82604 | 0.1 | 81482 | +697 | +17.8 | strong |
| Put | 81600 | 959280 | 955578 | 15.6 | 82562 | 0.1 | 81584 | +595 | +15.6 | strong |
| Put | 81700 | 1001440 | 1000096 | 17.1 | 82488 | 0.1 | 81683 | +496 | +17.1 | strong |
| Put | 81800 | 1118380 | 1117789 | 22.1 | 82497 | 0.1 | 81778 | +401 | +22.1 | strong |
| Put | 81900 | 1868560 | 1867362 | 25.4 | 82414 | 0.1 | 81875 | +305 | +25.3 | medium |
| Put | 82000 | 4654860 | 4630774 | 38.1 | 82439 | 0.1 | 81962 | +217 | +38.0 | medium |
| Put | 82100 | 8011440 | 8008831 | 24.8 | 82294 | 0.1 | 82075 | +104 | +24.7 | weak |
| Put | 82200 | 3451900 | 3450724 | 65.9 | 82363 | 58.5 | 82134 | +45 | +7.3 | weak |
| Put | 82300 | 1562680 | 1561734 | 106.0 | 82441 | 157.9 | 82194 | -15 | -51.9 | weak |
| Put | 82400 | 633400 | 632681 | 143.5 | 82528 | 257.5 | 82257 | -77 | -114.0 | weak |
| Put | 82500 | 907040 | 905295 | 172.7 | 82592 | 357.6 | 82327 | -148 | -184.9 | weak |
| Put | 82600 | 254220 | 254132 | 204.5 | 82634 | 459.0 | 82396 | -216 | -254.5 | weak |
| Put | 82700 | 207240 | 207201 | 234.8 | 82661 | 558.8 | 82465 | -286 | -323.9 | weak |
| Put | 82800 | 202520 | 202445 | 272.8 | 82698 | 657.8 | 82527 | -348 | -385.0 | weak |
| Put | 82900 | 156540 | 156493 | 301.6 | 82740 | 759.8 | 82598 | -419 | -458.2 | weak |
| Put | 83000 | 279360 | 278077 | 376.8 | 82754 | 858.4 | 82623 | -444 | -481.6 | weak |
| Put | 83100 | 97520 | 96918 | 363.9 | 82853 | 962.8 | 82736 | -557 | -598.9 | weak |
| Put | 83200 | 120660 | 119010 | 400.2 | 82989 | 1061.1 | 82800 | -621 | -660.9 | weak |
| Put | 83300 | 90260 | 89056 | 475.4 | 83016 | 1159.8 | 82825 | -645 | -684.4 | weak |
| Put | 83400 | 108680 | 103940 | 524.9 | 83171 | 1260.7 | 82875 | -696 | -735.8 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 82500, strongest put writers at 80000; weakest call writers at 80500, weakest put writers at 83000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81000 | 12340 | 12340 | 1577.3 | 82358 | 1291.6 | 82577 | +398 | +285.7 | strong |
| Call | 81100 | 20 | 20 | 1495.0 | 82357 | 1414.5 | 82595 | +416 | +80.5 | strong |
| Call | 81300 | 60 | 60 | 1064.3 | 82179 | 1064.3 | 82364 | +185 | +0.0 | medium |
| Call | 81400 | 740 | 740 | 1053.1 | 82194 | 996.0 | 82453 | +274 | +57.1 | medium |
| Call | 81500 | 9140 | 8667 | 1246.0 | 82370 | 925.2 | 82746 | +567 | +320.7 | strong |
| Call | 81600 | 2160 | 2160 | 904.2 | 82197 | 865.0 | 82504 | +325 | +39.2 | medium |
| Call | 81700 | 4300 | 4300 | 882.5 | 82216 | 793.1 | 82582 | +403 | +89.3 | strong |
| Call | 81800 | 5540 | 5540 | 904.8 | 82263 | 730.3 | 82705 | +526 | +174.5 | strong |
| Call | 81900 | 7380 | 7380 | 819.6 | 82230 | 671.5 | 82720 | +540 | +148.1 | strong |
| Call | 82000 | 104680 | 104617 | 839.7 | 82308 | 605.0 | 82840 | +661 | +234.7 | strong |
| Call | 82100 | 61940 | 61868 | 668.6 | 82222 | 562.1 | 82769 | +589 | +106.5 | strong |
| Call | 82200 | 132800 | 132787 | 626.2 | 82217 | 508.3 | 82826 | +647 | +117.9 | strong |
| Call | 82300 | 150140 | 150140 | 613.9 | 82261 | 465.0 | 82914 | +735 | +148.9 | strong |
| Call | 82400 | 117500 | 117500 | 568.7 | 82267 | 415.9 | 82969 | +790 | +152.9 | strong |
| Call | 82500 | 730540 | 730534 | 534.6 | 82275 | 382.7 | 83035 | +855 | +151.9 | strong |
| Call | 82600 | 90980 | 90980 | 511.9 | 82334 | 332.6 | 83112 | +933 | +179.3 | strong |
| Call | 82700 | 86000 | 85973 | 536.0 | 82453 | 303.0 | 83236 | +1057 | +233.0 | strong |
| Call | 82800 | 116300 | 116273 | 516.4 | 82486 | 271.8 | 83316 | +1137 | +244.6 | strong |
| Call | 82900 | 70580 | 70575 | 483.5 | 82535 | 239.0 | 83384 | +1204 | +244.5 | strong |
| Call | 83000 | 465260 | 465250 | 438.3 | 82474 | 216.0 | 83438 | +1259 | +222.3 | strong |
| Call | 83100 | 77060 | 77057 | 398.5 | 82509 | 182.0 | 83499 | +1319 | +216.5 | strong |
| Call | 83200 | 55100 | 55097 | 330.6 | 82452 | 171.3 | 83531 | +1351 | +159.3 | strong |
| Call | 83300 | 51260 | 51260 | 364.6 | 82515 | 152.2 | 83665 | +1485 | +212.5 | strong |
| Call | 83400 | 46280 | 46279 | 361.1 | 82570 | 133.8 | 83761 | +1582 | +227.3 | strong |
| Put | 81000 | 205220 | 205219 | 114.7 | 82518 | 138.6 | 80885 | +1294 | -23.9 | strong |
| Put | 81100 | 17740 | 17740 | 136.9 | 82320 | 152.4 | 80963 | +1216 | -15.5 | strong |
| Put | 81200 | 24200 | 24200 | 136.7 | 82520 | 178.9 | 81063 | +1116 | -42.2 | strong |
| Put | 81300 | 21800 | 21800 | 150.3 | 82491 | 206.7 | 81150 | +1030 | -56.4 | strong |
| Put | 81400 | 27640 | 27640 | 173.4 | 82475 | 224.7 | 81227 | +953 | -51.3 | strong |
| Put | 81500 | 195480 | 195391 | 188.0 | 82558 | 260.0 | 81312 | +867 | -72.0 | strong |
| Put | 81600 | 33020 | 33020 | 246.3 | 82369 | 297.2 | 81354 | +826 | -50.9 | strong |
| Put | 81700 | 127260 | 127260 | 295.0 | 82269 | 328.9 | 81405 | +774 | -33.9 | strong |
| Put | 81800 | 42380 | 42380 | 291.9 | 82373 | 366.2 | 81508 | +671 | -74.3 | strong |
| Put | 81900 | 25660 | 25660 | 281.3 | 82512 | 398.1 | 81619 | +560 | -116.8 | strong |
| Put | 82000 | 172800 | 172718 | 316.5 | 82684 | 442.6 | 81684 | +496 | -126.1 | strong |
| Put | 82100 | 63860 | 63860 | 407.9 | 82309 | 483.1 | 81692 | +487 | -75.1 | strong |
| Put | 82200 | 113640 | 113640 | 453.7 | 82301 | 546.0 | 81746 | +433 | -92.4 | strong |
| Put | 82300 | 107620 | 107620 | 481.1 | 82312 | 599.8 | 81819 | +360 | -118.7 | medium |
| Put | 82400 | 83920 | 83920 | 509.2 | 82354 | 645.1 | 81891 | +288 | -135.9 | medium |
| Put | 82500 | 557920 | 557914 | 577.0 | 82340 | 715.3 | 81923 | +256 | -138.3 | medium |
| Put | 82600 | 53340 | 53340 | 531.6 | 82513 | 764.3 | 82068 | +111 | -232.7 | weak |
| Put | 82700 | 88720 | 88720 | 582.2 | 82474 | 835.9 | 82118 | +61 | -253.7 | weak |
| Put | 82800 | 39900 | 39900 | 550.3 | 82690 | 895.8 | 82250 | -70 | -345.5 | weak |
| Put | 82900 | 29980 | 29980 | 599.5 | 82681 | 950.5 | 82300 | -121 | -351.0 | weak |
| Put | 83000 | 214320 | 214270 | 663.1 | 82750 | 1035.7 | 82337 | -158 | -372.6 | weak |
| Put | 83100 | 27860 | 27860 | 697.9 | 82723 | 1128.0 | 82402 | -223 | -430.1 | weak |
| Put | 83200 | 10520 | 10520 | 739.2 | 82782 | 1205.8 | 82461 | -282 | -466.5 | weak |
| Put | 83300 | 6780 | 6780 | 774.6 | 82888 | 1285.0 | 82525 | -346 | -510.4 | weak |
| Put | 83400 | 5600 | 5600 | 795.7 | 82952 | 1399.2 | 82604 | -425 | -603.5 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 30 | 68% | +0.17% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 20 | 47% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 18 | 62% | -0.12% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 18 | 39% | -0.12% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 18 | 44% | -0.07% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 15 | 0% | -0.16% | -0.22 to -0.10% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put writing · walls same · mid walls | 13 | 54% | +0.06% | -0.64 to +0.97% | 60% of 5 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 12 | 75% | +0.01% | -0.86 to +0.47% | 0% of 4 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 11 | 40% | -0.15% | -1.15 to +0.66% | 67% of 3 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 11 | 44% | +0.07% | -0.21 to +0.69% |  | too few (9/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 11 | 45% | -0.11% | -0.63 to +0.24% | 50% of 4 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near call wall | 10 | 80% | +0.07% | -0.40 to +0.65% | 60% of 5 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 9 | 100% | +0.37% | +0.02 to +0.63% | 50% of 4 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 8 | 43% | -0.16% | -0.53 to +0.26% |  | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.35% | -0.94 to +0.61% | 0% of 2 | too few (8/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 8 | 88% | +0.44% | -0.05 to +1.05% | 20% of 5 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 8 | 38% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near call wall | 8 | 50% | -0.03% | -0.52 to +1.23% | 33% of 3 | too few (8/10) |
| monthly | PCR down · call writing · walls same · near call wall | 7 | 60% | +0.04% | -0.52 to +0.72% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 7 | 25% | -0.04% | -0.11 to +0.06% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 7 | 57% | +0.13% | -0.33 to +0.80% | 0% of 4 | too few (7/10) |
| weekly | PCR up · put writing · walls same · near call wall | 7 | 86% | +0.37% | -0.10 to +1.01% | 25% of 4 | too few (7/10) |
| weekly | PCR up · put writing · walls up · mid walls | 7 | 43% | +0.04% | -0.80 to +1.05% | 100% of 3 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 7 | 83% | +0.22% | -0.51 to +0.56% | 100% of 1 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 7 | 43% | +0.16% | -0.22 to +0.89% |  | too few (7/10) |
| weekly | PCR down · call writing · walls down · near call wall | 7 | 57% | +0.14% | -1.14 to +1.17% | 67% of 3 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 7 | 86% | +0.51% | -0.15 to +1.20% | 33% of 3 | too few (7/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.27% | -0.28 to +1.00% | 0% of 3 | too few (6/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 5 | 50% | -0.16% | -0.51 to +0.07% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 5 | 60% | +0.13% | -0.12 to +0.54% |  | too few (5/10) |
| monthly | PCR up · put writing · walls same · near call wall | 4 | 100% | +0.09% | +0.05 to +0.14% |  | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 4 | 50% | -0.03% | -0.51 to +0.54% | 50% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 4 | 67% | +0.08% | -0.25 to +0.32% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| monthly | PCR up · put writing · walls same · mid walls | 4 | 75% | +0.15% | -0.22 to +0.54% |  | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 4 | 25% | -0.03% | -0.21 to +0.26% |  | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 3 | 50% | -0.05% | -0.37 to +0.27% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 3 | 0% | -0.08% | -0.15 to -0.01% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 3 | 67% | -0.01% | -0.32 to +0.24% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 3 | 33% | +0.17% | -0.12 to +0.62% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 3 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 3 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.15% | -0.11 to +0.42% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 2 | 50% | -0.06% | -0.21 to +0.08% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 2 | 50% | +0.00% | -0.17 to +0.17% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 0% | -0.35% | -0.35 to -0.35% | 100% of 2 | too few (1/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · put writing · walls down · near call wall | 2 | 0% | -0.06% | -0.06 to -0.06% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 2 | 100% | +0.39% | +0.24 to +0.53% | 100% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 2 | 50% | -0.02% | -0.20 to +0.15% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.57% | +0.54 to +0.61% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · near call wall | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls up · near put wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 1 | 100% | +0.44% | +0.44 to +0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.11% | +0.11 to +0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · near put wall | 1 | 100% | +0.16% | +0.16 to +0.16% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 33% | -0.26% | -1.17 to +1.33% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 2 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 0% | -0.98% | -1.01 to -0.95% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 0% | -0.35% | -0.54 to -0.17% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.45% | -0.45 to -0.45% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 200 | 53% | +0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 169 | 59% | +0.11% | up |
| intraday | monthly | call writers stronger · weak puts | 77 | 70% | +0.17% | up |
| intraday | weekly | call writers stronger · few weak writers | 55 | 51% | -0.06% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 35 | 53% | +0.13% | no clear direction |
| intraday | monthly | writers even · weak puts | 26 | 52% | +0.08% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 17 | 50% | -0.02% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | weekly | writers even · weak puts | 12 | 80% | +0.13% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak on both sides | 7 | 0% | -0.16% | too few (6/10) |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | monthly | call writers stronger · few weak writers | 2 | 50% | -0.03% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 16 | 31% | -0.18% | no clear direction |
| day | weekly | writers even · few weak writers | 13 | 33% | -0.34% | no clear direction |
| day | monthly | call writers stronger · weak puts | 6 | 80% | +0.22% | too few (5/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.18% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | writers even · weak puts | 1 | 0% | -0.95% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides | 1 |  |  | too few (0/10) |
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
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 39 | 72% | +0.17% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.24% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 15 | 73% | +0.25% | no clear direction |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 10 | 75% | +0.11% | too few (8/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 10 | 44% | -0.08% | too few (9/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 9 | 22% | -0.11% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 9 | 38% | -0.12% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 7 | 100% | +0.16% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 80% | +0.54% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly bullish · 125m sideways | 5 | 75% | -0.11% | too few (4/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly bullish · 125m down | 5 | 0% | -0.11% | too few (4/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m down | 4 | 100% | +0.25% | too few (4/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m sideways | 3 | 0% | -0.23% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 3 | 67% | +0.14% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.18% | too few (2/10) |
| intraday | monthly | writers even · weak puts · weekly bullish · 125m down | 2 | 100% | +0.12% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.32% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.26% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.51% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 100% | +0.16% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 3 | 50% | -0.19% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.49% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m down | 2 | 50% | -0.19% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 0% | -0.95% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.95% | too few (1/10) |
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
