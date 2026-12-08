# Sensex option chain pattern log
Updated 2026-12-08 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 163 snapshots over 13 trading days
- 321 patterns logged; 118 different patterns so far

## Latest read (2026-12-08 12:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 2.1 | 84865 | 0.995 | 84700 | 80000 | 88000 | ±1.08% (83946-85784) | 17.87 |
| 2026-12-31 (monthly) | 23.1 | 84865 | 0.995 | 84500 | 84000 | 85000 | ±2.83% (82466-87264) | 13.81 |

- **Weekly, last 30 min**: `PCR down · call writing · walls same · mid walls`. Seen 6 times before; Sensex was up after it 50% of the time, average +0.01%. Too few outcomes (6/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 92 times before; Sensex was up after it 74% of the time, average +0.24%. History points to a bull call debit spread, ATM to about the call wall 88000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 51 times before; Sensex was up after it 63% of the time, average +0.09%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.46%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 40% of the time, average -0.16%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · call writing · walls same · near call wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.80%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 112 times before; Sensex was up after it 64% of the time, average +0.12%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 71 times before; Sensex was up after it 62% of the time, average +0.04%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls up · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 9 times before; Sensex was up after it 44% of the time, average -0.10%. Too few outcomes (9/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 6 times before; Sensex was up after it 50% of the time, average -0.26%. Too few outcomes (6/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 86000, strongest put writers at 84000; weakest call writers at 84500, weakest put writers at 85200. Covers 76% of near-money call OI and 76% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83600 | 64820 | 15184 | 734.4 | 83817 | 1464.0 | 84334 | -531 | -729.6 | weak |
| Call | 83700 | 54080 | 16549 | 705.3 | 83871 | 1348.7 | 84405 | -460 | -643.4 | weak |
| Call | 83800 | 60640 | 26344 | 625.5 | 83827 | 1302.4 | 84426 | -439 | -676.9 | weak |
| Call | 83900 | 69860 | 49520 | 593.1 | 83877 | 1185.0 | 84493 | -372 | -591.9 | weak |
| Call | 84000 | 310920 | 187982 | 599.1 | 83977 | 1106.5 | 84599 | -266 | -507.4 | weak |
| Call | 84100 | 87040 | 50621 | 635.6 | 84142 | 1022.0 | 84736 | -129 | -386.4 | weak |
| Call | 84200 | 93380 | 63011 | 557.4 | 84100 | 946.9 | 84757 | -108 | -389.5 | weak |
| Call | 84300 | 126080 | 83736 | 542.2 | 84216 | 871.8 | 84842 | -23 | -329.6 | weak |
| Call | 84400 | 179380 | 157222 | 573.5 | 84477 | 795.0 | 84974 | +109 | -221.5 | weak |
| Call | 84500 | 437560 | 365029 | 492.4 | 84451 | 731.5 | 84992 | +127 | -239.1 | weak |
| Call | 84600 | 272800 | 255915 | 475.4 | 84566 | 665.8 | 85075 | +210 | -190.4 | medium |
| Call | 84700 | 254720 | 232895 | 445.3 | 84582 | 601.2 | 85145 | +280 | -156.0 | medium |
| Call | 84800 | 379980 | 326077 | 450.4 | 84668 | 544.5 | 85250 | +385 | -94.0 | strong |
| Call | 84900 | 346960 | 308180 | 430.3 | 84749 | 487.0 | 85330 | +465 | -56.7 | strong |
| Call | 85000 | 912080 | 727797 | 342.8 | 84565 | 437.2 | 85343 | +478 | -94.4 | strong |
| Call | 85100 | 473320 | 442593 | 392.1 | 84824 | 388.0 | 85492 | +627 | +4.1 | strong |
| Call | 85200 | 584420 | 544330 | 346.7 | 84812 | 345.1 | 85547 | +682 | +1.6 | strong |
| Call | 85300 | 405840 | 359393 | 287.9 | 84754 | 304.4 | 85588 | +723 | -16.5 | strong |
| Call | 85400 | 336740 | 293602 | 247.0 | 84726 | 266.2 | 85647 | +782 | -19.2 | strong |
| Call | 85500 | 697480 | 545589 | 195.2 | 84584 | 231.9 | 85695 | +830 | -36.7 | strong |
| Call | 85600 | 268600 | 219908 | 175.2 | 84640 | 200.5 | 85775 | +910 | -25.3 | strong |
| Call | 85700 | 263700 | 210688 | 146.9 | 84654 | 171.7 | 85847 | +982 | -24.8 | strong |
| Call | 85800 | 261780 | 210626 | 127.3 | 84643 | 147.5 | 85927 | +1062 | -20.2 | strong |
| Call | 85900 | 227860 | 159955 | 93.2 | 84466 | 125.6 | 85993 | +1128 | -32.4 | strong |
| Call | 86000 | 1122640 | 853782 | 83.5 | 84542 | 107.2 | 86084 | +1219 | -23.7 | strong |
| Call | 86100 | 229940 | 171834 | 59.4 | 84336 | 89.7 | 86159 | +1294 | -30.2 | strong |
| Put | 83600 | 335920 | 160324 | 280.4 | 84174 | 85.0 | 83320 | +1545 | +195.3 | strong |
| Put | 83700 | 366860 | 196596 | 280.9 | 84312 | 97.4 | 83419 | +1446 | +183.5 | strong |
| Put | 83800 | 369900 | 255884 | 331.0 | 84238 | 111.9 | 83469 | +1396 | +219.1 | strong |
| Put | 83900 | 369720 | 269343 | 355.1 | 84287 | 127.0 | 83545 | +1320 | +228.1 | strong |
| Put | 84000 | 1242540 | 1026456 | 328.4 | 84404 | 144.9 | 83672 | +1193 | +183.4 | strong |
| Put | 84100 | 356320 | 311741 | 341.8 | 84448 | 163.8 | 83758 | +1107 | +178.1 | strong |
| Put | 84200 | 335800 | 290637 | 341.9 | 84506 | 186.6 | 83858 | +1007 | +155.4 | strong |
| Put | 84300 | 342740 | 324582 | 306.7 | 84657 | 211.0 | 83993 | +872 | +95.7 | strong |
| Put | 84400 | 549620 | 524490 | 322.3 | 84707 | 239.7 | 84078 | +787 | +82.6 | strong |
| Put | 84500 | 920880 | 881397 | 344.3 | 84736 | 270.5 | 84156 | +709 | +73.8 | strong |
| Put | 84600 | 445720 | 436961 | 373.4 | 84761 | 306.1 | 84227 | +638 | +67.3 | strong |
| Put | 84700 | 393800 | 386674 | 389.4 | 84824 | 342.6 | 84311 | +554 | +46.9 | strong |
| Put | 84800 | 368580 | 361820 | 396.7 | 84888 | 384.8 | 84403 | +462 | +11.9 | strong |
| Put | 84900 | 289460 | 284503 | 399.8 | 84941 | 431.6 | 84500 | +365 | -31.9 | medium |
| Put | 85000 | 663740 | 639345 | 450.8 | 84942 | 479.6 | 84549 | +316 | -28.8 | medium |
| Put | 85100 | 260440 | 258969 | 454.3 | 85014 | 530.4 | 84646 | +219 | -76.1 | medium |
| Put | 85200 | 210480 | 209262 | 492.0 | 85030 | 585.4 | 84708 | +157 | -93.4 | weak |
| Put | 85300 | 86580 | 82933 | 546.1 | 85023 | 644.5 | 84754 | +111 | -98.4 | weak |
| Put | 85400 | 41900 | 40188 | 618.8 | 85002 | 706.5 | 84781 | +84 | -87.8 | weak |
| Put | 85500 | 75960 | 65789 | 723.6 | 84947 | 770.1 | 84776 | +89 | -46.5 | weak |
| Put | 85600 | 21380 | 20939 | 720.9 | 85034 | 840.0 | 84879 | -14 | -119.1 | weak |
| Put | 85700 | 14600 | 14139 | 800.9 | 85020 | 911.0 | 84899 | -34 | -110.1 | weak |
| Put | 85800 | 10980 | 10278 | 851.6 | 85040 | 986.5 | 84948 | -83 | -134.9 | weak |
| Put | 85900 | 6940 | 6491 | 967.9 | 84994 | 1064.8 | 84932 | -67 | -97.0 | weak |
| Put | 86000 | 69700 | 54554 | 1210.1 | 84814 | 1148.3 | 84790 | +75 | +61.8 | weak |
| Put | 86100 | 3660 | 3518 | 1084.4 | 85048 | 1238.0 | 85016 | -151 | -153.6 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 83000, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +468 | -642.7 | strong |
| Call | 83700 | 1060 | 1060 | 1561.7 | 83545 | 2343.0 | 85262 | +397 | -781.3 | strong |
| Call | 83800 | 640 | 640 | 1472.3 | 83474 | 2215.0 | 85272 | +407 | -742.7 | strong |
| Call | 83900 | 1460 | 1452 | 1507.8 | 83755 | 2118.9 | 85408 | +543 | -611.0 | strong |
| Call | 84000 | 53460 | 53460 | 1559.3 | 83927 | 2028.7 | 85559 | +694 | -469.3 | strong |
| Call | 84100 | 980 | 980 | 1525.9 | 84032 | 1754.5 | 85626 | +761 | -228.6 | strong |
| Call | 84200 | 2160 | 2157 | 1599.0 | 84163 | 2034.2 | 85799 | +934 | -435.2 | strong |
| Call | 84300 | 720 | 720 | 1381.2 | 83947 | 1900.0 | 85681 | +816 | -518.8 | strong |
| Call | 84400 | 840 | 840 | 1346.3 | 83821 | 1782.0 | 85746 | +881 | -435.7 | strong |
| Call | 84500 | 48780 | 48780 | 1361.7 | 83933 | 1687.2 | 85862 | +997 | -325.6 | strong |
| Call | 84600 | 5960 | 5960 | 1482.2 | 84373 | 1678.2 | 86082 | +1217 | -196.1 | strong |
| Call | 84700 | 660 | 660 | 1224.6 | 84108 | 1375.1 | 85925 | +1060 | -150.5 | strong |
| Call | 84800 | 540 | 540 | 1281.8 | 84378 | 1535.0 | 86082 | +1217 | -253.2 | strong |
| Call | 84900 | 1020 | 1020 | 1190.7 | 84289 | 1464.4 | 86091 | +1226 | -273.7 | strong |
| Call | 85000 | 34940 | 34940 | 1145.4 | 83962 | 1379.4 | 86145 | +1280 | -234.0 | strong |
| Call | 85100 | 940 | 940 | 1180.9 | 84543 | 1341.0 | 86281 | +1416 | -160.1 | strong |
| Call | 85200 | 720 | 720 | 1056.2 | 84385 | 1268.8 | 86256 | +1391 | -212.6 | strong |
| Call | 85300 | 640 | 640 | 888.8 | 83825 | 1205.8 | 86189 | +1324 | -317.0 | strong |
| Call | 85400 | 860 | 860 | 910.6 | 83839 | 1166.7 | 86311 | +1446 | -256.1 | strong |
| Call | 85500 | 5640 | 5640 | 937.8 | 84278 | 1108.2 | 86438 | +1573 | -170.4 | strong |
| Call | 85600 | 480 | 480 | 977.5 | 84494 | 1078.8 | 86578 | +1713 | -101.2 | strong |
| Call | 85700 | 760 | 760 | 825.0 | 84076 | 1032.2 | 86525 | +1660 | -207.2 | strong |
| Call | 85800 | 1280 | 1280 | 667.3 | 83457 | 699.0 | 86467 | +1602 | -31.7 | strong |
| Call | 85900 | 4340 | 4340 | 878.8 | 84468 | 924.5 | 86779 | +1914 | -45.7 | strong |
| Call | 86000 | 14480 | 14480 | 765.5 | 84045 | 884.0 | 86766 | +1901 | -118.5 | strong |
| Call | 86100 | 440 | 440 | 661.1 | 83881 | 568.0 | 86761 | +1896 | +93.1 | strong |
| Put | 83600 | 920 | 920 | 1114.5 | 83736 | 749.8 | 82486 | +2379 | +364.7 | strong |
| Put | 83700 | 740 | 740 | 1295.1 | 83540 | 503.4 | 82405 | +2460 | +791.8 | strong |
| Put | 83800 | 660 | 660 | 1159.4 | 83902 | 560.0 | 82641 | +2224 | +599.4 | strong |
| Put | 83900 | 1020 | 1017 | 1090.0 | 83887 | 603.2 | 82810 | +2055 | +486.8 | strong |
| Put | 84000 | 57560 | 57560 | 1147.8 | 84035 | 613.3 | 82852 | +2013 | +534.5 | strong |
| Put | 84100 | 1400 | 1400 | 1142.0 | 84171 | 630.8 | 82958 | +1907 | +511.3 | strong |
| Put | 84200 | 1140 | 1140 | 1283.9 | 84011 | 689.5 | 82916 | +1949 | +594.4 | strong |
| Put | 84300 | 1100 | 1100 | 1400.8 | 83996 | 696.1 | 82899 | +1966 | +704.6 | strong |
| Put | 84400 | 1320 | 1320 | 1479.6 | 83906 | 751.2 | 82920 | +1945 | +728.4 | strong |
| Put | 84500 | 45320 | 45320 | 1481.1 | 83947 | 790.3 | 83019 | +1846 | +690.8 | strong |
| Put | 84600 | 5540 | 5540 | 1290.9 | 84372 | 751.1 | 83309 | +1556 | +539.8 | strong |
| Put | 84700 | 720 | 720 | 1369.0 | 84284 | 865.0 | 83331 | +1534 | +504.0 | strong |
| Put | 84800 | 1460 | 1460 | 1344.1 | 84375 | 890.0 | 83456 | +1409 | +454.1 | strong |
| Put | 84900 | 740 | 740 | 1613.8 | 84012 | 934.3 | 83286 | +1579 | +679.5 | strong |
| Put | 85000 | 35960 | 35960 | 1494.9 | 84283 | 969.6 | 83505 | +1360 | +525.2 | strong |
| Put | 85100 | 1380 | 1380 | 1402.5 | 84550 | 1019.5 | 83697 | +1168 | +383.0 | strong |
| Put | 85200 | 2560 | 2560 | 1269.8 | 84744 | 1040.0 | 83930 | +935 | +229.8 | strong |
| Put | 85300 | 1780 | 1780 | 1717.6 | 84201 | 1087.1 | 83582 | +1283 | +630.5 | strong |
| Put | 85400 | 640 | 640 | 1786.0 | 84079 | 1151.1 | 83614 | +1251 | +634.9 | strong |
| Put | 85500 | 1980 | 1980 | 1847.2 | 84125 | 1190.0 | 83653 | +1212 | +657.2 | strong |
| Put | 85600 | 900 | 900 | 1972.9 | 84282 | 1177.5 | 83627 | +1238 | +795.4 | strong |
| Put | 85700 | 860 | 860 | 1981.1 | 84326 | 1267.9 | 83719 | +1146 | +713.2 | strong |
| Put | 85800 | 1000 | 1000 | 1998.8 | 84322 | 1317.3 | 83801 | +1064 | +681.5 | strong |
| Put | 85900 | 700 | 700 | 2178.6 | 84342 | 1367.2 | 83721 | +1144 | +811.5 | strong |
| Put | 86000 | 2120 | 2120 | 2047.1 | 84342 | 1460.5 | 83953 | +912 | +586.6 | strong |
| Put | 86100 | 520 | 520 | 2171.9 | 84425 | 1517.0 | 83928 | +937 | +654.9 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.09% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 11 | 64% | +0.33% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | +0.11% | -0.32 to +0.47% | 0% of 2 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 7 | 50% | +0.01% | -0.70 to +0.77% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.44% | -0.94 to +0.01% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 5 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 4 | 25% | -0.19% | -0.95 to +0.44% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 3 | 67% | +0.03% | -0.07 to +0.11% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 3 | 100% | +0.48% | +0.15 to +1.08% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 2 | 100% | +0.57% | +0.34 to +0.80% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.27% | -0.27 to -0.27% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.23% | +0.23 to +0.23% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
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
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 113 | 64% | +0.12% | up |
| intraday | weekly | writers even · few weak writers | 93 | 74% | +0.24% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 42% | -0.14% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.29% | too few (4/10) |
| intraday | weekly | writers even · weak puts | 5 | 67% | +0.11% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 67% | +0.27% | too few (3/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 10 | 44% | -0.10% | too few (9/10) |
| day | weekly | writers even · few weak writers | 7 | 40% | -0.16% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 100% | +0.46% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 72 | 62% | +0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 52 | 63% | +0.09% | no clear direction |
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
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.27% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.22% | too few (3/10) |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 50% | -0.26% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.46% | too few (1/10) |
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
