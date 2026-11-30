# Sensex option chain pattern log
Updated 2026-11-30 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 91 snapshots over 8 trading days
- 178 patterns logged; 79 different patterns so far

## Latest read (2026-11-30 11:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 3.2 | 84229 | 0.877 | 84100 | 80000 | 88000 | ±1.35% (83092-85366) | 18.16 |
| 2026-12-31 (monthly) | 31.2 | 84229 | 1.041 | 84400 | 84000 | 84500 | ±3.29% (81454-87004) | 13.98 |

- **Weekly, last 30 min**: `PCR up · put writing · walls same · mid walls`. Seen 4 times before; Sensex was up after it 25% of the time, average -0.26%. Too few outcomes (4/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 51 times before; Sensex was up after it 65% of the time, average +0.03%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 29 times before; Sensex was up after it 59% of the time, average +0.02%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.17%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR down · call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.35%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 59 times before; Sensex was up after it 59% of the time, average -0.05%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 41 times before; Sensex was up after it 62% of the time, average -0.04%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR down · put writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 5 times before; Sensex was up after it 60% of the time, average -0.07%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 4 times before; Sensex was up after it 50% of the time, average -0.35%. Too few outcomes (4/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 84200, strongest put writers at 84000; weakest call writers at 83500, weakest put writers at 85400. Covers 82% of near-money call OI and 88% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83000 | 59320 | 30433 | 1121.0 | 83703 | 1412.0 | 84121 | -108 | -291.1 | weak |
| Call | 83100 | 16760 | 14845 | 1002.2 | 83642 | 1321.0 | 84102 | -127 | -318.8 | weak |
| Call | 83200 | 31620 | 26313 | 873.5 | 83530 | 1235.2 | 84073 | -156 | -361.7 | weak |
| Call | 83300 | 65280 | 63323 | 772.5 | 83449 | 1171.0 | 84073 | -156 | -398.4 | weak |
| Call | 83400 | 80280 | 78325 | 761.2 | 83514 | 1094.0 | 84161 | -68 | -332.8 | weak |
| Call | 83500 | 176200 | 150885 | 786.6 | 83671 | 1023.5 | 84287 | +58 | -236.9 | weak |
| Call | 83600 | 119780 | 116422 | 729.1 | 83664 | 954.5 | 84329 | +100 | -225.4 | weak |
| Call | 83700 | 127440 | 120989 | 717.0 | 83727 | 887.2 | 84417 | +188 | -170.2 | medium |
| Call | 83800 | 132660 | 121315 | 705.3 | 83804 | 824.0 | 84505 | +276 | -118.7 | medium |
| Call | 83900 | 179740 | 159615 | 702.2 | 83944 | 761.5 | 84602 | +373 | -59.4 | medium |
| Call | 84000 | 725040 | 553120 | 675.7 | 83947 | 702.5 | 84676 | +447 | -26.8 | strong |
| Call | 84100 | 437560 | 389567 | 667.8 | 84074 | 649.5 | 84768 | +539 | +18.3 | strong |
| Call | 84200 | 613120 | 563367 | 624.5 | 84086 | 595.6 | 84825 | +595 | +28.9 | strong |
| Call | 84300 | 403000 | 277228 | 581.6 | 84024 | 544.9 | 84882 | +653 | +36.7 | strong |
| Call | 84400 | 238260 | 175666 | 486.7 | 83933 | 498.6 | 84887 | +658 | -11.9 | strong |
| Call | 84500 | 619440 | 433952 | 459.6 | 83957 | 453.5 | 84960 | +731 | +6.1 | strong |
| Call | 84600 | 228960 | 192368 | 432.9 | 83998 | 414.0 | 85033 | +804 | +18.9 | strong |
| Call | 84700 | 229900 | 204928 | 402.0 | 84053 | 374.9 | 85102 | +873 | +27.0 | strong |
| Call | 84800 | 201320 | 180225 | 367.0 | 84006 | 338.9 | 85167 | +938 | +28.1 | strong |
| Call | 84900 | 182600 | 165879 | 320.7 | 84000 | 305.5 | 85221 | +992 | +15.2 | strong |
| Call | 85000 | 663200 | 519011 | 301.7 | 83968 | 274.7 | 85302 | +1073 | +27.0 | strong |
| Call | 85100 | 171480 | 155858 | 265.1 | 83967 | 246.1 | 85365 | +1136 | +19.0 | strong |
| Call | 85200 | 165820 | 152034 | 253.5 | 84025 | 220.3 | 85453 | +1224 | +33.2 | strong |
| Call | 85300 | 143840 | 121295 | 234.8 | 84042 | 197.8 | 85535 | +1306 | +37.0 | strong |
| Call | 85400 | 123640 | 107687 | 202.8 | 84058 | 175.8 | 85603 | +1374 | +27.0 | strong |
| Put | 83000 | 498080 | 408987 | 216.5 | 84136 | 154.8 | 82783 | +1446 | +61.7 | strong |
| Put | 83100 | 144500 | 134806 | 230.8 | 84137 | 173.8 | 82869 | +1360 | +57.0 | strong |
| Put | 83200 | 162480 | 146275 | 302.5 | 84038 | 194.8 | 82897 | +1332 | +107.8 | strong |
| Put | 83300 | 170740 | 162880 | 405.3 | 83922 | 217.8 | 82895 | +1334 | +187.4 | strong |
| Put | 83400 | 164320 | 153051 | 388.6 | 83996 | 244.0 | 83011 | +1218 | +144.6 | strong |
| Put | 83500 | 437200 | 373455 | 395.8 | 84045 | 271.1 | 83104 | +1125 | +124.7 | strong |
| Put | 83600 | 207340 | 196972 | 517.5 | 83923 | 301.6 | 83082 | +1147 | +216.0 | strong |
| Put | 83700 | 188500 | 175401 | 495.8 | 84026 | 334.8 | 83204 | +1025 | +161.0 | strong |
| Put | 83800 | 271960 | 256728 | 464.2 | 84099 | 370.7 | 83336 | +893 | +93.5 | strong |
| Put | 83900 | 358680 | 330923 | 498.2 | 84107 | 407.8 | 83402 | +827 | +90.4 | strong |
| Put | 84000 | 974020 | 853275 | 518.9 | 84143 | 450.0 | 83481 | +748 | +68.9 | strong |
| Put | 84100 | 697760 | 673544 | 554.1 | 84139 | 493.8 | 83546 | +683 | +60.4 | strong |
| Put | 84200 | 525100 | 510749 | 592.2 | 84160 | 541.5 | 83608 | +621 | +50.7 | strong |
| Put | 84300 | 249020 | 214421 | 632.2 | 84176 | 592.0 | 83668 | +561 | +40.2 | strong |
| Put | 84400 | 125380 | 90283 | 701.6 | 84164 | 643.6 | 83698 | +531 | +58.0 | strong |
| Put | 84500 | 274860 | 208039 | 743.9 | 84161 | 701.5 | 83756 | +473 | +42.4 | strong |
| Put | 84600 | 43180 | 36785 | 824.3 | 84156 | 758.0 | 83776 | +453 | +66.3 | strong |
| Put | 84700 | 30140 | 24981 | 886.8 | 84151 | 822.8 | 83813 | +416 | +64.0 | strong |
| Put | 84800 | 25420 | 20500 | 981.7 | 84148 | 887.0 | 83818 | +411 | +94.7 | strong |
| Put | 84900 | 14380 | 10862 | 1054.1 | 84131 | 960.0 | 83846 | +383 | +94.1 | strong |
| Put | 85000 | 45540 | 27720 | 1104.6 | 84140 | 1020.0 | 83895 | +334 | +84.6 | medium |
| Put | 85100 | 7680 | 3700 | 1145.5 | 84164 | 1105.9 | 83954 | +275 | +39.6 | medium |
| Put | 85200 | 5360 | 2546 | 1262.7 | 84145 | 1175.8 | 83937 | +292 | +86.8 | medium |
| Put | 85300 | 9540 | 219 | 1561.0 | 83966 | 1250.0 | 83739 | +490 | +311.1 | strong |
| Put | 85400 | 2100 | 538 | 1332.3 | 84203 | 1312.0 | 84068 | +161 | +20.4 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 82600, weakest put writers at 86500. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83000 | 4400 | 4300 | 2180.5 | 83617 | 2397.9 | 85181 | +951 | -217.4 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +497 | -663.0 | strong |
| Call | 83200 | 460 | 374 | 1599.7 | 82751 | 2616.2 | 84800 | +571 | -1016.5 | strong |
| Call | 83300 | 460 | 460 | 1782.3 | 83333 | 2201.5 | 85082 | +853 | -419.2 | strong |
| Call | 83400 | 600 | 592 | 1621.0 | 83275 | 1662.0 | 85021 | +792 | -41.0 | strong |
| Call | 83500 | 8580 | 8515 | 2062.2 | 83834 | 2075.2 | 85562 | +1333 | -13.0 | strong |
| Call | 83600 | 700 | 700 | 1790.5 | 83671 | 1968.2 | 85390 | +1161 | -177.7 | strong |
| Call | 83700 | 860 | 860 | 1622.7 | 83374 | 1940.0 | 85323 | +1094 | -317.3 | strong |
| Call | 83800 | 540 | 540 | 1540.0 | 83472 | 1883.5 | 85340 | +1111 | -343.5 | strong |
| Call | 83900 | 680 | 663 | 1490.7 | 83446 | 1373.4 | 85391 | +1162 | +117.3 | strong |
| Call | 84000 | 27660 | 27660 | 1668.5 | 83856 | 1766.3 | 85669 | +1440 | -97.8 | strong |
| Call | 84100 | 660 | 660 | 1589.5 | 83834 | 1706.4 | 85690 | +1460 | -116.9 | strong |
| Call | 84200 | 500 | 496 | 1488.9 | 83645 | 1616.7 | 85689 | +1460 | -127.8 | strong |
| Call | 84300 | 620 | 620 | 1579.3 | 83973 | 1590.0 | 85879 | +1650 | -10.7 | strong |
| Call | 84400 | 760 | 760 | 1442.8 | 83790 | 1533.7 | 85843 | +1614 | -90.9 | strong |
| Call | 84500 | 35840 | 35840 | 1369.0 | 83786 | 1441.7 | 85869 | +1640 | -72.7 | strong |
| Call | 84600 | 660 | 660 | 1376.1 | 83838 | 1437.3 | 85976 | +1747 | -61.2 | strong |
| Call | 84700 | 620 | 620 | 1276.9 | 83704 | 1379.6 | 85977 | +1748 | -102.7 | strong |
| Call | 84800 | 700 | 700 | 1293.3 | 83935 | 1335.7 | 86093 | +1864 | -42.3 | strong |
| Call | 84900 | 860 | 860 | 1210.3 | 83799 | 1281.5 | 86110 | +1881 | -71.3 | strong |
| Call | 85000 | 16020 | 16020 | 1255.5 | 83929 | 1210.2 | 86255 | +2026 | +45.3 | strong |
| Call | 85100 | 600 | 600 | 981.5 | 83518 | 1186.7 | 86081 | +1852 | -205.2 | strong |
| Call | 85200 | 500 | 500 | 980.2 | 83498 | 1125.4 | 86180 | +1951 | -145.2 | strong |
| Call | 85300 | 200 | 200 | 1003.2 | 83797 | 1076.8 | 86303 | +2074 | -73.5 | strong |
| Call | 85400 | 680 | 680 | 854.2 | 83301 | 1044.0 | 86254 | +2025 | -189.8 | strong |
| Put | 83000 | 10360 | 10005 | 1074.0 | 83772 | 755.0 | 81926 | +2303 | +318.9 | strong |
| Put | 83100 | 140 | 140 | 1134.3 | 83624 | 1164.0 | 81966 | +2263 | -29.6 | strong |
| Put | 83200 | 460 | 460 | 1379.9 | 83227 | 984.0 | 81820 | +2409 | +395.9 | strong |
| Put | 83300 | 340 | 340 | 1447.4 | 83169 | 1236.8 | 81853 | +2376 | +210.6 | strong |
| Put | 83400 | 740 | 740 | 1367.2 | 83446 | 910.2 | 82033 | +2196 | +457.0 | strong |
| Put | 83500 | 9080 | 8829 | 1191.6 | 83874 | 915.1 | 82308 | +1921 | +276.5 | strong |
| Put | 83600 | 1100 | 1100 | 1468.9 | 83406 | 987.8 | 82131 | +2098 | +481.1 | strong |
| Put | 83700 | 660 | 660 | 1520.5 | 83381 | 1027.4 | 82179 | +2050 | +493.1 | strong |
| Put | 83800 | 880 | 880 | 1465.3 | 83587 | 1082.0 | 82335 | +1894 | +383.3 | strong |
| Put | 83900 | 440 | 431 | 1462.9 | 83661 | 1076.5 | 82437 | +1792 | +386.4 | strong |
| Put | 84000 | 24400 | 24400 | 1303.5 | 83987 | 1094.0 | 82696 | +1533 | +209.5 | strong |
| Put | 84100 | 1340 | 1340 | 1462.4 | 83870 | 1130.0 | 82638 | +1591 | +332.4 | strong |
| Put | 84200 | 1820 | 1820 | 1335.2 | 84046 | 1158.1 | 82865 | +1364 | +177.2 | strong |
| Put | 84300 | 1040 | 1040 | 1572.5 | 83837 | 1264.0 | 82728 | +1501 | +308.5 | strong |
| Put | 84400 | 1540 | 1540 | 1688.3 | 83720 | 1255.8 | 82712 | +1517 | +432.5 | strong |
| Put | 84500 | 34280 | 34280 | 1634.7 | 83795 | 1302.0 | 82865 | +1364 | +332.7 | strong |
| Put | 84600 | 940 | 940 | 1691.8 | 83913 | 1458.4 | 82908 | +1321 | +233.4 | strong |
| Put | 84700 | 800 | 800 | 1639.2 | 84085 | 1379.0 | 83061 | +1168 | +260.2 | strong |
| Put | 84800 | 900 | 900 | 1628.9 | 84205 | 1530.0 | 83171 | +1058 | +98.9 | strong |
| Put | 84900 | 860 | 860 | 2233.8 | 83202 | 1494.2 | 82666 | +1563 | +739.6 | strong |
| Put | 85000 | 13840 | 13840 | 1752.1 | 84043 | 1520.0 | 83248 | +981 | +232.1 | strong |
| Put | 85100 | 500 | 500 | 1944.0 | 83826 | 1722.8 | 83156 | +1073 | +221.2 | strong |
| Put | 85200 | 880 | 880 | 2045.5 | 83782 | 1776.2 | 83154 | +1075 | +269.4 | strong |
| Put | 85300 | 1180 | 1180 | 2062.3 | 83810 | 1813.7 | 83238 | +991 | +248.6 | strong |
| Put | 85400 | 760 | 760 | 1862.7 | 84099 | 1822.5 | 83537 | +692 | +40.3 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 15 | 50% | -0.20% | -1.29 to +0.23% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 13 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 12 | 64% | -0.16% | -0.94 to +0.16% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put writing · walls same · mid walls | 5 | 25% | -0.26% | -0.64 to +0.03% | 100% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 4 | 25% | -0.28% | -0.44 to +0.03% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.32% | -0.80 to +0.11% | 100% of 1 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 50% | -0.24% | -1.15 to +0.66% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 3 | 100% | +0.65% | +0.11 to +0.97% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 3 | 33% | -0.61% | -0.94 to +0.01% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | -0.23% | -1.14 to +0.23% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 0% | -0.35% | -0.35 to -0.35% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.50% | +0.11 to +0.90% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls same · near put wall | 2 | 100% | +0.13% | +0.03 to +0.22% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 2 | 0% | -0.33% | -0.40 to -0.26% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 0% | -0.70% | -0.70 to -0.70% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 0% | -0.95% | -0.95 to -0.95% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 1 | 100% | +0.25% | +0.25 to +0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +1.07% | +1.07 to +1.07% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 60 | 59% | -0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers | 52 | 65% | +0.03% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers | 16 | 20% | -0.37% | down |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 6 | 17% | +0.06% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | writers even · weak puts | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls | 1 | 0% | -0.50% | too few (1/10) |
| day | monthly | writers even · few weak writers | 6 | 60% | -0.07% | too few (5/10) |
| day | weekly | writers even · few weak writers | 5 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +1.07% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 42 | 62% | -0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 30 | 59% | +0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 22 | 86% | +0.08% | too few (7/10) |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 18 | 53% | -0.08% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 10 | 22% | -0.22% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 4 | 0% | -0.21% | too few (4/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 50% | -0.35% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +1.07% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +1.07% | too few (1/10) |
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
