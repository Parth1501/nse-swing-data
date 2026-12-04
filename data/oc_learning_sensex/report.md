# Sensex option chain pattern log
Updated 2026-12-04 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 141 snapshots over 11 trading days
- 278 patterns logged; 106 different patterns so far

## Latest read (2026-12-03 15:46:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 0.0 | 83367 | 0.986 | 83400 | 83300 | 83500 | ±0.04% (83335-83400) | 137.69 |
| 2026-12-31 (monthly) | 28.0 | 83367 | 1.137 | 84500 | 83000 | 84500 | ±3.19% (80707-86028) | 14.14 |

- **Weekly, last 30 min**: `PCR flat · unwinding · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · weak puts`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.11%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Sensex was up after it 100% of the time, average +0.01%. Too few outcomes (1/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -1.17%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · weak puts`. Seen 1 times before; Sensex was up after it 100% of the time, average +1.08%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · unwinding · walls same · near put wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.02%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 8 times before; Sensex was up after it 100% of the time, average +0.22%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 6 times before; Sensex was up after it 100% of the time, average +0.15%. Too few outcomes (6/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 84000, strongest put writers at 83000; weakest call writers at 83400, weakest put writers at 83300. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 3160 | 2964 | 1131.5 | 83306 | 1170.0 | 83331 | -36 | -38.6 | weak |
| Call | 82300 | 4860 | 4719 | 1004.5 | 83283 | 1069.1 | 83305 | -63 | -64.6 | weak |
| Call | 82400 | 8520 | 8499 | 884.2 | 83251 | 969.0 | 83284 | -83 | -84.7 | weak |
| Call | 82500 | 56300 | 55626 | 693.7 | 83173 | 866.1 | 83194 | -174 | -172.4 | weak |
| Call | 82600 | 14040 | 14012 | 570.7 | 83140 | 766.6 | 83171 | -197 | -195.9 | weak |
| Call | 82700 | 28260 | 28206 | 479.4 | 83136 | 665.9 | 83179 | -188 | -186.4 | weak |
| Call | 82800 | 24400 | 24373 | 402.5 | 83139 | 566.1 | 83202 | -165 | -163.6 | weak |
| Call | 82900 | 112840 | 112673 | 309.4 | 83116 | 466.4 | 83209 | -158 | -156.9 | weak |
| Call | 83000 | 415500 | 414970 | 258.6 | 83134 | 366.6 | 83259 | -109 | -108.0 | weak |
| Call | 83100 | 446420 | 446382 | 165.3 | 83094 | 266.7 | 83265 | -102 | -101.4 | weak |
| Call | 83200 | 686760 | 686674 | 157.6 | 83148 | 167.3 | 83358 | -10 | -9.8 | weak |
| Call | 83300 | 1191000 | 1190964 | 157.4 | 83211 | 67.2 | 83457 | +90 | +90.2 | weak |
| Call | 83400 | 5730420 | 5730311 | 127.8 | 83327 | 0.1 | 83528 | +160 | +127.8 | weak |
| Call | 83500 | 6180300 | 6176149 | 155.0 | 83324 | 0.1 | 83655 | +288 | +154.9 | medium |
| Call | 83600 | 3572860 | 3572567 | 121.5 | 83391 | 0.1 | 83722 | +354 | +121.5 | medium |
| Call | 83700 | 1930320 | 1930019 | 113.2 | 83429 | 0.1 | 83813 | +446 | +113.1 | strong |
| Call | 83800 | 1998060 | 1997606 | 128.7 | 83479 | 0.1 | 83929 | +561 | +128.7 | strong |
| Call | 83900 | 1247700 | 1247292 | 109.0 | 83502 | 0.1 | 84009 | +642 | +109.0 | strong |
| Call | 84000 | 2712660 | 2706493 | 110.8 | 83523 | 0.1 | 84111 | +743 | +110.8 | strong |
| Call | 84100 | 1386440 | 1384725 | 131.6 | 83684 | 0.1 | 84232 | +864 | +131.6 | strong |
| Call | 84200 | 1664380 | 1663297 | 115.6 | 83696 | 0.1 | 84316 | +948 | +115.5 | strong |
| Call | 84300 | 1050900 | 1048066 | 90.6 | 83659 | 0.1 | 84391 | +1023 | +90.5 | strong |
| Call | 84400 | 797980 | 796278 | 106.8 | 83699 | 0.1 | 84507 | +1139 | +106.8 | strong |
| Call | 84500 | 2515060 | 2508010 | 78.7 | 83692 | 0.1 | 84579 | +1211 | +78.6 | strong |
| Call | 84600 | 927440 | 926051 | 77.3 | 83680 | 0.1 | 84677 | +1310 | +77.2 | strong |
| Put | 82200 | 801920 | 799890 | 19.9 | 83522 | 0.1 | 82180 | +1187 | +19.8 | strong |
| Put | 82300 | 1062560 | 1061524 | 16.0 | 83448 | 0.1 | 82284 | +1083 | +16.0 | strong |
| Put | 82400 | 790120 | 788044 | 25.6 | 83539 | 0.1 | 82374 | +993 | +25.6 | strong |
| Put | 82500 | 2049380 | 2038398 | 28.3 | 83509 | 0.1 | 82472 | +896 | +28.3 | strong |
| Put | 82600 | 1126860 | 1125209 | 39.7 | 83441 | 0.1 | 82560 | +807 | +39.6 | strong |
| Put | 82700 | 954900 | 953978 | 42.7 | 83391 | 0.1 | 82657 | +710 | +42.6 | strong |
| Put | 82800 | 1133760 | 1132488 | 56.2 | 83398 | 0.1 | 82744 | +624 | +56.2 | strong |
| Put | 82900 | 1239000 | 1238369 | 56.7 | 83485 | 0.1 | 82843 | +524 | +56.6 | strong |
| Put | 83000 | 3051400 | 3043215 | 63.8 | 83500 | 0.1 | 82936 | +431 | +63.8 | strong |
| Put | 83100 | 2406800 | 2405961 | 90.5 | 83421 | 0.1 | 83010 | +358 | +90.5 | medium |
| Put | 83200 | 4821820 | 4819706 | 83.7 | 83428 | 0.1 | 83116 | +251 | +83.7 | medium |
| Put | 83300 | 7534160 | 7533465 | 95.2 | 83392 | 0.1 | 83205 | +163 | +95.1 | weak |
| Put | 83400 | 2829560 | 2829140 | 156.3 | 83412 | 32.5 | 83244 | +124 | +123.8 | weak |
| Put | 83500 | 1354600 | 1352469 | 218.0 | 83515 | 132.3 | 83282 | +85 | +85.7 | weak |
| Put | 83600 | 676180 | 675984 | 244.4 | 83557 | 232.1 | 83356 | +12 | +12.3 | weak |
| Put | 83700 | 334340 | 334158 | 257.7 | 83645 | 331.9 | 83442 | -75 | -74.2 | weak |
| Put | 83800 | 274460 | 274215 | 292.1 | 83697 | 432.7 | 83508 | -141 | -140.6 | weak |
| Put | 83900 | 195100 | 194590 | 323.6 | 83750 | 531.5 | 83576 | -209 | -207.9 | weak |
| Put | 84000 | 339020 | 335750 | 318.2 | 83932 | 633.0 | 83682 | -314 | -314.8 | weak |
| Put | 84100 | 154760 | 154171 | 278.8 | 84076 | 732.0 | 83821 | -454 | -453.2 | weak |
| Put | 84200 | 91180 | 90975 | 369.0 | 84045 | 832.4 | 83831 | -464 | -463.4 | weak |
| Put | 84300 | 99340 | 97048 | 425.7 | 84275 | 934.1 | 83874 | -507 | -508.5 | weak |
| Put | 84400 | 82240 | 80532 | 460.8 | 84391 | 1030.3 | 83939 | -572 | -569.5 | weak |
| Put | 84500 | 146460 | 143914 | 720.8 | 84045 | 1135.2 | 83779 | -412 | -414.4 | weak |
| Put | 84600 | 86320 | 86149 | 750.6 | 84086 | 1233.5 | 83849 | -482 | -482.9 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 160 | 120 | 2106.2 | 82925 | 2016.4 | 84306 | +939 | +89.8 | strong |
| Call | 82300 | 100 | 100 | 2104.6 | 82925 | 2300.0 | 84405 | +1037 | -195.4 | strong |
| Call | 82400 | 120 | 120 | 1994.6 | 82762 | 2765.2 | 84395 | +1027 | -770.6 | strong |
| Call | 82500 | 780 | 761 | 2475.3 | 83598 | 2216.8 | 84975 | +1608 | +258.5 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +1011 | -10.9 | strong |
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2148.9 | 84546 | +1178 | -303.4 | strong |
| Call | 82800 | 1580 | 1512 | 2270.6 | 83505 | 2066.5 | 85071 | +1703 | +204.1 | strong |
| Call | 82900 | 360 | 331 | 1777.1 | 82912 | 1735.8 | 84677 | +1310 | +41.3 | strong |
| Call | 83000 | 6020 | 5961 | 2024.9 | 83523 | 1881.2 | 85025 | +1658 | +143.7 | strong |
| Call | 83100 | 640 | 611 | 1650.1 | 82825 | 1795.7 | 84750 | +1383 | -145.6 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +1467 | -140.2 | strong |
| Call | 83300 | 480 | 480 | 1751.5 | 83327 | 1710.0 | 85051 | +1684 | +41.5 | strong |
| Call | 83400 | 1280 | 1273 | 1690.4 | 83460 | 1641.5 | 85090 | +1723 | +48.9 | strong |
| Call | 83500 | 16420 | 16365 | 1946.3 | 83829 | 1577.0 | 85446 | +2079 | +369.3 | strong |
| Call | 83600 | 920 | 920 | 1704.9 | 83603 | 1537.8 | 85305 | +1938 | +167.1 | strong |
| Call | 83700 | 1420 | 1420 | 1552.0 | 83471 | 1464.9 | 85252 | +1885 | +87.1 | strong |
| Call | 83800 | 820 | 820 | 1456.9 | 83414 | 1320.2 | 85257 | +1890 | +136.7 | strong |
| Call | 83900 | 1020 | 1007 | 1422.7 | 83432 | 1361.4 | 85323 | +1955 | +61.3 | strong |
| Call | 84000 | 42780 | 42780 | 1524.6 | 83735 | 1306.2 | 85525 | +2157 | +218.3 | strong |
| Call | 84100 | 760 | 760 | 1495.2 | 83729 | 1240.8 | 85595 | +2228 | +254.4 | strong |
| Call | 84200 | 2020 | 2016 | 1626.4 | 84170 | 1243.3 | 85826 | +2459 | +383.1 | strong |
| Call | 84300 | 340 | 340 | 1520.2 | 83927 | 1110.5 | 85820 | +2453 | +409.8 | strong |
| Call | 84400 | 680 | 680 | 1387.9 | 83769 | 1125.0 | 85788 | +2421 | +262.9 | strong |
| Call | 84500 | 52240 | 52240 | 1354.5 | 83843 | 1069.5 | 85854 | +2487 | +284.9 | strong |
| Call | 84600 | 5160 | 5160 | 1571.0 | 84486 | 1018.8 | 86171 | +2804 | +552.2 | strong |
| Put | 82200 | 640 | 640 | 763.8 | 83598 | 517.4 | 81436 | +1931 | +246.4 | strong |
| Put | 82300 | 820 | 820 | 887.8 | 83615 | 707.5 | 81412 | +1955 | +180.3 | strong |
| Put | 82400 | 1180 | 1180 | 909.8 | 83650 | 660.0 | 81490 | +1877 | +249.8 | strong |
| Put | 82500 | 3540 | 3504 | 808.5 | 83656 | 700.0 | 81691 | +1676 | +108.5 | strong |
| Put | 82600 | 1120 | 1120 | 875.0 | 83791 | 723.7 | 81725 | +1642 | +151.3 | strong |
| Put | 82700 | 940 | 940 | 875.7 | 83636 | 762.5 | 81824 | +1543 | +113.2 | strong |
| Put | 82800 | 640 | 640 | 835.0 | 83947 | 832.7 | 81965 | +1402 | +2.3 | strong |
| Put | 82900 | 620 | 620 | 865.9 | 83759 | 834.0 | 82034 | +1333 | +31.9 | strong |
| Put | 83000 | 14800 | 14567 | 956.0 | 83748 | 874.3 | 82044 | +1323 | +81.7 | strong |
| Put | 83100 | 740 | 740 | 980.8 | 83461 | 881.6 | 82119 | +1248 | +99.2 | strong |
| Put | 83200 | 840 | 840 | 1048.2 | 83601 | 964.0 | 82152 | +1216 | +84.2 | strong |
| Put | 83300 | 800 | 800 | 1106.4 | 83603 | 1064.8 | 82194 | +1174 | +41.6 | strong |
| Put | 83400 | 960 | 960 | 1210.7 | 83441 | 1019.2 | 82189 | +1178 | +191.5 | strong |
| Put | 83500 | 17500 | 17310 | 1060.8 | 83909 | 1065.6 | 82439 | +928 | -4.8 | strong |
| Put | 83600 | 980 | 980 | 1211.0 | 83573 | 1111.2 | 82389 | +978 | +99.8 | strong |
| Put | 83700 | 740 | 740 | 1316.6 | 83499 | 1210.6 | 82383 | +984 | +106.0 | strong |
| Put | 83800 | 700 | 700 | 1280.1 | 83771 | 1163.2 | 82520 | +847 | +117.0 | strong |
| Put | 83900 | 600 | 595 | 1342.2 | 83574 | 1230.0 | 82558 | +810 | +112.2 | strong |
| Put | 84000 | 44140 | 44140 | 1283.2 | 83849 | 1294.0 | 82717 | +651 | -10.8 | strong |
| Put | 84100 | 1120 | 1120 | 1403.6 | 83857 | 1326.8 | 82696 | +671 | +76.8 | strong |
| Put | 84200 | 960 | 960 | 1336.3 | 83991 | 1372.6 | 82864 | +504 | -36.3 | strong |
| Put | 84300 | 860 | 860 | 1547.5 | 83865 | 1431.9 | 82753 | +615 | +115.6 | strong |
| Put | 84400 | 1140 | 1140 | 1581.8 | 83842 | 1477.5 | 82818 | +549 | +104.3 | strong |
| Put | 84500 | 49040 | 49040 | 1492.5 | 83940 | 1544.0 | 83007 | +360 | -51.5 | medium |
| Put | 84600 | 5820 | 5820 | 1291.1 | 84378 | 1611.5 | 83309 | +58 | -320.5 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 24 | 91% | +0.24% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 14 | 69% | -0.07% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| weekly | PCR up · put writing · walls same · near put wall | 7 | 100% | +0.20% | +0.03 to +0.47% | 0% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR down · call writing · walls same · mid walls | 5 | 40% | -0.14% | -0.70 to +0.23% | 50% of 2 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 4 | 0% | -0.69% | -1.30 to -0.36% | 100% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 3 | 100% | +0.67% | +0.06 to +1.05% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 50% of 2 | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.80% | +0.80 to +0.80% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 91 | 61% | +0.06% | up |
| intraday | weekly | writers even · few weak writers | 77 | 69% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 42% | -0.14% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 5 | 67% | +0.11% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 8 | 38% | -0.17% | too few (8/10) |
| day | weekly | writers even · few weak writers | 6 | 40% | -0.16% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.08% | too few (1/10) |
| day | monthly | call writers stronger · weak puts | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 63 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 28 | 92% | +0.43% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 24 | 59% | +0.16% | no clear direction |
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
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +1.08% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
