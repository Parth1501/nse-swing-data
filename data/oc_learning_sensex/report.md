# Sensex option chain pattern log
Updated 2026-12-09 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 175 snapshots over 14 trading days
- 345 patterns logged; 125 different patterns so far

## Latest read (2026-12-09 12:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 1.1 | 84604 | 0.883 | 84600 | 84000 | 85000 | ±0.81% (83918-85291) | 18.31 |
| 2026-12-31 (monthly) | 22.1 | 84610 | 1.034 | 84500 | 84000 | 85000 | ±2.78% (82256-86964) | 13.84 |

- **Weekly, last 30 min**: `PCR down · unwinding · walls same · mid walls`. Seen 4 times before; Sensex was up after it 33% of the time, average -0.02%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 102 times before; Sensex was up after it 65% of the time, average +0.16%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 42 times before; Sensex was up after it 92% of the time, average +0.49%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.46%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 7 times before; Sensex was up after it 50% of the time, average -0.09%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 50% of the time, average +0.41%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR down · quiet OI · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 124 times before; Sensex was up after it 59% of the time, average +0.06%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 39 times before; Sensex was up after it 73% of the time, average +0.32%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls up · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.63%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 10 times before; Sensex was up after it 40% of the time, average -0.12%. Too few outcomes (10/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.50%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 85000, strongest put writers at 84500; weakest call writers at 84000, weakest put writers at 85000. Covers 93% of near-money call OI and 92% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83400 | 64220 | 7949 | 930.7 | 83964 | 1321.0 | 84331 | -274 | -390.3 | weak |
| Call | 83500 | 90820 | 16538 | 925.3 | 84015 | 1227.4 | 84425 | -179 | -302.1 | weak |
| Call | 83600 | 55880 | 14797 | 768.3 | 83912 | 1139.6 | 84368 | -236 | -371.3 | weak |
| Call | 83700 | 44000 | 14835 | 730.9 | 83950 | 1050.0 | 84431 | -173 | -319.1 | weak |
| Call | 83800 | 49700 | 26987 | 722.3 | 84077 | 962.4 | 84522 | -82 | -240.1 | weak |
| Call | 83900 | 63380 | 46819 | 634.7 | 83978 | 877.0 | 84535 | -70 | -242.3 | weak |
| Call | 84000 | 299240 | 218411 | 633.1 | 84193 | 796.8 | 84633 | +29 | -163.7 | weak |
| Call | 84100 | 93480 | 66020 | 642.7 | 84298 | 716.5 | 84743 | +138 | -73.8 | weak |
| Call | 84200 | 113640 | 94625 | 579.5 | 84353 | 638.3 | 84780 | +175 | -58.8 | weak |
| Call | 84300 | 193440 | 169209 | 510.4 | 84418 | 569.7 | 84810 | +206 | -59.3 | medium |
| Call | 84400 | 375200 | 367218 | 447.5 | 84477 | 500.3 | 84848 | +243 | -52.8 | medium |
| Call | 84500 | 1464880 | 1417318 | 417.3 | 84504 | 438.6 | 84917 | +313 | -21.3 | medium |
| Call | 84600 | 1458260 | 1443949 | 382.3 | 84543 | 382.2 | 84982 | +378 | +0.1 | medium |
| Call | 84700 | 1949980 | 1931757 | 382.0 | 84646 | 330.1 | 85082 | +478 | +51.9 | strong |
| Call | 84800 | 1592660 | 1551961 | 365.1 | 84696 | 280.6 | 85165 | +561 | +84.6 | strong |
| Call | 84900 | 1526020 | 1497395 | 310.4 | 84685 | 238.9 | 85210 | +606 | +71.5 | strong |
| Call | 85000 | 3135420 | 2983940 | 259.4 | 84620 | 202.5 | 85259 | +655 | +57.0 | strong |
| Call | 85100 | 1218840 | 1198495 | 252.4 | 84701 | 168.2 | 85352 | +748 | +84.2 | strong |
| Call | 85200 | 1294340 | 1267823 | 221.8 | 84694 | 140.3 | 85422 | +818 | +81.5 | strong |
| Call | 85300 | 1162600 | 1124955 | 175.7 | 84640 | 117.0 | 85476 | +871 | +58.7 | strong |
| Call | 85400 | 1037300 | 1009711 | 152.2 | 84692 | 96.5 | 85552 | +948 | +55.7 | strong |
| Call | 85500 | 2438180 | 2308355 | 117.2 | 84618 | 78.3 | 85617 | +1013 | +38.9 | strong |
| Call | 85600 | 1134660 | 1088026 | 110.6 | 84673 | 63.4 | 85711 | +1106 | +47.2 | strong |
| Call | 85700 | 838700 | 789961 | 90.2 | 84665 | 52.2 | 85790 | +1186 | +37.9 | strong |
| Call | 85800 | 968060 | 921695 | 73.6 | 84638 | 42.0 | 85874 | +1269 | +31.6 | strong |
| Put | 83400 | 686720 | 591435 | 83.7 | 84606 | 41.7 | 83316 | +1288 | +42.0 | strong |
| Put | 83500 | 1992880 | 1650558 | 96.0 | 84613 | 49.5 | 83404 | +1200 | +46.6 | strong |
| Put | 83600 | 848800 | 689831 | 118.5 | 84521 | 59.4 | 83482 | +1123 | +59.1 | strong |
| Put | 83700 | 872300 | 747016 | 117.6 | 84634 | 70.6 | 83582 | +1022 | +47.0 | strong |
| Put | 83800 | 1035220 | 943192 | 145.5 | 84582 | 83.8 | 83654 | +950 | +61.8 | strong |
| Put | 83900 | 954080 | 877614 | 178.5 | 84529 | 99.7 | 83721 | +883 | +78.8 | strong |
| Put | 84000 | 3074080 | 2910458 | 182.8 | 84612 | 118.2 | 83817 | +787 | +64.6 | strong |
| Put | 84100 | 989700 | 957079 | 205.7 | 84590 | 138.2 | 83894 | +710 | +67.6 | strong |
| Put | 84200 | 1101040 | 1066685 | 234.5 | 84577 | 163.4 | 83965 | +639 | +71.1 | strong |
| Put | 84300 | 1198340 | 1183331 | 238.9 | 84666 | 192.3 | 84061 | +543 | +46.6 | strong |
| Put | 84400 | 1431400 | 1416430 | 288.8 | 84619 | 225.3 | 84111 | +493 | +63.5 | strong |
| Put | 84500 | 3001780 | 2973137 | 294.1 | 84687 | 262.4 | 84206 | +398 | +31.6 | strong |
| Put | 84600 | 1883800 | 1880043 | 331.0 | 84663 | 304.1 | 84269 | +335 | +26.8 | medium |
| Put | 84700 | 1107300 | 1105666 | 366.3 | 84702 | 351.6 | 84334 | +271 | +14.7 | medium |
| Put | 84800 | 594780 | 593010 | 413.2 | 84723 | 401.4 | 84387 | +217 | +11.8 | medium |
| Put | 84900 | 241120 | 240329 | 452.7 | 84747 | 460.1 | 84447 | +157 | -7.5 | weak |
| Put | 85000 | 668180 | 656797 | 489.7 | 84806 | 525.3 | 84510 | +94 | -35.6 | weak |
| Put | 85100 | 118660 | 118110 | 479.9 | 84952 | 591.1 | 84620 | -16 | -111.2 | weak |
| Put | 85200 | 146640 | 145925 | 517.2 | 84977 | 665.2 | 84683 | -78 | -148.0 | weak |
| Put | 85300 | 74820 | 72425 | 591.3 | 84943 | 736.6 | 84709 | -104 | -145.3 | weak |
| Put | 85400 | 32640 | 31605 | 660.3 | 84930 | 818.5 | 84740 | -135 | -158.2 | weak |
| Put | 85500 | 81460 | 73946 | 781.5 | 84854 | 900.2 | 84718 | -114 | -118.7 | weak |
| Put | 85600 | 24320 | 24046 | 844.7 | 84857 | 984.5 | 84755 | -151 | -139.8 | weak |
| Put | 85700 | 11140 | 10916 | 881.1 | 84915 | 1074.3 | 84819 | -215 | -193.2 | weak |
| Put | 85800 | 11120 | 10786 | 996.1 | 84859 | 1164.3 | 84804 | -200 | -168.3 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 83100, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83400 | 1100 | 1095 | 1715.9 | 83508 | 2188.1 | 85116 | +506 | -472.2 | strong |
| Call | 83500 | 15000 | 14956 | 1919.0 | 83837 | 2038.3 | 85419 | +809 | -119.3 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +724 | -642.7 | strong |
| Call | 83700 | 940 | 940 | 1572.7 | 83566 | 1963.3 | 85273 | +663 | -390.6 | strong |
| Call | 83800 | 520 | 520 | 1472.3 | 83474 | 1830.0 | 85272 | +662 | -357.7 | strong |
| Call | 83900 | 1300 | 1293 | 1517.1 | 83775 | 1778.0 | 85417 | +807 | -261.0 | strong |
| Call | 84000 | 51200 | 51200 | 1563.3 | 83937 | 1806.7 | 85563 | +953 | -243.4 | strong |
| Call | 84100 | 940 | 940 | 1552.1 | 84095 | 1610.0 | 85652 | +1042 | -57.9 | strong |
| Call | 84200 | 2320 | 2317 | 1597.0 | 84185 | 1552.7 | 85797 | +1187 | +44.3 | strong |
| Call | 84300 | 760 | 760 | 1401.6 | 84002 | 1485.8 | 85702 | +1092 | -84.2 | strong |
| Call | 84400 | 1000 | 1000 | 1372.9 | 83983 | 1484.7 | 85773 | +1163 | -111.8 | strong |
| Call | 84500 | 47360 | 47360 | 1365.7 | 83958 | 1497.5 | 85866 | +1256 | -131.7 | strong |
| Call | 84600 | 5980 | 5980 | 1477.8 | 84382 | 1418.3 | 86078 | +1468 | +59.5 | strong |
| Call | 84700 | 1100 | 1100 | 1298.0 | 84368 | 1370.0 | 85998 | +1388 | -72.0 | strong |
| Call | 84800 | 940 | 940 | 1314.0 | 84515 | 1255.5 | 86114 | +1504 | +58.4 | strong |
| Call | 84900 | 1080 | 1080 | 1216.5 | 84348 | 1204.2 | 86117 | +1507 | +12.3 | strong |
| Call | 85000 | 37360 | 37360 | 1145.1 | 84020 | 1203.5 | 86145 | +1535 | -58.4 | strong |
| Call | 85100 | 1300 | 1300 | 1187.2 | 84558 | 1168.0 | 86287 | +1677 | +19.2 | strong |
| Call | 85200 | 920 | 920 | 1114.1 | 84497 | 1022.3 | 86314 | +1704 | +91.8 | strong |
| Call | 85300 | 680 | 680 | 921.0 | 83926 | 960.3 | 86221 | +1611 | -39.3 | strong |
| Call | 85400 | 920 | 920 | 952.6 | 84003 | 1084.1 | 86353 | +1743 | -131.5 | strong |
| Call | 85500 | 7760 | 7760 | 940.9 | 84357 | 949.0 | 86441 | +1831 | -8.1 | strong |
| Call | 85600 | 580 | 580 | 987.7 | 84542 | 984.8 | 86588 | +1978 | +2.9 | strong |
| Call | 85700 | 740 | 740 | 825.0 | 84076 | 1007.1 | 86525 | +1915 | -182.1 | strong |
| Call | 85800 | 1280 | 1280 | 667.3 | 83457 | 699.0 | 86467 | +1858 | -31.7 | strong |
| Put | 83400 | 740 | 740 | 1049.4 | 83724 | 600.0 | 82351 | +2259 | +449.4 | strong |
| Put | 83500 | 17700 | 17534 | 1013.8 | 83967 | 558.8 | 82486 | +2124 | +455.0 | strong |
| Put | 83600 | 860 | 860 | 1114.5 | 83736 | 587.8 | 82486 | +2124 | +526.7 | strong |
| Put | 83700 | 740 | 740 | 1275.2 | 83575 | 599.5 | 82425 | +2185 | +675.7 | strong |
| Put | 83800 | 680 | 680 | 1127.3 | 83945 | 630.9 | 82673 | +1937 | +496.4 | strong |
| Put | 83900 | 1060 | 1057 | 1061.6 | 83945 | 745.7 | 82838 | +1771 | +315.9 | strong |
| Put | 84000 | 56680 | 56680 | 1125.0 | 84068 | 694.0 | 82875 | +1735 | +430.9 | strong |
| Put | 84100 | 1380 | 1380 | 1122.0 | 84192 | 681.5 | 82978 | +1632 | +440.6 | strong |
| Put | 84200 | 1160 | 1160 | 1191.6 | 84109 | 820.6 | 83008 | +1601 | +371.0 | strong |
| Put | 84300 | 1160 | 1160 | 1339.2 | 84064 | 820.2 | 82961 | +1649 | +518.9 | strong |
| Put | 84400 | 1280 | 1280 | 1333.8 | 84063 | 860.0 | 83066 | +1544 | +473.8 | strong |
| Put | 84500 | 47460 | 47460 | 1433.6 | 83999 | 868.1 | 83066 | +1543 | +565.5 | strong |
| Put | 84600 | 5940 | 5940 | 1247.4 | 84401 | 935.7 | 83353 | +1257 | +311.7 | strong |
| Put | 84700 | 1060 | 1060 | 1203.5 | 84405 | 991.9 | 83496 | +1113 | +211.6 | strong |
| Put | 84800 | 1740 | 1740 | 1239.1 | 84453 | 1018.0 | 83561 | +1049 | +221.1 | strong |
| Put | 84900 | 1140 | 1140 | 1392.6 | 84238 | 1018.9 | 83507 | +1102 | +373.7 | strong |
| Put | 85000 | 37020 | 37020 | 1470.7 | 84305 | 1095.8 | 83529 | +1081 | +374.9 | strong |
| Put | 85100 | 1400 | 1400 | 1380.6 | 84543 | 1193.7 | 83719 | +890 | +187.0 | strong |
| Put | 85200 | 1240 | 1240 | 1262.1 | 84738 | 1165.0 | 83938 | +672 | +97.0 | strong |
| Put | 85300 | 1440 | 1440 | 1717.6 | 84201 | 1139.7 | 83582 | +1027 | +578.0 | strong |
| Put | 85400 | 580 | 580 | 1750.6 | 84110 | 1395.0 | 83649 | +960 | +355.6 | strong |
| Put | 85500 | 4740 | 4740 | 1505.5 | 84379 | 1315.3 | 83995 | +615 | +190.1 | strong |
| Put | 85600 | 840 | 840 | 1865.5 | 84344 | 1409.0 | 83734 | +875 | +456.6 | strong |
| Put | 85700 | 840 | 840 | 1945.2 | 84346 | 1479.5 | 83755 | +855 | +465.7 | strong |
| Put | 85800 | 880 | 880 | 1998.8 | 84322 | 1473.0 | 83801 | +809 | +525.9 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 12 | 58% | +0.28% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | -0.01% | -0.86 to +0.47% | 0% of 2 | too few (9/10) |
| weekly | PCR down · call writing · walls same · mid walls | 9 | 33% | -0.16% | -0.70 to +0.77% | 50% of 2 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 7 | 43% | -0.22% | -0.61 to +0.19% |  | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls down · mid walls | 5 | 40% | -0.22% | -0.95 to +0.44% | 50% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 5 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.22% | -0.31 to +1.08% | 50% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · near put wall | 3 | 67% | +0.27% | -0.33 to +0.80% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.12% | +0.05 to +0.19% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 2 | 100% | +0.13% | +0.09 to +0.16% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 0% | -0.57% | -0.57 to -0.57% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 100% | +0.10% | +0.10 to +0.10% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% |  | too few (1/10) |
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
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 125 | 59% | +0.06% | no clear direction |
| intraday | weekly | writers even · few weak writers | 103 | 65% | +0.16% | up |
| intraday | weekly | call writers stronger · few weak writers | 29 | 46% | -0.12% | no clear direction |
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
| day | monthly | writers even · few weak writers | 11 | 40% | -0.12% | no clear direction |
| day | weekly | writers even · few weak writers | 8 | 50% | -0.09% | too few (6/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.01% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 43 | 92% | +0.49% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 40 | 73% | +0.32% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 16 | 53% | +0.03% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.40% | too few (8/10) |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.27% | too few (7/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 50% | +0.41% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.50% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.35% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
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
