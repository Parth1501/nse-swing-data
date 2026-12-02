# Sensex option chain pattern log
Updated 2026-12-02 09:55 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 115 snapshots over 10 trading days
- 226 patterns logged; 99 different patterns so far

## Latest read (2026-12-02 09:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 1.2 | 83569 | 0.769 | 83700 | 82500 | 85000 | ±0.95% (82778-84361) | 20.52 |
| 2026-12-31 (monthly) | 29.2 | 83569 | 1.028 | 84500 | 83500 | 84500 | ±3.28% (80828-86311) | 14.33 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.63%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 16 times before; Sensex was up after it 20% of the time, average -0.31%. Too few outcomes (15/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 10 times before; Sensex was up after it 22% of the time, average -0.11%. Too few outcomes (9/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.46%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR down · put and call writing · walls same · near put wall`. Seen 6 times before; Sensex was up after it 75% of the time, average +0.24%. Too few outcomes (4/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 83 times before; Sensex was up after it 62% of the time, average +0.08%. History points to a bull call debit spread, ATM to about the call wall 84500.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 20 times before; Sensex was up after it 50% of the time, average +0.17%. Too few outcomes (18/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 7 times before; Sensex was up after it 43% of the time, average -0.16%. Too few outcomes (7/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.47%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 85000, strongest put writers at 82500; weakest call writers at 82600, weakest put writers at 84000. Covers 98% of near-money call OI and 97% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82400 | 2220 | 1747 | 1489.7 | 83745 | 1224.2 | 83890 | +320 | +265.4 | medium |
| Call | 82500 | 20880 | 12295 | 1548.6 | 83909 | 1119.0 | 84049 | +479 | +429.6 | strong |
| Call | 82600 | 5640 | 4670 | 1150.3 | 83539 | 1040.0 | 83750 | +181 | +110.3 | weak |
| Call | 82700 | 2740 | 1852 | 1305.1 | 83703 | 2050.2 | 84005 | +436 | -745.1 | strong |
| Call | 82800 | 10960 | 9661 | 987.6 | 83600 | 886.4 | 83788 | +218 | +101.2 | medium |
| Call | 82900 | 13620 | 11760 | 1084.2 | 83700 | 806.8 | 83984 | +415 | +277.4 | strong |
| Call | 83000 | 133920 | 117206 | 847.5 | 83653 | 732.8 | 83848 | +278 | +114.8 | medium |
| Call | 83100 | 29020 | 27897 | 791.3 | 83617 | 663.1 | 83891 | +322 | +128.2 | medium |
| Call | 83200 | 61220 | 57280 | 708.9 | 83576 | 598.0 | 83909 | +339 | +110.8 | medium |
| Call | 83300 | 105420 | 104270 | 659.8 | 83571 | 538.7 | 83960 | +390 | +121.1 | strong |
| Call | 83400 | 206140 | 205196 | 546.1 | 83579 | 479.2 | 83946 | +377 | +66.8 | strong |
| Call | 83500 | 858360 | 842242 | 479.6 | 83600 | 425.1 | 83980 | +410 | +54.5 | strong |
| Call | 83600 | 1459040 | 1457104 | 394.6 | 83580 | 374.1 | 83995 | +425 | +20.4 | strong |
| Call | 83700 | 1786960 | 1783495 | 350.6 | 83586 | 330.4 | 84051 | +481 | +20.2 | strong |
| Call | 83800 | 1529720 | 1526276 | 319.4 | 83611 | 291.4 | 84119 | +550 | +28.1 | strong |
| Call | 83900 | 919000 | 913695 | 312.7 | 83664 | 253.9 | 84213 | +643 | +58.8 | strong |
| Call | 84000 | 2899460 | 2848407 | 269.3 | 83640 | 221.9 | 84269 | +700 | +47.4 | strong |
| Call | 84100 | 902620 | 892736 | 275.8 | 83704 | 192.4 | 84376 | +806 | +83.3 | strong |
| Call | 84200 | 937760 | 932050 | 256.1 | 83732 | 166.1 | 84456 | +887 | +90.0 | strong |
| Call | 84300 | 832240 | 814985 | 255.9 | 83792 | 143.2 | 84556 | +986 | +112.7 | strong |
| Call | 84400 | 794860 | 785972 | 329.1 | 84005 | 124.6 | 84729 | +1160 | +204.5 | strong |
| Call | 84500 | 2457440 | 2421182 | 224.8 | 83834 | 107.7 | 84725 | +1155 | +117.1 | strong |
| Call | 84600 | 849760 | 841599 | 321.3 | 84107 | 92.1 | 84921 | +1352 | +229.2 | strong |
| Call | 84700 | 1155260 | 1145112 | 250.1 | 83983 | 79.0 | 84950 | +1381 | +171.2 | strong |
| Call | 84800 | 1051400 | 1043329 | 222.2 | 83981 | 67.8 | 85022 | +1453 | +154.4 | strong |
| Put | 82400 | 562000 | 552462 | 56.5 | 83946 | 62.6 | 82344 | +1226 | -6.1 | strong |
| Put | 82500 | 1978160 | 1916818 | 72.0 | 83921 | 74.7 | 82428 | +1141 | -2.7 | strong |
| Put | 82600 | 634480 | 626183 | 86.5 | 83879 | 90.0 | 82514 | +1056 | -3.6 | strong |
| Put | 82700 | 623440 | 616096 | 88.3 | 84018 | 107.3 | 82612 | +958 | -18.9 | strong |
| Put | 82800 | 629940 | 620565 | 114.7 | 83947 | 127.4 | 82685 | +884 | -12.8 | strong |
| Put | 82900 | 469860 | 465883 | 120.1 | 84075 | 150.2 | 82780 | +790 | -30.1 | strong |
| Put | 83000 | 1931500 | 1863652 | 146.9 | 84025 | 177.9 | 82853 | +716 | -31.0 | strong |
| Put | 83100 | 518100 | 513925 | 183.1 | 83839 | 208.0 | 82917 | +653 | -24.9 | strong |
| Put | 83200 | 723440 | 712497 | 229.7 | 83783 | 241.9 | 82970 | +599 | -12.3 | strong |
| Put | 83300 | 753160 | 747924 | 273.3 | 83754 | 280.4 | 83027 | +543 | -7.1 | strong |
| Put | 83400 | 847320 | 840217 | 302.9 | 83750 | 321.6 | 83097 | +472 | -18.8 | strong |
| Put | 83500 | 1733580 | 1693505 | 299.3 | 83931 | 367.1 | 83201 | +369 | -67.9 | medium |
| Put | 83600 | 1452580 | 1446187 | 410.1 | 83658 | 417.6 | 83190 | +380 | -7.5 | strong |
| Put | 83700 | 897340 | 889458 | 446.9 | 83719 | 474.1 | 83253 | +316 | -27.2 | medium |
| Put | 83800 | 626380 | 618300 | 427.3 | 83931 | 534.8 | 83373 | +197 | -107.4 | medium |
| Put | 83900 | 254540 | 243596 | 429.7 | 84153 | 597.5 | 83470 | +99 | -167.8 | weak |
| Put | 84000 | 706020 | 662015 | 398.4 | 84333 | 663.2 | 83602 | -32 | -264.8 | weak |
| Put | 84100 | 212480 | 206422 | 512.4 | 84199 | 734.0 | 83588 | -18 | -221.6 | weak |
| Put | 84200 | 156480 | 154026 | 494.9 | 84320 | 810.1 | 83705 | -136 | -315.1 | weak |
| Put | 84300 | 237720 | 229049 | 474.9 | 84398 | 885.0 | 83825 | -256 | -410.1 | weak |
| Put | 84400 | 344200 | 335785 | 472.0 | 84447 | 968.6 | 83928 | -359 | -496.6 | weak |
| Put | 84500 | 353180 | 340602 | 491.7 | 84548 | 1046.3 | 84008 | -439 | -554.6 | weak |
| Put | 84600 | 349240 | 347710 | 484.3 | 84650 | 1151.0 | 84116 | -546 | -666.6 | weak |
| Put | 84700 | 206160 | 204924 | 551.4 | 84605 | 1228.2 | 84149 | -579 | -676.9 | weak |
| Put | 84800 | 132420 | 131294 | 607.5 | 84655 | 1329.5 | 84193 | -623 | -722.0 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 86000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82400 | 120 | 120 | 1994.6 | 82762 | 2765.2 | 84395 | +825 | -770.6 | strong |
| Call | 82500 | 700 | 680 | 2518.2 | 83629 | 3038.8 | 85018 | +1449 | -520.5 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +809 | -10.9 | strong |
| Call | 82700 | 380 | 149 | 1845.6 | 82665 | 2577.9 | 84546 | +976 | -732.3 | strong |
| Call | 82800 | 1560 | 1487 | 2302.3 | 83528 | 2251.6 | 85102 | +1533 | +50.7 | strong |
| Call | 82900 | 220 | 186 | 1609.0 | 82444 | 2407.8 | 84509 | +940 | -798.9 | strong |
| Call | 83000 | 5380 | 5284 | 2211.1 | 83731 | 1930.0 | 85211 | +1642 | +281.1 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +1157 | -663.0 | strong |
| Call | 83200 | 460 | 374 | 1599.7 | 82751 | 2616.2 | 84800 | +1230 | -1016.5 | strong |
| Call | 83300 | 420 | 420 | 1782.3 | 83333 | 2494.2 | 85082 | +1513 | -711.9 | strong |
| Call | 83400 | 780 | 772 | 1798.1 | 83583 | 2212.8 | 85198 | +1629 | -414.7 | strong |
| Call | 83500 | 12340 | 12277 | 2154.5 | 84076 | 1627.6 | 85655 | +2085 | +526.9 | strong |
| Call | 83600 | 700 | 700 | 1805.1 | 83709 | 1575.5 | 85405 | +1836 | +229.6 | strong |
| Call | 83700 | 1560 | 1560 | 1625.2 | 83549 | 1525.0 | 85325 | +1756 | +100.2 | strong |
| Call | 83800 | 440 | 440 | 1540.0 | 83472 | 2272.6 | 85340 | +1771 | -732.6 | strong |
| Call | 83900 | 860 | 843 | 1477.0 | 83475 | 1432.8 | 85377 | +1808 | +44.2 | strong |
| Call | 84000 | 34960 | 34960 | 1647.4 | 83916 | 1340.8 | 85647 | +2078 | +306.6 | strong |
| Call | 84100 | 760 | 760 | 1527.8 | 83781 | 1322.0 | 85628 | +2058 | +205.8 | strong |
| Call | 84200 | 2000 | 1996 | 1679.0 | 84270 | 1325.0 | 85879 | +2310 | +354.0 | strong |
| Call | 84300 | 540 | 540 | 1532.8 | 83942 | 1231.8 | 85833 | +2263 | +301.0 | strong |
| Call | 84400 | 760 | 760 | 1453.1 | 83822 | 1138.3 | 85853 | +2284 | +314.8 | strong |
| Call | 84500 | 51600 | 51600 | 1373.7 | 83869 | 1121.5 | 85874 | +2304 | +252.2 | strong |
| Call | 84600 | 6620 | 6620 | 1577.1 | 84498 | 1072.5 | 86177 | +2608 | +504.6 | strong |
| Call | 84700 | 580 | 580 | 1294.4 | 83783 | 1130.7 | 85994 | +2425 | +163.7 | strong |
| Call | 84800 | 660 | 660 | 1311.4 | 84024 | 990.2 | 86111 | +2542 | +321.2 | strong |
| Put | 82400 | 1400 | 1400 | 909.8 | 83650 | 460.4 | 81490 | +2079 | +449.4 | strong |
| Put | 82500 | 2800 | 2755 | 859.1 | 83759 | 736.5 | 81641 | +1929 | +122.5 | strong |
| Put | 82600 | 980 | 980 | 877.5 | 83880 | 789.1 | 81723 | +1847 | +88.4 | strong |
| Put | 82700 | 580 | 580 | 874.1 | 83920 | 815.9 | 81826 | +1744 | +58.3 | strong |
| Put | 82800 | 580 | 580 | 840.9 | 84030 | 515.0 | 81959 | +1610 | +325.9 | strong |
| Put | 82900 | 280 | 280 | 828.0 | 84129 | 660.9 | 82072 | +1497 | +167.1 | strong |
| Put | 83000 | 13100 | 12774 | 955.0 | 83993 | 913.8 | 82045 | +1524 | +41.2 | strong |
| Put | 83100 | 380 | 380 | 866.4 | 84222 | 580.0 | 82234 | +1336 | +286.4 | strong |
| Put | 83200 | 440 | 440 | 1123.2 | 83731 | 630.5 | 82077 | +1493 | +492.7 | strong |
| Put | 83300 | 460 | 460 | 1134.7 | 83766 | 696.0 | 82165 | +1404 | +438.6 | strong |
| Put | 83400 | 780 | 780 | 1321.3 | 83465 | 1069.1 | 82079 | +1491 | +252.2 | strong |
| Put | 83500 | 14660 | 14422 | 1018.4 | 84193 | 1120.0 | 82482 | +1088 | -101.7 | strong |
| Put | 83600 | 920 | 920 | 1422.9 | 83493 | 1165.7 | 82177 | +1392 | +257.3 | strong |
| Put | 83700 | 780 | 780 | 1347.0 | 83519 | 1182.3 | 82353 | +1216 | +164.8 | strong |
| Put | 83800 | 640 | 640 | 1269.4 | 83916 | 1206.8 | 82531 | +1039 | +62.5 | strong |
| Put | 83900 | 440 | 433 | 1371.0 | 83754 | 1221.6 | 82529 | +1040 | +149.4 | strong |
| Put | 84000 | 34680 | 34680 | 1248.0 | 84042 | 1366.0 | 82752 | +817 | -118.1 | strong |
| Put | 84100 | 1260 | 1260 | 1418.2 | 83950 | 1398.2 | 82682 | +888 | +20.0 | strong |
| Put | 84200 | 900 | 900 | 1335.2 | 84046 | 1360.0 | 82865 | +705 | -24.8 | strong |
| Put | 84300 | 880 | 880 | 1555.6 | 83868 | 1430.0 | 82744 | +825 | +125.6 | strong |
| Put | 84400 | 1100 | 1100 | 1582.6 | 83865 | 1449.1 | 82817 | +752 | +133.5 | strong |
| Put | 84500 | 48900 | 48900 | 1490.0 | 83967 | 1566.4 | 83010 | +559 | -76.4 | strong |
| Put | 84600 | 5940 | 5940 | 1290.0 | 84382 | 1608.5 | 83310 | +259 | -318.5 | medium |
| Put | 84700 | 660 | 660 | 1552.6 | 84168 | 1650.0 | 83147 | +422 | -97.4 | strong |
| Put | 84800 | 940 | 940 | 1497.4 | 84315 | 1763.0 | 83303 | +267 | -265.6 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 14 | 100% | +0.52% | +0.52 to +0.52% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| weekly | PCR up · put writing · walls same · mid walls | 6 | 50% | +0.14% | -0.64 to +0.97% | 100% of 1 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 5 | 100% | +0.63% | +0.11 to +0.97% | 0% of 1 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% |  | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.15% | -1.15 to +0.66% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% |  | too few (3/10) |
| weekly | PCR down · call writing · walls same · mid walls | 3 | 33% | -0.25% | -0.70 to +0.09% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 3 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 3 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls same · near put wall | 3 | 100% | +0.24% | +0.03 to +0.47% | 0% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · mid walls | 2 | 0% | -0.58% | -0.95 to -0.22% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls up · near put wall | 2 | 0% | -0.13% | -0.15 to -0.11% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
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
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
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
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.08% | -1.08 to -1.08% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.08% | -1.08 to -1.08% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 84 | 62% | +0.08% | up |
| intraday | weekly | writers even · few weak writers | 71 | 66% | +0.15% | up |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers | 17 | 20% | -0.31% | down |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 6 | 17% | +0.06% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 3 | 50% | +0.12% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 8 | 43% | -0.16% | too few (7/10) |
| day | weekly | writers even · few weak writers | 5 | 50% | -0.14% | too few (4/10) |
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
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 21 | 50% | +0.17% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 11 | 22% | -0.11% | too few (9/10) |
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
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.29% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.47% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.37% | too few (2/10) |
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
