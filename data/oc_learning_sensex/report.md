# Sensex option chain pattern log
Updated 2026-12-02 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 121 snapshots over 10 trading days
- 238 patterns logged; 102 different patterns so far

## Latest read (2026-12-02 12:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 1.1 | 83509 | 0.655 | 83500 | 83000 | 85000 | ±0.91% (82750-84268) | 20.61 |
| 2026-12-31 (monthly) | 29.1 | 83509 | 1.01 | 84500 | 83500 | 84500 | ±3.29% (80763-86256) | 14.45 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls up · near put wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +1.08%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 21 times before; Sensex was up after it 35% of the time, average -0.20%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 15 times before; Sensex was up after it 43% of the time, average -0.03%. Too few outcomes (14/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR down · call writing · walls up · near put wall`. Seen 2 times before; Sensex was up after it 0% of the time, average -0.13%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 84 times before; Sensex was up after it 61% of the time, average +0.07%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 21 times before; Sensex was up after it 47% of the time, average +0.15%. Too few outcomes (19/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 7 times before; Sensex was up after it 43% of the time, average -0.17%. Too few outcomes (7/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.43%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 85000, strongest put writers at 83000; weakest call writers at 83200, weakest put writers at 84000. Covers 99% of near-money call OI and 98% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82300 | 2820 | 2071 | 1346.0 | 83532 | 1265.2 | 83646 | +137 | +80.8 | weak |
| Call | 82400 | 4800 | 4664 | 1103.4 | 83421 | 1200.5 | 83503 | -6 | -97.1 | weak |
| Call | 82500 | 38820 | 31308 | 1157.9 | 83534 | 1125.4 | 83658 | +149 | +32.5 | weak |
| Call | 82600 | 13160 | 12586 | 926.8 | 83378 | 1022.9 | 83527 | +17 | -96.1 | weak |
| Call | 82700 | 13880 | 13120 | 850.5 | 83374 | 957.5 | 83551 | +41 | -107.0 | weak |
| Call | 82800 | 36580 | 35398 | 799.3 | 83424 | 860.5 | 83599 | +90 | -61.2 | weak |
| Call | 82900 | 34740 | 33444 | 746.5 | 83408 | 783.7 | 83646 | +137 | -37.2 | weak |
| Call | 83000 | 345880 | 333253 | 654.0 | 83425 | 710.5 | 83654 | +145 | -56.5 | weak |
| Call | 83100 | 172920 | 171867 | 568.0 | 83385 | 639.3 | 83668 | +159 | -71.3 | weak |
| Call | 83200 | 444380 | 441813 | 474.0 | 83334 | 571.7 | 83674 | +165 | -97.7 | weak |
| Call | 83300 | 996360 | 995535 | 429.5 | 83349 | 510.8 | 83729 | +220 | -81.3 | medium |
| Call | 83400 | 1623240 | 1622332 | 398.6 | 83389 | 452.9 | 83799 | +289 | -54.2 | medium |
| Call | 83500 | 2768540 | 2752703 | 389.5 | 83463 | 398.2 | 83889 | +380 | -8.7 | strong |
| Call | 83600 | 1890320 | 1888531 | 369.8 | 83535 | 351.3 | 83970 | +461 | +18.5 | strong |
| Call | 83700 | 1866100 | 1863045 | 336.8 | 83556 | 307.4 | 84037 | +527 | +29.3 | strong |
| Call | 83800 | 2030220 | 2026797 | 295.4 | 83552 | 267.2 | 84095 | +586 | +28.2 | strong |
| Call | 83900 | 1311780 | 1307104 | 268.7 | 83554 | 231.3 | 84169 | +659 | +37.4 | strong |
| Call | 84000 | 3828500 | 3778947 | 242.9 | 83572 | 200.2 | 84243 | +734 | +42.8 | strong |
| Call | 84100 | 987340 | 978015 | 259.5 | 83667 | 172.2 | 84359 | +850 | +87.3 | strong |
| Call | 84200 | 959600 | 955164 | 223.3 | 83631 | 146.7 | 84423 | +914 | +76.7 | strong |
| Call | 84300 | 1067660 | 1051323 | 218.0 | 83685 | 126.6 | 84518 | +1009 | +91.4 | strong |
| Call | 84400 | 1089700 | 1081305 | 255.7 | 83809 | 108.8 | 84656 | +1146 | +146.9 | strong |
| Call | 84500 | 2970220 | 2934336 | 198.1 | 83748 | 93.5 | 84698 | +1189 | +104.6 | strong |
| Call | 84600 | 1259600 | 1251439 | 239.6 | 83877 | 79.3 | 84840 | +1330 | +160.3 | strong |
| Call | 84700 | 1508220 | 1498474 | 198.5 | 83810 | 67.4 | 84898 | +1389 | +131.1 | strong |
| Put | 82300 | 663260 | 658874 | 52.3 | 83843 | 49.1 | 82248 | +1262 | +3.2 | strong |
| Put | 82400 | 730220 | 722389 | 68.2 | 83715 | 59.4 | 82332 | +1177 | +8.8 | strong |
| Put | 82500 | 2298400 | 2242012 | 78.8 | 83804 | 71.8 | 82421 | +1088 | +7.0 | strong |
| Put | 82600 | 811740 | 805404 | 88.7 | 83718 | 85.5 | 82511 | +998 | +3.3 | strong |
| Put | 82700 | 764700 | 758288 | 98.5 | 83845 | 102.9 | 82601 | +908 | -4.4 | strong |
| Put | 82800 | 824400 | 817047 | 133.9 | 83726 | 122.5 | 82666 | +843 | +11.3 | strong |
| Put | 82900 | 655300 | 651651 | 142.8 | 83851 | 144.5 | 82757 | +752 | -1.7 | strong |
| Put | 83000 | 2596220 | 2534377 | 168.9 | 83828 | 171.1 | 82831 | +678 | -2.1 | strong |
| Put | 83100 | 1174740 | 1170774 | 221.9 | 83598 | 200.9 | 82878 | +631 | +21.0 | strong |
| Put | 83200 | 1307760 | 1298581 | 272.5 | 83577 | 236.0 | 82928 | +582 | +36.5 | strong |
| Put | 83300 | 1494360 | 1489690 | 303.5 | 83573 | 271.8 | 82997 | +513 | +31.7 | strong |
| Put | 83400 | 1425620 | 1420690 | 342.1 | 83559 | 312.6 | 83058 | +451 | +29.4 | strong |
| Put | 83500 | 1638300 | 1614543 | 334.6 | 83755 | 360.9 | 83165 | +344 | -26.3 | medium |
| Put | 83600 | 611840 | 609553 | 414.1 | 83630 | 410.9 | 83186 | +323 | +3.2 | medium |
| Put | 83700 | 459780 | 456329 | 452.1 | 83685 | 466.9 | 83248 | +261 | -14.9 | medium |
| Put | 83800 | 337520 | 333399 | 432.8 | 83909 | 527.9 | 83367 | +142 | -95.1 | weak |
| Put | 83900 | 174180 | 168027 | 462.5 | 84030 | 588.9 | 83437 | +72 | -126.3 | weak |
| Put | 84000 | 567480 | 534446 | 419.8 | 84272 | 660.0 | 83580 | -71 | -240.2 | weak |
| Put | 84100 | 159920 | 155436 | 517.4 | 84186 | 730.0 | 83583 | -73 | -212.6 | weak |
| Put | 84200 | 128620 | 127019 | 581.0 | 84131 | 809.6 | 83619 | -110 | -228.7 | weak |
| Put | 84300 | 202580 | 195191 | 474.9 | 84398 | 876.9 | 83825 | -316 | -402.0 | weak |
| Put | 84400 | 325880 | 317926 | 472.9 | 84445 | 963.9 | 83927 | -418 | -491.0 | weak |
| Put | 84500 | 284400 | 274271 | 491.7 | 84548 | 1050.2 | 84008 | -499 | -558.6 | weak |
| Put | 84600 | 275920 | 274920 | 610.0 | 84442 | 1144.9 | 83990 | -481 | -534.9 | weak |
| Put | 84700 | 159000 | 158047 | 551.4 | 84605 | 1221.5 | 84149 | -639 | -670.1 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 86000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82300 | 100 | 100 | 2104.6 | 82925 | 2300.0 | 84405 | +895 | -195.4 | strong |
| Call | 82400 | 120 | 120 | 1994.6 | 82762 | 2765.2 | 84395 | +885 | -770.6 | strong |
| Call | 82500 | 780 | 760 | 2483.3 | 83605 | 2247.2 | 84983 | +1474 | +236.1 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +869 | -10.9 | strong |
| Call | 82700 | 380 | 149 | 1845.6 | 82665 | 2577.9 | 84546 | +1036 | -732.3 | strong |
| Call | 82800 | 1560 | 1487 | 2302.3 | 83528 | 2251.6 | 85102 | +1593 | +50.7 | strong |
| Call | 82900 | 220 | 186 | 1609.0 | 82444 | 2407.8 | 84509 | +1000 | -798.9 | strong |
| Call | 83000 | 6540 | 6447 | 2134.1 | 83649 | 1938.0 | 85134 | +1625 | +196.1 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +1217 | -663.0 | strong |
| Call | 83200 | 480 | 394 | 1608.2 | 82790 | 1768.7 | 84808 | +1299 | -160.4 | strong |
| Call | 83300 | 500 | 500 | 1764.3 | 83338 | 1730.0 | 85064 | +1555 | +34.3 | strong |
| Call | 83400 | 1100 | 1092 | 1740.4 | 83527 | 1566.9 | 85140 | +1631 | +173.5 | strong |
| Call | 83500 | 13360 | 13297 | 2106.9 | 84023 | 1635.5 | 85607 | +2098 | +471.4 | strong |
| Call | 83600 | 880 | 880 | 1730.4 | 83634 | 1546.9 | 85330 | +1821 | +183.5 | strong |
| Call | 83700 | 1320 | 1320 | 1594.5 | 83514 | 1492.2 | 85294 | +1785 | +102.3 | strong |
| Call | 83800 | 580 | 580 | 1497.7 | 83451 | 1367.5 | 85298 | +1788 | +130.3 | strong |
| Call | 83900 | 940 | 923 | 1465.5 | 83465 | 1299.0 | 85365 | +1856 | +166.5 | strong |
| Call | 84000 | 40040 | 40040 | 1597.4 | 83847 | 1370.0 | 85597 | +2088 | +227.4 | strong |
| Call | 84100 | 780 | 780 | 1521.2 | 83768 | 1269.2 | 85621 | +2112 | +252.0 | strong |
| Call | 84200 | 2000 | 1996 | 1669.4 | 84251 | 1237.1 | 85869 | +2360 | +432.3 | strong |
| Call | 84300 | 560 | 560 | 1520.2 | 83927 | 1181.3 | 85820 | +2311 | +338.9 | strong |
| Call | 84400 | 700 | 700 | 1410.5 | 83787 | 1080.0 | 85810 | +2301 | +330.5 | strong |
| Call | 84500 | 51300 | 51300 | 1372.6 | 83868 | 1116.1 | 85873 | +2363 | +256.5 | strong |
| Call | 84600 | 5200 | 5200 | 1577.1 | 84498 | 998.0 | 86177 | +2668 | +579.1 | strong |
| Call | 84700 | 320 | 320 | 1294.4 | 83783 | 971.2 | 85994 | +2485 | +323.2 | strong |
| Put | 82300 | 960 | 960 | 887.8 | 83615 | 435.0 | 81412 | +2097 | +452.8 | strong |
| Put | 82400 | 1340 | 1340 | 909.8 | 83650 | 741.0 | 81490 | +2019 | +168.7 | strong |
| Put | 82500 | 2840 | 2798 | 855.9 | 83736 | 870.4 | 81644 | +1865 | -14.4 | strong |
| Put | 82600 | 1220 | 1220 | 879.7 | 83786 | 888.8 | 81720 | +1789 | -9.1 | strong |
| Put | 82700 | 1080 | 1080 | 875.7 | 83636 | 836.2 | 81824 | +1685 | +39.5 | strong |
| Put | 82800 | 580 | 580 | 840.9 | 84030 | 515.0 | 81959 | +1550 | +325.9 | strong |
| Put | 82900 | 280 | 280 | 828.0 | 84129 | 660.9 | 82072 | +1437 | +167.1 | strong |
| Put | 83000 | 14980 | 14673 | 962.4 | 83887 | 934.0 | 82038 | +1472 | +28.4 | strong |
| Put | 83100 | 380 | 380 | 866.4 | 84222 | 580.0 | 82234 | +1276 | +286.4 | strong |
| Put | 83200 | 440 | 440 | 1123.2 | 83731 | 630.5 | 82077 | +1432 | +492.7 | strong |
| Put | 83300 | 640 | 640 | 1134.2 | 83694 | 1132.9 | 82166 | +1343 | +1.3 | strong |
| Put | 83400 | 1200 | 1200 | 1259.0 | 83448 | 1073.8 | 82141 | +1368 | +185.2 | strong |
| Put | 83500 | 16220 | 15984 | 1039.3 | 84104 | 1111.0 | 82461 | +1049 | -71.7 | strong |
| Put | 83600 | 1160 | 1160 | 1381.1 | 83464 | 1280.0 | 82219 | +1290 | +101.1 | strong |
| Put | 83700 | 760 | 760 | 1347.0 | 83519 | 1200.0 | 82353 | +1156 | +147.1 | strong |
| Put | 83800 | 800 | 800 | 1279.5 | 83799 | 1395.8 | 82520 | +989 | -116.3 | strong |
| Put | 83900 | 640 | 633 | 1366.2 | 83630 | 1324.0 | 82534 | +975 | +42.2 | strong |
| Put | 84000 | 37540 | 37540 | 1265.4 | 83985 | 1367.2 | 82735 | +775 | -101.8 | strong |
| Put | 84100 | 1100 | 1100 | 1418.2 | 83950 | 1415.6 | 82682 | +827 | +2.6 | strong |
| Put | 84200 | 900 | 900 | 1335.2 | 84046 | 1360.0 | 82865 | +645 | -24.8 | strong |
| Put | 84300 | 900 | 900 | 1554.6 | 83860 | 1507.3 | 82745 | +764 | +47.2 | strong |
| Put | 84400 | 1140 | 1140 | 1583.7 | 83850 | 1613.3 | 82816 | +693 | -29.6 | strong |
| Put | 84500 | 47720 | 47720 | 1490.0 | 83967 | 1639.2 | 83010 | +499 | -149.3 | strong |
| Put | 84600 | 5940 | 5940 | 1290.0 | 84382 | 1543.5 | 83310 | +199 | -253.5 | medium |
| Put | 84700 | 660 | 660 | 1552.6 | 84168 | 1800.0 | 83147 | +362 | -247.4 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 18 | 100% | +0.26% | +0.10 to +0.52% |  | too few (5/10) |
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 60% | +0.18% | -0.07 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.57% | +0.11 to +0.97% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put writing · walls same · mid walls | 6 | 50% | +0.14% | -0.64 to +0.97% | 100% of 1 | too few (6/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% |  | too few (4/10) |
| weekly | PCR down · call writing · walls same · mid walls | 4 | 50% | -0.17% | -0.70 to +0.09% | 100% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls same · near put wall | 4 | 100% | +0.21% | +0.03 to +0.47% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.15% | -1.15 to +0.66% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.29% | -0.95 to +0.29% | 100% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 3 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 3 | 0% | -0.13% | -0.15 to -0.11% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 3 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 0% | -0.35% | -0.63 to -0.07% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 0% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +0.09% | +0.09 to +0.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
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
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 85 | 61% | +0.07% | no clear direction |
| intraday | weekly | writers even · few weak writers | 71 | 66% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 22 | 35% | -0.20% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 7 | 29% | +0.09% | too few (7/10) |
| intraday | monthly | writers even · weak puts | 4 | 75% | +0.02% | too few (4/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 3 | 50% | +0.09% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts | 2 | 100% | +0.28% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 8 | 43% | -0.17% | too few (7/10) |
| day | weekly | writers even · few weak writers | 5 | 50% | -0.16% | too few (4/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 63 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 23 | 86% | +0.62% | too few (7/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 22 | 47% | +0.15% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 16 | 43% | -0.03% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 4 | 75% | +0.02% | too few (4/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.28% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.36% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.43% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.33% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +2.02% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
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
