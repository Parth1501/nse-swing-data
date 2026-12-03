# Sensex option chain pattern log
Updated 2026-12-03 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 133 snapshots over 11 trading days
- 262 patterns logged; 105 different patterns so far

## Latest read (2026-12-03 11:46:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 0.2 | 83351 | 0.762 | 83500 | 83000 | 84000 | ±0.43% (82990-83712) | 26.42 |
| 2026-12-31 (monthly) | 28.2 | 83351 | 1.096 | 84500 | 83000 | 84500 | ±3.36% (80549-86152) | 14.88 |

- **Weekly, last 30 min**: `PCR up · put writing · walls same · mid walls`. Seen 6 times before; Sensex was up after it 50% of the time, average +0.14%. Too few outcomes (6/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 26 times before; Sensex was up after it 40% of the time, average -0.15%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 4 times before; Sensex was up after it 25% of the time, average -0.16%. Too few outcomes (4/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -1.17%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR up · call writing · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 3 times before; Sensex was up after it 100% of the time, average +0.29%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Sensex was up after it 100% of the time, average +0.04%. Too few outcomes (1/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · call writing · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 84000, strongest put writers at 83000; weakest call writers at 83200, weakest put writers at 83400. Covers 100% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 4220 | 3700 | 1399.3 | 83551 | 1159.1 | 83599 | +248 | +240.2 | medium |
| Call | 82300 | 4600 | 4235 | 1301.3 | 83544 | 1053.2 | 83601 | +250 | +248.1 | medium |
| Call | 82400 | 9380 | 9304 | 1103.6 | 83425 | 953.7 | 83504 | +153 | +149.9 | weak |
| Call | 82500 | 39340 | 36322 | 1021.9 | 83465 | 845.2 | 83522 | +171 | +176.7 | weak |
| Call | 82600 | 13640 | 13474 | 913.6 | 83430 | 754.0 | 83514 | +163 | +159.6 | weak |
| Call | 82700 | 18260 | 17968 | 774.1 | 83387 | 660.6 | 83474 | +123 | +113.5 | weak |
| Call | 82800 | 54040 | 53741 | 642.3 | 83369 | 572.0 | 83442 | +91 | +70.3 | weak |
| Call | 82900 | 61300 | 60556 | 618.2 | 83399 | 485.9 | 83518 | +167 | +132.3 | weak |
| Call | 83000 | 438620 | 435583 | 503.4 | 83393 | 402.5 | 83503 | +153 | +100.9 | weak |
| Call | 83100 | 214780 | 214496 | 426.1 | 83379 | 329.0 | 83526 | +175 | +97.1 | weak |
| Call | 83200 | 785140 | 784567 | 325.0 | 83366 | 260.1 | 83525 | +174 | +64.9 | weak |
| Call | 83300 | 1424720 | 1424593 | 265.2 | 83364 | 198.3 | 83565 | +214 | +66.8 | medium |
| Call | 83400 | 3055520 | 3055376 | 217.7 | 83374 | 149.2 | 83618 | +267 | +68.5 | medium |
| Call | 83500 | 4871140 | 4865367 | 226.8 | 83412 | 113.0 | 83727 | +376 | +113.8 | strong |
| Call | 83600 | 3909060 | 3908489 | 186.2 | 83435 | 84.2 | 83786 | +435 | +102.0 | strong |
| Call | 83700 | 3536320 | 3535258 | 187.8 | 83496 | 61.5 | 83888 | +537 | +126.2 | strong |
| Call | 83800 | 3855580 | 3854330 | 172.4 | 83533 | 46.4 | 83972 | +622 | +126.0 | strong |
| Call | 83900 | 4192700 | 4190958 | 133.8 | 83542 | 35.4 | 84034 | +683 | +98.4 | strong |
| Call | 84000 | 10120600 | 10094953 | 121.9 | 83543 | 27.9 | 84122 | +771 | +94.0 | strong |
| Call | 84100 | 4068620 | 4063097 | 143.4 | 83715 | 21.6 | 84243 | +893 | +121.8 | strong |
| Call | 84200 | 4320560 | 4317708 | 117.1 | 83702 | 17.2 | 84317 | +966 | +99.9 | strong |
| Call | 84300 | 2979000 | 2969821 | 102.7 | 83705 | 13.4 | 84403 | +1052 | +89.3 | strong |
| Call | 84400 | 2876660 | 2870526 | 106.8 | 83699 | 10.8 | 84507 | +1156 | +96.0 | strong |
| Call | 84500 | 6454280 | 6436171 | 78.7 | 83692 | 9.1 | 84579 | +1228 | +69.6 | strong |
| Call | 84600 | 2886560 | 2882131 | 79.1 | 83688 | 7.7 | 84679 | +1328 | +71.4 | strong |
| Put | 82200 | 1215100 | 1211459 | 22.2 | 83605 | 4.9 | 82178 | +1173 | +17.3 | strong |
| Put | 82300 | 2059760 | 2057139 | 18.0 | 83557 | 6.2 | 82282 | +1069 | +11.8 | strong |
| Put | 82400 | 1758820 | 1753923 | 26.9 | 83552 | 8.8 | 82373 | +978 | +18.1 | strong |
| Put | 82500 | 3631300 | 3603319 | 34.1 | 83653 | 12.3 | 82466 | +885 | +21.8 | strong |
| Put | 82600 | 2092480 | 2088248 | 43.5 | 83572 | 17.5 | 82557 | +794 | +26.0 | strong |
| Put | 82700 | 2718140 | 2714458 | 41.1 | 83523 | 23.9 | 82659 | +692 | +17.1 | strong |
| Put | 82800 | 2560800 | 2556197 | 61.6 | 83535 | 34.0 | 82738 | +612 | +27.6 | strong |
| Put | 82900 | 2827280 | 2825365 | 60.4 | 83557 | 48.0 | 82840 | +511 | +12.4 | strong |
| Put | 83000 | 7464700 | 7432476 | 80.4 | 83590 | 66.7 | 82920 | +431 | +13.7 | strong |
| Put | 83100 | 2836860 | 2834886 | 122.7 | 83503 | 90.6 | 82977 | +374 | +32.1 | medium |
| Put | 83200 | 3061640 | 3057282 | 128.8 | 83595 | 122.2 | 83071 | +280 | +6.7 | medium |
| Put | 83300 | 3549920 | 3547937 | 167.5 | 83523 | 163.2 | 83133 | +218 | +4.3 | medium |
| Put | 83400 | 3490920 | 3488769 | 220.2 | 83514 | 211.6 | 83180 | +171 | +8.6 | weak |
| Put | 83500 | 3493220 | 3482343 | 213.5 | 83676 | 273.9 | 83287 | +64 | -60.4 | weak |
| Put | 83600 | 1233460 | 1232894 | 235.8 | 83652 | 345.6 | 83364 | -13 | -109.9 | weak |
| Put | 83700 | 750280 | 749761 | 236.8 | 83708 | 425.2 | 83463 | -112 | -188.4 | weak |
| Put | 83800 | 583700 | 583088 | 266.2 | 83753 | 511.0 | 83534 | -183 | -244.8 | weak |
| Put | 83900 | 452760 | 451549 | 319.2 | 83759 | 598.1 | 83581 | -230 | -278.9 | weak |
| Put | 84000 | 780760 | 772739 | 299.5 | 83968 | 691.5 | 83701 | -350 | -392.0 | weak |
| Put | 84100 | 242680 | 241689 | 248.4 | 84123 | 783.5 | 83852 | -501 | -535.1 | weak |
| Put | 84200 | 139540 | 139191 | 318.1 | 84120 | 881.8 | 83882 | -531 | -563.7 | weak |
| Put | 84300 | 164000 | 160217 | 425.7 | 84275 | 980.0 | 83874 | -524 | -554.3 | weak |
| Put | 84400 | 158120 | 154837 | 460.8 | 84391 | 1073.2 | 83939 | -588 | -612.5 | weak |
| Put | 84500 | 241140 | 235193 | 549.7 | 84335 | 1177.6 | 83950 | -600 | -627.9 | weak |
| Put | 84600 | 260740 | 260223 | 750.2 | 84087 | 1262.7 | 83850 | -499 | -512.4 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 160 | 120 | 2106.2 | 82925 | 2016.4 | 84306 | +955 | +89.8 | strong |
| Call | 82300 | 100 | 100 | 2104.6 | 82925 | 2300.0 | 84405 | +1054 | -195.4 | strong |
| Call | 82400 | 120 | 120 | 1994.6 | 82762 | 2765.2 | 84395 | +1044 | -770.6 | strong |
| Call | 82500 | 780 | 760 | 2483.3 | 83605 | 2159.3 | 84983 | +1633 | +324.0 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +1028 | -10.9 | strong |
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2148.9 | 84546 | +1195 | -303.4 | strong |
| Call | 82800 | 1620 | 1547 | 2294.0 | 83527 | 2089.7 | 85094 | +1743 | +204.4 | strong |
| Call | 82900 | 380 | 349 | 1777.1 | 82912 | 1943.4 | 84677 | +1326 | -166.3 | strong |
| Call | 83000 | 5880 | 5812 | 2077.5 | 83595 | 1858.7 | 85078 | +1727 | +218.8 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +1375 | -663.0 | strong |
| Call | 83200 | 520 | 441 | 1636.2 | 82899 | 1756.9 | 84836 | +1485 | -120.7 | strong |
| Call | 83300 | 460 | 460 | 1764.3 | 83338 | 1650.0 | 85064 | +1713 | +114.3 | strong |
| Call | 83400 | 1200 | 1193 | 1702.5 | 83483 | 1696.2 | 85102 | +1752 | +6.3 | strong |
| Call | 83500 | 16360 | 16299 | 1996.7 | 83896 | 1540.0 | 85497 | +2146 | +456.7 | strong |
| Call | 83600 | 920 | 920 | 1711.1 | 83613 | 1508.6 | 85311 | +1960 | +202.5 | strong |
| Call | 83700 | 1440 | 1440 | 1561.5 | 83487 | 1425.0 | 85261 | +1911 | +136.5 | strong |
| Call | 83800 | 780 | 780 | 1466.5 | 83429 | 1440.0 | 85266 | +1916 | +26.5 | strong |
| Call | 83900 | 1200 | 1184 | 1436.8 | 83457 | 1311.0 | 85337 | +1986 | +125.8 | strong |
| Call | 84000 | 40600 | 40600 | 1557.8 | 83794 | 1275.0 | 85558 | +2207 | +282.8 | strong |
| Call | 84100 | 720 | 720 | 1515.3 | 83759 | 1287.8 | 85615 | +2265 | +227.6 | strong |
| Call | 84200 | 2060 | 2056 | 1652.1 | 84220 | 1176.5 | 85852 | +2501 | +475.6 | strong |
| Call | 84300 | 340 | 340 | 1520.2 | 83927 | 1147.5 | 85820 | +2469 | +372.7 | strong |
| Call | 84400 | 680 | 680 | 1387.9 | 83769 | 1125.0 | 85788 | +2437 | +262.9 | strong |
| Call | 84500 | 53540 | 53540 | 1354.7 | 83843 | 1050.0 | 85855 | +2504 | +304.7 | strong |
| Call | 84600 | 5220 | 5220 | 1571.0 | 84486 | 1053.7 | 86171 | +2820 | +517.3 | strong |
| Put | 82200 | 640 | 640 | 763.8 | 83598 | 517.4 | 81436 | +1915 | +246.4 | strong |
| Put | 82300 | 820 | 820 | 887.8 | 83615 | 707.5 | 81412 | +1939 | +180.3 | strong |
| Put | 82400 | 1320 | 1320 | 909.8 | 83650 | 761.1 | 81490 | +1861 | +148.7 | strong |
| Put | 82500 | 2940 | 2904 | 818.3 | 83747 | 731.0 | 81682 | +1669 | +87.3 | strong |
| Put | 82600 | 1200 | 1200 | 875.0 | 83791 | 690.8 | 81725 | +1626 | +184.2 | strong |
| Put | 82700 | 1060 | 1060 | 875.7 | 83636 | 831.4 | 81824 | +1526 | +44.3 | strong |
| Put | 82800 | 560 | 560 | 840.9 | 84030 | 664.1 | 81959 | +1392 | +176.8 | strong |
| Put | 82900 | 600 | 600 | 866.8 | 83792 | 895.2 | 82033 | +1318 | -28.5 | strong |
| Put | 83000 | 13560 | 13310 | 956.9 | 83838 | 905.2 | 82043 | +1308 | +51.6 | strong |
| Put | 83100 | 260 | 260 | 866.4 | 84222 | 797.5 | 82234 | +1117 | +68.8 | strong |
| Put | 83200 | 780 | 780 | 1057.0 | 83617 | 1035.0 | 82143 | +1208 | +22.0 | strong |
| Put | 83300 | 660 | 660 | 1118.9 | 83674 | 952.3 | 82181 | +1170 | +166.6 | strong |
| Put | 83400 | 1060 | 1060 | 1229.2 | 83445 | 1105.3 | 82171 | +1180 | +123.9 | strong |
| Put | 83500 | 18340 | 18120 | 1052.2 | 83982 | 1106.0 | 82448 | +903 | -53.9 | strong |
| Put | 83600 | 1620 | 1620 | 1210.7 | 83591 | 1085.0 | 82389 | +961 | +125.7 | strong |
| Put | 83700 | 760 | 760 | 1325.6 | 83506 | 1170.1 | 82374 | +976 | +155.5 | strong |
| Put | 83800 | 820 | 820 | 1276.9 | 83790 | 1171.7 | 82523 | +828 | +105.3 | strong |
| Put | 83900 | 640 | 634 | 1347.2 | 83595 | 1279.5 | 82553 | +798 | +67.7 | strong |
| Put | 84000 | 39000 | 39000 | 1275.2 | 83934 | 1330.0 | 82725 | +626 | -54.8 | strong |
| Put | 84100 | 1280 | 1280 | 1406.5 | 83876 | 1269.5 | 82694 | +657 | +137.1 | strong |
| Put | 84200 | 900 | 900 | 1335.2 | 84046 | 1313.8 | 82865 | +486 | +21.5 | strong |
| Put | 84300 | 900 | 900 | 1547.5 | 83865 | 1529.3 | 82753 | +598 | +18.2 | strong |
| Put | 84400 | 1140 | 1140 | 1583.7 | 83850 | 1613.3 | 82816 | +534 | -29.6 | strong |
| Put | 84500 | 49800 | 49800 | 1492.0 | 83945 | 1594.4 | 83008 | +343 | -102.4 | medium |
| Put | 84600 | 5820 | 5820 | 1290.0 | 84382 | 1484.9 | 83310 | +41 | -194.9 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 20 | 100% | +0.30% | +0.04 to +0.52% |  | too few (7/10) |
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put writing · walls same · mid walls | 7 | 50% | +0.14% | -0.64 to +0.97% | 100% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls same · near put wall | 6 | 100% | +0.21% | +0.03 to +0.47% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 5 | 40% | -0.14% | -0.70 to +0.23% | 50% of 2 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.15% | -1.15 to +0.66% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 4 | 0% | -0.70% | -1.30 to -0.38% | 100% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.22% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 3 | 100% | +0.66% | +0.04 to +1.05% | 0% of 2 | too few (3/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 2 | 100% | +0.22% | +0.20 to +0.24% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.00% | -0.20 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.08% | -0.38 to +0.54% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.08% | -0.09 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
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
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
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
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.33% | -0.33 to -0.33% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.33% | -0.33 to -0.33% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 91 | 61% | +0.06% | up |
| intraday | weekly | writers even · few weak writers | 77 | 69% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 40% | -0.15% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | monthly | writers even · weak puts | 8 | 75% | +0.14% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 7 | 29% | +0.11% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts | 4 | 100% | +0.29% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 3 | 50% | +0.16% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 8 | 38% | -0.17% | too few (8/10) |
| day | weekly | writers even · few weak writers | 6 | 40% | -0.16% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +2.02% | too few (1/10) |
| day | monthly | call writers stronger · weak puts | 1 |  |  | too few (0/10) |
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
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 25% | -0.16% | too few (4/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.09% | too few (5/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.49% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 2 | 100% | +0.04% | too few (1/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 1 | 0% | -0.09% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.91% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.33% | too few (1/10) |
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
