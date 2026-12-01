# Sensex option chain pattern log
Updated 2026-12-01 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 105 snapshots over 9 trading days
- 206 patterns logged; 93 different patterns so far

## Latest read (2026-12-01 11:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 2.2 | 84283 | 0.811 | 84400 | 84000 | 85000 | ±1.19% (83284-85283) | 19.36 |
| 2026-12-31 (monthly) | 30.2 | 84283 | 1.153 | 84500 | 84000 | 84500 | ±3.32% (81488-87078) | 14.3 |

- **Weekly, last 30 min**: `PCR down · call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 62 times before; Sensex was up after it 62% of the time, average +0.15%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 40 times before; Sensex was up after it 58% of the time, average +0.07%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.17%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · put writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 73 times before; Sensex was up after it 60% of the time, average +0.08%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 55 times before; Sensex was up after it 62% of the time, average +0.03%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 50% of the time, average -0.04%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 5 times before; Sensex was up after it 40% of the time, average -0.45%. Too few outcomes (5/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 83500, weakest put writers at 84600. Covers 93% of near-money call OI and 94% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83100 | 12520 | 11191 | 1037.9 | 83706 | 1316.2 | 84138 | -145 | -278.3 | weak |
| Call | 83200 | 25020 | 20921 | 892.3 | 83562 | 1220.8 | 84092 | -191 | -328.5 | weak |
| Call | 83300 | 47100 | 45785 | 806.7 | 83517 | 1152.5 | 84107 | -177 | -345.8 | weak |
| Call | 83400 | 49820 | 48672 | 780.4 | 83559 | 1079.2 | 84180 | -103 | -298.9 | weak |
| Call | 83500 | 140340 | 121811 | 815.1 | 83740 | 991.1 | 84315 | +32 | -176.0 | weak |
| Call | 83600 | 85060 | 82808 | 744.6 | 83705 | 925.7 | 84345 | +61 | -181.1 | weak |
| Call | 83700 | 88540 | 84449 | 738.6 | 83789 | 855.4 | 84439 | +155 | -116.8 | weak |
| Call | 83800 | 64040 | 59070 | 731.0 | 83878 | 788.0 | 84531 | +248 | -57.0 | medium |
| Call | 83900 | 86860 | 79095 | 732.9 | 84057 | 726.2 | 84633 | +349 | +6.7 | medium |
| Call | 84000 | 387060 | 303521 | 685.3 | 83997 | 662.5 | 84685 | +402 | +22.8 | strong |
| Call | 84100 | 187640 | 171957 | 685.2 | 84184 | 602.9 | 84785 | +502 | +82.3 | strong |
| Call | 84200 | 301740 | 287849 | 621.8 | 84226 | 549.9 | 84822 | +538 | +71.9 | strong |
| Call | 84300 | 353720 | 303061 | 568.6 | 84246 | 497.7 | 84869 | +585 | +70.9 | strong |
| Call | 84400 | 535360 | 513048 | 545.7 | 84386 | 452.2 | 84946 | +662 | +93.5 | strong |
| Call | 84500 | 1169320 | 1092806 | 538.3 | 84460 | 408.4 | 85038 | +755 | +129.9 | strong |
| Call | 84600 | 619680 | 606786 | 535.3 | 84570 | 365.1 | 85135 | +852 | +170.2 | strong |
| Call | 84700 | 524340 | 511820 | 497.5 | 84553 | 327.9 | 85198 | +914 | +169.6 | strong |
| Call | 84800 | 562560 | 550451 | 460.9 | 84575 | 292.8 | 85261 | +978 | +168.1 | strong |
| Call | 84900 | 459200 | 450743 | 424.4 | 84622 | 260.8 | 85324 | +1041 | +163.6 | strong |
| Call | 85000 | 1472300 | 1364965 | 358.0 | 84485 | 233.0 | 85358 | +1075 | +125.0 | strong |
| Call | 85100 | 332400 | 323993 | 336.2 | 84530 | 206.4 | 85436 | +1153 | +129.8 | strong |
| Call | 85200 | 283780 | 276851 | 295.4 | 84503 | 183.1 | 85495 | +1212 | +112.4 | strong |
| Call | 85300 | 264180 | 252436 | 264.4 | 84524 | 161.6 | 85564 | +1281 | +102.8 | strong |
| Call | 85400 | 264160 | 254460 | 228.8 | 84480 | 141.1 | 85629 | +1345 | +87.8 | strong |
| Call | 85500 | 662040 | 614215 | 207.9 | 84438 | 124.4 | 85708 | +1425 | +83.5 | strong |
| Put | 83100 | 172400 | 165674 | 174.7 | 84315 | 114.7 | 82925 | +1358 | +60.0 | strong |
| Put | 83200 | 195300 | 183091 | 224.5 | 84286 | 133.8 | 82976 | +1308 | +90.7 | strong |
| Put | 83300 | 167240 | 161655 | 325.5 | 84116 | 154.1 | 82975 | +1309 | +171.4 | strong |
| Put | 83400 | 179340 | 171023 | 304.7 | 84220 | 175.3 | 83095 | +1188 | +129.3 | strong |
| Put | 83500 | 525360 | 477826 | 304.2 | 84266 | 200.8 | 83196 | +1088 | +103.4 | strong |
| Put | 83600 | 192100 | 185147 | 426.7 | 84098 | 227.1 | 83173 | +1110 | +199.6 | strong |
| Put | 83700 | 207900 | 197975 | 410.5 | 84165 | 257.6 | 83290 | +994 | +152.9 | strong |
| Put | 83800 | 289040 | 278424 | 390.0 | 84238 | 290.2 | 83410 | +873 | +99.8 | strong |
| Put | 83900 | 252360 | 236240 | 453.2 | 84196 | 325.8 | 83447 | +837 | +127.4 | strong |
| Put | 84000 | 1007920 | 932475 | 436.1 | 84304 | 366.1 | 83564 | +720 | +70.1 | strong |
| Put | 84100 | 350140 | 338943 | 538.8 | 84168 | 407.9 | 83561 | +722 | +130.8 | strong |
| Put | 84200 | 439340 | 431877 | 508.3 | 84310 | 453.9 | 83692 | +592 | +54.5 | strong |
| Put | 84300 | 508860 | 486470 | 496.6 | 84381 | 501.9 | 83803 | +480 | -5.3 | strong |
| Put | 84400 | 524300 | 502587 | 502.2 | 84452 | 554.0 | 83898 | +386 | -51.7 | strong |
| Put | 84500 | 685580 | 649884 | 505.1 | 84572 | 611.7 | 83995 | +289 | -106.6 | medium |
| Put | 84600 | 463240 | 459935 | 488.9 | 84700 | 667.1 | 84111 | +172 | -178.2 | weak |
| Put | 84700 | 227020 | 224363 | 554.0 | 84656 | 730.8 | 84146 | +137 | -176.7 | weak |
| Put | 84800 | 192220 | 189784 | 582.6 | 84730 | 796.6 | 84217 | +66 | -214.0 | weak |
| Put | 84900 | 123760 | 121919 | 627.0 | 84757 | 865.9 | 84273 | +10 | -238.9 | weak |
| Put | 85000 | 285160 | 274229 | 680.2 | 84841 | 937.2 | 84320 | -36 | -257.0 | weak |
| Put | 85100 | 38860 | 36605 | 742.1 | 84777 | 1004.8 | 84358 | -74 | -262.7 | weak |
| Put | 85200 | 23820 | 22301 | 826.3 | 84687 | 1083.2 | 84374 | -90 | -256.9 | weak |
| Put | 85300 | 26740 | 20562 | 872.3 | 84709 | 1157.7 | 84428 | -144 | -285.4 | weak |
| Put | 85400 | 19680 | 18455 | 957.1 | 84663 | 1239.7 | 84443 | -159 | -282.6 | weak |
| Put | 85500 | 32240 | 31148 | 1101.4 | 84573 | 1322.3 | 84399 | -115 | -220.9 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 82600, weakest put writers at 86200. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +443 | -663.0 | strong |
| Call | 83200 | 460 | 374 | 1599.7 | 82751 | 2616.2 | 84800 | +516 | -1016.5 | strong |
| Call | 83300 | 420 | 420 | 1782.3 | 83333 | 2494.2 | 85082 | +799 | -711.9 | strong |
| Call | 83400 | 780 | 772 | 1798.1 | 83583 | 2212.8 | 85198 | +915 | -414.7 | strong |
| Call | 83500 | 12260 | 12196 | 2153.3 | 84069 | 2128.8 | 85653 | +1370 | +24.4 | strong |
| Call | 83600 | 660 | 660 | 1790.5 | 83671 | 2076.9 | 85390 | +1107 | -286.4 | strong |
| Call | 83700 | 840 | 840 | 1637.0 | 83402 | 2028.7 | 85337 | +1054 | -391.7 | strong |
| Call | 83800 | 440 | 440 | 1540.0 | 83472 | 2272.6 | 85340 | +1057 | -732.6 | strong |
| Call | 83900 | 660 | 643 | 1490.7 | 83446 | 2315.2 | 85391 | +1107 | -824.5 | strong |
| Call | 84000 | 27640 | 27640 | 1726.6 | 83993 | 1767.0 | 85727 | +1443 | -40.4 | strong |
| Call | 84100 | 560 | 560 | 1601.3 | 83856 | 2119.2 | 85701 | +1418 | -517.8 | strong |
| Call | 84200 | 520 | 516 | 1520.1 | 83724 | 2057.3 | 85720 | +1437 | -537.2 | strong |
| Call | 84300 | 460 | 460 | 1585.2 | 84007 | 1651.2 | 85885 | +1602 | -66.0 | strong |
| Call | 84400 | 800 | 800 | 1453.1 | 83822 | 1631.7 | 85853 | +1570 | -178.6 | strong |
| Call | 84500 | 37200 | 37200 | 1385.2 | 83833 | 1492.8 | 85885 | +1602 | -107.6 | strong |
| Call | 84600 | 6840 | 6840 | 1570.2 | 84466 | 1435.8 | 86170 | +1887 | +134.4 | strong |
| Call | 84700 | 620 | 620 | 1283.1 | 83727 | 1534.8 | 85983 | +1700 | -251.7 | strong |
| Call | 84800 | 680 | 680 | 1295.8 | 83955 | 1335.7 | 86096 | +1812 | -39.8 | strong |
| Call | 84900 | 860 | 860 | 1221.5 | 83835 | 1352.8 | 86122 | +1838 | -131.2 | strong |
| Call | 85000 | 21240 | 21240 | 1289.5 | 84102 | 1239.0 | 86289 | +2006 | +50.5 | strong |
| Call | 85100 | 620 | 620 | 990.7 | 83548 | 1157.2 | 86091 | +1807 | -166.6 | strong |
| Call | 85200 | 660 | 660 | 1061.4 | 83784 | 1155.3 | 86261 | +1978 | -93.9 | strong |
| Call | 85300 | 200 | 200 | 1019.6 | 83895 | 1085.0 | 86320 | +2036 | -65.4 | strong |
| Call | 85400 | 440 | 440 | 871.4 | 83363 | 1233.1 | 86271 | +1988 | -361.7 | strong |
| Call | 85500 | 4300 | 4300 | 1069.5 | 84073 | 1010.4 | 86570 | +2286 | +59.2 | strong |
| Put | 83100 | 240 | 240 | 955.7 | 84006 | 754.0 | 82144 | +2139 | +201.6 | strong |
| Put | 83200 | 440 | 440 | 1123.2 | 83731 | 777.8 | 82077 | +2207 | +345.4 | strong |
| Put | 83300 | 340 | 340 | 1289.3 | 83471 | 806.3 | 82011 | +2273 | +483.0 | strong |
| Put | 83400 | 660 | 660 | 1367.2 | 83446 | 846.6 | 82033 | +2251 | +520.6 | strong |
| Put | 83500 | 14380 | 14140 | 1023.3 | 84188 | 864.5 | 82477 | +1807 | +158.8 | strong |
| Put | 83600 | 920 | 920 | 1422.9 | 83493 | 908.8 | 82177 | +2106 | +514.1 | strong |
| Put | 83700 | 560 | 560 | 1520.5 | 83381 | 835.6 | 82179 | +2104 | +684.9 | strong |
| Put | 83800 | 780 | 780 | 1269.4 | 83916 | 967.9 | 82531 | +1753 | +301.5 | strong |
| Put | 83900 | 380 | 372 | 1462.9 | 83661 | 932.0 | 82437 | +1846 | +530.9 | strong |
| Put | 84000 | 30500 | 30500 | 1236.2 | 84100 | 1060.0 | 82764 | +1520 | +176.2 | strong |
| Put | 84100 | 1360 | 1360 | 1427.7 | 83930 | 1112.0 | 82672 | +1611 | +315.7 | strong |
| Put | 84200 | 960 | 960 | 1335.2 | 84046 | 1087.7 | 82865 | +1419 | +247.6 | strong |
| Put | 84300 | 980 | 980 | 1572.5 | 83837 | 1143.8 | 82728 | +1556 | +428.6 | strong |
| Put | 84400 | 1180 | 1180 | 1630.3 | 83800 | 1225.0 | 82770 | +1514 | +405.3 | strong |
| Put | 84500 | 37160 | 37160 | 1570.0 | 83903 | 1266.5 | 82930 | +1353 | +303.5 | strong |
| Put | 84600 | 5820 | 5820 | 1309.8 | 84367 | 1318.7 | 83290 | +993 | -8.9 | strong |
| Put | 84700 | 760 | 760 | 1605.3 | 84119 | 1379.0 | 83095 | +1189 | +226.3 | strong |
| Put | 84800 | 900 | 900 | 1596.2 | 84238 | 1361.0 | 83204 | +1080 | +235.2 | strong |
| Put | 84900 | 740 | 740 | 2123.8 | 83371 | 1411.7 | 82776 | +1507 | +712.1 | strong |
| Put | 85000 | 20820 | 20820 | 1610.9 | 84240 | 1522.0 | 83389 | +894 | +88.9 | strong |
| Put | 85100 | 680 | 680 | 1769.2 | 84106 | 1511.8 | 83331 | +953 | +257.4 | strong |
| Put | 85200 | 900 | 900 | 1951.1 | 83930 | 1625.0 | 83249 | +1034 | +326.1 | strong |
| Put | 85300 | 1160 | 1160 | 2001.9 | 83897 | 1469.8 | 83298 | +985 | +532.1 | strong |
| Put | 85400 | 520 | 520 | 1862.7 | 84099 | 1412.5 | 83537 | +746 | +450.2 | strong |
| Put | 85500 | 2040 | 2040 | 2306.0 | 83634 | 1761.3 | 83194 | +1089 | +544.7 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 14 | 100% | +0.52% | +0.52 to +0.52% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 5 | 100% | +0.63% | +0.11 to +0.97% | 0% of 1 | too few (5/10) |
| weekly | PCR up · put writing · walls same · mid walls | 5 | 40% | +0.17% | -0.64 to +0.97% | 100% of 1 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.61% | -0.94 to +0.01% |  | too few (4/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 4 | 25% | -0.04% | -0.44 to +0.97% |  | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 33% | -0.22% | -1.15 to +0.66% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.43% | -0.62 to -0.26% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 3 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| weekly | PCR up · put writing · walls same · near put wall | 3 | 100% | +0.24% | +0.03 to +0.47% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · mid walls | 2 | 0% | -0.70% | -0.95 to -0.45% | 100% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 2 | 0% | -0.42% | -0.70 to -0.15% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.45% | -0.45 to -0.45% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.18% | -0.18 to -0.18% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 1 | 100% | +0.25% | +0.25 to +0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.87% | -0.87 to -0.87% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.87% | -0.87 to -0.87% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 74 | 60% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers | 63 | 62% | +0.15% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers | 16 | 20% | -0.31% | down |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 6 | 17% | +0.06% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · weak puts | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | writers even · weak puts | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 7 | 50% | -0.04% | too few (6/10) |
| day | weekly | writers even · few weak writers | 5 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.87% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 56 | 62% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 41 | 58% | +0.07% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 22 | 86% | +0.62% | too few (7/10) |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 18 | 53% | +0.20% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 10 | 22% | -0.11% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 4 | 0% | -0.21% | too few (4/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 6 | 40% | -0.45% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.87% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +1.08% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
