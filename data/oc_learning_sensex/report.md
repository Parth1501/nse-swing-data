# Sensex option chain pattern log
Updated 2026-12-09 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 177 snapshots over 14 trading days
- 349 patterns logged; 128 different patterns so far

## Latest read (2026-12-09 13:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 1.1 | 84269 | 0.866 | 84500 | 84000 | 85000 | ±0.8% (83598-84940) | 18.32 |
| 2026-12-31 (monthly) | 22.1 | 84269 | 1.102 | 84500 | 84000 | 84500 | ±2.69% (82003-86535) | 13.43 |

- **Weekly, last 30 min**: `PCR down · call writing · walls same · near put wall`. Seen 3 times before; Sensex was up after it 100% of the time, average +0.24%. Too few outcomes (3/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 29 times before; Sensex was up after it 39% of the time, average -0.15%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 16 times before; Sensex was up after it 53% of the time, average +0.03%. Too few outcomes (15/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · mid walls`. Seen 12 times before; Sensex was up after it 58% of the time, average +0.28%. Too few outcomes (12/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 126 times before; Sensex was up after it 55% of the time, average +0.04%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 41 times before; Sensex was up after it 67% of the time, average +0.26%. History points to a bull call debit spread, ATM to about the call wall 84500.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 10 times before; Sensex was up after it 30% of the time, average -0.16%. Too few outcomes (10/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.50%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 83500, weakest put writers at 84500. Covers 95% of near-money call OI and 91% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83100 | 22600 | 7604 | 1171.0 | 83948 | 1263.6 | 84271 | +2 | -92.6 | weak |
| Call | 83200 | 30520 | 7061 | 1192.9 | 84206 | 1158.2 | 84393 | +124 | +34.7 | weak |
| Call | 83300 | 41120 | 5108 | 1005.0 | 84036 | 1070.1 | 84305 | +36 | -65.1 | weak |
| Call | 83400 | 62520 | 7738 | 930.7 | 83964 | 982.5 | 84331 | +62 | -51.7 | weak |
| Call | 83500 | 98960 | 26723 | 914.8 | 84116 | 898.9 | 84415 | +146 | +15.9 | weak |
| Call | 83600 | 59460 | 18965 | 779.4 | 83995 | 816.6 | 84379 | +110 | -37.2 | weak |
| Call | 83700 | 55180 | 26015 | 735.4 | 84091 | 732.8 | 84435 | +166 | +2.7 | weak |
| Call | 83800 | 70200 | 47487 | 698.5 | 84166 | 654.9 | 84498 | +229 | +43.6 | medium |
| Call | 83900 | 80980 | 64419 | 627.1 | 84065 | 584.8 | 84527 | +258 | +42.4 | medium |
| Call | 84000 | 473000 | 392171 | 596.2 | 84246 | 516.6 | 84596 | +327 | +79.6 | medium |
| Call | 84100 | 173060 | 145600 | 542.5 | 84287 | 453.6 | 84642 | +373 | +88.8 | medium |
| Call | 84200 | 266800 | 247785 | 470.0 | 84310 | 392.3 | 84670 | +401 | +77.7 | strong |
| Call | 84300 | 728840 | 704609 | 387.9 | 84316 | 340.6 | 84688 | +419 | +47.3 | strong |
| Call | 84400 | 1472840 | 1464858 | 337.7 | 84335 | 290.9 | 84738 | +469 | +46.8 | strong |
| Call | 84500 | 2229060 | 2181498 | 363.8 | 84432 | 249.9 | 84864 | +595 | +113.9 | strong |
| Call | 84600 | 1793200 | 1778889 | 360.1 | 84514 | 210.6 | 84960 | +691 | +149.5 | strong |
| Call | 84700 | 1955940 | 1938416 | 375.9 | 84636 | 178.2 | 85076 | +807 | +197.7 | strong |
| Call | 84800 | 1681940 | 1641241 | 355.6 | 84679 | 150.1 | 85156 | +887 | +205.5 | strong |
| Call | 84900 | 1763420 | 1734795 | 287.0 | 84635 | 125.0 | 85187 | +918 | +162.0 | strong |
| Call | 85000 | 3710420 | 3558940 | 236.3 | 84571 | 105.1 | 85236 | +967 | +131.2 | strong |
| Call | 85100 | 1315440 | 1297364 | 227.7 | 84650 | 86.8 | 85328 | +1059 | +140.9 | strong |
| Call | 85200 | 1290680 | 1264726 | 219.0 | 84686 | 71.8 | 85419 | +1150 | +147.2 | strong |
| Call | 85300 | 1648380 | 1610735 | 140.8 | 84529 | 59.2 | 85441 | +1172 | +81.5 | strong |
| Call | 85400 | 993380 | 967303 | 150.8 | 84686 | 48.6 | 85551 | +1282 | +102.2 | strong |
| Call | 85500 | 2336520 | 2215875 | 114.8 | 84606 | 40.4 | 85615 | +1346 | +74.4 | strong |
| Put | 83100 | 627740 | 557585 | 44.7 | 84615 | 39.4 | 83055 | +1214 | +5.4 | strong |
| Put | 83200 | 1050320 | 618500 | 62.3 | 84574 | 47.1 | 83138 | +1131 | +15.2 | strong |
| Put | 83300 | 820560 | 742880 | 57.1 | 84588 | 57.5 | 83243 | +1026 | -0.4 | strong |
| Put | 83400 | 885460 | 790175 | 79.1 | 84536 | 70.2 | 83321 | +948 | +8.9 | strong |
| Put | 83500 | 2053180 | 1737780 | 92.8 | 84588 | 85.0 | 83407 | +862 | +7.8 | strong |
| Put | 83600 | 888240 | 729271 | 116.8 | 84514 | 101.5 | 83483 | +786 | +15.2 | strong |
| Put | 83700 | 1138140 | 1012856 | 115.6 | 84558 | 122.0 | 83584 | +685 | -6.4 | strong |
| Put | 83800 | 1043980 | 956047 | 144.0 | 84572 | 145.9 | 83656 | +613 | -1.9 | strong |
| Put | 83900 | 956820 | 883653 | 176.7 | 84524 | 171.9 | 83723 | +546 | +4.7 | strong |
| Put | 84000 | 2657740 | 2518833 | 182.5 | 84608 | 204.7 | 83817 | +452 | -22.2 | strong |
| Put | 84100 | 1047180 | 1015612 | 205.0 | 84575 | 241.6 | 83895 | +374 | -36.6 | medium |
| Put | 84200 | 1174120 | 1139765 | 235.1 | 84565 | 283.4 | 83965 | +304 | -48.4 | medium |
| Put | 84300 | 1409100 | 1394091 | 249.8 | 84613 | 330.2 | 84050 | +219 | -80.4 | medium |
| Put | 84400 | 1375040 | 1361576 | 290.2 | 84606 | 381.4 | 84110 | +159 | -91.2 | weak |
| Put | 84500 | 1934540 | 1916178 | 294.4 | 84686 | 438.4 | 84206 | +63 | -143.9 | weak |
| Put | 84600 | 880420 | 878679 | 331.6 | 84661 | 496.9 | 84268 | +1 | -165.3 | weak |
| Put | 84700 | 577280 | 576428 | 366.3 | 84702 | 565.4 | 84334 | -65 | -199.0 | weak |
| Put | 84800 | 361640 | 360564 | 413.2 | 84723 | 638.2 | 84387 | -118 | -225.1 | weak |
| Put | 84900 | 185340 | 184732 | 452.7 | 84747 | 715.0 | 84447 | -178 | -262.3 | weak |
| Put | 85000 | 461320 | 453461 | 489.7 | 84806 | 789.6 | 84510 | -241 | -300.0 | weak |
| Put | 85100 | 97180 | 96730 | 479.9 | 84952 | 873.8 | 84620 | -351 | -393.8 | weak |
| Put | 85200 | 120220 | 119634 | 517.2 | 84977 | 958.4 | 84683 | -414 | -441.1 | weak |
| Put | 85300 | 59120 | 57227 | 591.3 | 84943 | 1046.2 | 84709 | -440 | -454.9 | weak |
| Put | 85400 | 26600 | 25757 | 660.3 | 84930 | 1135.5 | 84740 | -471 | -475.1 | weak |
| Put | 85500 | 68920 | 62563 | 781.5 | 84854 | 1230.0 | 84718 | -449 | -448.5 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82600, weakest put writers at 86200. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83100 | 620 | 591 | 1650.1 | 82825 | 2150.0 | 84750 | +481 | -499.9 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +565 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +782 | -182.9 | strong |
| Call | 83400 | 1140 | 1135 | 1726.2 | 83535 | 2008.6 | 85126 | +857 | -282.4 | strong |
| Call | 83500 | 14920 | 14876 | 1919.0 | 83837 | 1935.8 | 85419 | +1150 | -16.7 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +1064 | -642.7 | strong |
| Call | 83700 | 1140 | 1140 | 1612.4 | 83689 | 1798.9 | 85312 | +1043 | -186.5 | strong |
| Call | 83800 | 520 | 520 | 1472.3 | 83474 | 1830.0 | 85272 | +1003 | -357.7 | strong |
| Call | 83900 | 1300 | 1293 | 1517.1 | 83775 | 1778.0 | 85417 | +1148 | -261.0 | strong |
| Call | 84000 | 51180 | 51180 | 1563.8 | 83938 | 1599.2 | 85564 | +1295 | -35.4 | strong |
| Call | 84100 | 940 | 940 | 1552.1 | 84095 | 1610.0 | 85652 | +1383 | -57.9 | strong |
| Call | 84200 | 2520 | 2517 | 1591.0 | 84192 | 1521.5 | 85791 | +1522 | +69.5 | strong |
| Call | 84300 | 800 | 800 | 1403.8 | 84015 | 1446.0 | 85704 | +1435 | -42.2 | strong |
| Call | 84400 | 1060 | 1060 | 1372.6 | 83999 | 1366.8 | 85773 | +1504 | +5.7 | strong |
| Call | 84500 | 47760 | 47760 | 1365.1 | 83962 | 1301.4 | 85865 | +1596 | +63.7 | strong |
| Call | 84600 | 6320 | 6320 | 1466.4 | 84375 | 1266.7 | 86066 | +1797 | +199.8 | strong |
| Call | 84700 | 1120 | 1120 | 1298.5 | 84369 | 1327.0 | 85999 | +1729 | -28.4 | strong |
| Call | 84800 | 1000 | 1000 | 1309.4 | 84509 | 1238.3 | 86109 | +1840 | +71.1 | strong |
| Call | 84900 | 1160 | 1160 | 1213.8 | 84353 | 1176.3 | 86114 | +1845 | +37.4 | strong |
| Call | 85000 | 38140 | 38140 | 1143.5 | 84026 | 1042.8 | 86143 | +1874 | +100.7 | strong |
| Call | 85100 | 1440 | 1440 | 1172.3 | 84542 | 1000.0 | 86272 | +2003 | +172.3 | strong |
| Call | 85200 | 1120 | 1120 | 1090.8 | 84462 | 979.0 | 86291 | +2022 | +111.7 | strong |
| Call | 85300 | 800 | 800 | 924.2 | 83985 | 941.2 | 86224 | +1955 | -17.0 | strong |
| Call | 85400 | 920 | 920 | 952.6 | 84003 | 1084.1 | 86353 | +2084 | -131.5 | strong |
| Call | 85500 | 7900 | 7900 | 938.7 | 84355 | 819.0 | 86439 | +2170 | +119.7 | strong |
| Put | 83100 | 900 | 900 | 747.2 | 83957 | 507.2 | 82353 | +1916 | +240.0 | strong |
| Put | 83200 | 520 | 520 | 837.9 | 83969 | 553.0 | 82362 | +1907 | +284.9 | strong |
| Put | 83300 | 620 | 620 | 835.2 | 84107 | 560.0 | 82465 | +1804 | +275.2 | strong |
| Put | 83400 | 860 | 860 | 984.6 | 83800 | 584.8 | 82415 | +1854 | +399.8 | strong |
| Put | 83500 | 17620 | 17454 | 1013.4 | 83967 | 655.0 | 82487 | +1782 | +358.4 | strong |
| Put | 83600 | 820 | 820 | 1114.5 | 83736 | 651.6 | 82486 | +1784 | +462.8 | strong |
| Put | 83700 | 740 | 740 | 1275.2 | 83575 | 599.5 | 82425 | +1844 | +675.7 | strong |
| Put | 83800 | 680 | 680 | 1127.3 | 83945 | 684.0 | 82673 | +1596 | +443.2 | strong |
| Put | 83900 | 1120 | 1117 | 1046.2 | 83962 | 773.5 | 82854 | +1415 | +272.6 | strong |
| Put | 84000 | 56660 | 56660 | 1125.0 | 84068 | 818.0 | 82875 | +1394 | +306.9 | strong |
| Put | 84100 | 1340 | 1340 | 1122.0 | 84192 | 791.6 | 82978 | +1291 | +330.4 | strong |
| Put | 84200 | 1160 | 1160 | 1191.6 | 84109 | 877.8 | 83008 | +1261 | +313.9 | strong |
| Put | 84300 | 1160 | 1160 | 1339.2 | 84064 | 820.2 | 82961 | +1308 | +518.9 | strong |
| Put | 84400 | 1240 | 1240 | 1333.8 | 84063 | 960.0 | 83066 | +1203 | +373.8 | strong |
| Put | 84500 | 47540 | 47540 | 1431.2 | 84001 | 1005.0 | 83069 | +1200 | +426.2 | strong |
| Put | 84600 | 5920 | 5920 | 1247.4 | 84401 | 1057.2 | 83353 | +916 | +190.2 | strong |
| Put | 84700 | 980 | 980 | 1199.8 | 84406 | 1086.2 | 83500 | +769 | +113.6 | strong |
| Put | 84800 | 1180 | 1180 | 1239.1 | 84453 | 1150.0 | 83561 | +708 | +89.1 | strong |
| Put | 84900 | 940 | 940 | 1392.6 | 84238 | 1179.5 | 83507 | +762 | +213.1 | strong |
| Put | 85000 | 36300 | 36300 | 1470.7 | 84305 | 1250.0 | 83529 | +740 | +220.7 | strong |
| Put | 85100 | 1380 | 1380 | 1380.6 | 84543 | 1302.1 | 83719 | +550 | +78.5 | strong |
| Put | 85200 | 1220 | 1220 | 1262.1 | 84738 | 1209.0 | 83938 | +331 | +53.1 | medium |
| Put | 85300 | 1440 | 1440 | 1717.6 | 84201 | 1139.7 | 83582 | +687 | +578.0 | strong |
| Put | 85400 | 580 | 580 | 1750.6 | 84110 | 1395.0 | 83649 | +620 | +355.6 | strong |
| Put | 85500 | 7120 | 7120 | 1497.3 | 84358 | 1501.2 | 84003 | +266 | -3.9 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 13 | 58% | +0.28% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 9 | 33% | -0.16% | -0.70 to +0.77% | 50% of 2 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 44% | +0.07% | -0.64 to +0.97% | 100% of 2 | too few (9/10) |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | -0.01% | -0.86 to +0.47% | 0% of 2 | too few (9/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 7 | 29% | -0.27% | -0.61 to +0.11% |  | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 1 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 5 | 20% | -0.30% | -0.95 to +0.44% | 50% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 5 | 25% | -0.11% | -0.40 to +0.06% | 100% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 4 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.12% | -0.42 to +1.08% | 50% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · near put wall | 3 | 67% | +0.27% | -0.33 to +0.80% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 50% | -0.08% | -0.21 to +0.05% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 2 | 50% | -0.07% | -0.31 to +0.16% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.40% | -0.40 to -0.40% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 0% | -0.57% | -0.57 to -0.57% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 0% | -0.21% | -0.21 to -0.21% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 127 | 55% | +0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers | 104 | 62% | +0.13% | up |
| intraday | weekly | call writers stronger · few weak writers | 30 | 39% | -0.15% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.69% | too few (4/10) |
| intraday | weekly | writers even · weak puts | 5 | 67% | +0.11% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 11 | 30% | -0.16% | no clear direction |
| day | weekly | writers even · few weak writers | 7 | 33% | -0.16% | too few (6/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +2.02% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 51% | -0.06% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | -0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 44 | 82% | +0.41% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 42 | 67% | +0.26% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 17 | 53% | +0.03% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 12% | -0.50% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.09% | too few (5/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.47% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 29% | -0.32% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.50% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 33% | -0.49% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +2.02% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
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
