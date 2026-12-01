# Sensex option chain pattern log
Updated 2026-12-01 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 111 snapshots over 9 trading days
- 218 patterns logged; 97 different patterns so far

## Latest read (2026-12-01 14:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 2.0 | 84576 | 0.743 | 84500 | 84000 | 85000 | ±1.11% (83636-85516) | 18.62 |
| 2026-12-31 (monthly) | 30.0 | 84576 | 1.013 | 84500 | 84500 | 85000 | ±3.3% (81788-87364) | 14.23 |

- **Weekly, last 30 min**: `PCR down · put writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 68 times before; Sensex was up after it 69% of the time, average +0.19%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 46 times before; Sensex was up after it 66% of the time, average +0.12%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.17%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR down · call writing · walls up · near put wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.04%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 79 times before; Sensex was up after it 64% of the time, average +0.11%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 61 times before; Sensex was up after it 68% of the time, average +0.08%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 50% of the time, average +0.02%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 5 times before; Sensex was up after it 40% of the time, average -0.38%. Too few outcomes (5/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 84000, weakest put writers at 86000. Covers 94% of near-money call OI and 96% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83400 | 45840 | 44808 | 794.3 | 83584 | 1359.9 | 84194 | -382 | -565.6 | weak |
| Call | 83500 | 128360 | 111413 | 815.1 | 83740 | 1228.8 | 84315 | -261 | -413.7 | weak |
| Call | 83600 | 80280 | 78182 | 747.9 | 83714 | 1119.3 | 84348 | -228 | -371.4 | weak |
| Call | 83700 | 81080 | 77350 | 740.3 | 83793 | 1046.0 | 84440 | -136 | -305.8 | weak |
| Call | 83800 | 57560 | 53595 | 753.3 | 83949 | 974.2 | 84553 | -23 | -220.9 | weak |
| Call | 83900 | 86940 | 80347 | 748.9 | 84122 | 910.1 | 84649 | +73 | -161.2 | weak |
| Call | 84000 | 296060 | 233452 | 690.1 | 84013 | 842.9 | 84690 | +114 | -152.8 | weak |
| Call | 84100 | 155980 | 143567 | 683.1 | 84193 | 770.0 | 84783 | +207 | -86.8 | medium |
| Call | 84200 | 218240 | 210311 | 615.0 | 84257 | 707.9 | 84815 | +239 | -92.9 | medium |
| Call | 84300 | 295820 | 270754 | 572.9 | 84335 | 645.5 | 84873 | +297 | -72.6 | medium |
| Call | 84400 | 613960 | 599750 | 532.8 | 84408 | 586.4 | 84933 | +357 | -53.6 | medium |
| Call | 84500 | 978420 | 925714 | 524.3 | 84453 | 530.5 | 85024 | +448 | -6.2 | strong |
| Call | 84600 | 671980 | 659672 | 523.5 | 84558 | 480.8 | 85124 | +547 | +42.8 | strong |
| Call | 84700 | 559880 | 548391 | 482.4 | 84541 | 432.8 | 85182 | +606 | +49.7 | strong |
| Call | 84800 | 501900 | 492379 | 447.7 | 84563 | 387.7 | 85248 | +672 | +60.0 | strong |
| Call | 84900 | 489820 | 482377 | 402.4 | 84589 | 346.3 | 85302 | +726 | +56.1 | strong |
| Call | 85000 | 1426920 | 1333809 | 348.2 | 84478 | 310.0 | 85348 | +772 | +38.2 | strong |
| Call | 85100 | 346680 | 339175 | 321.6 | 84514 | 274.6 | 85422 | +845 | +46.9 | strong |
| Call | 85200 | 367720 | 361440 | 275.8 | 84504 | 242.2 | 85476 | +900 | +33.5 | strong |
| Call | 85300 | 313180 | 301502 | 252.9 | 84516 | 213.7 | 85553 | +977 | +39.2 | strong |
| Call | 85400 | 284380 | 275661 | 216.9 | 84470 | 187.2 | 85617 | +1041 | +29.7 | strong |
| Call | 85500 | 652720 | 614021 | 195.8 | 84438 | 163.8 | 85696 | +1120 | +31.9 | strong |
| Call | 85600 | 232880 | 219166 | 172.7 | 84381 | 143.3 | 85773 | +1197 | +29.4 | strong |
| Call | 85700 | 238760 | 223557 | 146.3 | 84334 | 123.6 | 85846 | +1270 | +22.7 | strong |
| Call | 85800 | 283040 | 275964 | 128.0 | 84377 | 106.7 | 85928 | +1352 | +21.4 | strong |
| Put | 83400 | 217380 | 209173 | 267.2 | 84275 | 92.7 | 83133 | +1443 | +174.5 | strong |
| Put | 83500 | 726780 | 680976 | 244.9 | 84351 | 107.3 | 83255 | +1321 | +137.7 | strong |
| Put | 83600 | 198020 | 191345 | 406.3 | 84127 | 124.7 | 83194 | +1382 | +281.6 | strong |
| Put | 83700 | 211520 | 202678 | 382.1 | 84200 | 145.2 | 83318 | +1258 | +237.0 | strong |
| Put | 83800 | 283100 | 273814 | 370.8 | 84264 | 168.2 | 83429 | +1147 | +202.6 | strong |
| Put | 83900 | 255160 | 241059 | 420.8 | 84242 | 192.9 | 83479 | +1097 | +227.8 | strong |
| Put | 84000 | 971900 | 905146 | 421.1 | 84317 | 220.8 | 83579 | +997 | +200.2 | strong |
| Put | 84100 | 357020 | 346785 | 514.2 | 84196 | 251.7 | 83586 | +990 | +262.6 | strong |
| Put | 84200 | 391760 | 385617 | 494.9 | 84320 | 286.2 | 83705 | +871 | +208.7 | strong |
| Put | 84300 | 534900 | 515389 | 474.9 | 84398 | 323.7 | 83825 | +751 | +151.2 | strong |
| Put | 84400 | 748200 | 729909 | 472.0 | 84447 | 365.2 | 83928 | +648 | +106.8 | strong |
| Put | 84500 | 811160 | 782271 | 491.7 | 84548 | 408.9 | 84008 | +568 | +82.8 | strong |
| Put | 84600 | 566200 | 563526 | 494.6 | 84644 | 459.3 | 84105 | +471 | +35.3 | strong |
| Put | 84700 | 300360 | 298281 | 575.0 | 84586 | 510.4 | 84125 | +451 | +64.6 | strong |
| Put | 84800 | 198220 | 196534 | 607.5 | 84655 | 569.0 | 84193 | +384 | +38.5 | strong |
| Put | 84900 | 129080 | 127379 | 635.4 | 84728 | 625.8 | 84265 | +311 | +9.6 | medium |
| Put | 85000 | 267200 | 257607 | 687.9 | 84817 | 688.5 | 84312 | +264 | -0.6 | medium |
| Put | 85100 | 36300 | 34523 | 755.8 | 84734 | 762.2 | 84344 | +232 | -6.5 | medium |
| Put | 85200 | 24520 | 23118 | 835.1 | 84667 | 819.9 | 84365 | +211 | +15.2 | medium |
| Put | 85300 | 25440 | 19807 | 873.2 | 84704 | 903.5 | 84427 | +149 | -30.2 | weak |
| Put | 85400 | 16400 | 15523 | 980.7 | 84619 | 973.0 | 84419 | +157 | +7.7 | weak |
| Put | 85500 | 28420 | 27675 | 1125.2 | 84531 | 1051.0 | 84375 | +201 | +74.2 | medium |
| Put | 85600 | 6740 | 6420 | 1105.0 | 84711 | 1126.2 | 84495 | +81 | -21.1 | weak |
| Put | 85700 | 3620 | 3106 | 1151.2 | 84726 | 1177.7 | 84549 | +27 | -26.5 | weak |
| Put | 85800 | 5220 | 4773 | 1159.8 | 84921 | 1290.0 | 84640 | -64 | -130.2 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 83100, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83400 | 780 | 772 | 1798.1 | 83583 | 2212.8 | 85198 | +622 | -414.7 | strong |
| Call | 83500 | 12460 | 12396 | 2154.1 | 84075 | 2220.0 | 85654 | +1078 | -65.9 | strong |
| Call | 83600 | 680 | 680 | 1811.8 | 83713 | 2153.2 | 85412 | +836 | -341.4 | strong |
| Call | 83700 | 860 | 860 | 1647.0 | 83425 | 2070.5 | 85347 | +771 | -423.5 | strong |
| Call | 83800 | 440 | 440 | 1540.0 | 83472 | 2272.6 | 85340 | +764 | -732.6 | strong |
| Call | 83900 | 660 | 643 | 1490.7 | 83446 | 2111.8 | 85391 | +815 | -621.0 | strong |
| Call | 84000 | 27340 | 27340 | 1727.9 | 83996 | 1940.0 | 85728 | +1152 | -212.1 | strong |
| Call | 84100 | 560 | 560 | 1601.3 | 83856 | 1982.0 | 85701 | +1125 | -380.7 | strong |
| Call | 84200 | 1820 | 1816 | 1713.0 | 84334 | 1789.7 | 85913 | +1337 | -76.6 | strong |
| Call | 84300 | 460 | 460 | 1585.2 | 84007 | 1665.8 | 85885 | +1309 | -80.6 | strong |
| Call | 84400 | 760 | 760 | 1453.1 | 83822 | 1625.3 | 85853 | +1277 | -172.2 | strong |
| Call | 84500 | 38660 | 38660 | 1395.2 | 83864 | 1680.3 | 85895 | +1319 | -285.2 | strong |
| Call | 84600 | 7240 | 7240 | 1565.3 | 84471 | 1612.6 | 86165 | +1589 | -47.3 | strong |
| Call | 84700 | 600 | 600 | 1294.4 | 83783 | 1462.1 | 85994 | +1418 | -167.7 | strong |
| Call | 84800 | 660 | 660 | 1305.0 | 84010 | 1523.6 | 86105 | +1529 | -218.7 | strong |
| Call | 84900 | 840 | 840 | 1221.5 | 83835 | 1341.8 | 86122 | +1545 | -120.2 | strong |
| Call | 85000 | 21860 | 21860 | 1290.7 | 84114 | 1355.1 | 86291 | +1715 | -64.5 | strong |
| Call | 85100 | 660 | 660 | 1013.5 | 83622 | 1350.2 | 86114 | +1537 | -336.6 | strong |
| Call | 85200 | 780 | 780 | 1089.3 | 83899 | 1254.0 | 86289 | +1713 | -164.7 | strong |
| Call | 85300 | 260 | 260 | 1053.7 | 84016 | 1133.0 | 86354 | +1778 | -79.3 | strong |
| Call | 85400 | 500 | 500 | 909.3 | 83496 | 1187.4 | 86309 | +1733 | -278.1 | strong |
| Call | 85500 | 4620 | 4620 | 1074.7 | 84117 | 1138.8 | 86575 | +1999 | -64.1 | strong |
| Call | 85600 | 180 | 180 | 854.8 | 83587 | 1034.9 | 86455 | +1879 | -180.1 | strong |
| Call | 85700 | 380 | 380 | 815.0 | 83537 | 984.6 | 86515 | +1939 | -169.6 | strong |
| Call | 85800 | 860 | 860 | 785.8 | 83406 | 958.8 | 86586 | +2010 | -173.0 | strong |
| Put | 83400 | 660 | 660 | 1367.2 | 83446 | 846.6 | 82033 | +2543 | +520.6 | strong |
| Put | 83500 | 14660 | 14420 | 1018.4 | 84195 | 750.3 | 82482 | +2094 | +268.1 | strong |
| Put | 83600 | 920 | 920 | 1422.9 | 83493 | 908.8 | 82177 | +2399 | +514.1 | strong |
| Put | 83700 | 600 | 600 | 1471.7 | 83454 | 788.5 | 82228 | +2348 | +683.3 | strong |
| Put | 83800 | 760 | 760 | 1269.4 | 83916 | 967.9 | 82531 | +2045 | +301.5 | strong |
| Put | 83900 | 360 | 352 | 1462.9 | 83661 | 954.4 | 82437 | +2139 | +508.5 | strong |
| Put | 84000 | 30500 | 30500 | 1233.5 | 84104 | 938.6 | 82767 | +1810 | +294.8 | strong |
| Put | 84100 | 1380 | 1380 | 1418.2 | 83950 | 1023.7 | 82682 | +1894 | +394.5 | strong |
| Put | 84200 | 920 | 920 | 1335.2 | 84046 | 1037.2 | 82865 | +1711 | +298.1 | strong |
| Put | 84300 | 980 | 980 | 1555.6 | 83868 | 1078.0 | 82744 | +1832 | +477.7 | strong |
| Put | 84400 | 1180 | 1180 | 1612.1 | 83821 | 1094.0 | 82788 | +1788 | +518.1 | strong |
| Put | 84500 | 38340 | 38340 | 1538.3 | 83945 | 1114.5 | 82962 | +1614 | +423.8 | strong |
| Put | 84600 | 5720 | 5720 | 1309.2 | 84367 | 1175.8 | 83291 | +1285 | +133.3 | strong |
| Put | 84700 | 840 | 840 | 1572.0 | 84148 | 1286.4 | 83128 | +1448 | +285.6 | strong |
| Put | 84800 | 1020 | 1020 | 1564.7 | 84270 | 1329.3 | 83235 | +1341 | +235.3 | strong |
| Put | 84900 | 840 | 840 | 2031.2 | 83501 | 1375.9 | 82869 | +1707 | +655.3 | strong |
| Put | 85000 | 21740 | 21740 | 1595.2 | 84261 | 1324.8 | 83405 | +1171 | +270.3 | strong |
| Put | 85100 | 720 | 720 | 1750.5 | 84126 | 1430.3 | 83349 | +1227 | +320.2 | strong |
| Put | 85200 | 860 | 860 | 1926.1 | 83960 | 1413.5 | 83274 | +1302 | +512.6 | strong |
| Put | 85300 | 1080 | 1080 | 2001.9 | 83897 | 1517.7 | 83298 | +1278 | +484.2 | strong |
| Put | 85400 | 440 | 440 | 1862.7 | 84099 | 1617.3 | 83537 | +1039 | +245.4 | strong |
| Put | 85500 | 1660 | 1660 | 2306.0 | 83634 | 1550.0 | 83194 | +1382 | +756.0 | strong |
| Put | 85600 | 1240 | 1240 | 2077.2 | 84179 | 1654.0 | 83523 | +1053 | +423.3 | strong |
| Put | 85700 | 980 | 980 | 2098.6 | 84213 | 1622.5 | 83601 | +975 | +476.1 | strong |
| Put | 85800 | 1340 | 1340 | 2094.7 | 84242 | 1764.2 | 83705 | +871 | +330.6 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 14 | 100% | +0.52% | +0.52 to +0.52% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 6 | 50% | +0.16% | -0.64 to +0.97% | 100% of 1 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 5 | 100% | +0.63% | +0.11 to +0.97% | 0% of 1 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.53% | -0.94 to +0.01% |  | too few (4/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 4 | 25% | -0.04% | -0.44 to +0.97% |  | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.11% | -1.15 to +0.66% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.19% | +0.15 to +0.20% |  | too few (3/10) |
| weekly | PCR down · call writing · walls same · mid walls | 3 | 33% | -0.18% | -0.70 to +0.20% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls same · near put wall | 3 | 100% | +0.24% | +0.03 to +0.47% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.31% | -0.40 to -0.26% |  | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 3 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.18% | +0.15 to +0.22% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.22% | +0.20 to +0.25% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · mid walls | 2 | 0% | -0.53% | -0.95 to -0.11% | 100% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls up · near put wall | 2 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.35% | +0.35 to +0.35% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 100% | +0.35% | +0.35 to +0.35% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.12% | +0.12 to +0.12% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 1 | 100% | +0.25% | +0.25 to +0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.25% | +0.25 to +0.25% |  | too few (1/10) |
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
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.52% | -0.52 to -0.52% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.52% | -0.52 to -0.52% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 80 | 64% | +0.11% | up |
| intraday | weekly | writers even · few weak writers | 69 | 69% | +0.19% | up |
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
| day | monthly | writers even · few weak writers | 7 | 50% | +0.02% | too few (6/10) |
| day | weekly | writers even · few weak writers | 5 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.52% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 62 | 68% | +0.08% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 47 | 66% | +0.12% | up |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 6 | 40% | -0.38% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.52% | too few (1/10) |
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
