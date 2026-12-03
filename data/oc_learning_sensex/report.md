# Sensex option chain pattern log
Updated 2026-12-03 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 137 snapshots over 11 trading days
- 270 patterns logged; 105 different patterns so far

## Latest read (2026-12-03 13:46:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 0.1 | 83388 | 0.819 | 83400 | 83000 | 84000 | ±0.32% (83124-83651) | 28.23 |
| 2026-12-31 (monthly) | 28.1 | 83386 | 1.123 | 84500 | 83000 | 84500 | ±3.21% (80711-86061) | 14.14 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls same · mid walls`. Seen 4 times before; Sensex was up after it 67% of the time, average -0.15%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · weak on both sides`. Seen 3 times before; Sensex was up after it 100% of the time, average +0.04%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -1.17%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · weak on both sides`. Seen 1 times before; Sensex was up after it 0% of the time, average -1.17%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · unwinding · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · weak puts`. Seen 8 times before; Sensex was up after it 75% of the time, average +0.15%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.05%. Too few outcomes (1/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 84000, strongest put writers at 83000; weakest call writers at 83400, weakest put writers at 83400. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 5260 | 4934 | 1131.5 | 83306 | 1200.0 | 83331 | -56 | -68.5 | weak |
| Call | 82300 | 7480 | 7225 | 987.3 | 83263 | 1100.9 | 83287 | -101 | -113.6 | weak |
| Call | 82400 | 12440 | 12400 | 843.5 | 83208 | 1001.6 | 83243 | -144 | -158.2 | weak |
| Call | 82500 | 67860 | 66976 | 681.1 | 83156 | 914.2 | 83181 | -207 | -233.1 | weak |
| Call | 82600 | 25780 | 25725 | 557.5 | 83123 | 803.9 | 83158 | -230 | -246.4 | weak |
| Call | 82700 | 55700 | 55582 | 452.4 | 83106 | 719.0 | 83152 | -236 | -266.6 | weak |
| Call | 82800 | 128080 | 127939 | 402.5 | 83139 | 624.7 | 83202 | -185 | -222.2 | weak |
| Call | 82900 | 214240 | 213924 | 309.4 | 83116 | 525.5 | 83209 | -179 | -216.1 | weak |
| Call | 83000 | 844580 | 843502 | 258.6 | 83134 | 434.7 | 83259 | -129 | -176.1 | weak |
| Call | 83100 | 811380 | 811310 | 165.3 | 83094 | 348.9 | 83265 | -123 | -183.7 | weak |
| Call | 83200 | 1420440 | 1420262 | 157.6 | 83148 | 268.9 | 83358 | -30 | -111.4 | weak |
| Call | 83300 | 2550880 | 2550803 | 157.4 | 83211 | 196.2 | 83457 | +70 | -38.8 | weak |
| Call | 83400 | 4019600 | 4019485 | 164.6 | 83293 | 138.1 | 83565 | +177 | +26.5 | weak |
| Call | 83500 | 7264780 | 7259497 | 161.9 | 83316 | 95.8 | 83662 | +274 | +66.0 | medium |
| Call | 83600 | 5027100 | 5026577 | 147.7 | 83388 | 62.9 | 83748 | +360 | +84.8 | medium |
| Call | 83700 | 5148440 | 5147489 | 130.6 | 83437 | 40.9 | 83831 | +443 | +89.7 | strong |
| Call | 83800 | 5264340 | 5263113 | 131.4 | 83480 | 26.9 | 83931 | +543 | +104.5 | strong |
| Call | 83900 | 3680160 | 3678912 | 112.6 | 83505 | 18.8 | 84013 | +625 | +93.8 | strong |
| Call | 84000 | 10259580 | 10236256 | 110.8 | 83523 | 13.7 | 84111 | +723 | +97.2 | strong |
| Call | 84100 | 3810820 | 3806105 | 131.6 | 83684 | 9.8 | 84232 | +844 | +121.8 | strong |
| Call | 84200 | 3609720 | 3607371 | 115.6 | 83696 | 7.4 | 84316 | +928 | +108.2 | strong |
| Call | 84300 | 2575260 | 2568316 | 90.6 | 83659 | 5.6 | 84391 | +1003 | +85.0 | strong |
| Call | 84400 | 1947580 | 1943427 | 106.8 | 83699 | 4.5 | 84507 | +1119 | +102.4 | strong |
| Call | 84500 | 4852340 | 4838725 | 78.7 | 83692 | 3.6 | 84579 | +1191 | +75.1 | strong |
| Call | 84600 | 2156940 | 2153631 | 79.1 | 83688 | 3.0 | 84679 | +1291 | +76.2 | strong |
| Put | 82200 | 1291260 | 1287992 | 19.9 | 83522 | 2.1 | 82180 | +1208 | +17.8 | strong |
| Put | 82300 | 2293660 | 2291423 | 16.0 | 83448 | 2.5 | 82284 | +1104 | +13.5 | strong |
| Put | 82400 | 1577520 | 1573188 | 26.7 | 83547 | 3.0 | 82373 | +1015 | +23.7 | strong |
| Put | 82500 | 3814900 | 3792222 | 31.1 | 83522 | 4.0 | 82469 | +919 | +27.2 | strong |
| Put | 82600 | 2451660 | 2448067 | 39.7 | 83441 | 5.3 | 82560 | +828 | +34.3 | strong |
| Put | 82700 | 3080200 | 3077227 | 42.7 | 83391 | 7.2 | 82657 | +731 | +35.4 | strong |
| Put | 82800 | 3490660 | 3486744 | 56.2 | 83398 | 10.6 | 82744 | +644 | +45.6 | strong |
| Put | 82900 | 3547820 | 3545905 | 59.3 | 83489 | 15.9 | 82841 | +547 | +43.3 | strong |
| Put | 83000 | 8528180 | 8502034 | 70.2 | 83510 | 23.9 | 82930 | +458 | +46.3 | strong |
| Put | 83100 | 4234560 | 4232586 | 111.2 | 83426 | 36.4 | 82989 | +399 | +74.9 | strong |
| Put | 83200 | 4852380 | 4849319 | 108.1 | 83444 | 55.4 | 83092 | +296 | +52.7 | medium |
| Put | 83300 | 4021740 | 4021045 | 138.9 | 83390 | 84.7 | 83161 | +227 | +54.2 | medium |
| Put | 83400 | 3424440 | 3423724 | 169.4 | 83417 | 125.4 | 83231 | +157 | +44.0 | weak |
| Put | 83500 | 2487920 | 2483761 | 220.1 | 83522 | 181.2 | 83280 | +108 | +38.9 | weak |
| Put | 83600 | 869540 | 869250 | 243.5 | 83577 | 250.6 | 83357 | +31 | -7.1 | weak |
| Put | 83700 | 482720 | 482408 | 245.1 | 83685 | 328.1 | 83455 | -67 | -83.0 | weak |
| Put | 83800 | 448780 | 448350 | 278.9 | 83721 | 414.1 | 83521 | -133 | -135.2 | weak |
| Put | 83900 | 325520 | 324669 | 323.6 | 83750 | 507.4 | 83576 | -188 | -183.8 | weak |
| Put | 84000 | 628180 | 622122 | 318.2 | 83932 | 601.8 | 83682 | -294 | -283.6 | weak |
| Put | 84100 | 195000 | 194204 | 248.4 | 84123 | 697.4 | 83852 | -464 | -448.9 | weak |
| Put | 84200 | 99940 | 99702 | 342.4 | 84083 | 803.9 | 83858 | -470 | -461.5 | weak |
| Put | 84300 | 152760 | 149236 | 425.7 | 84275 | 901.0 | 83874 | -486 | -475.3 | weak |
| Put | 84400 | 139820 | 136917 | 460.8 | 84391 | 995.2 | 83939 | -551 | -534.5 | weak |
| Put | 84500 | 309780 | 304396 | 720.8 | 84045 | 1100.2 | 83779 | -391 | -379.4 | weak |
| Put | 84600 | 254260 | 253756 | 750.6 | 84086 | 1205.3 | 83849 | -461 | -454.7 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 85000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 160 | 120 | 2106.2 | 82925 | 2016.4 | 84306 | +920 | +89.8 | strong |
| Call | 82300 | 100 | 100 | 2104.6 | 82925 | 2300.0 | 84405 | +1019 | -195.4 | strong |
| Call | 82400 | 120 | 120 | 1994.6 | 82762 | 2765.2 | 84395 | +1009 | -770.6 | strong |
| Call | 82500 | 780 | 760 | 2483.3 | 83605 | 2180.7 | 84983 | +1597 | +302.6 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +992 | -10.9 | strong |
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2148.9 | 84546 | +1160 | -303.4 | strong |
| Call | 82800 | 1600 | 1531 | 2270.6 | 83505 | 2066.5 | 85071 | +1685 | +204.1 | strong |
| Call | 82900 | 360 | 331 | 1777.1 | 82912 | 1735.8 | 84677 | +1291 | +41.3 | strong |
| Call | 83000 | 6800 | 6734 | 2024.9 | 83523 | 1892.6 | 85025 | +1639 | +132.3 | strong |
| Call | 83100 | 640 | 611 | 1650.1 | 82825 | 1735.7 | 84750 | +1364 | -85.6 | strong |
| Call | 83200 | 540 | 461 | 1634.3 | 82910 | 1722.7 | 84834 | +1448 | -88.3 | strong |
| Call | 83300 | 460 | 460 | 1753.3 | 83325 | 1640.0 | 85053 | +1667 | +113.3 | strong |
| Call | 83400 | 1280 | 1273 | 1692.5 | 83462 | 1684.8 | 85093 | +1706 | +7.8 | strong |
| Call | 83500 | 16240 | 16183 | 1960.2 | 83845 | 1603.8 | 85460 | +2074 | +356.4 | strong |
| Call | 83600 | 920 | 920 | 1704.9 | 83603 | 1502.5 | 85305 | +1919 | +202.4 | strong |
| Call | 83700 | 1500 | 1500 | 1552.6 | 83472 | 1321.3 | 85253 | +1867 | +231.3 | strong |
| Call | 83800 | 800 | 800 | 1460.3 | 83415 | 1282.0 | 85260 | +1874 | +178.4 | strong |
| Call | 83900 | 1300 | 1284 | 1422.7 | 83432 | 1311.0 | 85323 | +1937 | +111.7 | strong |
| Call | 84000 | 41860 | 41860 | 1529.5 | 83743 | 1345.8 | 85529 | +2143 | +183.6 | strong |
| Call | 84100 | 740 | 740 | 1509.3 | 83749 | 1292.7 | 85609 | +2223 | +216.6 | strong |
| Call | 84200 | 2060 | 2056 | 1626.4 | 84170 | 1243.3 | 85826 | +2440 | +383.1 | strong |
| Call | 84300 | 340 | 340 | 1520.2 | 83927 | 1110.5 | 85820 | +2434 | +409.8 | strong |
| Call | 84400 | 680 | 680 | 1387.9 | 83769 | 1125.0 | 85788 | +2402 | +262.9 | strong |
| Call | 84500 | 53100 | 53100 | 1354.5 | 83843 | 1110.0 | 85854 | +2468 | +244.6 | strong |
| Call | 84600 | 5220 | 5220 | 1571.0 | 84486 | 1035.2 | 86171 | +2785 | +535.8 | strong |
| Put | 82200 | 640 | 640 | 763.8 | 83598 | 517.4 | 81436 | +1950 | +246.4 | strong |
| Put | 82300 | 820 | 820 | 887.8 | 83615 | 707.5 | 81412 | +1974 | +180.3 | strong |
| Put | 82400 | 1240 | 1240 | 909.8 | 83650 | 761.1 | 81490 | +1896 | +148.7 | strong |
| Put | 82500 | 3360 | 3324 | 815.7 | 83671 | 683.2 | 81684 | +1702 | +132.5 | strong |
| Put | 82600 | 1160 | 1160 | 875.0 | 83791 | 873.6 | 81725 | +1661 | +1.4 | strong |
| Put | 82700 | 1060 | 1060 | 875.7 | 83636 | 831.4 | 81824 | +1562 | +44.3 | strong |
| Put | 82800 | 580 | 580 | 838.6 | 84007 | 774.6 | 81961 | +1425 | +64.0 | strong |
| Put | 82900 | 620 | 620 | 867.4 | 83771 | 886.5 | 82033 | +1353 | -19.1 | strong |
| Put | 83000 | 15180 | 14940 | 956.5 | 83750 | 850.5 | 82043 | +1343 | +106.0 | strong |
| Put | 83100 | 860 | 860 | 980.8 | 83461 | 890.9 | 82119 | +1267 | +90.0 | strong |
| Put | 83200 | 840 | 840 | 1048.2 | 83601 | 934.4 | 82152 | +1234 | +113.8 | strong |
| Put | 83300 | 680 | 680 | 1116.8 | 83662 | 957.0 | 82183 | +1203 | +159.8 | strong |
| Put | 83400 | 980 | 980 | 1229.2 | 83445 | 990.5 | 82171 | +1215 | +238.7 | strong |
| Put | 83500 | 18200 | 17994 | 1061.5 | 83931 | 1028.8 | 82438 | +948 | +32.7 | strong |
| Put | 83600 | 1020 | 1020 | 1211.0 | 83573 | 1204.5 | 82389 | +997 | +6.6 | strong |
| Put | 83700 | 740 | 740 | 1325.6 | 83506 | 1296.1 | 82374 | +1012 | +29.5 | strong |
| Put | 83800 | 760 | 760 | 1280.1 | 83771 | 1169.3 | 82520 | +866 | +110.8 | strong |
| Put | 83900 | 580 | 575 | 1346.1 | 83581 | 1269.5 | 82554 | +832 | +76.6 | strong |
| Put | 84000 | 42600 | 42600 | 1282.8 | 83873 | 1251.5 | 82717 | +669 | +31.3 | strong |
| Put | 84100 | 1080 | 1080 | 1406.5 | 83876 | 1427.0 | 82694 | +693 | -20.4 | strong |
| Put | 84200 | 920 | 920 | 1335.8 | 84032 | 1359.2 | 82864 | +522 | -23.4 | strong |
| Put | 84300 | 860 | 860 | 1547.5 | 83865 | 1705.7 | 82753 | +634 | -158.2 | strong |
| Put | 84400 | 1120 | 1120 | 1583.7 | 83850 | 1661.8 | 82816 | +570 | -78.1 | strong |
| Put | 84500 | 50080 | 50080 | 1492.5 | 83940 | 1486.5 | 83007 | +379 | +6.0 | strong |
| Put | 84600 | 5800 | 5800 | 1290.0 | 84382 | 1800.0 | 83310 | +76 | -510.0 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 22 | 100% | +0.30% | +0.08 to +0.52% |  | too few (9/10) |
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 14 | 69% | -0.07% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 7 | 57% | +0.13% | -0.64 to +0.97% | 100% of 2 | too few (7/10) |
| weekly | PCR up · put writing · walls same · near put wall | 7 | 100% | +0.20% | +0.03 to +0.47% | 0% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 5 | 40% | -0.14% | -0.70 to +0.23% | 50% of 2 | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 67% | -0.15% | -1.15 to +0.66% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 4 | 0% | -0.69% | -1.30 to -0.33% | 100% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.25% | +0.20 to +0.30% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.20% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 3 | 100% | +0.68% | +0.08 to +1.05% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.30% | +0.17 to +0.43% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 50% of 2 | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.10% | -0.33 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.02% | -0.15 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.10% | -0.05 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.80% | +0.80 to +0.80% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.29% | -0.29 to -0.29% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.29% | -0.29 to -0.29% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 91 | 61% | +0.06% | up |
| intraday | weekly | writers even · few weak writers | 77 | 69% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 42% | -0.14% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | writers even · weak puts | 9 | 75% | +0.15% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | monthly | call writers stronger · weak puts | 7 | 100% | +0.26% | too few (7/10) |
| intraday | weekly | writers even · weak on both sides | 4 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 3 | 50% | +0.16% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 8 | 38% | -0.16% | too few (8/10) |
| day | weekly | writers even · few weak writers | 6 | 40% | -0.16% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 2 | 0% | -1.17% | too few (1/10) |
| day | monthly | writers even · weak puts | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 63 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 28 | 92% | +0.43% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 24 | 59% | +0.16% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 16 | 53% | +0.03% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.20% | too few (5/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.08% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.09% | too few (5/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.45% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.29% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 2 | 0% | -0.05% | too few (1/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.87% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.29% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.29% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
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
