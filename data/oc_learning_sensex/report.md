# Sensex option chain pattern log
Updated 2026-12-16 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 239 snapshots over 19 trading days
- 472 patterns logged; 156 different patterns so far

## Latest read (2026-12-16 09:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 1.2 | 83710 | 0.774 | 84100 | 82000 | 85000 | ±0.86% (82990-84431) | 18.32 |
| 2026-12-31 (monthly) | 15.2 | 83710 | 1.06 | 84500 | 80000 | 85000 | ±2.18% (81883-85538) | 13.09 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls down · mid walls`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.06%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 37 times before; Sensex was up after it 56% of the time, average -0.06%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 8 times before; Sensex was up after it 38% of the time, average -0.43%. Too few outcomes (8/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.31%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls down · near call wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.15%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · weak puts`. Seen 13 times before; Sensex was up after it 62% of the time, average +0.27%. Too few outcomes (13/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls down · near call wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.91%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m up`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 85000, strongest put writers at 83000; weakest call writers at -, weakest put writers at 84000. Covers 98% of near-money call OI and 96% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82500 | 7360 | 3919 | 1815.4 | 84131 | 1330.7 | 84315 | +605 | +484.7 | strong |
| Call | 82600 | 1460 | 1460 | 1876.1 | 84374 | 1626.0 | 84476 | +766 | +250.1 | strong |
| Call | 82700 | 1200 | 1165 | 1595.3 | 84074 | 1137.4 | 84295 | +585 | +457.9 | strong |
| Call | 82800 | 2940 | 2940 | 1536.5 | 84058 | 1050.7 | 84337 | +626 | +485.8 | strong |
| Call | 82900 | 3720 | 3720 | 1313.7 | 83862 | 968.0 | 84214 | +503 | +345.7 | strong |
| Call | 83000 | 57800 | 42278 | 1062.6 | 83842 | 880.0 | 84063 | +352 | +182.6 | medium |
| Call | 83100 | 6980 | 6564 | 1231.0 | 83958 | 795.8 | 84331 | +621 | +435.2 | strong |
| Call | 83200 | 15320 | 14880 | 928.6 | 83869 | 720.6 | 84129 | +418 | +208.0 | strong |
| Call | 83300 | 22920 | 21843 | 781.9 | 83763 | 649.9 | 84082 | +371 | +131.9 | medium |
| Call | 83400 | 42880 | 41031 | 952.6 | 83877 | 579.9 | 84353 | +642 | +372.7 | strong |
| Call | 83500 | 196300 | 190471 | 683.8 | 83825 | 517.0 | 84184 | +473 | +166.8 | strong |
| Call | 83600 | 92720 | 91891 | 697.0 | 83891 | 454.8 | 84297 | +586 | +242.2 | strong |
| Call | 83700 | 166940 | 165716 | 539.8 | 83803 | 399.7 | 84240 | +529 | +140.1 | strong |
| Call | 83800 | 323620 | 320398 | 408.5 | 83749 | 347.8 | 84208 | +498 | +60.7 | strong |
| Call | 83900 | 792660 | 785319 | 324.9 | 83729 | 300.3 | 84225 | +514 | +24.6 | strong |
| Call | 84000 | 1632620 | 1564379 | 299.6 | 83757 | 258.6 | 84300 | +589 | +41.0 | strong |
| Call | 84100 | 1302220 | 1289591 | 236.7 | 83728 | 221.4 | 84337 | +626 | +15.3 | strong |
| Call | 84200 | 1804600 | 1800799 | 211.3 | 83744 | 189.2 | 84411 | +701 | +22.0 | strong |
| Call | 84300 | 1351140 | 1346713 | 205.9 | 83789 | 160.6 | 84506 | +795 | +45.3 | strong |
| Call | 84400 | 1226840 | 1219621 | 211.6 | 83851 | 135.9 | 84612 | +901 | +75.7 | strong |
| Call | 84500 | 2912140 | 2838225 | 273.5 | 84019 | 114.4 | 84773 | +1063 | +159.1 | strong |
| Call | 84600 | 1241540 | 1225279 | 264.3 | 84052 | 95.0 | 84864 | +1154 | +169.3 | strong |
| Call | 84700 | 1023140 | 1008560 | 247.1 | 84071 | 79.4 | 84947 | +1237 | +167.7 | strong |
| Call | 84800 | 1124740 | 1113282 | 191.9 | 84017 | 66.0 | 84992 | +1281 | +125.9 | strong |
| Call | 84900 | 769120 | 757530 | 182.5 | 84042 | 55.1 | 85082 | +1372 | +127.4 | strong |
| Put | 82500 | 1355240 | 1260247 | 46.4 | 84093 | 35.7 | 82454 | +1257 | +10.7 | strong |
| Put | 82600 | 452120 | 445975 | 52.3 | 84125 | 43.9 | 82548 | +1163 | +8.5 | strong |
| Put | 82700 | 438620 | 428617 | 73.7 | 84093 | 54.5 | 82626 | +1084 | +19.1 | strong |
| Put | 82800 | 686380 | 678545 | 77.9 | 84058 | 66.5 | 82722 | +988 | +11.5 | strong |
| Put | 82900 | 429720 | 423095 | 108.2 | 84020 | 81.5 | 82792 | +919 | +26.7 | strong |
| Put | 83000 | 1608260 | 1499160 | 109.8 | 84169 | 98.7 | 82890 | +820 | +11.2 | strong |
| Put | 83100 | 457940 | 452706 | 125.0 | 84063 | 118.5 | 82975 | +735 | +6.4 | strong |
| Put | 83200 | 543440 | 538265 | 143.2 | 84091 | 141.7 | 83057 | +654 | +1.5 | strong |
| Put | 83300 | 622860 | 616876 | 171.6 | 84023 | 169.1 | 83128 | +582 | +2.5 | strong |
| Put | 83400 | 551280 | 543033 | 223.3 | 83970 | 201.2 | 83177 | +534 | +22.1 | strong |
| Put | 83500 | 1447920 | 1410620 | 228.6 | 83994 | 236.5 | 83271 | +439 | -7.9 | strong |
| Put | 83600 | 615020 | 602721 | 290.6 | 83912 | 275.8 | 83309 | +401 | +14.8 | strong |
| Put | 83700 | 846520 | 836690 | 309.2 | 83958 | 320.4 | 83391 | +320 | -11.2 | medium |
| Put | 83800 | 1026840 | 1009405 | 377.2 | 83872 | 368.6 | 83423 | +288 | +8.5 | medium |
| Put | 83900 | 852620 | 834211 | 429.3 | 83830 | 422.1 | 83471 | +240 | +7.2 | medium |
| Put | 84000 | 1374920 | 1261749 | 394.7 | 84103 | 479.1 | 83605 | +105 | -84.4 | weak |
| Put | 84100 | 698180 | 676868 | 488.2 | 83941 | 544.2 | 83612 | +99 | -56.0 | weak |
| Put | 84200 | 556180 | 547455 | 524.7 | 84026 | 610.1 | 83675 | +35 | -85.4 | weak |
| Put | 84300 | 322080 | 310932 | 461.1 | 84403 | 682.2 | 83839 | -128 | -221.1 | weak |
| Put | 84400 | 205180 | 201659 | 485.9 | 84441 | 755.6 | 83914 | -204 | -269.7 | weak |
| Put | 84500 | 671420 | 645007 | 432.4 | 84546 | 831.6 | 84068 | -357 | -399.3 | weak |
| Put | 84600 | 291520 | 282106 | 490.4 | 84538 | 919.6 | 84110 | -399 | -429.2 | weak |
| Put | 84700 | 240300 | 233983 | 514.9 | 84591 | 997.0 | 84185 | -475 | -482.2 | weak |
| Put | 84800 | 139160 | 135041 | 595.5 | 84556 | 1086.8 | 84205 | -494 | -491.3 | weak |
| Put | 84900 | 84620 | 81333 | 710.9 | 84502 | 1180.3 | 84189 | -479 | -469.4 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84500; weakest call writers at -, weakest put writers at 85000. Covers 99% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82500 | 740 | 722 | 2475.3 | 83598 | 2582.3 | 84975 | +1265 | -107.1 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +668 | -10.9 | strong |
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2140.3 | 84546 | +835 | -294.7 | strong |
| Call | 82800 | 1360 | 1302 | 2270.6 | 83505 | 2531.3 | 85071 | +1360 | -260.7 | strong |
| Call | 82900 | 340 | 312 | 1777.1 | 82912 | 2772.2 | 84677 | +967 | -995.1 | strong |
| Call | 83000 | 7180 | 7148 | 2012.4 | 83839 | 1630.0 | 85012 | +1302 | +382.4 | strong |
| Call | 83100 | 600 | 572 | 1650.1 | 82825 | 2353.9 | 84750 | +1040 | -703.8 | strong |
| Call | 83200 | 500 | 432 | 1628.8 | 82967 | 2300.0 | 84829 | +1118 | -671.2 | strong |
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +1321 | +14.4 | strong |
| Call | 83400 | 920 | 916 | 1710.6 | 83545 | 1947.5 | 85111 | +1400 | -236.9 | strong |
| Call | 83500 | 14820 | 14781 | 1884.8 | 83853 | 1327.2 | 85385 | +1674 | +557.6 | strong |
| Call | 83600 | 780 | 780 | 1671.0 | 83794 | 1289.2 | 85271 | +1561 | +381.8 | strong |
| Call | 83700 | 1360 | 1360 | 1492.9 | 83761 | 1219.0 | 85193 | +1482 | +273.9 | strong |
| Call | 83800 | 940 | 940 | 1385.0 | 83775 | 1150.0 | 85185 | +1475 | +235.0 | strong |
| Call | 83900 | 1280 | 1277 | 1429.1 | 83910 | 1108.6 | 85329 | +1619 | +320.5 | strong |
| Call | 84000 | 45140 | 45140 | 1493.8 | 83957 | 1014.0 | 85494 | +1783 | +479.8 | strong |
| Call | 84100 | 2040 | 2040 | 1240.9 | 83979 | 980.0 | 85341 | +1630 | +260.9 | strong |
| Call | 84200 | 3080 | 3078 | 1368.1 | 84077 | 973.1 | 85568 | +1858 | +395.0 | strong |
| Call | 84300 | 1520 | 1520 | 1175.0 | 84098 | 906.5 | 85475 | +1764 | +268.5 | strong |
| Call | 84400 | 1680 | 1680 | 1193.8 | 84159 | 857.2 | 85594 | +1883 | +336.6 | strong |
| Call | 84500 | 51700 | 51700 | 1273.5 | 84023 | 785.8 | 85774 | +2063 | +487.8 | strong |
| Call | 84600 | 7180 | 7180 | 1364.0 | 84356 | 735.2 | 85964 | +2254 | +628.8 | strong |
| Call | 84700 | 2360 | 2360 | 1112.3 | 84386 | 701.8 | 85812 | +2102 | +410.5 | strong |
| Call | 84800 | 2080 | 2080 | 1087.1 | 84352 | 699.7 | 85887 | +2177 | +387.4 | strong |
| Call | 84900 | 2020 | 2020 | 1024.0 | 84322 | 650.0 | 85924 | +2214 | +374.1 | strong |
| Put | 82500 | 5960 | 5947 | 502.5 | 84080 | 388.9 | 81997 | +1713 | +113.7 | strong |
| Put | 82600 | 1440 | 1440 | 658.5 | 84022 | 229.8 | 81942 | +1769 | +428.7 | strong |
| Put | 82700 | 1840 | 1840 | 630.9 | 83811 | 328.6 | 82069 | +1641 | +302.4 | strong |
| Put | 82800 | 1500 | 1500 | 625.8 | 83929 | 267.7 | 82174 | +1536 | +358.1 | strong |
| Put | 82900 | 1100 | 1100 | 635.4 | 84001 | 269.1 | 82265 | +1446 | +366.3 | strong |
| Put | 83000 | 20020 | 19900 | 678.1 | 84071 | 521.1 | 82322 | +1389 | +157.0 | strong |
| Put | 83100 | 1080 | 1080 | 676.7 | 84072 | 471.9 | 82423 | +1287 | +204.9 | strong |
| Put | 83200 | 1080 | 1080 | 631.9 | 84200 | 346.8 | 82568 | +1142 | +285.1 | strong |
| Put | 83300 | 920 | 920 | 659.4 | 84287 | 365.0 | 82641 | +1070 | +294.4 | strong |
| Put | 83400 | 1260 | 1260 | 812.8 | 83946 | 530.0 | 82587 | +1123 | +282.9 | strong |
| Put | 83500 | 20500 | 20391 | 871.1 | 84052 | 700.0 | 82629 | +1082 | +171.1 | strong |
| Put | 83600 | 1320 | 1320 | 866.1 | 83862 | 710.5 | 82734 | +977 | +155.7 | strong |
| Put | 83700 | 600 | 600 | 1107.7 | 83711 | 608.8 | 82592 | +1118 | +498.9 | strong |
| Put | 83800 | 1240 | 1240 | 917.4 | 83974 | 796.6 | 82883 | +828 | +120.8 | strong |
| Put | 83900 | 860 | 859 | 1004.9 | 83917 | 832.1 | 82895 | +815 | +172.7 | strong |
| Put | 84000 | 52740 | 52740 | 1074.4 | 84070 | 916.0 | 82926 | +785 | +158.4 | strong |
| Put | 84100 | 1520 | 1520 | 1026.7 | 84099 | 937.9 | 83073 | +637 | +88.8 | strong |
| Put | 84200 | 920 | 920 | 976.4 | 84100 | 938.3 | 83224 | +487 | +38.1 | strong |
| Put | 84300 | 1120 | 1120 | 1076.2 | 84174 | 907.2 | 83224 | +487 | +168.9 | strong |
| Put | 84400 | 1000 | 1000 | 1085.9 | 84255 | 982.3 | 83314 | +396 | +103.6 | strong |
| Put | 84500 | 58680 | 58680 | 1261.2 | 84029 | 1153.4 | 83239 | +472 | +107.8 | strong |
| Put | 84600 | 5480 | 5480 | 1141.2 | 84403 | 1220.0 | 83459 | +252 | -78.8 | medium |
| Put | 84700 | 860 | 860 | 1104.9 | 84447 | 1100.0 | 83595 | +115 | +4.9 | weak |
| Put | 84800 | 1980 | 1980 | 1085.3 | 84369 | 1229.0 | 83715 | -4 | -143.7 | weak |
| Put | 84900 | 920 | 920 | 1191.8 | 84410 | 1190.0 | 83708 | +2 | +1.8 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 27 | 86% | +0.23% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 26 | 71% | +0.18% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 16 | 50% | -0.06% | -0.69 to +1.20% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 12 | 42% | -0.15% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 33% of 3 | too few (7/10) |
| weekly | PCR down · call writing · walls same · near put wall | 7 | 71% | +0.07% | -0.56 to +0.56% | 0% of 2 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 0% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 1 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 50% | -0.16% | -0.63 to +0.24% | 100% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 5 | 80% | +0.49% | -0.05 to +1.05% | 33% of 3 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.60% | -0.15 to +1.20% | 0% of 1 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 1 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 60% | -0.03% | -0.29 to +0.25% | 33% of 3 | too few (5/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.42% | -0.10 to +1.01% | 0% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 0% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 67% | +0.38% | -0.04 to +1.00% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 3 | 100% | +0.26% | +0.07 to +0.54% |  | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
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
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.89% | -0.89 to -0.89% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.89% | -0.89 to -0.89% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 185 | 57% | +0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers | 140 | 62% | +0.14% | up |
| intraday | weekly | call writers stronger · few weak writers | 38 | 56% | -0.06% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | writers even · weak puts | 14 | 62% | +0.27% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 10 | 100% | +0.35% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 15 | 33% | -0.15% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 33% | -0.28% | too few (9/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · weak puts | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 91 | 52% | -0.06% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 86 | 62% | +0.13% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 69 | 49% | -0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 68 | 78% | +0.31% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 24 | 65% | +0.08% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 9 | 89% | +0.41% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 9 | 38% | -0.43% | too few (8/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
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
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.36% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.52% | too few (4/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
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
