# Sensex option chain pattern log
Updated 2026-12-15 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 231 snapshots over 18 trading days
- 456 patterns logged; 154 different patterns so far

## Latest read (2026-12-15 12:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 2.1 | 84565 | 0.741 | 84500 | 80500 | 85000 | ±1.03% (83694-85435) | 16.95 |
| 2026-12-31 (monthly) | 16.1 | 84561 | 0.913 | 84500 | 84000 | 85000 | ±2.34% (82584-86539) | 13.85 |

- **Weekly, last 30 min**: `PCR flat · unwinding · walls same · near call wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.62%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 132 times before; Sensex was up after it 66% of the time, average +0.17%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 61 times before; Sensex was up after it 53% of the time, average +0.01%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 9 times before; Sensex was up after it 38% of the time, average -0.19%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 3 times before; Sensex was up after it 67% of the time, average -0.39%. Too few outcomes (3/20) to trade on.
- **Monthly, last 30 min**: `PCR down · quiet OI · walls same · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.12%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 177 times before; Sensex was up after it 60% of the time, average +0.06%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 83 times before; Sensex was up after it 55% of the time, average -0.04%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR flat · call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.05%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 14 times before; Sensex was up after it 36% of the time, average -0.09%. Too few outcomes (14/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 7 times before; Sensex was up after it 43% of the time, average -0.28%. Too few outcomes (7/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 85000, strongest put writers at 84500; weakest call writers at 84200, weakest put writers at 85500. Covers 92% of near-money call OI and 92% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 10000 | 8706 | 1044.7 | 83865 | 1346.0 | 84345 | -220 | -301.3 | weak |
| Call | 83400 | 40640 | 38599 | 1013.5 | 83902 | 1256.2 | 84413 | -151 | -242.8 | weak |
| Call | 83500 | 75540 | 68698 | 955.0 | 83962 | 1220.8 | 84455 | -110 | -265.8 | weak |
| Call | 83600 | 40700 | 39720 | 870.6 | 83913 | 1138.8 | 84471 | -94 | -268.1 | weak |
| Call | 83700 | 47740 | 46409 | 771.6 | 83858 | 1034.0 | 84472 | -93 | -262.3 | weak |
| Call | 83800 | 60340 | 56503 | 743.1 | 83949 | 963.6 | 84543 | -21 | -220.5 | weak |
| Call | 83900 | 71900 | 61778 | 690.7 | 83987 | 897.1 | 84591 | +26 | -206.4 | weak |
| Call | 84000 | 226020 | 150117 | 653.3 | 84131 | 823.5 | 84653 | +89 | -170.3 | weak |
| Call | 84100 | 86680 | 70204 | 587.7 | 84130 | 753.1 | 84688 | +123 | -165.5 | weak |
| Call | 84200 | 182680 | 176693 | 542.4 | 84247 | 681.1 | 84742 | +178 | -138.7 | weak |
| Call | 84300 | 284860 | 276975 | 496.3 | 84287 | 620.0 | 84796 | +232 | -123.7 | medium |
| Call | 84400 | 356860 | 345244 | 467.6 | 84316 | 559.9 | 84868 | +303 | -92.2 | medium |
| Call | 84500 | 930980 | 854148 | 471.9 | 84366 | 502.9 | 84972 | +407 | -31.1 | strong |
| Call | 84600 | 714840 | 690177 | 474.5 | 84450 | 450.1 | 85074 | +510 | +24.4 | strong |
| Call | 84700 | 588000 | 567727 | 433.7 | 84443 | 400.0 | 85134 | +569 | +33.7 | strong |
| Call | 84800 | 555240 | 540801 | 358.8 | 84403 | 353.6 | 85159 | +594 | +5.2 | strong |
| Call | 84900 | 447680 | 432301 | 328.9 | 84409 | 312.6 | 85229 | +664 | +16.3 | strong |
| Call | 85000 | 1405760 | 1277851 | 297.6 | 84413 | 274.4 | 85298 | +733 | +23.2 | strong |
| Call | 85100 | 354360 | 343418 | 253.2 | 84403 | 239.0 | 85353 | +789 | +14.2 | strong |
| Call | 85200 | 340980 | 327713 | 236.3 | 84413 | 207.9 | 85436 | +872 | +28.3 | strong |
| Call | 85300 | 288860 | 278812 | 200.6 | 84383 | 180.4 | 85501 | +936 | +20.1 | strong |
| Call | 85400 | 220320 | 200981 | 193.1 | 84358 | 155.2 | 85593 | +1029 | +37.9 | strong |
| Call | 85500 | 817380 | 757143 | 156.8 | 84344 | 133.7 | 85657 | +1092 | +23.2 | strong |
| Call | 85600 | 236620 | 229954 | 131.4 | 84327 | 113.3 | 85731 | +1167 | +18.1 | strong |
| Call | 85700 | 207380 | 198324 | 120.8 | 84356 | 98.0 | 85821 | +1256 | +22.8 | strong |
| Call | 85800 | 268440 | 258515 | 101.7 | 84315 | 83.4 | 85902 | +1337 | +18.3 | strong |
| Put | 83300 | 214240 | 207842 | 244.8 | 84241 | 67.2 | 83055 | +1509 | +177.6 | strong |
| Put | 83400 | 233080 | 224740 | 276.2 | 84220 | 79.1 | 83124 | +1441 | +197.1 | strong |
| Put | 83500 | 527000 | 488057 | 283.6 | 84227 | 92.8 | 83216 | +1348 | +190.9 | strong |
| Put | 83600 | 215000 | 200881 | 394.2 | 84099 | 108.0 | 83206 | +1359 | +286.2 | strong |
| Put | 83700 | 262560 | 252366 | 385.6 | 84153 | 125.9 | 83314 | +1250 | +259.7 | strong |
| Put | 83800 | 309620 | 291260 | 462.8 | 84096 | 145.8 | 83337 | +1227 | +317.0 | strong |
| Put | 83900 | 269160 | 244943 | 502.3 | 84103 | 168.7 | 83398 | +1167 | +333.7 | strong |
| Put | 84000 | 770680 | 641466 | 361.3 | 84398 | 195.0 | 83639 | +926 | +166.3 | strong |
| Put | 84100 | 229440 | 204748 | 417.2 | 84371 | 223.4 | 83683 | +882 | +193.7 | strong |
| Put | 84200 | 288980 | 278199 | 453.9 | 84368 | 255.8 | 83746 | +819 | +198.1 | strong |
| Put | 84300 | 428320 | 412881 | 471.1 | 84390 | 291.9 | 83829 | +736 | +179.2 | strong |
| Put | 84400 | 430920 | 423062 | 499.4 | 84426 | 329.5 | 83901 | +664 | +169.9 | strong |
| Put | 84500 | 822300 | 773995 | 489.8 | 84517 | 372.2 | 84010 | +554 | +117.5 | strong |
| Put | 84600 | 432620 | 414556 | 525.4 | 84520 | 420.0 | 84075 | +490 | +105.3 | strong |
| Put | 84700 | 298360 | 286358 | 562.7 | 84565 | 469.6 | 84137 | +427 | +93.1 | strong |
| Put | 84800 | 181040 | 172835 | 661.2 | 84505 | 525.7 | 84139 | +426 | +135.5 | strong |
| Put | 84900 | 108420 | 103716 | 731.7 | 84487 | 584.0 | 84168 | +396 | +147.6 | strong |
| Put | 85000 | 197800 | 178532 | 762.1 | 84515 | 646.9 | 84238 | +327 | +115.2 | medium |
| Put | 85100 | 40140 | 36446 | 856.5 | 84498 | 708.8 | 84244 | +321 | +147.7 | medium |
| Put | 85200 | 36220 | 34108 | 929.3 | 84503 | 779.3 | 84271 | +294 | +150.0 | medium |
| Put | 85300 | 25740 | 17606 | 996.6 | 84508 | 849.4 | 84303 | +261 | +147.2 | medium |
| Put | 85400 | 13460 | 11105 | 1059.5 | 84515 | 930.0 | 84340 | +224 | +129.5 | medium |
| Put | 85500 | 35660 | 29789 | 1103.6 | 84507 | 1004.2 | 84396 | +168 | +99.4 | weak |
| Put | 85600 | 8200 | 6769 | 1237.1 | 84467 | 1093.5 | 84363 | +202 | +143.6 | medium |
| Put | 85700 | 6580 | 5677 | 1276.4 | 84524 | 1179.1 | 84424 | +141 | +97.3 | weak |
| Put | 85800 | 4700 | 4012 | 1368.0 | 84485 | 1282.8 | 84432 | +133 | +85.2 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 82900, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +470 | +14.4 | strong |
| Call | 83400 | 920 | 916 | 1710.6 | 83545 | 1947.5 | 85111 | +549 | -236.9 | strong |
| Call | 83500 | 14900 | 14860 | 1889.4 | 83853 | 1880.0 | 85389 | +828 | +9.4 | strong |
| Call | 83600 | 760 | 760 | 1691.7 | 83798 | 1705.8 | 85292 | +730 | -14.2 | strong |
| Call | 83700 | 1120 | 1120 | 1551.6 | 83772 | 1558.8 | 85252 | +690 | -7.3 | strong |
| Call | 83800 | 760 | 760 | 1456.8 | 83795 | 1658.0 | 85257 | +695 | -201.2 | strong |
| Call | 83900 | 1220 | 1217 | 1456.3 | 83927 | 1350.6 | 85356 | +795 | +105.7 | strong |
| Call | 84000 | 42940 | 42940 | 1527.3 | 83971 | 1450.0 | 85527 | +966 | +77.3 | strong |
| Call | 84100 | 1440 | 1440 | 1395.8 | 84138 | 1420.0 | 85496 | +934 | -24.2 | strong |
| Call | 84200 | 2360 | 2358 | 1499.5 | 84196 | 1360.8 | 85699 | +1138 | +138.7 | strong |
| Call | 84300 | 1100 | 1100 | 1284.4 | 84240 | 1322.1 | 85584 | +1023 | -37.7 | strong |
| Call | 84400 | 1560 | 1560 | 1221.6 | 84174 | 1204.0 | 85622 | +1060 | +17.6 | strong |
| Call | 84500 | 48740 | 48740 | 1310.3 | 84027 | 1184.0 | 85810 | +1249 | +126.2 | strong |
| Call | 84600 | 7200 | 7200 | 1378.5 | 84366 | 1106.5 | 85979 | +1417 | +272.0 | strong |
| Call | 84700 | 1820 | 1820 | 1143.4 | 84366 | 1104.8 | 85843 | +1282 | +38.5 | strong |
| Call | 84800 | 1700 | 1700 | 1148.5 | 84421 | 918.0 | 85948 | +1387 | +230.5 | strong |
| Call | 84900 | 1760 | 1760 | 1078.2 | 84393 | 945.1 | 85978 | +1417 | +133.0 | strong |
| Call | 85000 | 61720 | 61720 | 1040.7 | 84149 | 920.0 | 86041 | +1479 | +120.7 | strong |
| Call | 85100 | 1440 | 1440 | 1121.5 | 84514 | 840.0 | 86222 | +1660 | +281.5 | strong |
| Call | 85200 | 980 | 980 | 1009.5 | 84401 | 989.5 | 86210 | +1648 | +20.1 | strong |
| Call | 85300 | 820 | 820 | 895.3 | 83986 | 751.4 | 86195 | +1634 | +144.0 | strong |
| Call | 85400 | 1080 | 1080 | 867.1 | 84092 | 726.3 | 86267 | +1706 | +140.8 | strong |
| Call | 85500 | 8940 | 8940 | 822.9 | 84325 | 713.5 | 86323 | +1762 | +109.4 | strong |
| Call | 85600 | 1520 | 1520 | 676.6 | 84284 | 655.4 | 86277 | +1715 | +21.3 | strong |
| Call | 85700 | 1080 | 1080 | 701.9 | 83944 | 578.5 | 86402 | +1841 | +123.4 | strong |
| Call | 85800 | 1340 | 1340 | 589.0 | 83666 | 526.2 | 86389 | +1828 | +62.7 | strong |
| Put | 83300 | 680 | 680 | 763.1 | 84162 | 522.5 | 82537 | +2024 | +240.6 | strong |
| Put | 83400 | 1280 | 1280 | 839.3 | 83910 | 435.0 | 82561 | +2001 | +404.3 | strong |
| Put | 83500 | 20980 | 20868 | 873.1 | 84050 | 469.1 | 82627 | +1934 | +404.0 | strong |
| Put | 83600 | 1200 | 1200 | 908.0 | 83903 | 493.4 | 82692 | +1869 | +414.7 | strong |
| Put | 83700 | 940 | 940 | 1107.7 | 83711 | 640.1 | 82592 | +1969 | +467.6 | strong |
| Put | 83800 | 960 | 960 | 952.6 | 84051 | 655.0 | 82847 | +1714 | +297.6 | strong |
| Put | 83900 | 880 | 878 | 1032.9 | 83950 | 694.9 | 82867 | +1694 | +338.1 | strong |
| Put | 84000 | 53640 | 53640 | 1080.4 | 84065 | 605.1 | 82920 | +1642 | +475.3 | strong |
| Put | 84100 | 1520 | 1520 | 1041.0 | 84131 | 641.9 | 83059 | +1502 | +399.1 | strong |
| Put | 84200 | 1160 | 1160 | 1015.4 | 84121 | 714.5 | 83185 | +1377 | +300.9 | strong |
| Put | 84300 | 1540 | 1540 | 1087.0 | 84162 | 705.0 | 83213 | +1348 | +382.0 | strong |
| Put | 84400 | 1280 | 1280 | 1103.0 | 84238 | 753.8 | 83297 | +1264 | +349.3 | strong |
| Put | 84500 | 48140 | 48140 | 1302.5 | 84086 | 805.4 | 83197 | +1364 | +497.2 | strong |
| Put | 84600 | 6400 | 6400 | 1175.8 | 84381 | 870.6 | 83424 | +1137 | +305.2 | strong |
| Put | 84700 | 980 | 980 | 1109.6 | 84448 | 883.4 | 83590 | +971 | +226.2 | strong |
| Put | 84800 | 1480 | 1480 | 1209.2 | 84390 | 938.2 | 83591 | +971 | +270.9 | strong |
| Put | 84900 | 1020 | 1020 | 1197.1 | 84404 | 971.5 | 83703 | +858 | +225.5 | strong |
| Put | 85000 | 41360 | 41360 | 1396.5 | 84328 | 1063.5 | 83603 | +958 | +333.0 | strong |
| Put | 85100 | 1440 | 1440 | 1364.2 | 84543 | 1065.0 | 83736 | +826 | +299.2 | strong |
| Put | 85200 | 1140 | 1140 | 1258.8 | 84731 | 1266.2 | 83941 | +620 | -7.4 | strong |
| Put | 85300 | 1500 | 1500 | 1673.1 | 84232 | 1414.4 | 83627 | +935 | +258.7 | strong |
| Put | 85400 | 660 | 660 | 1717.9 | 84123 | 1531.6 | 83682 | +879 | +186.3 | strong |
| Put | 85500 | 3580 | 3580 | 1484.2 | 84392 | 1326.3 | 84016 | +546 | +157.9 | strong |
| Put | 85600 | 1000 | 1000 | 1818.4 | 84342 | 1660.0 | 83782 | +780 | +158.4 | strong |
| Put | 85700 | 1000 | 1000 | 1834.9 | 84369 | 1617.2 | 83865 | +696 | +217.7 | strong |
| Put | 85800 | 880 | 880 | 1998.8 | 84322 | 2266.0 | 83801 | +760 | -267.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 27 | 86% | +0.23% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 25 | 71% | +0.19% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 15 | 53% | -0.05% | -0.69 to +1.20% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 12 | 42% | -0.15% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| weekly | PCR down · call writing · walls same · near put wall | 7 | 71% | +0.07% | -0.56 to +0.56% | 0% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 0% of 2 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 50% | -0.16% | -0.63 to +0.24% | 100% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 6 | 83% | +0.18% | -0.40 to +0.65% | 33% of 3 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 60% | -0.03% | -0.29 to +0.25% | 33% of 3 | too few (5/10) |
| weekly | PCR up · put writing · walls up · near put wall | 5 | 60% | +0.21% | -0.33 to +0.80% | 0% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.63% | -0.15 to +1.20% | 0% of 1 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 1 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.45% | -0.10 to +1.01% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 3 | 100% | +0.30% | +0.07 to +0.54% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 100% | +0.42% | +0.08 to +1.00% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 3 | 67% | +0.10% | -0.69 to +0.67% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 2 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 2 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 178 | 60% | +0.06% | up |
| intraday | weekly | writers even · few weak writers | 133 | 66% | +0.17% | up |
| intraday | weekly | call writers stronger · few weak writers | 37 | 56% | -0.05% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | writers even · weak puts | 13 | 62% | +0.27% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 10 | 100% | +0.35% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 15 | 36% | -0.09% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 38% | -0.19% | too few (8/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 86 | 64% | +0.14% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 84 | 55% | -0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 68 | 80% | +0.32% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 62 | 53% | +0.01% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 24 | 65% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 9 | 89% | +0.41% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 3 | 100% | +0.75% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 3 | 100% | +1.00% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.33% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.18% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.01% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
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
