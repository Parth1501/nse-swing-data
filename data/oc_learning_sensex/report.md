# Sensex option chain pattern log
Updated 2026-12-15 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 225 snapshots over 18 trading days
- 444 patterns logged; 154 different patterns so far

## Latest read (2026-12-15 09:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 2.2 | 84495 | 0.786 | 84500 | 80500 | 85000 | ±1.15% (83525-85465) | 18.27 |
| 2026-12-31 (monthly) | 16.2 | 84495 | 0.988 | 84500 | 84000 | 85000 | ±2.4% (82465-86524) | 14.09 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls same · near call wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.59%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 129 times before; Sensex was up after it 65% of the time, average +0.17%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 67 times before; Sensex was up after it 80% of the time, average +0.32%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 9 times before; Sensex was up after it 38% of the time, average -0.20%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 5 times before; Sensex was up after it 25% of the time, average -0.03%. Too few outcomes (4/20) to trade on.
- **Monthly, last 30 min**: `PCR up · unwinding · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 171 times before; Sensex was up after it 58% of the time, average +0.05%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 82 times before; Sensex was up after it 62% of the time, average +0.13%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR flat · unwinding · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 14 times before; Sensex was up after it 36% of the time, average -0.09%. Too few outcomes (14/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 6 times before; Sensex was up after it 33% of the time, average +0.17%. Too few outcomes (6/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 85000, strongest put writers at 83000; weakest call writers at 84000, weakest put writers at 85500. Covers 89% of near-money call OI and 88% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 10040 | 8676 | 1040.6 | 83839 | 1346.5 | 84341 | -154 | -305.9 | weak |
| Call | 83400 | 44340 | 42113 | 1013.5 | 83902 | 1281.2 | 84413 | -81 | -267.8 | weak |
| Call | 83500 | 73180 | 65658 | 953.3 | 83912 | 1158.7 | 84453 | -41 | -205.4 | weak |
| Call | 83600 | 38840 | 37800 | 865.2 | 83864 | 1108.1 | 84465 | -30 | -242.9 | weak |
| Call | 83700 | 43960 | 42532 | 761.9 | 83780 | 1000.0 | 84462 | -33 | -238.1 | weak |
| Call | 83800 | 53400 | 49134 | 736.0 | 83846 | 930.0 | 84536 | +41 | -194.0 | weak |
| Call | 83900 | 61540 | 50267 | 685.1 | 83863 | 859.5 | 84585 | +90 | -174.4 | weak |
| Call | 84000 | 211140 | 115912 | 664.7 | 84027 | 789.2 | 84665 | +170 | -124.6 | weak |
| Call | 84100 | 74540 | 52963 | 596.2 | 84011 | 727.0 | 84696 | +201 | -130.7 | medium |
| Call | 84200 | 100080 | 91636 | 580.0 | 84173 | 659.5 | 84780 | +285 | -79.4 | medium |
| Call | 84300 | 154940 | 139901 | 555.1 | 84236 | 601.7 | 84855 | +360 | -46.6 | medium |
| Call | 84400 | 188760 | 169656 | 559.1 | 84335 | 546.1 | 84959 | +464 | +13.0 | strong |
| Call | 84500 | 658120 | 566503 | 542.1 | 84414 | 493.4 | 85042 | +547 | +48.6 | strong |
| Call | 84600 | 573580 | 548326 | 501.2 | 84466 | 446.6 | 85101 | +606 | +54.6 | strong |
| Call | 84700 | 573820 | 551592 | 450.4 | 84460 | 401.8 | 85150 | +656 | +48.6 | strong |
| Call | 84800 | 546500 | 526985 | 392.3 | 84439 | 360.9 | 85192 | +698 | +31.3 | strong |
| Call | 84900 | 431100 | 413009 | 349.7 | 84436 | 320.9 | 85250 | +755 | +28.7 | strong |
| Call | 85000 | 1229920 | 1084376 | 326.7 | 84448 | 286.0 | 85327 | +832 | +40.7 | strong |
| Call | 85100 | 272580 | 260735 | 282.3 | 84448 | 253.6 | 85382 | +888 | +28.7 | strong |
| Call | 85200 | 305140 | 290908 | 251.9 | 84432 | 223.2 | 85452 | +957 | +28.8 | strong |
| Call | 85300 | 236100 | 225656 | 217.8 | 84408 | 197.2 | 85518 | +1023 | +20.7 | strong |
| Call | 85400 | 202400 | 181649 | 206.3 | 84371 | 172.2 | 85606 | +1112 | +34.1 | strong |
| Call | 85500 | 636300 | 568973 | 181.7 | 84362 | 151.7 | 85682 | +1187 | +30.0 | strong |
| Call | 85600 | 164700 | 157584 | 153.6 | 84341 | 132.6 | 85754 | +1259 | +21.0 | strong |
| Call | 85700 | 151560 | 140839 | 148.6 | 84378 | 114.6 | 85849 | +1354 | +34.0 | strong |
| Put | 83300 | 185280 | 178505 | 277.7 | 84195 | 105.9 | 83022 | +1472 | +171.8 | strong |
| Put | 83400 | 212040 | 203180 | 299.5 | 84197 | 122.2 | 83100 | +1394 | +177.3 | strong |
| Put | 83500 | 406460 | 360206 | 354.1 | 84157 | 140.7 | 83146 | +1349 | +213.4 | strong |
| Put | 83600 | 191460 | 177051 | 426.6 | 84059 | 160.9 | 83173 | +1321 | +265.7 | strong |
| Put | 83700 | 210500 | 198872 | 457.8 | 84069 | 183.8 | 83242 | +1253 | +274.0 | strong |
| Put | 83800 | 257440 | 238043 | 522.3 | 84027 | 210.0 | 83278 | +1217 | +312.3 | strong |
| Put | 83900 | 249680 | 224047 | 536.3 | 84064 | 239.0 | 83364 | +1131 | +297.3 | strong |
| Put | 84000 | 601950 | 471734 | 391.9 | 84389 | 269.9 | 83608 | +887 | +122.0 | strong |
| Put | 84100 | 202200 | 176313 | 425.7 | 84380 | 303.8 | 83674 | +820 | +122.0 | strong |
| Put | 84200 | 234480 | 223224 | 455.8 | 84390 | 344.6 | 83744 | +751 | +111.2 | strong |
| Put | 84300 | 302020 | 285408 | 464.1 | 84432 | 384.2 | 83836 | +659 | +79.9 | strong |
| Put | 84400 | 283660 | 275729 | 521.5 | 84443 | 431.1 | 83879 | +616 | +90.4 | strong |
| Put | 84500 | 555100 | 499513 | 504.6 | 84570 | 476.5 | 83995 | +499 | +28.1 | strong |
| Put | 84600 | 431300 | 404739 | 568.5 | 84509 | 529.8 | 84032 | +463 | +38.8 | strong |
| Put | 84700 | 308820 | 292842 | 580.3 | 84577 | 583.9 | 84120 | +375 | -3.5 | medium |
| Put | 84800 | 223700 | 212284 | 667.1 | 84510 | 640.6 | 84133 | +362 | +26.5 | medium |
| Put | 84900 | 142460 | 135675 | 725.6 | 84500 | 704.1 | 84174 | +320 | +21.5 | medium |
| Put | 85000 | 341920 | 303154 | 782.2 | 84507 | 770.0 | 84218 | +277 | +12.2 | medium |
| Put | 85100 | 49680 | 44525 | 856.5 | 84508 | 830.6 | 84244 | +251 | +25.9 | medium |
| Put | 85200 | 36420 | 34016 | 948.8 | 84496 | 905.4 | 84251 | +244 | +43.4 | medium |
| Put | 85300 | 26040 | 17324 | 1004.1 | 84508 | 974.2 | 84296 | +199 | +29.9 | medium |
| Put | 85400 | 12500 | 9923 | 1070.1 | 84518 | 1058.2 | 84330 | +165 | +11.9 | weak |
| Put | 85500 | 24560 | 16882 | 1154.4 | 84498 | 1131.6 | 84346 | +149 | +22.8 | weak |
| Put | 85600 | 7700 | 6160 | 1250.2 | 84459 | 1181.6 | 84350 | +145 | +68.6 | weak |
| Put | 85700 | 5440 | 4488 | 1284.4 | 84533 | 1275.8 | 84416 | +79 | +8.6 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 82900, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +537 | +14.4 | strong |
| Call | 83400 | 920 | 916 | 1710.6 | 83545 | 1947.5 | 85111 | +616 | -236.9 | strong |
| Call | 83500 | 14660 | 14620 | 1895.6 | 83842 | 1877.7 | 85396 | +901 | +17.9 | strong |
| Call | 83600 | 700 | 700 | 1703.8 | 83750 | 1598.7 | 85304 | +809 | +105.2 | strong |
| Call | 83700 | 1120 | 1120 | 1551.6 | 83772 | 1947.5 | 85252 | +757 | -395.9 | strong |
| Call | 83800 | 780 | 780 | 1456.8 | 83795 | 1582.7 | 85257 | +762 | -125.8 | strong |
| Call | 83900 | 1220 | 1217 | 1456.3 | 83927 | 1384.8 | 85356 | +862 | +71.5 | strong |
| Call | 84000 | 43440 | 43440 | 1529.5 | 83966 | 1446.2 | 85530 | +1035 | +83.3 | strong |
| Call | 84100 | 1340 | 1340 | 1427.3 | 84098 | 1444.0 | 85527 | +1033 | -16.7 | strong |
| Call | 84200 | 2240 | 2238 | 1522.0 | 84187 | 1409.3 | 85722 | +1227 | +112.7 | strong |
| Call | 84300 | 780 | 780 | 1342.7 | 84188 | 1323.1 | 85643 | +1148 | +19.6 | strong |
| Call | 84400 | 1340 | 1340 | 1262.9 | 84124 | 1241.2 | 85663 | +1168 | +21.7 | strong |
| Call | 84500 | 48440 | 48440 | 1318.7 | 84015 | 1152.5 | 85819 | +1324 | +166.2 | strong |
| Call | 84600 | 6980 | 6980 | 1393.4 | 84366 | 1107.4 | 85993 | +1499 | +286.0 | strong |
| Call | 84700 | 1660 | 1660 | 1170.9 | 84374 | 1081.0 | 85871 | +1376 | +89.9 | strong |
| Call | 84800 | 1600 | 1600 | 1172.0 | 84436 | 1016.0 | 85972 | +1477 | +156.0 | strong |
| Call | 84900 | 1760 | 1760 | 1089.0 | 84394 | 998.5 | 85989 | +1494 | +90.5 | strong |
| Call | 85000 | 53200 | 53200 | 1072.5 | 84113 | 900.5 | 86073 | +1578 | +172.0 | strong |
| Call | 85100 | 1380 | 1380 | 1141.3 | 84527 | 929.5 | 86241 | +1747 | +211.8 | strong |
| Call | 85200 | 980 | 980 | 1009.5 | 84401 | 989.5 | 86210 | +1715 | +20.1 | strong |
| Call | 85300 | 880 | 880 | 899.0 | 83978 | 620.0 | 86199 | +1704 | +279.0 | strong |
| Call | 85400 | 1160 | 1160 | 869.8 | 84083 | 722.2 | 86270 | +1775 | +147.6 | strong |
| Call | 85500 | 8920 | 8920 | 826.7 | 84325 | 696.8 | 86327 | +1832 | +129.9 | strong |
| Call | 85600 | 1520 | 1520 | 676.6 | 84284 | 655.4 | 86277 | +1782 | +21.3 | strong |
| Call | 85700 | 1080 | 1080 | 701.9 | 83944 | 578.5 | 86402 | +1907 | +123.4 | strong |
| Put | 83300 | 660 | 660 | 778.1 | 84149 | 533.2 | 82522 | +1973 | +244.9 | strong |
| Put | 83400 | 1460 | 1460 | 839.3 | 83910 | 572.0 | 82561 | +1934 | +267.4 | strong |
| Put | 83500 | 21600 | 21484 | 874.6 | 84048 | 504.0 | 82625 | +1869 | +370.6 | strong |
| Put | 83600 | 1240 | 1240 | 924.4 | 83878 | 536.7 | 82676 | +1819 | +387.7 | strong |
| Put | 83700 | 940 | 940 | 1107.7 | 83711 | 640.1 | 82592 | +1902 | +467.6 | strong |
| Put | 83800 | 1180 | 1180 | 958.5 | 84044 | 684.7 | 82842 | +1653 | +273.8 | strong |
| Put | 83900 | 880 | 878 | 1032.9 | 83950 | 694.9 | 82867 | +1628 | +338.1 | strong |
| Put | 84000 | 52320 | 52320 | 1092.8 | 84053 | 687.9 | 82907 | +1588 | +405.0 | strong |
| Put | 84100 | 1840 | 1840 | 1043.6 | 84129 | 642.0 | 83056 | +1438 | +401.6 | strong |
| Put | 84200 | 1340 | 1340 | 1049.2 | 84076 | 732.0 | 83151 | +1344 | +317.2 | strong |
| Put | 84300 | 1720 | 1720 | 1093.5 | 84158 | 726.0 | 83206 | +1288 | +367.5 | strong |
| Put | 84400 | 1760 | 1760 | 1108.3 | 84233 | 806.9 | 83292 | +1203 | +301.5 | strong |
| Put | 84500 | 48200 | 48200 | 1313.0 | 84079 | 876.9 | 83187 | +1308 | +436.1 | strong |
| Put | 84600 | 6360 | 6360 | 1202.3 | 84383 | 881.5 | 83398 | +1097 | +320.8 | strong |
| Put | 84700 | 1360 | 1360 | 1110.2 | 84450 | 904.0 | 83590 | +905 | +206.2 | strong |
| Put | 84800 | 1800 | 1800 | 1215.0 | 84392 | 963.0 | 83585 | +910 | +251.9 | strong |
| Put | 84900 | 1340 | 1340 | 1197.1 | 84404 | 1081.7 | 83703 | +792 | +115.4 | strong |
| Put | 85000 | 38040 | 38040 | 1407.6 | 84333 | 1095.0 | 83592 | +902 | +312.6 | strong |
| Put | 85100 | 1460 | 1460 | 1364.2 | 84543 | 959.5 | 83736 | +759 | +404.7 | strong |
| Put | 85200 | 1140 | 1140 | 1258.8 | 84731 | 1266.2 | 83941 | +554 | -7.4 | strong |
| Put | 85300 | 1520 | 1520 | 1673.1 | 84232 | 1163.3 | 83627 | +868 | +509.8 | strong |
| Put | 85400 | 660 | 660 | 1717.9 | 84123 | 1531.6 | 83682 | +813 | +186.3 | strong |
| Put | 85500 | 3540 | 3540 | 1485.0 | 84391 | 1436.2 | 84015 | +480 | +48.8 | strong |
| Put | 85600 | 920 | 920 | 1832.1 | 84345 | 1759.9 | 83768 | +727 | +72.2 | strong |
| Put | 85700 | 920 | 920 | 1853.9 | 84370 | 1632.3 | 83846 | +649 | +221.5 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 27 | 86% | +0.23% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 22 | 67% | +0.19% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 15 | 53% | -0.05% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 12 | 42% | -0.15% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · near put wall | 7 | 71% | +0.07% | -0.56 to +0.56% | 0% of 2 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 0% of 2 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 50% | -0.16% | -0.63 to +0.24% | 100% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 5 | 60% | +0.21% | -0.33 to +0.80% | 0% of 2 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 60% | -0.03% | -0.29 to +0.25% | 33% of 3 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 1 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 75% | +0.70% | -0.15 to +1.20% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR up · put writing · walls same · near call wall | 3 | 67% | +0.52% | -0.10 to +1.01% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 3 | 67% | +0.10% | -0.69 to +0.67% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 100% | +0.59% | +0.19 to +1.00% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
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
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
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
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.13% | -0.13 to -0.13% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.13% | -0.13 to -0.13% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 172 | 58% | +0.05% | up |
| intraday | weekly | writers even · few weak writers | 130 | 65% | +0.17% | up |
| intraday | weekly | call writers stronger · few weak writers | 34 | 52% | -0.08% | no clear direction |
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
| day | monthly | writers even · few weak writers | 15 | 36% | -0.09% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 38% | -0.20% | too few (8/10) |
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
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 83 | 62% | +0.13% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 68 | 80% | +0.32% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 21 | 60% | +0.07% | no clear direction |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 7 | 33% | +0.17% | too few (6/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 25% | -0.03% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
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
