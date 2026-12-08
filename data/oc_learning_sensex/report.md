# Sensex option chain pattern log
Updated 2026-12-08 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 167 snapshots over 13 trading days
- 329 patterns logged; 121 different patterns so far

## Latest read (2026-12-08 14:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 2.0 | 84683 | 0.927 | 84700 | 84000 | 88000 | ±1.09% (83761-85606) | 18.23 |
| 2026-12-31 (monthly) | 23.0 | 84686 | 1.033 | 84500 | 84000 | 85000 | ±2.8% (82313-87058) | 13.54 |

- **Weekly, last 30 min**: `PCR up · put writing · walls up · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.57%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 96 times before; Sensex was up after it 71% of the time, average +0.21%. History points to a bull call debit spread, ATM to about the call wall 88000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 55 times before; Sensex was up after it 60% of the time, average +0.06%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 40% of the time, average -0.16%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near call wall`. Seen 5 times before; Sensex was up after it 60% of the time, average -0.08%. Too few outcomes (5/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 116 times before; Sensex was up after it 63% of the time, average +0.10%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 75 times before; Sensex was up after it 59% of the time, average +0.01%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR up · put writing · walls up · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 9 times before; Sensex was up after it 44% of the time, average -0.12%. Too few outcomes (9/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 6 times before; Sensex was up after it 50% of the time, average -0.30%. Too few outcomes (6/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 86000, strongest put writers at 84000; weakest call writers at 84000, weakest put writers at 85000. Covers 79% of near-money call OI and 77% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83500 | 119980 | 21056 | 915.7 | 83992 | 1506.5 | 84416 | -268 | -590.8 | weak |
| Call | 83600 | 60920 | 14270 | 734.4 | 83817 | 1410.0 | 84334 | -349 | -675.6 | weak |
| Call | 83700 | 52960 | 16289 | 709.3 | 83877 | 1307.8 | 84409 | -274 | -598.5 | weak |
| Call | 83800 | 63360 | 29074 | 684.1 | 83920 | 1243.2 | 84484 | -199 | -559.1 | weak |
| Call | 83900 | 66920 | 48140 | 621.0 | 83925 | 1159.8 | 84521 | -163 | -538.9 | weak |
| Call | 84000 | 295860 | 178877 | 599.1 | 83977 | 1077.3 | 84599 | -84 | -478.3 | weak |
| Call | 84100 | 92220 | 56338 | 670.1 | 84215 | 997.2 | 84770 | +87 | -327.2 | weak |
| Call | 84200 | 96320 | 66939 | 589.8 | 84166 | 920.1 | 84790 | +106 | -330.4 | weak |
| Call | 84300 | 123160 | 82733 | 551.7 | 84235 | 847.2 | 84852 | +168 | -295.5 | weak |
| Call | 84400 | 172760 | 151855 | 576.6 | 84482 | 775.9 | 84977 | +293 | -199.3 | medium |
| Call | 84500 | 462120 | 392407 | 507.8 | 84484 | 704.9 | 85008 | +324 | -197.0 | medium |
| Call | 84600 | 259920 | 244906 | 482.3 | 84580 | 641.4 | 85082 | +399 | -159.0 | strong |
| Call | 84700 | 383180 | 361692 | 482.6 | 84649 | 577.5 | 85183 | +499 | -94.9 | strong |
| Call | 84800 | 474660 | 423726 | 460.8 | 84702 | 520.0 | 85261 | +577 | -59.2 | strong |
| Call | 84900 | 372480 | 338897 | 430.3 | 84758 | 464.0 | 85330 | +647 | -33.7 | strong |
| Call | 85000 | 1092380 | 917634 | 352.3 | 84621 | 411.2 | 85352 | +669 | -58.9 | strong |
| Call | 85100 | 475620 | 447908 | 384.3 | 84817 | 362.4 | 85484 | +801 | +21.9 | strong |
| Call | 85200 | 587760 | 550622 | 341.1 | 84808 | 318.6 | 85541 | +858 | +22.5 | strong |
| Call | 85300 | 370980 | 330759 | 285.3 | 84754 | 277.1 | 85585 | +902 | +8.2 | strong |
| Call | 85400 | 313520 | 281667 | 238.5 | 84729 | 239.0 | 85638 | +955 | -0.5 | strong |
| Call | 85500 | 772340 | 624843 | 192.9 | 84611 | 205.1 | 85693 | +1009 | -12.2 | strong |
| Call | 85600 | 356220 | 307528 | 170.8 | 84670 | 172.8 | 85771 | +1087 | -2.0 | strong |
| Call | 85700 | 280220 | 228403 | 145.2 | 84664 | 146.8 | 85845 | +1162 | -1.6 | strong |
| Call | 85800 | 323460 | 272958 | 123.2 | 84662 | 123.0 | 85923 | +1240 | +0.2 | strong |
| Call | 85900 | 291160 | 223255 | 93.8 | 84535 | 101.9 | 85994 | +1310 | -8.1 | strong |
| Put | 83500 | 983660 | 618317 | 168.6 | 84499 | 72.3 | 83331 | +1352 | +96.3 | strong |
| Put | 83600 | 329220 | 157126 | 280.4 | 84174 | 84.0 | 83320 | +1364 | +196.3 | strong |
| Put | 83700 | 394820 | 231862 | 247.2 | 84383 | 96.8 | 83453 | +1231 | +150.4 | strong |
| Put | 83800 | 348960 | 243395 | 325.1 | 84250 | 111.0 | 83475 | +1209 | +214.1 | strong |
| Put | 83900 | 358180 | 261658 | 352.7 | 84291 | 126.5 | 83547 | +1136 | +226.3 | strong |
| Put | 84000 | 1182620 | 983718 | 321.2 | 84415 | 144.6 | 83679 | +1005 | +176.7 | strong |
| Put | 84100 | 325380 | 285143 | 339.7 | 84451 | 164.2 | 83760 | +923 | +175.4 | strong |
| Put | 84200 | 325380 | 284346 | 332.1 | 84518 | 187.8 | 83868 | +816 | +144.3 | strong |
| Put | 84300 | 405420 | 387803 | 292.9 | 84675 | 210.9 | 84007 | +676 | +82.0 | strong |
| Put | 84400 | 444980 | 424634 | 322.3 | 84707 | 240.2 | 84078 | +606 | +82.1 | strong |
| Put | 84500 | 910280 | 873102 | 341.2 | 84733 | 271.2 | 84159 | +525 | +70.0 | strong |
| Put | 84600 | 499680 | 491677 | 362.4 | 84746 | 305.9 | 84238 | +446 | +56.5 | strong |
| Put | 84700 | 474760 | 467861 | 385.1 | 84797 | 344.6 | 84315 | +369 | +40.6 | medium |
| Put | 84800 | 365520 | 359414 | 399.3 | 84875 | 385.2 | 84401 | +283 | +14.0 | medium |
| Put | 84900 | 233340 | 229430 | 400.5 | 84935 | 430.1 | 84500 | +184 | -29.6 | weak |
| Put | 85000 | 559460 | 539314 | 451.4 | 84937 | 476.8 | 84549 | +135 | -25.4 | weak |
| Put | 85100 | 197280 | 196180 | 454.8 | 85012 | 529.0 | 84645 | +38 | -74.2 | weak |
| Put | 85200 | 192160 | 191055 | 492.9 | 85028 | 585.8 | 84707 | -24 | -92.9 | weak |
| Put | 85300 | 79360 | 76028 | 546.6 | 85022 | 644.5 | 84753 | -70 | -97.9 | weak |
| Put | 85400 | 37280 | 35757 | 618.8 | 85002 | 707.0 | 84781 | -98 | -88.2 | weak |
| Put | 85500 | 71580 | 62011 | 723.8 | 84946 | 773.4 | 84776 | -93 | -49.6 | weak |
| Put | 85600 | 21880 | 21481 | 732.9 | 85003 | 841.2 | 84867 | -184 | -108.3 | weak |
| Put | 85700 | 12320 | 11973 | 808.6 | 85006 | 914.5 | 84891 | -208 | -105.9 | weak |
| Put | 85800 | 9340 | 8744 | 851.9 | 85039 | 990.5 | 84948 | -265 | -138.6 | weak |
| Put | 85900 | 6600 | 6213 | 974.8 | 84983 | 1066.6 | 84925 | -242 | -91.8 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 83100, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83500 | 15120 | 15076 | 1918.9 | 83836 | 2284.9 | 85419 | +733 | -366.1 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +648 | -642.7 | strong |
| Call | 83700 | 1080 | 1080 | 1572.7 | 83566 | 2158.0 | 85273 | +587 | -585.3 | strong |
| Call | 83800 | 620 | 620 | 1472.3 | 83474 | 2086.8 | 85272 | +587 | -614.5 | strong |
| Call | 83900 | 1420 | 1412 | 1507.8 | 83755 | 2015.8 | 85408 | +722 | -507.9 | strong |
| Call | 84000 | 53060 | 53060 | 1561.0 | 83929 | 1994.6 | 85561 | +875 | -433.6 | strong |
| Call | 84100 | 1000 | 1000 | 1544.9 | 84066 | 1943.7 | 85645 | +959 | -398.8 | strong |
| Call | 84200 | 2160 | 2157 | 1599.0 | 84163 | 1942.2 | 85799 | +1113 | -343.2 | strong |
| Call | 84300 | 720 | 720 | 1391.0 | 83969 | 1741.9 | 85691 | +1005 | -350.9 | strong |
| Call | 84400 | 860 | 860 | 1356.2 | 83846 | 1773.3 | 85756 | +1071 | -417.1 | strong |
| Call | 84500 | 46080 | 46080 | 1364.0 | 83939 | 1649.7 | 85864 | +1178 | -285.6 | strong |
| Call | 84600 | 5880 | 5880 | 1482.6 | 84374 | 1597.5 | 86083 | +1397 | -114.8 | strong |
| Call | 84700 | 640 | 640 | 1232.0 | 84128 | 1505.0 | 85932 | +1246 | -273.0 | strong |
| Call | 84800 | 640 | 640 | 1334.0 | 84472 | 1416.8 | 86134 | +1448 | -82.8 | strong |
| Call | 84900 | 1080 | 1080 | 1207.8 | 84323 | 1395.3 | 86108 | +1422 | -187.5 | strong |
| Call | 85000 | 35120 | 35120 | 1148.1 | 83972 | 1351.1 | 86148 | +1463 | -203.0 | strong |
| Call | 85100 | 960 | 960 | 1184.9 | 84552 | 1288.0 | 86285 | +1599 | -103.1 | strong |
| Call | 85200 | 980 | 980 | 1116.1 | 84498 | 1240.0 | 86316 | +1631 | -123.8 | strong |
| Call | 85300 | 720 | 720 | 921.0 | 83926 | 1177.0 | 86221 | +1535 | -256.0 | strong |
| Call | 85400 | 960 | 960 | 945.8 | 83980 | 1122.0 | 86346 | +1660 | -176.2 | strong |
| Call | 85500 | 6220 | 6220 | 949.9 | 84317 | 1070.3 | 86450 | +1764 | -120.4 | strong |
| Call | 85600 | 600 | 600 | 987.7 | 84542 | 1014.0 | 86588 | +1902 | -26.4 | strong |
| Call | 85700 | 740 | 740 | 825.0 | 84076 | 1007.1 | 86525 | +1839 | -182.1 | strong |
| Call | 85800 | 1280 | 1280 | 667.3 | 83457 | 699.0 | 86467 | +1782 | -31.7 | strong |
| Call | 85900 | 2820 | 2820 | 874.5 | 84514 | 876.5 | 86775 | +2089 | -1.9 | strong |
| Put | 83500 | 17580 | 17412 | 1020.3 | 83960 | 506.4 | 82480 | +2206 | +513.9 | strong |
| Put | 83600 | 920 | 920 | 1114.5 | 83736 | 749.8 | 82486 | +2200 | +364.7 | strong |
| Put | 83700 | 760 | 760 | 1275.2 | 83575 | 579.1 | 82425 | +2261 | +696.1 | strong |
| Put | 83800 | 680 | 680 | 1141.4 | 83932 | 547.5 | 82659 | +2027 | +593.8 | strong |
| Put | 83900 | 980 | 977 | 1090.0 | 83887 | 603.2 | 82810 | +1876 | +486.8 | strong |
| Put | 84000 | 58580 | 58580 | 1131.4 | 84060 | 638.5 | 82869 | +1817 | +492.9 | strong |
| Put | 84100 | 1420 | 1420 | 1122.0 | 84192 | 657.1 | 82978 | +1708 | +464.9 | strong |
| Put | 84200 | 1160 | 1160 | 1274.0 | 84023 | 700.4 | 82926 | +1760 | +573.6 | strong |
| Put | 84300 | 1100 | 1100 | 1387.8 | 84012 | 760.0 | 82912 | +1773 | +627.8 | strong |
| Put | 84400 | 1360 | 1360 | 1456.4 | 83935 | 750.5 | 82944 | +1742 | +705.9 | strong |
| Put | 84500 | 47920 | 47920 | 1442.1 | 83990 | 803.0 | 83058 | +1628 | +639.1 | strong |
| Put | 84600 | 5500 | 5500 | 1280.7 | 84383 | 812.8 | 83319 | +1366 | +468.0 | strong |
| Put | 84700 | 740 | 740 | 1328.0 | 84327 | 867.7 | 83372 | +1314 | +460.3 | strong |
| Put | 84800 | 1380 | 1380 | 1326.7 | 84388 | 917.7 | 83473 | +1212 | +409.0 | strong |
| Put | 84900 | 800 | 800 | 1547.8 | 84083 | 947.5 | 83352 | +1333 | +600.4 | strong |
| Put | 85000 | 35980 | 35980 | 1486.0 | 84290 | 984.4 | 83514 | +1172 | +501.6 | strong |
| Put | 85100 | 1320 | 1320 | 1397.7 | 84552 | 1034.2 | 83702 | +983 | +363.6 | strong |
| Put | 85200 | 1480 | 1480 | 1269.8 | 84744 | 1074.8 | 83930 | +755 | +195.0 | strong |
| Put | 85300 | 1580 | 1580 | 1717.6 | 84201 | 1160.0 | 83582 | +1103 | +557.6 | strong |
| Put | 85400 | 600 | 600 | 1786.0 | 84079 | 1170.5 | 83614 | +1072 | +615.5 | strong |
| Put | 85500 | 1680 | 1680 | 1847.2 | 84125 | 1218.9 | 83653 | +1033 | +628.3 | strong |
| Put | 85600 | 680 | 680 | 1972.9 | 84282 | 1242.4 | 83627 | +1058 | +730.5 | strong |
| Put | 85700 | 820 | 820 | 1981.1 | 84326 | 1321.0 | 83719 | +967 | +660.1 | strong |
| Put | 85800 | 900 | 900 | 1998.8 | 84322 | 1387.5 | 83801 | +884 | +611.3 | strong |
| Put | 85900 | 680 | 680 | 2178.6 | 84342 | 1353.3 | 83721 | +964 | +825.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.11% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 11 | 64% | +0.33% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | +0.06% | -0.53 to +0.47% | 0% of 2 | too few (9/10) |
| weekly | PCR down · call writing · walls same · mid walls | 9 | 33% | -0.05% | -0.70 to +0.77% | 50% of 2 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 6 | 60% | -0.08% | -0.28 to +0.11% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.51% | -0.94 to +0.01% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 5 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 4 | 25% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · near put wall | 3 | 100% | +0.57% | +0.34 to +0.80% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 3 | 100% | +0.41% | +0.01 to +1.08% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.29% | -0.21 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.36% | -0.36 to -0.36% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.48% | -0.48 to -0.48% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.09% | -0.09 to -0.09% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +0.25% | +0.25 to +0.25% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 117 | 63% | +0.10% | up |
| intraday | weekly | writers even · few weak writers | 97 | 71% | +0.21% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 42% | -0.14% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.45% | too few (4/10) |
| intraday | weekly | writers even · weak puts | 5 | 67% | +0.11% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 67% | +0.20% | too few (3/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 10 | 44% | -0.12% | too few (9/10) |
| day | weekly | writers even · few weak writers | 7 | 40% | -0.16% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 100% | +0.25% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 76 | 59% | +0.01% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 56 | 60% | +0.06% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 40 | 96% | +0.53% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 37 | 74% | +0.33% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 16 | 53% | +0.03% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.09% | too few (5/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.47% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.20% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.43% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 50% | -0.30% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.25% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +1.08% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
