# Sensex option chain pattern log
Updated 2026-12-01 10:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 103 snapshots over 9 trading days
- 202 patterns logged; 90 different patterns so far

## Latest read (2026-12-01 10:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 2.2 | 84439 | 0.88 | 84500 | 84000 | 85000 | ±1.22% (83412-85466) | 19.63 |
| 2026-12-31 (monthly) | 30.2 | 84439 | 1.123 | 84500 | 84000 | 84500 | ±3.34% (81616-87262) | 14.38 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls same · mid walls`. Seen 3 times before; Sensex was up after it 50% of the time, average -0.24%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 60 times before; Sensex was up after it 65% of the time, average +0.18%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 38 times before; Sensex was up after it 61% of the time, average +0.10%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.17%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR up · put and call writing · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 71 times before; Sensex was up after it 62% of the time, average +0.09%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 53 times before; Sensex was up after it 65% of the time, average +0.05%. History points to a bull call debit spread, ATM to about the call wall 84500.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 50% of the time, average -0.01%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 5 times before; Sensex was up after it 40% of the time, average -0.42%. Too few outcomes (5/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 83500, weakest put writers at 85000. Covers 92% of near-money call OI and 94% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 25440 | 21272 | 892.3 | 83562 | 1366.0 | 84092 | -347 | -473.7 | weak |
| Call | 83300 | 46720 | 45399 | 802.1 | 83507 | 1280.8 | 84102 | -337 | -478.7 | weak |
| Call | 83400 | 47160 | 46012 | 761.4 | 83515 | 1193.0 | 84161 | -278 | -431.6 | weak |
| Call | 83500 | 134220 | 115691 | 804.4 | 83709 | 1111.5 | 84304 | -135 | -307.1 | weak |
| Call | 83600 | 81800 | 79548 | 735.2 | 83679 | 1038.5 | 84335 | -104 | -303.4 | weak |
| Call | 83700 | 82780 | 78689 | 727.8 | 83750 | 963.8 | 84428 | -11 | -236.0 | weak |
| Call | 83800 | 63420 | 58313 | 728.7 | 83861 | 907.8 | 84529 | +90 | -179.1 | weak |
| Call | 83900 | 79580 | 71576 | 733.8 | 84025 | 838.8 | 84634 | +195 | -105.0 | medium |
| Call | 84000 | 358640 | 275101 | 682.6 | 83961 | 772.6 | 84683 | +244 | -90.0 | medium |
| Call | 84100 | 175000 | 159077 | 693.3 | 84174 | 710.0 | 84793 | +354 | -16.7 | medium |
| Call | 84200 | 212680 | 198789 | 641.3 | 84182 | 650.2 | 84841 | +402 | -8.9 | strong |
| Call | 84300 | 200000 | 149341 | 612.7 | 84166 | 595.2 | 84913 | +474 | +17.5 | strong |
| Call | 84400 | 322880 | 300568 | 572.0 | 84394 | 541.0 | 84972 | +533 | +31.0 | strong |
| Call | 84500 | 915600 | 839086 | 561.8 | 84486 | 494.0 | 85062 | +623 | +67.8 | strong |
| Call | 84600 | 576660 | 563616 | 550.5 | 84595 | 446.1 | 85150 | +711 | +104.3 | strong |
| Call | 84700 | 508520 | 495994 | 501.0 | 84558 | 401.6 | 85201 | +762 | +99.3 | strong |
| Call | 84800 | 547180 | 535071 | 464.8 | 84582 | 362.9 | 85265 | +826 | +101.9 | strong |
| Call | 84900 | 454920 | 446406 | 426.2 | 84626 | 325.2 | 85326 | +887 | +100.9 | strong |
| Call | 85000 | 1353220 | 1245885 | 369.0 | 84502 | 293.2 | 85369 | +930 | +75.8 | strong |
| Call | 85100 | 336780 | 328242 | 336.4 | 84530 | 260.0 | 85436 | +997 | +76.4 | strong |
| Call | 85200 | 314100 | 306353 | 296.2 | 84504 | 231.1 | 85496 | +1057 | +65.2 | strong |
| Call | 85300 | 296440 | 282752 | 267.2 | 84529 | 205.5 | 85567 | +1128 | +61.7 | strong |
| Call | 85400 | 237160 | 227460 | 238.0 | 84499 | 181.2 | 85638 | +1199 | +56.8 | strong |
| Call | 85500 | 618720 | 570895 | 213.3 | 84445 | 160.4 | 85713 | +1274 | +52.9 | strong |
| Call | 85600 | 197120 | 182182 | 185.9 | 84359 | 140.8 | 85786 | +1347 | +45.2 | strong |
| Call | 85700 | 205380 | 187424 | 162.1 | 84306 | 123.2 | 85862 | +1423 | +38.9 | strong |
| Put | 83200 | 203520 | 190013 | 231.4 | 84278 | 117.0 | 82969 | +1470 | +114.4 | strong |
| Put | 83300 | 153480 | 147895 | 342.1 | 84094 | 133.7 | 82958 | +1481 | +208.5 | strong |
| Put | 83400 | 197620 | 188455 | 304.7 | 84220 | 152.7 | 83095 | +1344 | +152.0 | strong |
| Put | 83500 | 516040 | 468091 | 308.0 | 84262 | 173.3 | 83192 | +1247 | +134.7 | strong |
| Put | 83600 | 202080 | 194766 | 426.7 | 84098 | 197.8 | 83173 | +1266 | +228.9 | strong |
| Put | 83700 | 185740 | 175815 | 430.6 | 84146 | 224.0 | 83269 | +1170 | +206.6 | strong |
| Put | 83800 | 253760 | 243144 | 405.5 | 84228 | 251.6 | 83394 | +1045 | +153.9 | strong |
| Put | 83900 | 252340 | 235078 | 465.6 | 84180 | 284.1 | 83434 | +1005 | +181.6 | strong |
| Put | 84000 | 1076940 | 996329 | 436.1 | 84304 | 318.9 | 83564 | +875 | +117.3 | strong |
| Put | 84100 | 377140 | 364984 | 540.2 | 84166 | 355.1 | 83560 | +879 | +185.2 | strong |
| Put | 84200 | 396140 | 388583 | 515.2 | 84313 | 396.0 | 83685 | +754 | +119.2 | strong |
| Put | 84300 | 369400 | 347010 | 512.0 | 84381 | 438.4 | 83788 | +651 | +73.7 | strong |
| Put | 84400 | 441160 | 417581 | 504.8 | 84465 | 485.7 | 83895 | +544 | +19.1 | strong |
| Put | 84500 | 827760 | 784661 | 505.1 | 84572 | 536.6 | 83995 | +444 | -31.5 | strong |
| Put | 84600 | 533240 | 529436 | 488.9 | 84700 | 591.0 | 84111 | +328 | -102.1 | medium |
| Put | 84700 | 342980 | 338966 | 554.0 | 84656 | 645.0 | 84146 | +293 | -91.0 | medium |
| Put | 84800 | 256660 | 253408 | 582.6 | 84730 | 706.9 | 84217 | +222 | -124.3 | medium |
| Put | 84900 | 147660 | 145464 | 627.0 | 84757 | 770.0 | 84273 | +166 | -143.0 | weak |
| Put | 85000 | 320100 | 307830 | 680.2 | 84841 | 835.0 | 84320 | +119 | -154.8 | weak |
| Put | 85100 | 44660 | 42069 | 742.1 | 84777 | 911.7 | 84358 | +81 | -169.6 | weak |
| Put | 85200 | 27560 | 25774 | 823.4 | 84691 | 1003.1 | 84377 | +62 | -179.7 | weak |
| Put | 85300 | 29220 | 22469 | 872.3 | 84709 | 1060.2 | 84428 | +11 | -187.9 | weak |
| Put | 85400 | 20820 | 19524 | 957.1 | 84663 | 1138.2 | 84443 | -4 | -181.1 | weak |
| Put | 85500 | 35000 | 33572 | 1072.5 | 84608 | 1216.5 | 84427 | +12 | -144.0 | weak |
| Put | 85600 | 7960 | 7550 | 1093.2 | 84733 | 1294.2 | 84507 | -68 | -201.0 | weak |
| Put | 85700 | 5900 | 5062 | 1151.2 | 84726 | 1392.1 | 84549 | -110 | -240.9 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 82900, weakest put writers at 86200. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 460 | 374 | 1599.7 | 82751 | 2616.2 | 84800 | +361 | -1016.5 | medium |
| Call | 83300 | 420 | 420 | 1782.3 | 83333 | 2494.2 | 85082 | +643 | -711.9 | strong |
| Call | 83400 | 740 | 732 | 1775.4 | 83538 | 2296.1 | 85175 | +736 | -520.6 | strong |
| Call | 83500 | 12020 | 11956 | 2153.1 | 84063 | 2205.6 | 85653 | +1214 | -52.4 | strong |
| Call | 83600 | 660 | 660 | 1790.5 | 83671 | 2076.9 | 85390 | +951 | -286.4 | strong |
| Call | 83700 | 860 | 860 | 1637.0 | 83402 | 2105.7 | 85337 | +898 | -468.7 | strong |
| Call | 83800 | 440 | 440 | 1540.0 | 83472 | 2272.6 | 85340 | +901 | -732.6 | strong |
| Call | 83900 | 660 | 643 | 1490.7 | 83446 | 2315.2 | 85391 | +952 | -824.5 | strong |
| Call | 84000 | 28700 | 28700 | 1726.2 | 83990 | 1870.0 | 85726 | +1287 | -143.8 | strong |
| Call | 84100 | 560 | 560 | 1601.3 | 83856 | 2119.2 | 85701 | +1262 | -517.8 | strong |
| Call | 84200 | 520 | 516 | 1520.1 | 83724 | 2057.3 | 85720 | +1281 | -537.2 | strong |
| Call | 84300 | 440 | 440 | 1582.2 | 83989 | 1890.4 | 85882 | +1443 | -308.2 | strong |
| Call | 84400 | 800 | 800 | 1453.1 | 83822 | 1650.0 | 85853 | +1414 | -196.9 | strong |
| Call | 84500 | 37780 | 37780 | 1384.7 | 83831 | 1567.4 | 85885 | +1446 | -182.7 | strong |
| Call | 84600 | 5420 | 5420 | 1608.0 | 84517 | 1565.0 | 86208 | +1769 | +43.0 | strong |
| Call | 84700 | 620 | 620 | 1283.1 | 83727 | 1534.8 | 85983 | +1544 | -251.7 | strong |
| Call | 84800 | 640 | 640 | 1293.3 | 83935 | 1404.8 | 86093 | +1654 | -111.4 | strong |
| Call | 84900 | 840 | 840 | 1218.4 | 83822 | 1395.3 | 86118 | +1679 | -177.0 | strong |
| Call | 85000 | 20960 | 20960 | 1289.5 | 84098 | 1320.2 | 86289 | +1850 | -30.7 | strong |
| Call | 85100 | 620 | 620 | 990.7 | 83548 | 1508.2 | 86091 | +1652 | -517.6 | strong |
| Call | 85200 | 640 | 640 | 1058.4 | 83769 | 1288.2 | 86258 | +1819 | -229.8 | strong |
| Call | 85300 | 160 | 160 | 1003.2 | 83797 | 1229.2 | 86303 | +1864 | -225.9 | strong |
| Call | 85400 | 440 | 440 | 871.4 | 83363 | 1233.1 | 86271 | +1832 | -361.7 | strong |
| Call | 85500 | 4300 | 4300 | 1069.5 | 84071 | 1088.5 | 86570 | +2131 | -18.9 | strong |
| Call | 85600 | 180 | 180 | 854.8 | 83587 | 1227.0 | 86455 | +2016 | -372.2 | strong |
| Call | 85700 | 600 | 600 | 805.0 | 83472 | 1068.8 | 86505 | +2066 | -263.7 | strong |
| Put | 83200 | 320 | 320 | 1252.7 | 83524 | 701.5 | 81947 | +2492 | +551.2 | strong |
| Put | 83300 | 320 | 320 | 1319.5 | 83420 | 737.3 | 81981 | +2458 | +582.2 | strong |
| Put | 83400 | 700 | 700 | 1367.2 | 83446 | 766.5 | 82033 | +2406 | +600.7 | strong |
| Put | 83500 | 14220 | 13980 | 1025.1 | 84186 | 848.0 | 82475 | +1964 | +177.1 | strong |
| Put | 83600 | 980 | 980 | 1422.9 | 83493 | 795.7 | 82177 | +2262 | +627.2 | strong |
| Put | 83700 | 560 | 560 | 1520.5 | 83381 | 835.6 | 82179 | +2260 | +684.9 | strong |
| Put | 83800 | 780 | 780 | 1269.4 | 83916 | 838.4 | 82531 | +1908 | +431.0 | strong |
| Put | 83900 | 380 | 372 | 1462.9 | 83661 | 932.0 | 82437 | +2002 | +530.9 | strong |
| Put | 84000 | 30460 | 30460 | 1236.5 | 84099 | 1006.5 | 82763 | +1676 | +230.0 | strong |
| Put | 84100 | 1360 | 1360 | 1427.7 | 83930 | 929.6 | 82672 | +1767 | +498.1 | strong |
| Put | 84200 | 1060 | 1060 | 1335.2 | 84046 | 1020.0 | 82865 | +1574 | +315.2 | strong |
| Put | 84300 | 980 | 980 | 1572.5 | 83837 | 1143.8 | 82728 | +1711 | +428.6 | strong |
| Put | 84400 | 1200 | 1200 | 1645.3 | 83780 | 1172.7 | 82755 | +1684 | +472.6 | strong |
| Put | 84500 | 38300 | 38300 | 1570.0 | 83903 | 1223.0 | 82930 | +1509 | +347.0 | strong |
| Put | 84600 | 2120 | 2120 | 1319.0 | 84449 | 1234.9 | 83281 | +1158 | +84.1 | strong |
| Put | 84700 | 740 | 740 | 1611.4 | 84114 | 1266.6 | 83089 | +1350 | +344.8 | strong |
| Put | 84800 | 880 | 880 | 1601.6 | 84234 | 1344.9 | 83198 | +1241 | +256.7 | strong |
| Put | 84900 | 700 | 700 | 2164.5 | 83312 | 1411.7 | 82736 | +1704 | +752.8 | strong |
| Put | 85000 | 20080 | 20080 | 1614.5 | 84238 | 1399.5 | 83386 | +1053 | +215.0 | strong |
| Put | 85100 | 700 | 700 | 1769.2 | 84106 | 1540.0 | 83331 | +1108 | +229.2 | strong |
| Put | 85200 | 900 | 900 | 1951.1 | 83930 | 1441.0 | 83249 | +1190 | +510.0 | strong |
| Put | 85300 | 1160 | 1160 | 2001.9 | 83897 | 1469.8 | 83298 | +1141 | +532.1 | strong |
| Put | 85400 | 520 | 520 | 1862.7 | 84099 | 1412.5 | 83537 | +902 | +450.2 | strong |
| Put | 85500 | 2060 | 2060 | 2306.0 | 83634 | 1650.0 | 83194 | +1245 | +656.0 | strong |
| Put | 85600 | 1720 | 1720 | 2077.2 | 84179 | 1546.0 | 83523 | +916 | +531.3 | strong |
| Put | 85700 | 1160 | 1160 | 2098.6 | 84213 | 1826.9 | 83601 | +838 | +271.7 | strong |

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
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.57% | -0.94 to +0.01% |  | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 50% | -0.24% | -1.15 to +0.66% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 3 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| weekly | PCR up · put writing · walls same · near put wall | 3 | 100% | +0.24% | +0.03 to +0.47% | 0% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.37% | -0.44 to -0.26% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 2 | 0% | -0.61% | -0.95 to -0.27% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 0% | -0.70% | -0.70 to -0.70% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.27% | -0.27 to -0.27% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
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
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.68% | -0.68 to -0.68% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.68% | -0.68 to -0.68% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 72 | 62% | +0.09% | no clear direction |
| intraday | weekly | writers even · few weak writers | 61 | 65% | +0.18% | up |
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
| day | monthly | writers even · few weak writers | 7 | 50% | -0.01% | too few (6/10) |
| day | weekly | writers even · few weak writers | 5 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.68% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 54 | 65% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 39 | 61% | +0.10% | no clear direction |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 6 | 40% | -0.42% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.68% | too few (1/10) |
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
