# Sensex option chain pattern log
Updated 2026-12-02 10:55 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 117 snapshots over 10 trading days
- 230 patterns logged; 100 different patterns so far

## Latest read (2026-12-02 10:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 1.2 | 83299 | 0.761 | 83600 | 83000 | 84000 | ±0.94% (82513-84085) | 20.64 |
| 2026-12-31 (monthly) | 29.2 | 83294 | 1.118 | 84500 | 83000 | 84500 | ±3.83% (80104-86484) | 16.73 |

- **Weekly, last 30 min**: `PCR flat · put and call writing · walls same · near put wall`. Seen 5 times before; Sensex was up after it 100% of the time, average +0.63%. Too few outcomes (5/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 6 times before; Sensex was up after it 17% of the time, average +0.06%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 4 times before; Sensex was up after it 0% of the time, average -0.21%. Too few outcomes (4/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near put wall`. Seen 14 times before; Sensex was up after it 100% of the time, average +0.52%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 84000, strongest put writers at 83000; weakest call writers at 81500, weakest put writers at 83500. Covers 99% of near-money call OI and 97% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82100 | 2180 | 715 | 1967.0 | 83994 | 1279.2 | 84067 | +768 | +687.8 | strong |
| Call | 82200 | 4000 | 2935 | 1695.4 | 83837 | 1185.2 | 83895 | +597 | +510.2 | strong |
| Call | 82300 | 1980 | 1175 | 1528.3 | 83681 | 1093.5 | 83828 | +530 | +434.8 | strong |
| Call | 82400 | 10420 | 9947 | 1158.5 | 83489 | 1020.0 | 83558 | +260 | +138.4 | medium |
| Call | 82500 | 34100 | 25515 | 1243.0 | 83617 | 932.5 | 83743 | +444 | +310.4 | strong |
| Call | 82600 | 7980 | 7010 | 1073.1 | 83500 | 859.2 | 83673 | +374 | +213.9 | medium |
| Call | 82700 | 6940 | 6052 | 969.1 | 83482 | 780.0 | 83669 | +370 | +189.2 | medium |
| Call | 82800 | 24420 | 23121 | 855.9 | 83492 | 710.5 | 83656 | +357 | +145.4 | medium |
| Call | 82900 | 21920 | 20060 | 911.6 | 83561 | 641.0 | 83812 | +513 | +270.6 | strong |
| Call | 83000 | 302620 | 285906 | 713.3 | 83509 | 575.2 | 83713 | +414 | +138.0 | strong |
| Call | 83100 | 87600 | 86477 | 627.5 | 83463 | 513.7 | 83727 | +429 | +113.8 | strong |
| Call | 83200 | 197120 | 193180 | 548.9 | 83428 | 458.0 | 83749 | +450 | +90.9 | strong |
| Call | 83300 | 394060 | 392910 | 491.9 | 83428 | 404.9 | 83792 | +493 | +87.0 | strong |
| Call | 83400 | 1000520 | 999576 | 414.8 | 83415 | 357.6 | 83815 | +516 | +57.1 | strong |
| Call | 83500 | 2101220 | 2085102 | 397.8 | 83478 | 315.1 | 83898 | +599 | +82.8 | strong |
| Call | 83600 | 1984860 | 1982924 | 371.6 | 83538 | 275.5 | 83972 | +673 | +96.1 | strong |
| Call | 83700 | 2066560 | 2063095 | 339.6 | 83563 | 240.4 | 84040 | +741 | +99.2 | strong |
| Call | 83800 | 1775480 | 1772036 | 307.7 | 83585 | 210.0 | 84108 | +809 | +97.7 | strong |
| Call | 83900 | 1339740 | 1334435 | 275.1 | 83569 | 181.7 | 84175 | +876 | +93.4 | strong |
| Call | 84000 | 3661920 | 3610867 | 249.7 | 83592 | 157.6 | 84250 | +951 | +92.2 | strong |
| Call | 84100 | 939640 | 930282 | 264.8 | 83679 | 136.7 | 84365 | +1066 | +128.1 | strong |
| Call | 84200 | 1100120 | 1094803 | 227.4 | 83642 | 117.8 | 84427 | +1129 | +109.6 | strong |
| Call | 84300 | 829180 | 812640 | 249.9 | 83773 | 101.8 | 84550 | +1251 | +148.1 | strong |
| Call | 84400 | 977720 | 968832 | 284.9 | 83887 | 87.8 | 84685 | +1386 | +197.0 | strong |
| Call | 84500 | 2728220 | 2691962 | 210.7 | 83790 | 76.1 | 84711 | +1412 | +134.6 | strong |
| Put | 82100 | 540600 | 535714 | 42.8 | 83958 | 50.5 | 82057 | +1242 | -7.8 | strong |
| Put | 82200 | 549080 | 543346 | 40.8 | 83932 | 61.2 | 82159 | +1140 | -20.5 | strong |
| Put | 82300 | 539980 | 535572 | 48.6 | 83942 | 75.0 | 82251 | +1047 | -26.4 | strong |
| Put | 82400 | 537560 | 529729 | 61.3 | 83853 | 90.2 | 82339 | +960 | -28.9 | strong |
| Put | 82500 | 2075000 | 2014150 | 74.0 | 83886 | 108.0 | 82426 | +873 | -34.1 | strong |
| Put | 82600 | 567500 | 560453 | 88.6 | 83850 | 129.4 | 82511 | +787 | -40.8 | strong |
| Put | 82700 | 598960 | 592088 | 90.1 | 83999 | 154.5 | 82610 | +689 | -64.4 | strong |
| Put | 82800 | 642060 | 633851 | 124.2 | 83854 | 181.9 | 82676 | +623 | -57.6 | strong |
| Put | 82900 | 486780 | 482803 | 123.2 | 84049 | 213.7 | 82777 | +522 | -90.5 | strong |
| Put | 83000 | 2263420 | 2195572 | 160.1 | 83928 | 250.1 | 82840 | +459 | -89.9 | strong |
| Put | 83100 | 602260 | 598085 | 197.3 | 83767 | 289.4 | 82903 | +396 | -92.1 | strong |
| Put | 83200 | 766560 | 756055 | 239.6 | 83736 | 333.6 | 82960 | +338 | -94.0 | medium |
| Put | 83300 | 905340 | 900130 | 291.9 | 83675 | 381.1 | 83008 | +291 | -89.2 | medium |
| Put | 83400 | 1310520 | 1303417 | 344.1 | 83608 | 432.7 | 83056 | +243 | -88.6 | medium |
| Put | 83500 | 1644720 | 1606699 | 299.3 | 83931 | 490.9 | 83201 | +98 | -191.6 | weak |
| Put | 83600 | 843380 | 839668 | 410.1 | 83658 | 551.9 | 83190 | +109 | -141.8 | weak |
| Put | 83700 | 559220 | 554308 | 446.9 | 83719 | 619.2 | 83253 | +46 | -172.3 | weak |
| Put | 83800 | 465800 | 459791 | 427.3 | 83931 | 684.5 | 83373 | -74 | -257.1 | weak |
| Put | 83900 | 173240 | 165791 | 429.7 | 84153 | 756.4 | 83470 | -172 | -326.7 | weak |
| Put | 84000 | 592800 | 555852 | 398.4 | 84333 | 831.8 | 83602 | -303 | -433.4 | weak |
| Put | 84100 | 169480 | 164648 | 512.4 | 84199 | 909.2 | 83588 | -289 | -396.9 | weak |
| Put | 84200 | 119700 | 117823 | 494.9 | 84320 | 991.4 | 83705 | -406 | -496.4 | weak |
| Put | 84300 | 226100 | 217853 | 474.9 | 84398 | 1071.7 | 83825 | -526 | -596.8 | weak |
| Put | 84400 | 332840 | 324703 | 472.0 | 84447 | 1159.0 | 83928 | -629 | -687.0 | weak |
| Put | 84500 | 304760 | 293906 | 491.7 | 84548 | 1252.3 | 84008 | -710 | -760.6 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 160 | 120 | 2106.2 | 82925 | 2016.4 | 84306 | +1012 | +89.8 | strong |
| Call | 82300 | 100 | 100 | 2104.6 | 82925 | 2300.0 | 84405 | +1110 | -195.4 | strong |
| Call | 82400 | 120 | 120 | 1994.6 | 82762 | 2765.2 | 84395 | +1100 | -770.6 | strong |
| Call | 82500 | 700 | 680 | 2518.2 | 83629 | 2163.3 | 85018 | +1724 | +354.9 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +1084 | -10.9 | strong |
| Call | 82700 | 380 | 149 | 1845.6 | 82665 | 2577.9 | 84546 | +1251 | -732.3 | strong |
| Call | 82800 | 1560 | 1487 | 2302.3 | 83528 | 2251.6 | 85102 | +1808 | +50.7 | strong |
| Call | 82900 | 220 | 186 | 1609.0 | 82444 | 2407.8 | 84509 | +1215 | -798.9 | strong |
| Call | 83000 | 5780 | 5684 | 2182.3 | 83701 | 1800.0 | 85182 | +1888 | +382.3 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +1432 | -663.0 | strong |
| Call | 83200 | 460 | 374 | 1599.7 | 82751 | 2616.2 | 84800 | +1505 | -1016.5 | strong |
| Call | 83300 | 420 | 420 | 1782.3 | 83333 | 2494.2 | 85082 | +1788 | -711.9 | strong |
| Call | 83400 | 800 | 792 | 1793.6 | 83576 | 1619.5 | 85194 | +1899 | +174.1 | strong |
| Call | 83500 | 12820 | 12757 | 2131.4 | 84050 | 1540.0 | 85631 | +2337 | +591.4 | strong |
| Call | 83600 | 680 | 680 | 1805.1 | 83709 | 1544.8 | 85405 | +2111 | +260.3 | strong |
| Call | 83700 | 1580 | 1580 | 1620.4 | 83546 | 1429.0 | 85320 | +2026 | +191.4 | strong |
| Call | 83800 | 480 | 480 | 1527.8 | 83458 | 1392.8 | 85328 | +2034 | +135.0 | strong |
| Call | 83900 | 900 | 883 | 1470.6 | 83470 | 1311.0 | 85371 | +2076 | +159.6 | strong |
| Call | 84000 | 40020 | 40020 | 1599.3 | 83850 | 1261.0 | 85599 | +2305 | +338.3 | strong |
| Call | 84100 | 780 | 780 | 1521.2 | 83768 | 1269.2 | 85621 | +2327 | +252.0 | strong |
| Call | 84200 | 2040 | 2036 | 1669.4 | 84251 | 1193.0 | 85869 | +2575 | +476.5 | strong |
| Call | 84300 | 540 | 540 | 1532.8 | 83942 | 1231.8 | 85833 | +2539 | +301.0 | strong |
| Call | 84400 | 620 | 620 | 1453.1 | 83822 | 1100.0 | 85853 | +2559 | +353.1 | strong |
| Call | 84500 | 51620 | 51620 | 1373.0 | 83868 | 1025.8 | 85873 | +2579 | +347.2 | strong |
| Put | 82100 | 480 | 480 | 712.0 | 83773 | 574.3 | 81388 | +1906 | +137.7 | strong |
| Put | 82200 | 620 | 620 | 766.4 | 83601 | 695.0 | 81434 | +1861 | +71.4 | strong |
| Put | 82300 | 960 | 960 | 887.8 | 83615 | 435.0 | 81412 | +1882 | +452.8 | strong |
| Put | 82400 | 1400 | 1400 | 909.8 | 83650 | 460.4 | 81490 | +1804 | +449.4 | strong |
| Put | 82500 | 2880 | 2836 | 857.2 | 83745 | 793.8 | 81643 | +1651 | +63.5 | strong |
| Put | 82600 | 980 | 980 | 877.5 | 83880 | 878.0 | 81723 | +1572 | -0.5 | strong |
| Put | 82700 | 1020 | 1020 | 872.8 | 83650 | 871.0 | 81827 | +1467 | +1.8 | strong |
| Put | 82800 | 580 | 580 | 840.9 | 84030 | 515.0 | 81959 | +1335 | +325.9 | strong |
| Put | 82900 | 280 | 280 | 828.0 | 84129 | 660.9 | 82072 | +1222 | +167.1 | strong |
| Put | 83000 | 12820 | 12504 | 955.6 | 83988 | 1020.9 | 82044 | +1250 | -65.3 | strong |
| Put | 83100 | 380 | 380 | 866.4 | 84222 | 580.0 | 82234 | +1061 | +286.4 | strong |
| Put | 83200 | 440 | 440 | 1123.2 | 83731 | 630.5 | 82077 | +1217 | +492.7 | strong |
| Put | 83300 | 460 | 460 | 1134.7 | 83766 | 696.0 | 82165 | +1129 | +438.6 | strong |
| Put | 83400 | 800 | 800 | 1315.4 | 83464 | 1084.7 | 82085 | +1210 | +230.8 | strong |
| Put | 83500 | 15560 | 15322 | 1030.0 | 84144 | 1236.3 | 82470 | +824 | -206.3 | strong |
| Put | 83600 | 1080 | 1080 | 1390.2 | 83468 | 1216.0 | 82210 | +1084 | +174.2 | strong |
| Put | 83700 | 760 | 760 | 1347.0 | 83519 | 1200.0 | 82353 | +941 | +147.1 | strong |
| Put | 83800 | 780 | 780 | 1279.0 | 83808 | 1325.0 | 82521 | +773 | -46.0 | strong |
| Put | 83900 | 640 | 633 | 1366.2 | 83630 | 1372.3 | 82534 | +760 | -6.2 | strong |
| Put | 84000 | 37840 | 37840 | 1264.6 | 83988 | 1484.6 | 82735 | +559 | -220.0 | strong |
| Put | 84100 | 1120 | 1120 | 1418.2 | 83950 | 1530.0 | 82682 | +612 | -111.8 | strong |
| Put | 84200 | 900 | 900 | 1335.2 | 84046 | 1360.0 | 82865 | +429 | -24.8 | strong |
| Put | 84300 | 880 | 880 | 1555.6 | 83868 | 1430.0 | 82744 | +550 | +125.6 | strong |
| Put | 84400 | 1140 | 1140 | 1583.7 | 83850 | 1613.3 | 82816 | +478 | -29.6 | strong |
| Put | 84500 | 48480 | 48480 | 1490.0 | 83967 | 1758.2 | 83010 | +284 | -268.3 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 15 | 100% | +0.52% | +0.52 to +0.52% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 60% | +0.12% | -0.33 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.63% | +0.11 to +0.97% | 0% of 1 | too few (5/10) |
| weekly | PCR up · put writing · walls same · mid walls | 6 | 50% | +0.14% | -0.64 to +0.97% | 100% of 1 | too few (6/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 4 | 25% | -0.23% | -0.70 to +0.09% | 100% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% |  | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.15% | -1.15 to +0.66% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 3 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · put writing · walls same · near put wall | 3 | 100% | +0.24% | +0.03 to +0.47% | 0% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 3 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · mid walls | 2 | 0% | -0.58% | -0.95 to -0.22% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 0% | -0.48% | -0.63 to -0.32% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · near put wall | 2 | 0% | -0.13% | -0.15 to -0.11% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% |  | too few (1/10) |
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
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.41% | -1.41 to -1.41% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.41% | -1.41 to -1.41% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 84 | 61% | +0.07% | no clear direction |
| intraday | weekly | writers even · few weak writers | 71 | 66% | +0.15% | up |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers | 18 | 18% | -0.30% | down |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 7 | 17% | +0.06% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 3 | 50% | -0.04% | too few (2/10) |
| intraday | monthly | writers even · weak puts | 2 | 0% | -0.19% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | call writers stronger · weak puts | 1 |  |  | too few (0/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 7 | 43% | -0.20% | too few (7/10) |
| day | weekly | writers even · few weak writers | 5 | 50% | -0.22% | too few (4/10) |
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
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 23 | 86% | +0.62% | too few (7/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 21 | 47% | +0.13% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 12 | 18% | -0.14% | down |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 0% | -0.21% | too few (4/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.19% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.62% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.21% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.31% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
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
