# Sensex option chain pattern log
Updated 2026-12-03 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 129 snapshots over 11 trading days
- 254 patterns logged; 104 different patterns so far

## Latest read (2026-12-03 09:47:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 0.2 | 83666 | 0.718 | 83800 | 83000 | 84000 | ±0.56% (83196-84137) | 27.42 |
| 2026-12-31 (monthly) | 28.2 | 83666 | 1.025 | 84500 | 83500 | 84500 | ±3.3% (80902-86430) | 14.69 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls down · mid walls`. Seen 3 times before; Sensex was up after it 0% of the time, average -0.86%. Too few outcomes (2/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 22 times before; Sensex was up after it 43% of the time, average -0.15%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · mid walls`. Seen 2 times before; Sensex was up after it 100% of the time, average +1.82%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls down · near put wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.54%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 89 times before; Sensex was up after it 63% of the time, average +0.07%. History points to a bull call debit spread, ATM to about the call wall 84500.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 2 times before; Sensex was up after it 0% of the time, average -0.54%. Too few outcomes (1/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · unwinding · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 50% of the time, average -0.12%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Sensex was up after it 100% of the time, average +0.04%. Too few outcomes (1/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 84000, strongest put writers at 83000; weakest call writers at 83400, weakest put writers at 84000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82500 | 25100 | 20751 | 1179.4 | 83561 | 1271.2 | 83679 | +13 | -91.8 | weak |
| Call | 82600 | 6700 | 6511 | 987.2 | 83459 | 1147.0 | 83587 | -79 | -159.8 | weak |
| Call | 82700 | 7140 | 6754 | 850.8 | 83375 | 1050.0 | 83551 | -115 | -199.2 | weak |
| Call | 82800 | 11640 | 11276 | 798.8 | 83424 | 963.8 | 83599 | -67 | -165.0 | weak |
| Call | 82900 | 20740 | 19996 | 745.0 | 83409 | 865.5 | 83645 | -21 | -120.6 | weak |
| Call | 83000 | 130540 | 126441 | 661.6 | 83444 | 764.8 | 83662 | -4 | -103.2 | weak |
| Call | 83100 | 51980 | 51665 | 568.2 | 83385 | 678.5 | 83668 | +2 | -110.3 | weak |
| Call | 83200 | 124520 | 123929 | 486.7 | 83367 | 592.0 | 83687 | +21 | -105.2 | weak |
| Call | 83300 | 180920 | 180783 | 432.4 | 83359 | 512.0 | 83732 | +66 | -79.6 | weak |
| Call | 83400 | 349420 | 349249 | 399.2 | 83398 | 432.9 | 83799 | +133 | -33.7 | weak |
| Call | 83500 | 1107980 | 1102179 | 386.1 | 83463 | 365.1 | 83886 | +220 | +21.0 | medium |
| Call | 83600 | 717620 | 717049 | 364.1 | 83539 | 302.9 | 83964 | +298 | +61.2 | medium |
| Call | 83700 | 1531100 | 1530038 | 284.5 | 83617 | 245.4 | 83985 | +318 | +39.1 | medium |
| Call | 83800 | 2313160 | 2311910 | 229.6 | 83623 | 197.6 | 84030 | +363 | +32.0 | medium |
| Call | 83900 | 2559560 | 2557818 | 181.2 | 83639 | 158.8 | 84081 | +415 | +22.4 | strong |
| Call | 84000 | 6217120 | 6191473 | 163.3 | 83634 | 125.9 | 84163 | +497 | +37.4 | strong |
| Call | 84100 | 3661680 | 3656095 | 155.1 | 83749 | 98.4 | 84255 | +589 | +56.7 | strong |
| Call | 84200 | 4087600 | 4084493 | 129.0 | 83740 | 76.9 | 84329 | +663 | +52.1 | strong |
| Call | 84300 | 3159740 | 3149345 | 107.6 | 83718 | 59.3 | 84408 | +741 | +48.3 | strong |
| Call | 84400 | 2459420 | 2453130 | 123.3 | 83746 | 45.9 | 84523 | +857 | +77.4 | strong |
| Call | 84500 | 5829360 | 5809497 | 91.3 | 83744 | 35.8 | 84591 | +925 | +55.5 | strong |
| Call | 84600 | 2358560 | 2353546 | 103.5 | 83789 | 27.1 | 84704 | +1037 | +76.4 | strong |
| Call | 84700 | 2579780 | 2574051 | 87.1 | 83769 | 20.9 | 84787 | +1121 | +66.1 | strong |
| Call | 84800 | 2397660 | 2390640 | 102.0 | 83760 | 15.9 | 84902 | +1236 | +86.2 | strong |
| Call | 84900 | 1889740 | 1885788 | 79.0 | 83794 | 12.7 | 84979 | +1313 | +66.3 | strong |
| Put | 82500 | 2963420 | 2933307 | 39.8 | 83745 | 9.8 | 82460 | +1206 | +29.9 | strong |
| Put | 82600 | 1468140 | 1463714 | 53.3 | 83672 | 12.8 | 82547 | +1119 | +40.5 | strong |
| Put | 82700 | 1129260 | 1125578 | 58.3 | 83712 | 16.6 | 82642 | +1024 | +41.7 | strong |
| Put | 82800 | 1416300 | 1411639 | 75.5 | 83672 | 21.8 | 82725 | +942 | +53.7 | strong |
| Put | 82900 | 1607740 | 1605730 | 61.3 | 83712 | 28.4 | 82839 | +827 | +32.8 | strong |
| Put | 83000 | 4094260 | 4062036 | 82.1 | 83774 | 38.1 | 82918 | +748 | +43.9 | strong |
| Put | 83100 | 1581020 | 1579046 | 137.2 | 83611 | 49.8 | 82963 | +703 | +87.5 | strong |
| Put | 83200 | 1888740 | 1884382 | 130.8 | 83724 | 65.3 | 83069 | +597 | +65.5 | strong |
| Put | 83300 | 1815960 | 1813977 | 164.5 | 83668 | 85.0 | 83135 | +531 | +79.5 | strong |
| Put | 83400 | 1619800 | 1617629 | 225.6 | 83646 | 110.6 | 83174 | +492 | +115.0 | strong |
| Put | 83500 | 3460740 | 3447166 | 218.2 | 83724 | 141.7 | 83282 | +384 | +76.5 | strong |
| Put | 83600 | 1674560 | 1673633 | 236.0 | 83681 | 179.1 | 83364 | +302 | +57.0 | medium |
| Put | 83700 | 2039380 | 2037939 | 235.5 | 83712 | 225.0 | 83464 | +202 | +10.5 | medium |
| Put | 83800 | 1783620 | 1781720 | 264.5 | 83757 | 275.1 | 83535 | +131 | -10.6 | weak |
| Put | 83900 | 1478360 | 1474249 | 310.5 | 83772 | 334.1 | 83590 | +77 | -23.6 | weak |
| Put | 84000 | 1802320 | 1783504 | 293.4 | 83978 | 401.2 | 83707 | -40 | -107.9 | weak |
| Put | 84100 | 612900 | 610397 | 248.4 | 84123 | 475.5 | 83852 | -185 | -227.1 | weak |
| Put | 84200 | 375620 | 374680 | 318.1 | 84120 | 552.8 | 83882 | -216 | -234.6 | weak |
| Put | 84300 | 272140 | 265862 | 425.7 | 84275 | 635.5 | 83874 | -208 | -209.8 | weak |
| Put | 84400 | 225960 | 221244 | 457.6 | 84396 | 720.0 | 83942 | -276 | -262.4 | weak |
| Put | 84500 | 314060 | 306266 | 545.7 | 84341 | 817.8 | 83954 | -288 | -272.1 | weak |
| Put | 84600 | 283640 | 283077 | 750.2 | 84087 | 904.5 | 83850 | -184 | -154.3 | weak |
| Put | 84700 | 139940 | 139124 | 552.8 | 84591 | 995.2 | 84147 | -481 | -442.5 | weak |
| Put | 84800 | 112600 | 111735 | 627.3 | 84589 | 1057.7 | 84173 | -507 | -430.3 | weak |
| Put | 84900 | 89560 | 88504 | 677.1 | 84646 | 1194.0 | 84223 | -557 | -516.8 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 86000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82500 | 780 | 760 | 2483.3 | 83605 | 2214.7 | 84983 | +1317 | +268.7 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +712 | -10.9 | strong |
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2148.9 | 84546 | +879 | -303.4 | strong |
| Call | 82800 | 1560 | 1487 | 2302.3 | 83528 | 2251.6 | 85102 | +1436 | +50.7 | strong |
| Call | 82900 | 240 | 206 | 1636.4 | 82540 | 1891.2 | 84536 | +870 | -254.8 | strong |
| Call | 83000 | 5180 | 5106 | 2134.1 | 83649 | 2002.1 | 85134 | +1468 | +132.0 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +1060 | -663.0 | strong |
| Call | 83200 | 500 | 421 | 1630.4 | 82879 | 1794.2 | 84830 | +1164 | -163.7 | strong |
| Call | 83300 | 460 | 460 | 1764.3 | 83338 | 1692.5 | 85064 | +1398 | +71.8 | strong |
| Call | 83400 | 980 | 973 | 1739.6 | 83528 | 1844.3 | 85140 | +1473 | -104.7 | strong |
| Call | 83500 | 13320 | 13259 | 2094.1 | 84009 | 1700.0 | 85594 | +1928 | +394.0 | strong |
| Call | 83600 | 840 | 840 | 1730.4 | 83634 | 1610.0 | 85330 | +1664 | +120.4 | strong |
| Call | 83700 | 1220 | 1220 | 1591.0 | 83515 | 1686.9 | 85291 | +1625 | -95.9 | strong |
| Call | 83800 | 560 | 560 | 1485.0 | 83450 | 1675.2 | 85285 | +1619 | -190.2 | strong |
| Call | 83900 | 1040 | 1023 | 1455.5 | 83464 | 1541.3 | 85356 | +1689 | -85.8 | strong |
| Call | 84000 | 38460 | 38460 | 1573.4 | 83818 | 1432.4 | 85573 | +1907 | +141.0 | strong |
| Call | 84100 | 780 | 780 | 1515.3 | 83759 | 1376.9 | 85615 | +1949 | +138.4 | strong |
| Call | 84200 | 2060 | 2056 | 1656.7 | 84227 | 1233.3 | 85857 | +2191 | +423.3 | strong |
| Call | 84300 | 340 | 340 | 1520.2 | 83927 | 1289.9 | 85820 | +2154 | +230.3 | strong |
| Call | 84400 | 660 | 660 | 1395.3 | 83777 | 1239.0 | 85795 | +2129 | +156.4 | strong |
| Call | 84500 | 53000 | 53000 | 1360.4 | 83852 | 1183.9 | 85860 | +2194 | +176.5 | strong |
| Call | 84600 | 5200 | 5200 | 1575.2 | 84494 | 1060.4 | 86175 | +2509 | +514.8 | strong |
| Call | 84700 | 320 | 320 | 1294.4 | 83783 | 1021.5 | 85994 | +2328 | +272.9 | strong |
| Call | 84800 | 520 | 520 | 1311.4 | 84024 | 979.1 | 86111 | +2445 | +332.2 | strong |
| Call | 84900 | 460 | 460 | 1224.2 | 83914 | 955.0 | 86124 | +2458 | +269.2 | strong |
| Put | 82500 | 2920 | 2882 | 826.9 | 83762 | 665.2 | 81673 | +1993 | +161.7 | strong |
| Put | 82600 | 1200 | 1200 | 875.0 | 83791 | 690.8 | 81725 | +1941 | +184.2 | strong |
| Put | 82700 | 1060 | 1060 | 875.7 | 83636 | 831.4 | 81824 | +1842 | +44.3 | strong |
| Put | 82800 | 560 | 560 | 840.9 | 84030 | 664.1 | 81959 | +1707 | +176.8 | strong |
| Put | 82900 | 600 | 600 | 866.8 | 83792 | 895.2 | 82033 | +1633 | -28.5 | strong |
| Put | 83000 | 13080 | 12815 | 961.1 | 83882 | 802.0 | 82039 | +1627 | +159.1 | strong |
| Put | 83100 | 260 | 260 | 866.4 | 84222 | 797.5 | 82234 | +1432 | +68.8 | strong |
| Put | 83200 | 500 | 500 | 1078.8 | 83741 | 750.9 | 82121 | +1545 | +327.9 | strong |
| Put | 83300 | 700 | 700 | 1118.9 | 83674 | 920.0 | 82181 | +1485 | +198.9 | strong |
| Put | 83400 | 1140 | 1140 | 1253.4 | 83448 | 1085.5 | 82147 | +1520 | +168.0 | strong |
| Put | 83500 | 15920 | 15694 | 1041.5 | 84089 | 976.9 | 82458 | +1208 | +64.6 | strong |
| Put | 83600 | 4660 | 4660 | 1210.7 | 83592 | 1035.0 | 82389 | +1277 | +175.6 | strong |
| Put | 83700 | 700 | 700 | 1347.0 | 83519 | 1077.0 | 82353 | +1313 | +270.1 | strong |
| Put | 83800 | 800 | 800 | 1279.5 | 83799 | 1285.2 | 82520 | +1146 | -5.6 | strong |
| Put | 83900 | 620 | 613 | 1366.2 | 83630 | 1128.4 | 82534 | +1132 | +237.8 | strong |
| Put | 84000 | 38460 | 38460 | 1272.9 | 83950 | 1196.7 | 82727 | +939 | +76.2 | strong |
| Put | 84100 | 1100 | 1100 | 1418.2 | 83950 | 1235.0 | 82682 | +984 | +183.2 | strong |
| Put | 84200 | 900 | 900 | 1335.2 | 84046 | 1360.0 | 82865 | +801 | -24.8 | strong |
| Put | 84300 | 920 | 920 | 1547.5 | 83865 | 1176.0 | 82753 | +914 | +371.5 | strong |
| Put | 84400 | 1140 | 1140 | 1583.7 | 83850 | 1613.3 | 82816 | +850 | -29.6 | strong |
| Put | 84500 | 48280 | 48280 | 1488.8 | 83961 | 1425.0 | 83011 | +655 | +63.9 | strong |
| Put | 84600 | 5880 | 5880 | 1290.0 | 84382 | 1640.8 | 83310 | +356 | -350.8 | medium |
| Put | 84700 | 620 | 620 | 1552.6 | 84168 | 1718.7 | 83147 | +519 | -166.1 | strong |
| Put | 84800 | 980 | 980 | 1609.7 | 84093 | 1608.7 | 83190 | +476 | +1.0 | strong |
| Put | 84900 | 700 | 700 | 2031.2 | 83501 | 1768.9 | 82869 | +797 | +262.3 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 19 | 100% | +0.35% | +0.20 to +0.52% |  | too few (6/10) |
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls same · mid walls | 6 | 50% | +0.14% | -0.64 to +0.97% | 100% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls same · near put wall | 6 | 100% | +0.21% | +0.03 to +0.47% | 0% of 2 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 4 | 50% | -0.13% | -0.70 to +0.23% | 50% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.15% | -1.15 to +0.66% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 4 | 0% | -0.86% | -1.30 to -0.43% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 2 | 100% | +0.22% | +0.20 to +0.24% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.28% | -0.63 to +0.07% | 100% of 2 | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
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
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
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
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 90 | 63% | +0.07% | up |
| intraday | weekly | writers even · few weak writers | 77 | 69% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 23 | 43% | -0.15% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.23% | too few (9/10) |
| intraday | monthly | writers even · weak puts | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · weak puts | 7 | 29% | +0.11% | too few (7/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 3 | 50% | +0.16% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 9 | 50% | -0.12% | too few (8/10) |
| day | weekly | writers even · few weak writers | 6 | 60% | -0.09% | too few (5/10) |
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
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 28 | 92% | +0.43% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 24 | 59% | +0.16% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 16 | 53% | +0.03% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.09% | too few (5/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 3 | 0% | -0.54% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.54% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.04% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.04% | too few (1/10) |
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
