# Sensex option chain pattern log
Updated 2026-12-03 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 135 snapshots over 11 trading days
- 266 patterns logged; 105 different patterns so far

## Latest read (2026-12-03 12:47:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 0.1 | 83031 | 0.694 | 83200 | 83000 | 84000 | ±0.38% (82715-83346) | 26.93 |
| 2026-12-31 (monthly) | 28.1 | 83030 | 1.115 | 84500 | 83000 | 84500 | ±3.28% (80308-85752) | 14.48 |

- **Weekly, last 30 min**: `PCR flat · call writing · walls same · near put wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.17%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 8 times before; Sensex was up after it 25% of the time, average +0.08%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.13%. Too few outcomes (1/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near put wall`. Seen 20 times before; Sensex was up after it 86% of the time, average +0.25%. Too few outcomes (7/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 5 times before; Sensex was up after it 40% of the time, average -0.00%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 3 times before; Sensex was up after it 0% of the time, average -0.29%. Too few outcomes (3/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 84000, strongest put writers at 82500; weakest call writers at 82900, weakest put writers at 83000. Covers 100% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81800 | 3860 | 3472 | 1449.4 | 83240 | 1210.0 | 83249 | +219 | +239.4 | medium |
| Call | 81900 | 5760 | 5350 | 1385.0 | 83274 | 1108.3 | 83285 | +254 | +276.7 | medium |
| Call | 82000 | 36960 | 27659 | 1251.8 | 83233 | 1018.8 | 83252 | +221 | +233.1 | medium |
| Call | 82100 | 7700 | 6940 | 1128.1 | 83220 | 915.9 | 83228 | +197 | +212.2 | medium |
| Call | 82200 | 8400 | 7880 | 1131.5 | 83306 | 818.3 | 83331 | +301 | +313.2 | medium |
| Call | 82300 | 10720 | 10355 | 987.3 | 83263 | 721.0 | 83287 | +257 | +266.4 | medium |
| Call | 82400 | 23860 | 23784 | 843.5 | 83208 | 630.0 | 83243 | +213 | +213.4 | medium |
| Call | 82500 | 227520 | 224502 | 676.9 | 83151 | 538.4 | 83177 | +146 | +138.5 | weak |
| Call | 82600 | 78420 | 78254 | 557.5 | 83123 | 450.9 | 83158 | +127 | +106.7 | weak |
| Call | 82700 | 137440 | 137148 | 452.4 | 83106 | 366.0 | 83152 | +122 | +86.4 | weak |
| Call | 82800 | 271040 | 270741 | 402.5 | 83139 | 290.2 | 83202 | +172 | +112.2 | weak |
| Call | 82900 | 504060 | 503316 | 309.4 | 83116 | 222.6 | 83209 | +179 | +86.9 | weak |
| Call | 83000 | 2379360 | 2376323 | 258.6 | 83134 | 164.3 | 83259 | +228 | +94.3 | medium |
| Call | 83100 | 3310980 | 3310696 | 165.3 | 83094 | 117.7 | 83265 | +235 | +47.6 | medium |
| Call | 83200 | 4571720 | 4571147 | 157.6 | 83148 | 83.8 | 83358 | +327 | +73.8 | medium |
| Call | 83300 | 4218500 | 4218373 | 157.4 | 83211 | 59.9 | 83457 | +427 | +97.5 | strong |
| Call | 83400 | 4559580 | 4559436 | 167.3 | 83283 | 43.0 | 83567 | +537 | +124.2 | strong |
| Call | 83500 | 7293040 | 7287267 | 167.7 | 83309 | 32.1 | 83668 | +637 | +135.6 | strong |
| Call | 83600 | 4022760 | 4022237 | 170.6 | 83403 | 24.9 | 83771 | +740 | +145.7 | strong |
| Call | 83700 | 3463820 | 3462869 | 174.4 | 83465 | 19.6 | 83874 | +844 | +154.8 | strong |
| Call | 83800 | 3913560 | 3912333 | 167.6 | 83520 | 16.0 | 83968 | +937 | +151.6 | strong |
| Call | 83900 | 3003860 | 3002612 | 133.8 | 83542 | 13.7 | 84034 | +1003 | +120.1 | strong |
| Call | 84000 | 9203840 | 9180516 | 121.9 | 83543 | 12.2 | 84122 | +1091 | +109.7 | strong |
| Call | 84100 | 3472900 | 3468185 | 143.4 | 83715 | 10.6 | 84243 | +1213 | +132.8 | strong |
| Call | 84200 | 3625080 | 3622687 | 117.1 | 83702 | 9.3 | 84317 | +1287 | +107.8 | strong |
| Put | 81800 | 927280 | 921726 | 17.4 | 83696 | 3.2 | 81783 | +1248 | +14.2 | strong |
| Put | 81900 | 944700 | 942495 | 13.3 | 83601 | 3.8 | 81887 | +1144 | +9.5 | strong |
| Put | 82000 | 3531500 | 3460507 | 17.2 | 83722 | 4.8 | 81983 | +1048 | +12.3 | strong |
| Put | 82100 | 1088060 | 1085428 | 19.0 | 83569 | 5.9 | 82081 | +950 | +13.1 | strong |
| Put | 82200 | 1438760 | 1435119 | 19.9 | 83522 | 7.8 | 82180 | +850 | +12.0 | strong |
| Put | 82300 | 2687180 | 2684559 | 16.0 | 83448 | 10.8 | 82284 | +747 | +5.2 | strong |
| Put | 82400 | 1705740 | 1701056 | 26.7 | 83547 | 16.1 | 82373 | +657 | +10.6 | strong |
| Put | 82500 | 4706880 | 4678899 | 31.1 | 83522 | 23.9 | 82469 | +562 | +7.2 | strong |
| Put | 82600 | 2888260 | 2884028 | 39.7 | 83441 | 34.9 | 82560 | +470 | +4.8 | strong |
| Put | 82700 | 3814520 | 3810838 | 42.7 | 83391 | 51.0 | 82657 | +373 | -8.3 | medium |
| Put | 82800 | 3555220 | 3550617 | 60.8 | 83417 | 75.6 | 82739 | +291 | -14.8 | medium |
| Put | 82900 | 3134340 | 3132425 | 62.7 | 83514 | 108.4 | 82837 | +193 | -45.7 | medium |
| Put | 83000 | 6056800 | 6030654 | 80.4 | 83590 | 151.6 | 82920 | +111 | -71.1 | weak |
| Put | 83100 | 2966760 | 2964786 | 124.7 | 83485 | 203.4 | 82975 | +55 | -78.7 | weak |
| Put | 83200 | 2150360 | 2147299 | 128.8 | 83595 | 269.1 | 83071 | -41 | -140.2 | weak |
| Put | 83300 | 1243660 | 1242965 | 167.5 | 83523 | 346.4 | 83133 | -102 | -178.9 | weak |
| Put | 83400 | 1161860 | 1161144 | 220.2 | 83514 | 428.1 | 83180 | -149 | -207.9 | weak |
| Put | 83500 | 1335540 | 1331381 | 213.5 | 83676 | 516.9 | 83287 | -256 | -303.4 | weak |
| Put | 83600 | 631640 | 631350 | 235.8 | 83652 | 608.5 | 83364 | -334 | -372.7 | weak |
| Put | 83700 | 450260 | 449948 | 236.8 | 83708 | 708.5 | 83463 | -433 | -471.8 | weak |
| Put | 83800 | 417400 | 416962 | 266.2 | 83753 | 801.3 | 83534 | -503 | -535.1 | weak |
| Put | 83900 | 323540 | 322674 | 319.2 | 83759 | 900.0 | 83581 | -550 | -580.8 | weak |
| Put | 84000 | 599280 | 593123 | 299.5 | 83968 | 999.9 | 83701 | -670 | -700.4 | weak |
| Put | 84100 | 210500 | 209640 | 248.4 | 84123 | 1100.2 | 83852 | -821 | -851.7 | weak |
| Put | 84200 | 109280 | 109006 | 318.1 | 84120 | 1195.0 | 83882 | -851 | -876.8 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 83500; weakest call writers at -, weakest put writers at 84500. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82000 | 2020 | 1499 | 3175.8 | 84031 | 2310.6 | 85176 | +2145 | +865.2 | strong |
| Call | 82200 | 160 | 120 | 2106.2 | 82925 | 2016.4 | 84306 | +1276 | +89.8 | strong |
| Call | 82300 | 100 | 100 | 2104.6 | 82925 | 2300.0 | 84405 | +1374 | -195.4 | strong |
| Call | 82400 | 120 | 120 | 1994.6 | 82762 | 2765.2 | 84395 | +1364 | -770.6 | strong |
| Call | 82500 | 780 | 760 | 2483.3 | 83605 | 2015.8 | 84983 | +1953 | +467.5 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +1348 | -10.9 | strong |
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2148.9 | 84546 | +1515 | -303.4 | strong |
| Call | 82800 | 1640 | 1569 | 2276.1 | 83508 | 1825.3 | 85076 | +2046 | +450.8 | strong |
| Call | 82900 | 380 | 349 | 1777.1 | 82912 | 1780.3 | 84677 | +1647 | -3.2 | strong |
| Call | 83000 | 6620 | 6552 | 2034.7 | 83535 | 1675.5 | 85035 | +2004 | +359.2 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +1696 | -663.0 | strong |
| Call | 83200 | 540 | 461 | 1634.3 | 82910 | 1593.7 | 84834 | +1804 | +40.7 | strong |
| Call | 83300 | 480 | 480 | 1753.3 | 83325 | 1500.0 | 85053 | +2023 | +253.3 | strong |
| Call | 83400 | 1260 | 1253 | 1692.8 | 83465 | 1511.8 | 85093 | +2062 | +180.9 | strong |
| Call | 83500 | 17460 | 17399 | 1960.2 | 83845 | 1390.0 | 85460 | +2430 | +570.2 | strong |
| Call | 83600 | 940 | 940 | 1704.9 | 83603 | 1399.3 | 85305 | +2275 | +305.6 | strong |
| Call | 83700 | 1500 | 1500 | 1552.6 | 83472 | 1321.3 | 85253 | +2222 | +231.3 | strong |
| Call | 83800 | 800 | 800 | 1460.3 | 83415 | 1282.0 | 85260 | +2230 | +178.4 | strong |
| Call | 83900 | 1300 | 1284 | 1422.7 | 83432 | 1255.4 | 85323 | +2292 | +167.3 | strong |
| Call | 84000 | 42560 | 42560 | 1529.5 | 83743 | 1150.0 | 85529 | +2499 | +379.5 | strong |
| Call | 84100 | 720 | 720 | 1515.3 | 83759 | 1287.8 | 85615 | +2585 | +227.6 | strong |
| Call | 84200 | 2160 | 2156 | 1626.4 | 84170 | 1097.2 | 85826 | +2796 | +529.2 | strong |
| Put | 81800 | 160 | 160 | 643.4 | 83666 | 704.9 | 81157 | +1874 | -61.5 | strong |
| Put | 81900 | 740 | 740 | 553.0 | 84082 | 641.0 | 81347 | +1683 | -88.1 | strong |
| Put | 82000 | 7940 | 7624 | 629.0 | 83722 | 703.6 | 81371 | +1659 | -74.7 | strong |
| Put | 82100 | 500 | 500 | 708.8 | 83759 | 686.5 | 81391 | +1639 | +22.4 | strong |
| Put | 82200 | 640 | 640 | 763.8 | 83598 | 517.4 | 81436 | +1594 | +246.4 | strong |
| Put | 82300 | 820 | 820 | 887.8 | 83615 | 707.5 | 81412 | +1618 | +180.3 | strong |
| Put | 82400 | 1240 | 1240 | 909.8 | 83650 | 761.1 | 81490 | +1540 | +148.7 | strong |
| Put | 82500 | 3180 | 3144 | 819.0 | 83697 | 850.0 | 81681 | +1349 | -30.9 | strong |
| Put | 82600 | 1200 | 1200 | 875.0 | 83791 | 848.6 | 81725 | +1305 | +26.4 | strong |
| Put | 82700 | 1060 | 1060 | 875.7 | 83636 | 831.4 | 81824 | +1206 | +44.3 | strong |
| Put | 82800 | 560 | 560 | 840.9 | 84030 | 664.1 | 81959 | +1071 | +176.8 | strong |
| Put | 82900 | 620 | 620 | 867.4 | 83771 | 886.5 | 82033 | +998 | -19.1 | strong |
| Put | 83000 | 14160 | 13910 | 959.6 | 83806 | 1046.6 | 82040 | +990 | -87.0 | strong |
| Put | 83100 | 760 | 760 | 984.0 | 83483 | 1059.0 | 82116 | +914 | -75.0 | strong |
| Put | 83200 | 780 | 780 | 1057.0 | 83617 | 1041.8 | 82143 | +887 | +15.2 | strong |
| Put | 83300 | 660 | 660 | 1118.9 | 83674 | 952.3 | 82181 | +849 | +166.6 | strong |
| Put | 83400 | 1020 | 1020 | 1229.2 | 83445 | 1189.5 | 82171 | +860 | +39.8 | strong |
| Put | 83500 | 19460 | 19240 | 1061.5 | 83931 | 1264.4 | 82438 | +592 | -202.9 | strong |
| Put | 83600 | 1640 | 1640 | 1211.5 | 83584 | 1276.8 | 82389 | +642 | -65.3 | strong |
| Put | 83700 | 740 | 740 | 1325.6 | 83506 | 1296.1 | 82374 | +656 | +29.5 | strong |
| Put | 83800 | 820 | 820 | 1280.1 | 83771 | 1407.9 | 82520 | +510 | -127.8 | strong |
| Put | 83900 | 660 | 654 | 1346.1 | 83581 | 1311.8 | 82554 | +476 | +34.2 | strong |
| Put | 84000 | 40920 | 40920 | 1284.3 | 83896 | 1527.7 | 82716 | +315 | -243.4 | medium |
| Put | 84100 | 1280 | 1280 | 1406.5 | 83876 | 1269.5 | 82694 | +337 | +137.1 | medium |
| Put | 84200 | 900 | 900 | 1335.2 | 84046 | 1313.8 | 82865 | +166 | +21.5 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 21 | 86% | +0.25% | -0.35 to +0.52% |  | too few (7/10) |
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 14 | 62% | -0.11% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put writing · walls same · mid walls | 7 | 43% | +0.07% | -0.64 to +0.97% | 100% of 2 | too few (7/10) |
| weekly | PCR up · put writing · walls same · near put wall | 6 | 100% | +0.21% | +0.03 to +0.47% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 5 | 40% | -0.22% | -0.70 to +0.23% | 50% of 2 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.15% | -1.15 to +0.66% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 4 | 0% | -0.83% | -1.30 to -0.43% | 100% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 67% | +0.10% | -0.13 to +0.24% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 3 | 67% | +0.53% | -0.35 to +1.05% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.34% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 50% of 2 | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | -0.19% | -0.58 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | -0.11% | -0.76 to +0.54% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | -0.12% | -0.47 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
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
| monthly | PCR up · call writing · walls down · near put wall | 1 | 0% | -0.38% | -0.38 to -0.38% |  | too few (1/10) |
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
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.72% | -0.72 to -0.72% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.72% | -0.72 to -0.72% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 91 | 61% | +0.04% | up |
| intraday | weekly | writers even · few weak writers | 77 | 69% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 35% | -0.22% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 9 | 25% | +0.08% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.32% | too few (9/10) |
| intraday | monthly | writers even · weak puts | 8 | 75% | +0.09% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts | 6 | 40% | -0.00% | too few (5/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 3 | 50% | +0.16% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 8 | 38% | -0.22% | too few (8/10) |
| day | weekly | writers even · few weak writers | 6 | 40% | -0.24% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts | 1 |  |  | too few (0/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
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
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 0% | -0.51% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.09% | too few (5/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 4 | 0% | -0.29% | too few (3/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.88% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 2 | 0% | -0.13% | too few (1/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 1 | 0% | -0.47% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -1.29% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.72% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.72% | too few (1/10) |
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
