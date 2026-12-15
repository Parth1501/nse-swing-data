# Sensex option chain pattern log
Updated 2026-12-15 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 233 snapshots over 18 trading days
- 460 patterns logged; 155 different patterns so far

## Latest read (2026-12-15 13:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 2.1 | 84638 | 0.838 | 84500 | 84500 | 85000 | ±1.01% (83784-85491) | 16.69 |
| 2026-12-31 (monthly) | 16.1 | 84638 | 0.91 | 84500 | 84000 | 85000 | ±2.35% (82645-86630) | 13.86 |

- **Weekly, last 30 min**: `PCR up · put writing · walls up · near put wall`. Seen 5 times before; Sensex was up after it 60% of the time, average +0.21%. Too few outcomes (5/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 134 times before; Sensex was up after it 66% of the time, average +0.17%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 63 times before; Sensex was up after it 53% of the time, average +0.01%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 9 times before; Sensex was up after it 50% of the time, average -0.18%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 3 times before; Sensex was up after it 67% of the time, average -0.39%. Too few outcomes (3/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · unwinding · walls same · mid walls`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.24%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 179 times before; Sensex was up after it 59% of the time, average +0.06%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 85 times before; Sensex was up after it 55% of the time, average -0.04%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR flat · unwinding · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 14 times before; Sensex was up after it 43% of the time, average -0.08%. Too few outcomes (14/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 7 times before; Sensex was up after it 43% of the time, average -0.28%. Too few outcomes (7/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 85000, strongest put writers at 84500; weakest call writers at 84300, weakest put writers at 86000. Covers 92% of near-money call OI and 93% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83400 | 40280 | 38257 | 1013.5 | 83902 | 1386.5 | 84413 | -224 | -373.0 | weak |
| Call | 83500 | 71560 | 65079 | 955.0 | 83962 | 1256.9 | 84455 | -183 | -301.9 | weak |
| Call | 83600 | 35880 | 35016 | 870.6 | 83913 | 1182.2 | 84471 | -167 | -311.5 | weak |
| Call | 83700 | 45100 | 43843 | 771.6 | 83858 | 1094.0 | 84472 | -166 | -322.3 | weak |
| Call | 83800 | 55820 | 52270 | 743.1 | 83949 | 1016.8 | 84543 | -95 | -273.6 | weak |
| Call | 83900 | 62040 | 53306 | 690.7 | 83987 | 935.4 | 84591 | -47 | -244.7 | weak |
| Call | 84000 | 209600 | 139211 | 653.3 | 84131 | 856.4 | 84653 | +16 | -203.1 | weak |
| Call | 84100 | 77440 | 62720 | 587.7 | 84130 | 785.4 | 84688 | +50 | -197.7 | weak |
| Call | 84200 | 137280 | 132781 | 542.4 | 84247 | 712.9 | 84742 | +105 | -170.4 | weak |
| Call | 84300 | 203280 | 197653 | 496.3 | 84287 | 646.6 | 84796 | +159 | -150.3 | weak |
| Call | 84400 | 260080 | 251614 | 467.6 | 84316 | 583.5 | 84868 | +230 | -115.9 | medium |
| Call | 84500 | 1122560 | 1045728 | 490.9 | 84425 | 522.8 | 84991 | +353 | -31.8 | medium |
| Call | 84600 | 553620 | 534768 | 475.4 | 84454 | 470.1 | 85075 | +438 | +5.3 | strong |
| Call | 84700 | 609680 | 590607 | 432.4 | 84461 | 420.4 | 85132 | +495 | +11.9 | strong |
| Call | 84800 | 596160 | 582160 | 360.1 | 84426 | 371.9 | 85160 | +522 | -11.8 | strong |
| Call | 84900 | 396140 | 382532 | 328.9 | 84409 | 327.4 | 85229 | +591 | +1.6 | strong |
| Call | 85000 | 1249960 | 1136227 | 297.6 | 84413 | 288.9 | 85298 | +660 | +8.7 | strong |
| Call | 85100 | 274680 | 266199 | 253.2 | 84403 | 253.3 | 85353 | +715 | -0.2 | strong |
| Call | 85200 | 372400 | 359133 | 237.7 | 84438 | 219.2 | 85438 | +800 | +18.4 | strong |
| Call | 85300 | 334840 | 325464 | 198.5 | 84434 | 190.0 | 85498 | +861 | +8.5 | strong |
| Call | 85400 | 233320 | 213981 | 191.9 | 84376 | 164.2 | 85592 | +954 | +27.7 | strong |
| Call | 85500 | 756980 | 701194 | 156.8 | 84344 | 140.3 | 85657 | +1019 | +16.5 | strong |
| Call | 85600 | 217780 | 211735 | 131.6 | 84333 | 120.5 | 85732 | +1094 | +11.1 | strong |
| Call | 85700 | 182600 | 174738 | 120.8 | 84361 | 103.3 | 85821 | +1183 | +17.5 | strong |
| Call | 85800 | 245900 | 237067 | 101.9 | 84326 | 87.7 | 85902 | +1264 | +14.2 | strong |
| Call | 85900 | 189980 | 183454 | 99.9 | 84353 | 75.0 | 86000 | +1362 | +24.9 | strong |
| Put | 83400 | 235460 | 227213 | 271.5 | 84231 | 66.0 | 83128 | +1509 | +205.5 | strong |
| Put | 83500 | 556840 | 518157 | 270.0 | 84258 | 77.5 | 83230 | +1408 | +192.5 | strong |
| Put | 83600 | 243820 | 229701 | 355.4 | 84173 | 91.7 | 83245 | +1393 | +263.7 | strong |
| Put | 83700 | 283960 | 274105 | 354.9 | 84206 | 106.8 | 83345 | +1293 | +248.1 | strong |
| Put | 83800 | 312660 | 294615 | 453.3 | 84111 | 126.0 | 83347 | +1291 | +327.3 | strong |
| Put | 83900 | 248980 | 227365 | 488.0 | 84126 | 147.8 | 83412 | +1226 | +340.1 | strong |
| Put | 84000 | 832160 | 702946 | 344.4 | 84420 | 170.9 | 83656 | +982 | +173.4 | strong |
| Put | 84100 | 265560 | 240868 | 382.9 | 84416 | 197.3 | 83717 | +921 | +185.5 | strong |
| Put | 84200 | 302940 | 292159 | 442.6 | 84383 | 227.0 | 83757 | +880 | +215.6 | strong |
| Put | 84300 | 425880 | 411139 | 461.1 | 84403 | 261.9 | 83839 | +799 | +199.2 | strong |
| Put | 84400 | 457940 | 450082 | 485.9 | 84441 | 297.2 | 83914 | +724 | +188.7 | strong |
| Put | 84500 | 1083140 | 1034835 | 446.4 | 84557 | 338.6 | 84054 | +584 | +107.8 | strong |
| Put | 84600 | 506360 | 488296 | 500.1 | 84544 | 383.2 | 84100 | +538 | +116.9 | strong |
| Put | 84700 | 443640 | 431638 | 516.2 | 84594 | 433.2 | 84184 | +454 | +82.9 | strong |
| Put | 84800 | 277220 | 269015 | 595.5 | 84556 | 484.0 | 84205 | +433 | +111.5 | strong |
| Put | 84900 | 119400 | 114696 | 712.3 | 84503 | 542.2 | 84188 | +450 | +170.1 | strong |
| Put | 85000 | 212280 | 193084 | 744.4 | 84530 | 603.6 | 84256 | +382 | +140.8 | strong |
| Put | 85100 | 41220 | 37603 | 843.2 | 84509 | 669.1 | 84257 | +381 | +174.1 | strong |
| Put | 85200 | 40680 | 38568 | 900.8 | 84524 | 732.0 | 84299 | +339 | +168.8 | medium |
| Put | 85300 | 28440 | 20306 | 963.3 | 84533 | 804.2 | 84337 | +301 | +159.1 | medium |
| Put | 85400 | 27580 | 25225 | 950.9 | 84591 | 879.9 | 84449 | +189 | +71.0 | medium |
| Put | 85500 | 35260 | 29455 | 1103.6 | 84507 | 953.5 | 84396 | +241 | +150.2 | medium |
| Put | 85600 | 9880 | 8449 | 1184.9 | 84510 | 1026.8 | 84415 | +223 | +158.1 | medium |
| Put | 85700 | 6700 | 5800 | 1272.8 | 84526 | 1130.0 | 84427 | +211 | +142.9 | medium |
| Put | 85800 | 5360 | 4707 | 1336.1 | 84514 | 1201.2 | 84464 | +174 | +134.9 | weak |
| Put | 85900 | 2320 | 2149 | 1547.5 | 84406 | 1294.2 | 84352 | +285 | +253.3 | medium |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 83100, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83400 | 920 | 916 | 1710.6 | 83545 | 1947.5 | 85111 | +473 | -236.9 | strong |
| Call | 83500 | 14720 | 14681 | 1889.4 | 83853 | 1960.5 | 85389 | +752 | -71.0 | strong |
| Call | 83600 | 760 | 760 | 1691.7 | 83798 | 1705.8 | 85292 | +654 | -14.2 | strong |
| Call | 83700 | 1120 | 1120 | 1551.6 | 83772 | 1558.8 | 85252 | +614 | -7.3 | strong |
| Call | 83800 | 740 | 740 | 1456.8 | 83795 | 1710.0 | 85257 | +619 | -253.2 | strong |
| Call | 83900 | 1220 | 1217 | 1456.3 | 83927 | 1350.6 | 85356 | +719 | +105.7 | strong |
| Call | 84000 | 42060 | 42060 | 1527.3 | 83971 | 1580.0 | 85527 | +890 | -52.7 | strong |
| Call | 84100 | 1340 | 1340 | 1395.8 | 84138 | 1453.3 | 85496 | +858 | -57.5 | strong |
| Call | 84200 | 2360 | 2358 | 1499.5 | 84196 | 1360.8 | 85699 | +1062 | +138.7 | strong |
| Call | 84300 | 1100 | 1100 | 1285.6 | 84249 | 1316.5 | 85586 | +948 | -30.9 | strong |
| Call | 84400 | 1540 | 1540 | 1223.3 | 84180 | 1352.0 | 85623 | +986 | -128.7 | strong |
| Call | 84500 | 47060 | 47060 | 1310.3 | 84027 | 1243.3 | 85810 | +1173 | +66.9 | strong |
| Call | 84600 | 7280 | 7280 | 1376.5 | 84369 | 1190.1 | 85977 | +1339 | +186.4 | strong |
| Call | 84700 | 2200 | 2200 | 1134.1 | 84413 | 1089.8 | 85834 | +1196 | +44.3 | strong |
| Call | 84800 | 1680 | 1680 | 1148.5 | 84421 | 1024.4 | 85948 | +1311 | +124.1 | strong |
| Call | 84900 | 1760 | 1760 | 1076.6 | 84404 | 1031.8 | 85977 | +1339 | +44.8 | strong |
| Call | 85000 | 59600 | 59600 | 1040.7 | 84149 | 936.0 | 86041 | +1403 | +104.6 | strong |
| Call | 85100 | 1440 | 1440 | 1118.3 | 84516 | 890.0 | 86218 | +1581 | +228.3 | strong |
| Call | 85200 | 980 | 980 | 1009.5 | 84401 | 989.5 | 86210 | +1572 | +20.1 | strong |
| Call | 85300 | 820 | 820 | 895.3 | 83986 | 796.0 | 86195 | +1558 | +99.3 | strong |
| Call | 85400 | 1120 | 1120 | 864.1 | 84113 | 789.9 | 86264 | +1626 | +74.2 | strong |
| Call | 85500 | 9100 | 9100 | 821.4 | 84331 | 719.2 | 86321 | +1684 | +102.2 | strong |
| Call | 85600 | 1140 | 1140 | 678.0 | 84300 | 663.6 | 86278 | +1640 | +14.3 | strong |
| Call | 85700 | 1080 | 1080 | 701.9 | 83944 | 578.5 | 86402 | +1764 | +123.4 | strong |
| Call | 85800 | 1260 | 1260 | 589.0 | 83666 | 576.0 | 86389 | +1751 | +13.0 | strong |
| Call | 85900 | 780 | 780 | 606.5 | 84215 | 585.9 | 86507 | +1869 | +20.6 | strong |
| Put | 83400 | 1240 | 1240 | 839.3 | 83910 | 351.4 | 82561 | +2077 | +488.0 | strong |
| Put | 83500 | 20800 | 20689 | 873.1 | 84050 | 432.8 | 82627 | +2011 | +440.3 | strong |
| Put | 83600 | 1180 | 1180 | 908.0 | 83903 | 458.5 | 82692 | +1946 | +449.6 | strong |
| Put | 83700 | 940 | 940 | 1107.7 | 83711 | 640.1 | 82592 | +2045 | +467.6 | strong |
| Put | 83800 | 960 | 960 | 952.6 | 84051 | 655.0 | 82847 | +1790 | +297.6 | strong |
| Put | 83900 | 820 | 819 | 1032.9 | 83950 | 514.6 | 82867 | +1771 | +518.3 | strong |
| Put | 84000 | 53340 | 53340 | 1080.4 | 84065 | 583.0 | 82920 | +1718 | +497.4 | strong |
| Put | 84100 | 1540 | 1540 | 1035.7 | 84139 | 608.9 | 83064 | +1573 | +426.8 | strong |
| Put | 84200 | 1020 | 1020 | 1015.4 | 84121 | 641.0 | 83185 | +1453 | +374.4 | strong |
| Put | 84300 | 1580 | 1580 | 1076.2 | 84174 | 657.1 | 83224 | +1414 | +419.0 | strong |
| Put | 84400 | 1280 | 1280 | 1091.4 | 84250 | 730.5 | 83309 | +1329 | +361.0 | strong |
| Put | 84500 | 46400 | 46400 | 1302.5 | 84086 | 770.0 | 83197 | +1440 | +532.5 | strong |
| Put | 84600 | 6920 | 6920 | 1147.4 | 84401 | 802.3 | 83453 | +1185 | +345.1 | strong |
| Put | 84700 | 960 | 960 | 1109.6 | 84448 | 822.0 | 83590 | +1047 | +287.6 | strong |
| Put | 84800 | 1440 | 1440 | 1204.6 | 84395 | 882.4 | 83595 | +1042 | +322.2 | strong |
| Put | 84900 | 980 | 980 | 1191.8 | 84410 | 913.3 | 83708 | +930 | +278.5 | strong |
| Put | 85000 | 39460 | 39460 | 1396.5 | 84328 | 999.0 | 83603 | +1034 | +397.5 | strong |
| Put | 85100 | 1420 | 1420 | 1364.2 | 84543 | 1000.8 | 83736 | +902 | +363.4 | strong |
| Put | 85200 | 1120 | 1120 | 1258.8 | 84731 | 1064.3 | 83941 | +697 | +194.5 | strong |
| Put | 85300 | 1520 | 1520 | 1665.3 | 84238 | 1076.7 | 83635 | +1003 | +588.6 | strong |
| Put | 85400 | 660 | 660 | 1717.9 | 84123 | 1531.6 | 83682 | +956 | +186.3 | strong |
| Put | 85500 | 3620 | 3620 | 1482.2 | 84395 | 1300.0 | 84018 | +620 | +182.2 | strong |
| Put | 85600 | 940 | 940 | 1818.4 | 84342 | 1376.2 | 83782 | +856 | +442.2 | strong |
| Put | 85700 | 1000 | 1000 | 1834.9 | 84369 | 1617.2 | 83865 | +773 | +217.7 | strong |
| Put | 85800 | 880 | 880 | 1998.8 | 84322 | 2266.0 | 83801 | +837 | -267.2 | strong |
| Put | 85900 | 920 | 920 | 2040.8 | 84405 | 1535.2 | 83859 | +779 | +505.6 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 27 | 86% | +0.23% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 25 | 71% | +0.20% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 16 | 50% | -0.05% | -0.69 to +1.20% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 12 | 42% | -0.15% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| weekly | PCR down · call writing · walls same · near put wall | 7 | 71% | +0.07% | -0.56 to +0.56% | 0% of 2 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.18% | -0.40 to +0.65% | 33% of 3 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 50% | -0.16% | -0.63 to +0.24% | 100% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 60% | +0.21% | -0.33 to +0.80% | 0% of 2 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 1 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 60% | -0.03% | -0.29 to +0.25% | 33% of 3 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.64% | -0.15 to +1.20% | 0% of 1 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.47% | -0.10 to +1.01% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 3 | 100% | +0.33% | +0.07 to +0.54% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 100% | +0.45% | +0.17 to +1.00% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 3 | 67% | +0.10% | -0.69 to +0.67% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 2 | 50% | -0.01% | -0.12 to +0.09% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 100% | +0.36% | +0.09 to +0.62% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.43% | +0.43 to +0.43% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 180 | 59% | +0.06% | up |
| intraday | weekly | writers even · few weak writers | 135 | 66% | +0.17% | up |
| intraday | weekly | call writers stronger · few weak writers | 37 | 56% | -0.04% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | writers even · weak puts | 13 | 62% | +0.27% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 10 | 100% | +0.35% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 15 | 43% | -0.08% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 50% | -0.18% | too few (8/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 86 | 64% | +0.14% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 86 | 55% | -0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 68 | 80% | +0.32% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 64 | 53% | +0.01% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 24 | 65% | +0.11% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 9 | 89% | +0.41% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 3 | 100% | +0.75% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 3 | 100% | +1.00% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.33% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 50% | +0.19% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 50% | +0.01% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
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
