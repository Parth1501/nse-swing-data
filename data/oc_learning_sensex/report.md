# Sensex option chain pattern log
Updated 2026-12-10 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 195 snapshots over 15 trading days
- 385 patterns logged; 137 different patterns so far

## Latest read (2026-12-10 15:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 0.0 | 83840 | 1.074 | 84000 | 83800 | 84000 | ±0.2% (83672-84008) | 58.59 |
| 2026-12-31 (monthly) | 21.0 | 83840 | 1.046 | 84500 | 80000 | 84500 | ±2.75% (81533-86147) | 14.16 |

- **Weekly, last 30 min**: `PCR up · unwinding · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 14 times before; Sensex was up after it 36% of the time, average +0.02%. Too few outcomes (14/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 9 times before; Sensex was up after it 11% of the time, average -0.19%. Too few outcomes (9/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls same · near call wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.69%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 144 times before; Sensex was up after it 53% of the time, average +0.00%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 59 times before; Sensex was up after it 54% of the time, average +0.09%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 11 times before; Sensex was up after it 36% of the time, average -0.19%. Too few outcomes (11/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 33% of the time, average +0.07%. Too few outcomes (3/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 84200, strongest put writers at 83000; weakest call writers at 83900, weakest put writers at 83900. Covers 99% of near-money call OI and 98% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82600 | 9340 | 8012 | 1385.5 | 83998 | 1371.4 | 83986 | +146 | +14.1 | weak |
| Call | 82700 | 9440 | 7302 | 1317.8 | 84022 | 1263.2 | 84018 | +178 | +54.6 | weak |
| Call | 82800 | 11500 | 8910 | 1246.5 | 84011 | 1171.8 | 84047 | +207 | +74.8 | medium |
| Call | 82900 | 11800 | 8632 | 1140.0 | 84013 | 1066.9 | 84040 | +200 | +73.1 | medium |
| Call | 83000 | 21700 | 14130 | 1106.0 | 84095 | 970.5 | 84106 | +266 | +135.5 | medium |
| Call | 83100 | 21240 | 9987 | 1061.1 | 83980 | 867.1 | 84161 | +321 | +194.0 | medium |
| Call | 83200 | 33560 | 13235 | 1066.6 | 84186 | 768.6 | 84267 | +427 | +297.9 | strong |
| Call | 83300 | 28000 | 13671 | 834.1 | 84084 | 665.6 | 84134 | +294 | +168.5 | medium |
| Call | 83400 | 69420 | 41810 | 590.8 | 83952 | 566.0 | 83991 | +151 | +24.8 | weak |
| Call | 83500 | 142580 | 122974 | 564.2 | 84058 | 466.6 | 84064 | +224 | +97.7 | medium |
| Call | 83600 | 107160 | 89882 | 430.3 | 84007 | 367.7 | 84030 | +191 | +62.6 | medium |
| Call | 83700 | 188880 | 179079 | 359.2 | 84043 | 266.7 | 84059 | +219 | +92.5 | medium |
| Call | 83800 | 478400 | 474836 | 212.3 | 83998 | 167.4 | 84012 | +172 | +44.8 | weak |
| Call | 83900 | 2032580 | 2029525 | 106.6 | 83981 | 68.2 | 84007 | +167 | +38.4 | weak |
| Call | 84000 | 8503420 | 8478819 | 66.3 | 83992 | 0.3 | 84066 | +227 | +66.0 | medium |
| Call | 84100 | 4530380 | 4524296 | 80.9 | 84050 | 0.1 | 84181 | +341 | +80.7 | medium |
| Call | 84200 | 3077660 | 3075751 | 99.3 | 84166 | 0.1 | 84299 | +460 | +99.2 | strong |
| Call | 84300 | 2875600 | 2873506 | 124.3 | 84269 | 0.1 | 84424 | +585 | +124.2 | strong |
| Call | 84400 | 2232680 | 2232063 | 145.8 | 84339 | 0.1 | 84546 | +706 | +145.7 | strong |
| Call | 84500 | 2413760 | 2406820 | 147.3 | 84374 | 0.1 | 84647 | +808 | +147.2 | strong |
| Call | 84600 | 1851520 | 1849584 | 146.3 | 84449 | 0.2 | 84746 | +907 | +146.1 | strong |
| Call | 84700 | 1629080 | 1627057 | 125.5 | 84461 | 0.2 | 84825 | +986 | +125.3 | strong |
| Call | 84800 | 1760200 | 1753809 | 109.9 | 84474 | 0.1 | 84910 | +1070 | +109.7 | strong |
| Call | 84900 | 1059720 | 1056362 | 97.5 | 84490 | 0.1 | 84997 | +1158 | +97.3 | strong |
| Call | 85000 | 2696760 | 2676708 | 74.0 | 84468 | 0.1 | 85074 | +1234 | +73.8 | strong |
| Put | 82600 | 526340 | 509221 | 11.1 | 84485 | 0.1 | 82589 | +1251 | +11.0 | strong |
| Put | 82700 | 854740 | 829434 | 12.2 | 84366 | 0.1 | 82688 | +1152 | +12.1 | strong |
| Put | 82800 | 636860 | 605541 | 15.5 | 84503 | 0.2 | 82784 | +1055 | +15.3 | strong |
| Put | 82900 | 699420 | 670836 | 18.1 | 84498 | 0.2 | 82882 | +958 | +17.9 | strong |
| Put | 83000 | 2443280 | 2296524 | 23.7 | 84488 | 0.3 | 82976 | +864 | +23.4 | strong |
| Put | 83100 | 749880 | 724696 | 15.1 | 84389 | 0.2 | 83085 | +755 | +14.9 | strong |
| Put | 83200 | 1167520 | 987940 | 20.9 | 84472 | 0.2 | 83179 | +661 | +20.7 | strong |
| Put | 83300 | 1479320 | 1442342 | 20.2 | 84483 | 0.3 | 83280 | +560 | +19.9 | strong |
| Put | 83400 | 1298020 | 1273635 | 19.1 | 84418 | 0.2 | 83381 | +459 | +18.9 | strong |
| Put | 83500 | 1974440 | 1907517 | 26.7 | 84372 | 0.2 | 83473 | +366 | +26.5 | medium |
| Put | 83600 | 1198840 | 1163438 | 27.5 | 84365 | 0.2 | 83572 | +267 | +27.3 | medium |
| Put | 83700 | 2386080 | 2356974 | 27.1 | 84254 | 0.1 | 83673 | +167 | +27.0 | weak |
| Put | 83800 | 4181720 | 4157362 | 29.2 | 84184 | 0.5 | 83771 | +69 | +28.7 | weak |
| Put | 83900 | 12337380 | 12296696 | 27.1 | 84105 | 1.4 | 83873 | -33 | +25.7 | weak |
| Put | 84000 | 4758740 | 4728623 | 69.5 | 84393 | 33.3 | 83930 | -91 | +36.2 | weak |
| Put | 84100 | 996460 | 994390 | 89.2 | 84330 | 132.2 | 84011 | -171 | -43.1 | weak |
| Put | 84200 | 819180 | 817046 | 121.6 | 84368 | 232.8 | 84078 | -239 | -111.2 | weak |
| Put | 84300 | 827100 | 826244 | 141.7 | 84435 | 331.6 | 84158 | -319 | -189.9 | weak |
| Put | 84400 | 790740 | 789980 | 170.4 | 84463 | 431.3 | 84230 | -390 | -260.9 | weak |
| Put | 84500 | 747120 | 745665 | 238.4 | 84520 | 530.9 | 84262 | -422 | -292.4 | weak |
| Put | 84600 | 559900 | 559764 | 294.3 | 84501 | 632.2 | 84306 | -466 | -337.9 | weak |
| Put | 84700 | 358720 | 358646 | 373.2 | 84495 | 731.5 | 84327 | -487 | -358.3 | weak |
| Put | 84800 | 214280 | 214136 | 429.4 | 84530 | 830.3 | 84371 | -531 | -400.9 | weak |
| Put | 84900 | 127920 | 127775 | 491.4 | 84577 | 930.9 | 84409 | -569 | -439.5 | weak |
| Put | 85000 | 155720 | 154298 | 540.4 | 84645 | 1035.8 | 84460 | -620 | -495.5 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85500. Covers 99% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +539 | -10.9 | strong |
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2140.3 | 84546 | +706 | -294.7 | strong |
| Call | 82800 | 1360 | 1302 | 2270.6 | 83505 | 2941.4 | 85071 | +1231 | -670.9 | strong |
| Call | 82900 | 340 | 312 | 1777.1 | 82912 | 2772.2 | 84677 | +837 | -995.1 | strong |
| Call | 83000 | 5900 | 5860 | 2025.5 | 83666 | 1879.1 | 85026 | +1186 | +146.4 | strong |
| Call | 83100 | 620 | 591 | 1650.1 | 82825 | 2150.0 | 84750 | +910 | -499.9 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +995 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +1212 | -182.9 | strong |
| Call | 83400 | 1120 | 1115 | 1726.2 | 83535 | 2147.3 | 85126 | +1286 | -421.1 | strong |
| Call | 83500 | 15060 | 15017 | 1914.3 | 83843 | 1559.8 | 85414 | +1575 | +354.5 | strong |
| Call | 83600 | 840 | 840 | 1715.6 | 83700 | 1546.4 | 85316 | +1476 | +169.2 | strong |
| Call | 83700 | 1120 | 1120 | 1610.3 | 83694 | 1434.8 | 85310 | +1471 | +175.4 | strong |
| Call | 83800 | 640 | 640 | 1457.3 | 83550 | 1382.1 | 85257 | +1418 | +75.2 | strong |
| Call | 83900 | 1860 | 1854 | 1478.5 | 83869 | 1316.8 | 85379 | +1539 | +161.7 | strong |
| Call | 84000 | 53760 | 53760 | 1552.4 | 83952 | 1248.0 | 85552 | +1713 | +304.4 | strong |
| Call | 84100 | 1560 | 1560 | 1437.9 | 84037 | 1216.2 | 85538 | +1698 | +221.7 | strong |
| Call | 84200 | 2720 | 2717 | 1542.8 | 84173 | 1165.5 | 85743 | +1903 | +377.3 | strong |
| Call | 84300 | 1080 | 1080 | 1364.9 | 84061 | 1078.7 | 85665 | +1825 | +286.2 | strong |
| Call | 84400 | 1600 | 1600 | 1322.7 | 84085 | 1078.4 | 85723 | +1883 | +244.3 | strong |
| Call | 84500 | 56300 | 56300 | 1336.4 | 83990 | 999.6 | 85836 | +1997 | +336.8 | strong |
| Call | 84600 | 7040 | 7040 | 1439.9 | 84373 | 1017.0 | 86040 | +2200 | +422.9 | strong |
| Call | 84700 | 1540 | 1540 | 1207.4 | 84317 | 919.0 | 85907 | +2068 | +288.4 | strong |
| Call | 84800 | 1480 | 1480 | 1251.0 | 84470 | 868.0 | 86051 | +2211 | +382.9 | strong |
| Call | 84900 | 1400 | 1400 | 1141.3 | 84348 | 815.5 | 86041 | +2202 | +325.9 | strong |
| Call | 85000 | 44140 | 44140 | 1111.2 | 84054 | 783.2 | 86111 | +2271 | +327.9 | strong |
| Put | 82600 | 1420 | 1420 | 753.6 | 83973 | 505.0 | 81846 | +1993 | +248.6 | strong |
| Put | 82700 | 2020 | 2020 | 643.1 | 83791 | 534.2 | 82057 | +1783 | +108.8 | strong |
| Put | 82800 | 1760 | 1760 | 633.4 | 83907 | 548.9 | 82167 | +1673 | +84.5 | strong |
| Put | 82900 | 1120 | 1120 | 656.2 | 83968 | 538.0 | 82244 | +1596 | +118.2 | strong |
| Put | 83000 | 16300 | 16131 | 799.1 | 83966 | 621.5 | 82201 | +1639 | +177.6 | strong |
| Put | 83100 | 900 | 900 | 747.2 | 83957 | 461.4 | 82353 | +1487 | +285.8 | strong |
| Put | 83200 | 860 | 860 | 696.6 | 84061 | 627.2 | 82503 | +1336 | +69.4 | strong |
| Put | 83300 | 600 | 600 | 835.2 | 84107 | 511.1 | 82465 | +1375 | +324.1 | strong |
| Put | 83400 | 1280 | 1280 | 880.8 | 83829 | 719.5 | 82519 | +1321 | +161.3 | strong |
| Put | 83500 | 20220 | 20060 | 961.9 | 83993 | 812.0 | 82538 | +1302 | +149.9 | strong |
| Put | 83600 | 1120 | 1120 | 970.4 | 83895 | 755.7 | 82630 | +1210 | +214.7 | strong |
| Put | 83700 | 620 | 620 | 1257.9 | 83600 | 882.3 | 82442 | +1398 | +375.6 | strong |
| Put | 83800 | 900 | 900 | 1054.0 | 83960 | 925.0 | 82746 | +1094 | +129.0 | strong |
| Put | 83900 | 880 | 878 | 1034.6 | 83981 | 947.5 | 82865 | +974 | +87.1 | strong |
| Put | 84000 | 59200 | 59200 | 1104.8 | 84067 | 1012.9 | 82895 | +945 | +91.9 | strong |
| Put | 84100 | 1820 | 1820 | 1059.0 | 84124 | 1013.5 | 83041 | +799 | +45.5 | strong |
| Put | 84200 | 1980 | 1980 | 1078.3 | 84016 | 1067.2 | 83122 | +718 | +11.0 | strong |
| Put | 84300 | 1360 | 1360 | 1175.4 | 84050 | 1132.8 | 83125 | +715 | +42.5 | strong |
| Put | 84400 | 1160 | 1160 | 1237.3 | 84100 | 1182.3 | 83163 | +677 | +55.0 | strong |
| Put | 84500 | 51760 | 51760 | 1366.9 | 84035 | 1261.5 | 83133 | +707 | +105.4 | strong |
| Put | 84600 | 5320 | 5320 | 1236.0 | 84397 | 1277.0 | 83364 | +476 | -40.9 | strong |
| Put | 84700 | 900 | 900 | 1192.0 | 84405 | 1227.2 | 83508 | +332 | -35.2 | medium |
| Put | 84800 | 1280 | 1280 | 1207.8 | 84438 | 1295.0 | 83592 | +248 | -87.2 | medium |
| Put | 84900 | 1000 | 1000 | 1237.0 | 84355 | 1382.8 | 83663 | +177 | -145.8 | weak |
| Put | 85000 | 35660 | 35660 | 1463.2 | 84296 | 1548.8 | 83537 | +303 | -85.6 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 26 | 85% | +0.21% | -0.34 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 15 | 53% | +0.18% | -0.56 to +0.97% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 11 | 36% | -0.30% | -0.69 to +0.19% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 11 | 36% | -0.18% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | -0.01% | -0.86 to +0.47% | 0% of 3 | too few (9/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · call writing · walls same · near put wall | 6 | 67% | -0.01% | -0.56 to +0.29% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 4 | 0% | -0.39% | -0.53 to -0.26% |  | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 4 | 25% | -0.31% | -0.63 to +0.07% | 100% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 4 | 50% | +0.16% | -0.33 to +0.80% | 0% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 33% of 3 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 2 | 50% | -0.06% | -0.15 to +0.03% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 2 | too few (2/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 100% | +0.12% | +0.12 to +0.12% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 145 | 53% | +0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers | 111 | 60% | +0.11% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers | 32 | 48% | -0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.69% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 12 | 36% | -0.19% | no clear direction |
| day | weekly | writers even · few weak writers | 8 | 43% | -0.21% | too few (7/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts | 1 |  |  | too few (0/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 60 | 54% | +0.09% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 51 | 74% | +0.28% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 19 | 56% | +0.02% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.47% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.07% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.01% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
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
