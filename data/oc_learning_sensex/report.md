# Sensex option chain pattern log
Updated 2026-12-01 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 101 snapshots over 9 trading days
- 198 patterns logged; 88 different patterns so far

## Latest read (2026-12-01 09:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 2.2 | 84808 | 0.938 | 84600 | 84000 | 88500 | ±1.23% (83768-85848) | 19.61 |
| 2026-12-31 (monthly) | 30.2 | 84810 | 0.977 | 84300 | 84500 | 85000 | ±2.93% (82325-87296) | 12.6 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls same · near put wall`. Seen 3 times before; Sensex was up after it 33% of the time, average -0.61%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 58 times before; Sensex was up after it 71% of the time, average +0.22%. History points to a bull call debit spread, ATM to about the call wall 88500.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 36 times before; Sensex was up after it 68% of the time, average +0.14%. History points to a bull call debit spread, ATM to about the call wall 88500.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.17%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls same · mid walls`. Seen 2 times before; Sensex was up after it 0% of the time, average -0.33%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 69 times before; Sensex was up after it 65% of the time, average +0.11%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 51 times before; Sensex was up after it 70% of the time, average +0.08%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 50% of the time, average +0.06%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 5 times before; Sensex was up after it 40% of the time, average -0.33%. Too few outcomes (5/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 84000, weakest put writers at 85800. Covers 91% of near-money call OI and 94% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83600 | 80320 | 78068 | 729.1 | 83664 | 1316.6 | 84329 | -479 | -587.5 | weak |
| Call | 83700 | 81800 | 77696 | 721.4 | 83735 | 1224.5 | 84421 | -387 | -503.1 | weak |
| Call | 83800 | 62020 | 56801 | 713.0 | 83822 | 1144.3 | 84513 | -295 | -431.3 | weak |
| Call | 83900 | 74060 | 66056 | 713.5 | 83972 | 1063.5 | 84614 | -195 | -350.0 | weak |
| Call | 84000 | 373380 | 286408 | 682.6 | 83961 | 1000.0 | 84683 | -125 | -317.4 | weak |
| Call | 84100 | 150700 | 134777 | 678.3 | 84104 | 922.7 | 84778 | -30 | -244.4 | weak |
| Call | 84200 | 171180 | 157289 | 624.5 | 84086 | 851.6 | 84825 | +16 | -227.1 | weak |
| Call | 84300 | 173240 | 122581 | 597.5 | 84070 | 787.2 | 84898 | +89 | -189.7 | weak |
| Call | 84400 | 151520 | 129208 | 560.7 | 84228 | 723.2 | 84961 | +153 | -162.6 | weak |
| Call | 84500 | 521800 | 445286 | 581.4 | 84439 | 665.0 | 85081 | +273 | -83.6 | medium |
| Call | 84600 | 348300 | 335256 | 573.1 | 84590 | 606.6 | 85173 | +365 | -33.5 | medium |
| Call | 84700 | 321580 | 309054 | 510.2 | 84507 | 554.0 | 85210 | +402 | -43.8 | strong |
| Call | 84800 | 442160 | 430051 | 473.1 | 84571 | 502.7 | 85273 | +465 | -29.6 | strong |
| Call | 84900 | 410960 | 402421 | 428.8 | 84621 | 456.4 | 85329 | +521 | -27.7 | strong |
| Call | 85000 | 1112540 | 1005205 | 374.9 | 84480 | 411.9 | 85375 | +567 | -37.0 | strong |
| Call | 85100 | 317220 | 307841 | 337.8 | 84507 | 369.6 | 85438 | +630 | -31.9 | strong |
| Call | 85200 | 241140 | 233393 | 303.7 | 84477 | 331.1 | 85504 | +696 | -27.4 | strong |
| Call | 85300 | 217260 | 203572 | 276.7 | 84506 | 295.9 | 85577 | +769 | -19.2 | strong |
| Call | 85400 | 169540 | 159840 | 245.5 | 84453 | 263.2 | 85646 | +837 | -17.7 | strong |
| Call | 85500 | 524720 | 476895 | 220.0 | 84428 | 233.6 | 85720 | +912 | -13.6 | strong |
| Call | 85600 | 184160 | 169222 | 188.0 | 84345 | 207.8 | 85788 | +980 | -19.7 | strong |
| Call | 85700 | 186180 | 168224 | 164.1 | 84277 | 182.9 | 85864 | +1056 | -18.9 | strong |
| Call | 85800 | 175480 | 167369 | 145.9 | 84263 | 159.9 | 85946 | +1138 | -14.0 | strong |
| Call | 85900 | 132760 | 119886 | 134.6 | 84291 | 140.7 | 86035 | +1226 | -6.1 | strong |
| Call | 86000 | 788440 | 663770 | 114.0 | 84263 | 123.0 | 86114 | +1306 | -8.9 | strong |
| Put | 83600 | 197380 | 189960 | 435.9 | 84084 | 140.5 | 83164 | +1644 | +295.4 | strong |
| Put | 83700 | 195120 | 184429 | 436.1 | 84138 | 159.9 | 83264 | +1544 | +276.1 | strong |
| Put | 83800 | 272640 | 261234 | 405.5 | 84228 | 181.3 | 83394 | +1414 | +224.2 | strong |
| Put | 83900 | 287660 | 267982 | 465.6 | 84180 | 204.4 | 83434 | +1374 | +261.2 | strong |
| Put | 84000 | 1204180 | 1114045 | 436.1 | 84304 | 230.9 | 83564 | +1244 | +205.2 | strong |
| Put | 84100 | 436220 | 422160 | 540.2 | 84166 | 258.4 | 83560 | +1248 | +281.8 | strong |
| Put | 84200 | 450800 | 442077 | 516.9 | 84311 | 288.9 | 83683 | +1125 | +228.1 | strong |
| Put | 84300 | 363160 | 337717 | 524.4 | 84372 | 322.6 | 83776 | +1032 | +201.8 | strong |
| Put | 84400 | 321820 | 297680 | 513.1 | 84477 | 359.1 | 83887 | +921 | +154.0 | strong |
| Put | 84500 | 842360 | 792589 | 500.6 | 84591 | 398.5 | 83999 | +809 | +102.1 | strong |
| Put | 84600 | 660240 | 655530 | 488.9 | 84700 | 443.3 | 84111 | +697 | +45.6 | strong |
| Put | 84700 | 380380 | 375809 | 551.5 | 84661 | 488.3 | 84148 | +660 | +63.2 | strong |
| Put | 84800 | 344200 | 339839 | 582.6 | 84730 | 537.5 | 84217 | +591 | +45.1 | strong |
| Put | 84900 | 236500 | 232982 | 627.0 | 84757 | 590.8 | 84273 | +535 | +36.2 | strong |
| Put | 85000 | 448160 | 430981 | 680.2 | 84841 | 644.5 | 84320 | +488 | +35.7 | strong |
| Put | 85100 | 62340 | 58723 | 742.1 | 84777 | 700.1 | 84358 | +450 | +42.0 | strong |
| Put | 85200 | 42460 | 39709 | 823.4 | 84691 | 762.1 | 84377 | +432 | +61.3 | strong |
| Put | 85300 | 35100 | 26991 | 872.3 | 84709 | 830.5 | 84428 | +380 | +41.8 | medium |
| Put | 85400 | 24280 | 22769 | 957.1 | 84663 | 894.3 | 84443 | +365 | +62.8 | medium |
| Put | 85500 | 34520 | 33086 | 1072.8 | 84607 | 967.7 | 84427 | +381 | +105.2 | medium |
| Put | 85600 | 8860 | 8404 | 1093.2 | 84733 | 1040.2 | 84507 | +301 | +53.0 | medium |
| Put | 85700 | 6140 | 5250 | 1145.3 | 84733 | 1109.5 | 84555 | +253 | +35.8 | medium |
| Put | 85800 | 7960 | 7214 | 1137.2 | 84964 | 1198.0 | 84663 | +145 | -60.9 | weak |
| Put | 85900 | 1440 | 1260 | 1504.8 | 84492 | 1200.5 | 84395 | +413 | +304.3 | strong |
| Put | 86000 | 27780 | 21516 | 1596.3 | 84538 | 1355.1 | 84404 | +404 | +241.2 | strong |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 83100, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83600 | 660 | 660 | 1790.5 | 83671 | 2076.9 | 85390 | +580 | -286.4 | strong |
| Call | 83700 | 880 | 880 | 1637.0 | 83402 | 2248.8 | 85337 | +527 | -611.9 | strong |
| Call | 83800 | 440 | 440 | 1540.0 | 83472 | 2272.6 | 85340 | +530 | -732.6 | strong |
| Call | 83900 | 660 | 643 | 1490.7 | 83446 | 2315.2 | 85391 | +581 | -824.5 | strong |
| Call | 84000 | 33080 | 33080 | 1725.4 | 83987 | 2150.6 | 85725 | +915 | -425.2 | strong |
| Call | 84100 | 560 | 560 | 1601.3 | 83856 | 2119.2 | 85701 | +891 | -517.8 | strong |
| Call | 84200 | 520 | 516 | 1520.1 | 83724 | 2057.3 | 85720 | +910 | -537.2 | strong |
| Call | 84300 | 440 | 440 | 1582.2 | 83989 | 1890.4 | 85882 | +1072 | -308.2 | strong |
| Call | 84400 | 760 | 760 | 1442.8 | 83790 | 1630.8 | 85843 | +1033 | -188.1 | strong |
| Call | 84500 | 37180 | 37180 | 1381.4 | 83821 | 1765.5 | 85881 | +1071 | -384.1 | strong |
| Call | 84600 | 4860 | 4860 | 1609.2 | 84513 | 1760.0 | 86209 | +1399 | -150.8 | strong |
| Call | 84700 | 620 | 620 | 1283.1 | 83727 | 1669.0 | 85983 | +1173 | -385.9 | strong |
| Call | 84800 | 700 | 700 | 1293.3 | 83935 | 1335.7 | 86093 | +1283 | -42.3 | strong |
| Call | 84900 | 880 | 880 | 1218.4 | 83822 | 1565.8 | 86118 | +1308 | -347.4 | strong |
| Call | 85000 | 17060 | 17060 | 1281.5 | 84018 | 1510.5 | 86281 | +1471 | -229.0 | strong |
| Call | 85100 | 620 | 620 | 990.7 | 83548 | 1508.2 | 86091 | +1281 | -517.6 | strong |
| Call | 85200 | 660 | 660 | 1058.4 | 83769 | 1386.4 | 86258 | +1448 | -328.0 | strong |
| Call | 85300 | 160 | 160 | 1003.2 | 83797 | 1235.2 | 86303 | +1493 | -232.0 | strong |
| Call | 85400 | 420 | 420 | 854.2 | 83301 | 1233.1 | 86254 | +1444 | -378.9 | strong |
| Call | 85500 | 3980 | 3980 | 1067.9 | 84040 | 1211.0 | 86568 | +1758 | -143.0 | strong |
| Call | 85600 | 180 | 180 | 854.8 | 83587 | 1227.0 | 86455 | +1645 | -372.2 | strong |
| Call | 85700 | 720 | 720 | 805.0 | 83472 | 1124.0 | 86505 | +1695 | -319.0 | strong |
| Call | 85800 | 860 | 860 | 785.8 | 83406 | 1013.0 | 86586 | +1776 | -227.3 | strong |
| Call | 85900 | 2380 | 2380 | 759.7 | 83439 | 966.2 | 86660 | +1850 | -206.6 | strong |
| Call | 86000 | 9500 | 9500 | 895.5 | 84122 | 993.2 | 86896 | +2085 | -97.7 | strong |
| Put | 83600 | 980 | 980 | 1422.9 | 83493 | 795.7 | 82177 | +2633 | +627.2 | strong |
| Put | 83700 | 560 | 560 | 1520.5 | 83381 | 835.6 | 82179 | +2631 | +684.9 | strong |
| Put | 83800 | 780 | 780 | 1269.4 | 83916 | 838.4 | 82531 | +2279 | +431.0 | strong |
| Put | 83900 | 420 | 411 | 1462.9 | 83661 | 932.6 | 82437 | +2373 | +530.2 | strong |
| Put | 84000 | 30420 | 30420 | 1237.0 | 84098 | 889.9 | 82763 | +2047 | +347.1 | strong |
| Put | 84100 | 1360 | 1360 | 1427.7 | 83930 | 929.6 | 82672 | +2138 | +498.1 | strong |
| Put | 84200 | 1120 | 1120 | 1335.2 | 84046 | 912.8 | 82865 | +1945 | +422.5 | strong |
| Put | 84300 | 1020 | 1020 | 1572.5 | 83837 | 974.4 | 82728 | +2083 | +598.1 | strong |
| Put | 84400 | 1220 | 1220 | 1645.3 | 83780 | 1000.0 | 82755 | +2055 | +645.2 | strong |
| Put | 84500 | 35920 | 35920 | 1595.8 | 83859 | 1083.5 | 82904 | +1906 | +512.4 | strong |
| Put | 84600 | 1160 | 1160 | 1399.5 | 84333 | 1091.8 | 83200 | +1610 | +307.8 | strong |
| Put | 84700 | 760 | 760 | 1611.4 | 84114 | 1122.8 | 83089 | +1722 | +488.6 | strong |
| Put | 84800 | 920 | 920 | 1608.7 | 84225 | 1149.8 | 83191 | +1619 | +458.9 | strong |
| Put | 84900 | 680 | 680 | 2188.7 | 83272 | 1190.7 | 82711 | +2099 | +998.0 | strong |
| Put | 85000 | 15920 | 15920 | 1673.1 | 84177 | 1279.6 | 83327 | +1483 | +393.5 | strong |
| Put | 85100 | 480 | 480 | 1944.0 | 83826 | 1300.0 | 83156 | +1654 | +644.0 | strong |
| Put | 85200 | 980 | 980 | 1951.1 | 83930 | 1373.2 | 83249 | +1561 | +577.9 | strong |
| Put | 85300 | 1060 | 1060 | 2052.1 | 83824 | 1411.3 | 83248 | +1562 | +640.8 | strong |
| Put | 85400 | 520 | 520 | 1862.7 | 84099 | 1412.5 | 83537 | +1273 | +450.2 | strong |
| Put | 85500 | 2060 | 2060 | 2306.0 | 83634 | 1480.0 | 83194 | +1616 | +826.0 | strong |
| Put | 85600 | 1720 | 1720 | 2077.2 | 84179 | 1546.0 | 83523 | +1287 | +531.3 | strong |
| Put | 85700 | 1140 | 1140 | 2103.4 | 84209 | 1613.2 | 83597 | +1213 | +490.2 | strong |
| Put | 85800 | 1420 | 1420 | 2094.7 | 84242 | 1545.0 | 83705 | +1105 | +549.8 | strong |
| Put | 85900 | 1260 | 1260 | 2178.6 | 84342 | 1819.8 | 83721 | +1089 | +358.8 | strong |
| Put | 86000 | 4660 | 4660 | 2216.4 | 84252 | 1785.0 | 83784 | +1027 | +431.4 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 14 | 100% | +0.52% | +0.52 to +0.52% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put writing · walls same · mid walls | 5 | 40% | +0.17% | -0.64 to +0.97% | 100% of 1 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 5 | 100% | +0.63% | +0.11 to +0.97% | 0% of 1 | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 4 | 25% | -0.04% | -0.44 to +0.97% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 33% | -0.61% | -0.94 to +0.01% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 3 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 50% | -0.24% | -1.15 to +0.66% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls same · near put wall | 3 | 100% | +0.24% | +0.03 to +0.47% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.33% | -0.40 to -0.26% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 0% | -0.70% | -0.70 to -0.70% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 0% | -0.95% | -0.95 to -0.95% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 1 | 100% | +0.25% | +0.25 to +0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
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
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.25% | -0.25 to -0.25% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.25% | -0.25 to -0.25% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 70 | 65% | +0.11% | up |
| intraday | weekly | writers even · few weak writers | 59 | 71% | +0.22% | up |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers | 16 | 20% | -0.31% | down |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 6 | 17% | +0.06% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · weak puts | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | writers even · weak puts | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 7 | 50% | +0.06% | too few (6/10) |
| day | weekly | writers even · few weak writers | 5 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.25% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 52 | 70% | +0.08% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 37 | 68% | +0.14% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 22 | 86% | +0.62% | too few (7/10) |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 18 | 53% | +0.20% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 10 | 22% | -0.11% | too few (9/10) |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 6 | 40% | -0.33% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.25% | too few (1/10) |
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
