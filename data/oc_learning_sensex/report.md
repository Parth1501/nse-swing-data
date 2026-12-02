# Sensex option chain pattern log
Updated 2026-12-02 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 119 snapshots over 10 trading days
- 234 patterns logged; 101 different patterns so far

## Latest read (2026-12-02 11:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 1.2 | 83428 | 0.793 | 83500 | 83000 | 85000 | ±0.95% (82640-84216) | 21.04 |
| 2026-12-31 (monthly) | 29.2 | 83428 | 1.113 | 84500 | 83000 | 84500 | ±3.32% (80658-86198) | 14.46 |

- **Weekly, last 30 min**: `PCR up · put writing · walls same · near put wall`. Seen 3 times before; Sensex was up after it 100% of the time, average +0.24%. Too few outcomes (3/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 19 times before; Sensex was up after it 22% of the time, average -0.26%. Too few outcomes (18/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 13 times before; Sensex was up after it 25% of the time, average -0.10%. Too few outcomes (12/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near put wall`. Seen 16 times before; Sensex was up after it 100% of the time, average +0.24%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · weak puts`. Seen 3 times before; Sensex was up after it 33% of the time, average -0.07%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 33% of the time, average -0.07%. Too few outcomes (3/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 85000, strongest put writers at 83000; weakest call writers at 82600, weakest put writers at 84000. Covers 99% of near-money call OI and 98% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 4480 | 3461 | 1615.4 | 83755 | 1344.6 | 83815 | +388 | +270.8 | strong |
| Call | 82300 | 2420 | 1671 | 1404.7 | 83584 | 1210.0 | 83705 | +277 | +194.7 | medium |
| Call | 82400 | 4980 | 4796 | 1143.9 | 83472 | 1128.0 | 83544 | +116 | +15.9 | weak |
| Call | 82500 | 34860 | 27139 | 1206.9 | 83583 | 1041.1 | 83707 | +279 | +165.8 | medium |
| Call | 82600 | 12840 | 11924 | 1001.0 | 83455 | 953.8 | 83601 | +173 | +47.2 | weak |
| Call | 82700 | 8700 | 7897 | 933.0 | 83457 | 877.4 | 83633 | +205 | +55.6 | medium |
| Call | 82800 | 24220 | 23038 | 848.8 | 83484 | 804.8 | 83649 | +221 | +44.1 | medium |
| Call | 82900 | 23200 | 21698 | 859.3 | 83520 | 735.9 | 83759 | +331 | +123.4 | medium |
| Call | 83000 | 266560 | 252208 | 711.1 | 83506 | 659.2 | 83711 | +283 | +52.0 | medium |
| Call | 83100 | 120060 | 118937 | 615.0 | 83450 | 596.7 | 83715 | +287 | +18.3 | medium |
| Call | 83200 | 249980 | 246789 | 534.1 | 83418 | 530.0 | 83734 | +306 | +4.1 | medium |
| Call | 83300 | 647380 | 646425 | 473.5 | 83415 | 473.5 | 83774 | +346 | +0.0 | medium |
| Call | 83400 | 1329480 | 1328572 | 411.6 | 83411 | 418.7 | 83812 | +384 | -7.1 | strong |
| Call | 83500 | 2772180 | 2756062 | 389.4 | 83462 | 369.9 | 83889 | +461 | +19.4 | strong |
| Call | 83600 | 1834740 | 1832951 | 371.6 | 83538 | 323.8 | 83972 | +544 | +47.8 | strong |
| Call | 83700 | 1910360 | 1907157 | 339.6 | 83563 | 282.1 | 84040 | +612 | +57.5 | strong |
| Call | 83800 | 1856740 | 1853317 | 304.3 | 83576 | 246.1 | 84104 | +676 | +58.2 | strong |
| Call | 83900 | 1423520 | 1418359 | 269.4 | 83554 | 213.8 | 84169 | +741 | +55.6 | strong |
| Call | 84000 | 3734420 | 3683815 | 247.8 | 83587 | 185.6 | 84248 | +820 | +62.2 | strong |
| Call | 84100 | 974180 | 964822 | 261.0 | 83670 | 158.6 | 84361 | +933 | +102.4 | strong |
| Call | 84200 | 1149980 | 1144664 | 223.3 | 83631 | 137.2 | 84423 | +995 | +86.1 | strong |
| Call | 84300 | 1029380 | 1013043 | 222.0 | 83696 | 117.6 | 84522 | +1094 | +104.4 | strong |
| Call | 84400 | 1033280 | 1024885 | 265.0 | 83834 | 101.0 | 84665 | +1237 | +164.0 | strong |
| Call | 84500 | 2844260 | 2808002 | 205.5 | 83774 | 87.0 | 84706 | +1278 | +118.5 | strong |
| Call | 84600 | 1095620 | 1087459 | 264.7 | 83942 | 74.0 | 84865 | +1437 | +190.7 | strong |
| Put | 82200 | 594460 | 588726 | 42.3 | 83892 | 53.5 | 82158 | +1270 | -11.3 | strong |
| Put | 82300 | 647620 | 643212 | 52.4 | 83853 | 64.2 | 82248 | +1180 | -11.8 | strong |
| Put | 82400 | 613980 | 606149 | 64.3 | 83797 | 77.1 | 82336 | +1092 | -12.8 | strong |
| Put | 82500 | 2446600 | 2385750 | 78.4 | 83812 | 92.2 | 82422 | +1006 | -13.8 | strong |
| Put | 82600 | 583680 | 576993 | 90.3 | 83817 | 109.5 | 82510 | +918 | -19.2 | strong |
| Put | 82700 | 589360 | 582948 | 92.2 | 83969 | 130.0 | 82608 | +820 | -37.8 | strong |
| Put | 82800 | 870800 | 862591 | 134.5 | 83738 | 153.6 | 82665 | +762 | -19.1 | strong |
| Put | 82900 | 666740 | 662763 | 142.7 | 83876 | 180.2 | 82757 | +671 | -37.6 | strong |
| Put | 83000 | 2608100 | 2540252 | 168.7 | 83858 | 210.3 | 82831 | +597 | -41.6 | strong |
| Put | 83100 | 1061240 | 1057065 | 225.4 | 83612 | 243.2 | 82875 | +553 | -17.7 | strong |
| Put | 83200 | 1303880 | 1294275 | 274.3 | 83580 | 281.9 | 82926 | +502 | -7.6 | strong |
| Put | 83300 | 1303460 | 1298271 | 312.2 | 83590 | 323.9 | 82988 | +440 | -11.8 | strong |
| Put | 83400 | 1577860 | 1571063 | 349.4 | 83571 | 369.7 | 83051 | +377 | -20.4 | strong |
| Put | 83500 | 1876820 | 1843948 | 329.1 | 83807 | 420.1 | 83171 | +257 | -91.1 | medium |
| Put | 83600 | 747080 | 744010 | 414.4 | 83642 | 475.9 | 83186 | +242 | -61.5 | medium |
| Put | 83700 | 478540 | 474495 | 450.2 | 83708 | 534.9 | 83250 | +178 | -84.7 | weak |
| Put | 83800 | 394540 | 389451 | 427.3 | 83931 | 598.7 | 83373 | +55 | -171.4 | weak |
| Put | 83900 | 175600 | 168422 | 441.8 | 84115 | 665.9 | 83458 | -30 | -224.0 | weak |
| Put | 84000 | 592860 | 557350 | 412.4 | 84296 | 734.9 | 83588 | -160 | -322.5 | weak |
| Put | 84100 | 166560 | 161888 | 517.3 | 84187 | 810.8 | 83583 | -155 | -293.5 | weak |
| Put | 84200 | 150760 | 148883 | 581.0 | 84131 | 887.2 | 83619 | -191 | -306.3 | weak |
| Put | 84300 | 218600 | 210626 | 474.9 | 84398 | 959.1 | 83825 | -397 | -484.2 | weak |
| Put | 84400 | 329260 | 321219 | 472.6 | 84446 | 1047.9 | 83927 | -499 | -575.3 | weak |
| Put | 84500 | 294440 | 283954 | 491.7 | 84548 | 1135.7 | 84008 | -580 | -644.0 | weak |
| Put | 84600 | 267700 | 266685 | 585.3 | 84485 | 1232.0 | 84015 | -587 | -646.7 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 85000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 160 | 120 | 2106.2 | 82925 | 2016.4 | 84306 | +878 | +89.8 | strong |
| Call | 82300 | 100 | 100 | 2104.6 | 82925 | 2300.0 | 84405 | +977 | -195.4 | strong |
| Call | 82400 | 120 | 120 | 1994.6 | 82762 | 2765.2 | 84395 | +967 | -770.6 | strong |
| Call | 82500 | 780 | 760 | 2483.3 | 83605 | 2247.2 | 84983 | +1555 | +236.1 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +951 | -10.9 | strong |
| Call | 82700 | 380 | 149 | 1845.6 | 82665 | 2577.9 | 84546 | +1118 | -732.3 | strong |
| Call | 82800 | 1560 | 1487 | 2302.3 | 83528 | 2251.6 | 85102 | +1674 | +50.7 | strong |
| Call | 82900 | 220 | 186 | 1609.0 | 82444 | 2407.8 | 84509 | +1081 | -798.9 | strong |
| Call | 83000 | 6240 | 6144 | 2159.2 | 83680 | 1889.5 | 85159 | +1731 | +269.7 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +1298 | -663.0 | strong |
| Call | 83200 | 460 | 374 | 1599.7 | 82751 | 2616.2 | 84800 | +1372 | -1016.5 | strong |
| Call | 83300 | 440 | 440 | 1780.9 | 83337 | 1752.6 | 85081 | +1653 | +28.3 | strong |
| Call | 83400 | 1020 | 1012 | 1754.8 | 83538 | 1651.9 | 85155 | +1727 | +102.8 | strong |
| Call | 83500 | 13240 | 13177 | 2112.1 | 84029 | 1600.5 | 85612 | +2184 | +511.6 | strong |
| Call | 83600 | 740 | 740 | 1776.5 | 83684 | 1453.2 | 85377 | +1949 | +323.3 | strong |
| Call | 83700 | 1360 | 1360 | 1620.4 | 83546 | 1494.3 | 85320 | +1893 | +126.1 | strong |
| Call | 83800 | 560 | 560 | 1502.4 | 83449 | 1450.0 | 85302 | +1874 | +52.4 | strong |
| Call | 83900 | 920 | 903 | 1469.1 | 83469 | 1403.1 | 85369 | +1941 | +66.0 | strong |
| Call | 84000 | 40040 | 40040 | 1598.4 | 83849 | 1308.9 | 85598 | +2171 | +289.5 | strong |
| Call | 84100 | 780 | 780 | 1521.2 | 83768 | 1269.2 | 85621 | +2193 | +252.0 | strong |
| Call | 84200 | 2000 | 1996 | 1669.4 | 84251 | 1237.1 | 85869 | +2442 | +432.3 | strong |
| Call | 84300 | 540 | 540 | 1532.8 | 83942 | 1231.8 | 85833 | +2405 | +301.0 | strong |
| Call | 84400 | 620 | 620 | 1453.1 | 83822 | 1100.0 | 85853 | +2425 | +353.1 | strong |
| Call | 84500 | 51280 | 51280 | 1373.0 | 83868 | 1115.5 | 85873 | +2445 | +257.4 | strong |
| Call | 84600 | 5240 | 5240 | 1577.1 | 84498 | 1044.8 | 86177 | +2749 | +532.3 | strong |
| Put | 82200 | 620 | 620 | 766.4 | 83601 | 695.0 | 81434 | +1994 | +71.4 | strong |
| Put | 82300 | 960 | 960 | 887.8 | 83615 | 435.0 | 81412 | +2016 | +452.8 | strong |
| Put | 82400 | 1400 | 1400 | 909.8 | 83650 | 460.4 | 81490 | +1938 | +449.4 | strong |
| Put | 82500 | 2880 | 2837 | 855.9 | 83736 | 789.9 | 81644 | +1784 | +66.0 | strong |
| Put | 82600 | 1220 | 1220 | 879.7 | 83786 | 888.8 | 81720 | +1708 | -9.1 | strong |
| Put | 82700 | 1080 | 1080 | 875.7 | 83636 | 924.8 | 81824 | +1604 | -49.1 | strong |
| Put | 82800 | 580 | 580 | 840.9 | 84030 | 515.0 | 81959 | +1469 | +325.9 | strong |
| Put | 82900 | 280 | 280 | 828.0 | 84129 | 660.9 | 82072 | +1356 | +167.1 | strong |
| Put | 83000 | 15200 | 14888 | 962.4 | 83887 | 969.0 | 82038 | +1390 | -6.6 | strong |
| Put | 83100 | 380 | 380 | 866.4 | 84222 | 580.0 | 82234 | +1194 | +286.4 | strong |
| Put | 83200 | 440 | 440 | 1123.2 | 83731 | 630.5 | 82077 | +1351 | +492.7 | strong |
| Put | 83300 | 460 | 460 | 1134.7 | 83766 | 696.0 | 82165 | +1263 | +438.6 | strong |
| Put | 83400 | 1100 | 1100 | 1273.4 | 83447 | 1118.3 | 82127 | +1301 | +155.1 | strong |
| Put | 83500 | 16120 | 15882 | 1036.0 | 84118 | 1164.3 | 82464 | +964 | -128.3 | strong |
| Put | 83600 | 1160 | 1160 | 1381.1 | 83464 | 1257.3 | 82219 | +1209 | +123.7 | strong |
| Put | 83700 | 760 | 760 | 1347.0 | 83519 | 1200.0 | 82353 | +1075 | +147.1 | strong |
| Put | 83800 | 800 | 800 | 1279.5 | 83799 | 1301.0 | 82520 | +907 | -21.5 | strong |
| Put | 83900 | 640 | 633 | 1366.2 | 83630 | 1324.0 | 82534 | +894 | +42.2 | strong |
| Put | 84000 | 37600 | 37600 | 1264.6 | 83988 | 1397.2 | 82735 | +693 | -132.6 | strong |
| Put | 84100 | 1100 | 1100 | 1418.2 | 83950 | 1415.6 | 82682 | +746 | +2.6 | strong |
| Put | 84200 | 900 | 900 | 1335.2 | 84046 | 1360.0 | 82865 | +563 | -24.8 | strong |
| Put | 84300 | 880 | 880 | 1555.6 | 83868 | 1430.0 | 82744 | +684 | +125.6 | strong |
| Put | 84400 | 1140 | 1140 | 1583.7 | 83850 | 1613.3 | 82816 | +612 | -29.6 | strong |
| Put | 84500 | 48200 | 48200 | 1490.0 | 83967 | 1656.8 | 83010 | +418 | -166.8 | strong |
| Put | 84600 | 5940 | 5940 | 1290.0 | 84382 | 1543.5 | 83310 | +118 | -253.5 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 17 | 100% | +0.24% | +0.03 to +0.52% |  | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 60% | +0.16% | -0.17 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.55% | +0.11 to +0.97% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put writing · walls same · mid walls | 6 | 50% | +0.14% | -0.64 to +0.97% | 100% of 1 | too few (6/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% |  | too few (4/10) |
| weekly | PCR down · call writing · walls same · mid walls | 4 | 25% | -0.19% | -0.70 to +0.09% | 100% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls same · near put wall | 4 | 100% | +0.24% | +0.03 to +0.47% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.15% | -1.15 to +0.66% | 100% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 3 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 3 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 0% | -0.40% | -0.63 to -0.17% | 100% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 0% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · mid walls | 2 | 0% | -0.58% | -0.95 to -0.22% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR down · call writing · walls up · near put wall | 2 | 0% | -0.13% | -0.15 to -0.11% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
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
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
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
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.03% | +0.03 to +0.03% |  | too few (1/10) |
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
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.25% | -1.25 to -1.25% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.25% | -1.25 to -1.25% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 84 | 61% | +0.07% | no clear direction |
| intraday | weekly | writers even · few weak writers | 71 | 66% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 20 | 22% | -0.26% | down |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 7 | 29% | +0.08% | too few (7/10) |
| intraday | monthly | writers even · weak puts | 4 | 33% | -0.07% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 3 | 50% | +0.04% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | call writers stronger · weak puts | 1 | 100% | +0.16% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 7 | 43% | -0.18% | too few (7/10) |
| day | weekly | writers even · few weak writers | 5 | 50% | -0.18% | too few (4/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +2.02% | too few (1/10) |
| day | monthly | writers even · weak puts | 1 |  |  | too few (0/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 63 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 23 | 86% | +0.62% | too few (7/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 21 | 47% | +0.14% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 14 | 25% | -0.10% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.14% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 4 | 33% | -0.07% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.16% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.46% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.29% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.38% | too few (2/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +2.02% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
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
