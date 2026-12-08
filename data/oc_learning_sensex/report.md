# Sensex option chain pattern log
Updated 2026-12-08 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 165 snapshots over 13 trading days
- 325 patterns logged; 119 different patterns so far

## Latest read (2026-12-08 13:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 2.1 | 84764 | 0.877 | 84700 | 80000 | 88000 | ±1.05% (83874-85655) | 17.44 |
| 2026-12-31 (monthly) | 23.1 | 84764 | 1.028 | 84500 | 84000 | 85000 | ±2.75% (82430-87099) | 13.45 |

- **Weekly, last 30 min**: `PCR down · call writing · walls same · mid walls`. Seen 8 times before; Sensex was up after it 38% of the time, average -0.03%. Too few outcomes (8/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 94 times before; Sensex was up after it 72% of the time, average +0.22%. History points to a bull call debit spread, ATM to about the call wall 88000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 53 times before; Sensex was up after it 61% of the time, average +0.07%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.46%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 40% of the time, average -0.16%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR up · unwinding · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 114 times before; Sensex was up after it 63% of the time, average +0.11%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 73 times before; Sensex was up after it 60% of the time, average +0.02%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR flat · put writing · walls up · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 9 times before; Sensex was up after it 44% of the time, average -0.11%. Too few outcomes (9/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 6 times before; Sensex was up after it 50% of the time, average -0.28%. Too few outcomes (6/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 86000, strongest put writers at 84000; weakest call writers at 84000, weakest put writers at 85100. Covers 78% of near-money call OI and 76% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83500 | 119740 | 19899 | 875.5 | 83945 | 1413.7 | 84376 | -389 | -538.1 | weak |
| Call | 83600 | 62580 | 14659 | 734.4 | 83817 | 1332.3 | 84334 | -430 | -597.9 | weak |
| Call | 83700 | 53140 | 16345 | 709.3 | 83877 | 1241.6 | 84409 | -355 | -532.3 | weak |
| Call | 83800 | 63340 | 29044 | 683.3 | 83919 | 1173.6 | 84483 | -281 | -490.3 | weak |
| Call | 83900 | 72480 | 52140 | 621.0 | 83925 | 1075.0 | 84521 | -243 | -454.1 | weak |
| Call | 84000 | 299480 | 181066 | 599.1 | 83977 | 992.0 | 84599 | -165 | -392.9 | weak |
| Call | 84100 | 93300 | 56881 | 668.7 | 84213 | 917.0 | 84769 | +4 | -248.3 | weak |
| Call | 84200 | 99560 | 69191 | 589.8 | 84166 | 842.6 | 84790 | +25 | -252.9 | weak |
| Call | 84300 | 128480 | 86136 | 550.3 | 84233 | 769.4 | 84850 | +86 | -219.1 | weak |
| Call | 84400 | 176320 | 154696 | 574.6 | 84479 | 698.4 | 84975 | +210 | -123.8 | medium |
| Call | 84500 | 467240 | 396754 | 507.8 | 84484 | 638.3 | 85008 | +243 | -130.5 | medium |
| Call | 84600 | 289460 | 272739 | 482.3 | 84580 | 573.8 | 85082 | +318 | -91.4 | medium |
| Call | 84700 | 341740 | 319915 | 476.4 | 84645 | 516.6 | 85176 | +412 | -40.3 | strong |
| Call | 84800 | 497520 | 443617 | 460.7 | 84702 | 463.2 | 85261 | +496 | -2.5 | strong |
| Call | 84900 | 430120 | 391340 | 430.3 | 84758 | 410.2 | 85330 | +566 | +20.0 | strong |
| Call | 85000 | 1152000 | 967717 | 352.3 | 84621 | 364.3 | 85352 | +588 | -12.0 | strong |
| Call | 85100 | 517880 | 487706 | 384.3 | 84817 | 320.6 | 85484 | +720 | +63.7 | strong |
| Call | 85200 | 634480 | 594390 | 341.1 | 84808 | 279.4 | 85541 | +777 | +61.7 | strong |
| Call | 85300 | 412500 | 367740 | 285.3 | 84754 | 243.8 | 85585 | +821 | +41.5 | strong |
| Call | 85400 | 351160 | 313502 | 240.2 | 84733 | 209.7 | 85640 | +876 | +30.6 | strong |
| Call | 85500 | 788600 | 636905 | 193.0 | 84610 | 180.0 | 85693 | +929 | +13.0 | strong |
| Call | 85600 | 328820 | 280128 | 171.6 | 84670 | 152.7 | 85772 | +1007 | +18.9 | strong |
| Call | 85700 | 276220 | 224403 | 145.5 | 84663 | 130.2 | 85846 | +1081 | +15.3 | strong |
| Call | 85800 | 291720 | 241218 | 124.7 | 84660 | 108.5 | 85925 | +1160 | +16.1 | strong |
| Call | 85900 | 248900 | 180995 | 92.9 | 84501 | 90.3 | 85993 | +1229 | +2.6 | strong |
| Call | 86000 | 1245640 | 976782 | 83.7 | 84574 | 75.9 | 86084 | +1319 | +7.8 | strong |
| Put | 83500 | 960880 | 595537 | 172.3 | 84492 | 80.7 | 83328 | +1437 | +91.6 | strong |
| Put | 83600 | 331000 | 157976 | 280.4 | 84174 | 93.2 | 83320 | +1445 | +187.1 | strong |
| Put | 83700 | 356620 | 193662 | 276.0 | 84325 | 107.5 | 83424 | +1340 | +168.4 | strong |
| Put | 83800 | 344840 | 238795 | 330.2 | 84240 | 123.2 | 83470 | +1295 | +207.1 | strong |
| Put | 83900 | 356940 | 260032 | 355.1 | 84287 | 140.6 | 83545 | +1219 | +214.5 | strong |
| Put | 84000 | 1143740 | 944838 | 328.4 | 84404 | 160.9 | 83672 | +1093 | +167.5 | strong |
| Put | 84100 | 322480 | 282135 | 341.8 | 84448 | 182.3 | 83758 | +1006 | +159.5 | strong |
| Put | 84200 | 305660 | 264551 | 341.9 | 84506 | 207.4 | 83858 | +906 | +134.6 | strong |
| Put | 84300 | 407020 | 388862 | 294.6 | 84676 | 234.4 | 84005 | +759 | +60.2 | strong |
| Put | 84400 | 463600 | 442403 | 322.3 | 84707 | 266.8 | 84078 | +687 | +55.5 | strong |
| Put | 84500 | 867120 | 829942 | 344.3 | 84736 | 302.9 | 84156 | +609 | +41.5 | strong |
| Put | 84600 | 407260 | 399257 | 373.4 | 84761 | 340.4 | 84227 | +538 | +33.1 | strong |
| Put | 84700 | 390340 | 383441 | 389.2 | 84823 | 382.2 | 84311 | +454 | +7.0 | strong |
| Put | 84800 | 370140 | 363796 | 398.8 | 84880 | 427.2 | 84401 | +363 | -28.4 | medium |
| Put | 84900 | 228320 | 224410 | 399.8 | 84941 | 476.4 | 84500 | +264 | -76.6 | medium |
| Put | 85000 | 551500 | 531230 | 450.8 | 84942 | 530.0 | 84549 | +215 | -79.2 | medium |
| Put | 85100 | 216920 | 215711 | 454.8 | 85012 | 585.1 | 84645 | +119 | -130.4 | weak |
| Put | 85200 | 200540 | 199380 | 492.0 | 85030 | 642.5 | 84708 | +56 | -150.5 | weak |
| Put | 85300 | 79740 | 76381 | 546.1 | 85023 | 705.6 | 84754 | +11 | -159.5 | weak |
| Put | 85400 | 38660 | 37081 | 618.8 | 85002 | 777.4 | 84781 | -17 | -158.6 | weak |
| Put | 85500 | 74180 | 64264 | 723.8 | 84946 | 844.1 | 84776 | -12 | -120.3 | weak |
| Put | 85600 | 21260 | 20845 | 725.0 | 85026 | 915.5 | 84875 | -111 | -190.5 | weak |
| Put | 85700 | 14780 | 14364 | 808.6 | 85006 | 972.6 | 84891 | -127 | -164.1 | weak |
| Put | 85800 | 9920 | 9286 | 851.6 | 85040 | 1050.7 | 84948 | -184 | -199.0 | weak |
| Put | 85900 | 7060 | 6643 | 974.2 | 84985 | 1131.5 | 84926 | -161 | -157.2 | weak |
| Put | 86000 | 78860 | 63714 | 1205.7 | 84814 | 1228.0 | 84794 | -30 | -22.3 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 83100, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83500 | 15140 | 15095 | 1918.9 | 83836 | 2401.7 | 85419 | +654 | -482.8 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +569 | -642.7 | strong |
| Call | 83700 | 1060 | 1060 | 1561.7 | 83545 | 2277.4 | 85262 | +497 | -715.8 | strong |
| Call | 83800 | 640 | 640 | 1472.3 | 83474 | 2180.2 | 85272 | +508 | -707.9 | strong |
| Call | 83900 | 1440 | 1432 | 1507.8 | 83755 | 2181.7 | 85408 | +643 | -673.9 | strong |
| Call | 84000 | 53440 | 53440 | 1559.5 | 83927 | 1930.0 | 85560 | +795 | -370.5 | strong |
| Call | 84100 | 1000 | 1000 | 1544.9 | 84066 | 1943.7 | 85645 | +880 | -398.8 | strong |
| Call | 84200 | 2160 | 2157 | 1599.0 | 84163 | 1942.2 | 85799 | +1035 | -343.2 | strong |
| Call | 84300 | 740 | 740 | 1391.0 | 83969 | 1741.0 | 85691 | +927 | -350.1 | strong |
| Call | 84400 | 860 | 860 | 1356.2 | 83846 | 1773.3 | 85756 | +992 | -417.1 | strong |
| Call | 84500 | 45720 | 45720 | 1361.7 | 83933 | 1632.2 | 85862 | +1097 | -270.6 | strong |
| Call | 84600 | 5880 | 5880 | 1482.6 | 84374 | 1609.0 | 86083 | +1318 | -126.4 | strong |
| Call | 84700 | 660 | 660 | 1232.0 | 84128 | 1470.0 | 85932 | +1168 | -238.0 | strong |
| Call | 84800 | 640 | 640 | 1334.0 | 84472 | 1420.5 | 86134 | +1370 | -86.4 | strong |
| Call | 84900 | 1080 | 1080 | 1207.8 | 84323 | 1427.3 | 86108 | +1343 | -219.5 | strong |
| Call | 85000 | 34800 | 34800 | 1146.3 | 83966 | 1335.9 | 86146 | +1382 | -189.6 | strong |
| Call | 85100 | 980 | 980 | 1184.9 | 84552 | 1277.3 | 86285 | +1520 | -92.4 | strong |
| Call | 85200 | 820 | 820 | 1080.3 | 84444 | 1211.7 | 86280 | +1516 | -131.4 | strong |
| Call | 85300 | 660 | 660 | 900.0 | 83857 | 1257.3 | 86200 | +1436 | -357.3 | strong |
| Call | 85400 | 800 | 800 | 910.6 | 83839 | 1162.3 | 86311 | +1546 | -251.7 | strong |
| Call | 85500 | 5660 | 5660 | 938.5 | 84280 | 1061.7 | 86438 | +1674 | -123.2 | strong |
| Call | 85600 | 480 | 480 | 981.9 | 84506 | 1080.8 | 86582 | +1817 | -99.0 | strong |
| Call | 85700 | 740 | 740 | 825.0 | 84076 | 1007.1 | 86525 | +1761 | -182.1 | strong |
| Call | 85800 | 1280 | 1280 | 667.3 | 83457 | 699.0 | 86467 | +1703 | -31.7 | strong |
| Call | 85900 | 2820 | 2820 | 874.5 | 84514 | 851.5 | 86775 | +2010 | +23.1 | strong |
| Call | 86000 | 13820 | 13820 | 765.5 | 84045 | 833.2 | 86766 | +2001 | -67.7 | strong |
| Put | 83500 | 18020 | 17848 | 1020.3 | 83960 | 518.3 | 82480 | +2285 | +502.0 | strong |
| Put | 83600 | 920 | 920 | 1114.5 | 83736 | 749.8 | 82486 | +2279 | +364.7 | strong |
| Put | 83700 | 760 | 760 | 1275.2 | 83575 | 536.9 | 82425 | +2340 | +738.3 | strong |
| Put | 83800 | 680 | 680 | 1141.4 | 83932 | 547.5 | 82659 | +2106 | +593.8 | strong |
| Put | 83900 | 980 | 977 | 1090.0 | 83887 | 603.2 | 82810 | +1954 | +486.8 | strong |
| Put | 84000 | 59480 | 59480 | 1131.4 | 84060 | 652.4 | 82869 | +1896 | +479.0 | strong |
| Put | 84100 | 1360 | 1360 | 1142.0 | 84171 | 628.4 | 82958 | +1806 | +513.7 | strong |
| Put | 84200 | 1140 | 1140 | 1283.9 | 84011 | 693.1 | 82916 | +1848 | +590.7 | strong |
| Put | 84300 | 1120 | 1120 | 1387.8 | 84012 | 676.0 | 82912 | +1852 | +711.8 | strong |
| Put | 84400 | 1360 | 1360 | 1456.4 | 83935 | 750.5 | 82944 | +1821 | +705.9 | strong |
| Put | 84500 | 45440 | 45440 | 1476.9 | 83952 | 800.0 | 83023 | +1741 | +676.9 | strong |
| Put | 84600 | 5640 | 5640 | 1280.7 | 84383 | 787.1 | 83319 | +1445 | +493.6 | strong |
| Put | 84700 | 720 | 720 | 1340.8 | 84317 | 847.1 | 83359 | +1405 | +493.6 | strong |
| Put | 84800 | 1320 | 1320 | 1344.1 | 84375 | 914.3 | 83456 | +1309 | +429.8 | strong |
| Put | 84900 | 740 | 740 | 1595.0 | 84035 | 980.0 | 83305 | +1459 | +615.0 | strong |
| Put | 85000 | 36040 | 36040 | 1493.6 | 84284 | 999.2 | 83506 | +1258 | +494.4 | strong |
| Put | 85100 | 1380 | 1380 | 1402.5 | 84550 | 957.1 | 83697 | +1067 | +445.4 | strong |
| Put | 85200 | 1580 | 1580 | 1269.8 | 84744 | 1090.1 | 83930 | +834 | +179.7 | strong |
| Put | 85300 | 1580 | 1580 | 1717.6 | 84201 | 1162.2 | 83582 | +1182 | +555.4 | strong |
| Put | 85400 | 600 | 600 | 1786.0 | 84079 | 1200.7 | 83614 | +1150 | +585.3 | strong |
| Put | 85500 | 1740 | 1740 | 1847.2 | 84125 | 1256.9 | 83653 | +1112 | +590.3 | strong |
| Put | 85600 | 680 | 680 | 1972.9 | 84282 | 1242.4 | 83627 | +1137 | +730.5 | strong |
| Put | 85700 | 860 | 860 | 1981.1 | 84326 | 1267.9 | 83719 | +1045 | +713.2 | strong |
| Put | 85800 | 900 | 900 | 1998.8 | 84322 | 1387.5 | 83801 | +963 | +611.3 | strong |
| Put | 85900 | 680 | 680 | 2178.6 | 84342 | 1353.3 | 83721 | +1043 | +825.2 | strong |
| Put | 86000 | 2440 | 2440 | 1973.7 | 84399 | 1496.8 | 84026 | +738 | +476.9 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 11 | 64% | +0.33% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 9 | 38% | -0.03% | -0.70 to +0.77% | 50% of 2 | too few (8/10) |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | +0.08% | -0.44 to +0.47% | 0% of 2 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.48% | -0.94 to +0.01% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 5 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 4 | 50% | -0.05% | -0.19 to +0.11% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 4 | 25% | -0.22% | -0.95 to +0.44% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 3 | 100% | +0.45% | +0.11 to +1.08% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 2 | 100% | +0.57% | +0.34 to +0.80% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.34% | -0.12 to +0.80% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.27% | -0.27 to -0.27% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.39% | -0.39 to -0.39% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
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
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 115 | 63% | +0.11% | up |
| intraday | weekly | writers even · few weak writers | 95 | 72% | +0.22% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 42% | -0.14% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.38% | too few (4/10) |
| intraday | weekly | writers even · weak puts | 5 | 67% | +0.11% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 67% | +0.23% | too few (3/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 10 | 44% | -0.11% | too few (9/10) |
| day | weekly | writers even · few weak writers | 7 | 40% | -0.16% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 100% | +0.34% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 74 | 60% | +0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 54 | 61% | +0.07% | no clear direction |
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
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.23% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.34% | too few (3/10) |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 50% | -0.28% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.34% | too few (1/10) |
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
