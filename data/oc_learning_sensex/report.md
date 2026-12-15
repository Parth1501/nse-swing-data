# Sensex option chain pattern log
Updated 2026-12-15 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 229 snapshots over 18 trading days
- 452 patterns logged; 155 different patterns so far

## Latest read (2026-12-15 11:47:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 2.1 | 84363 | 0.765 | 84400 | 80500 | 85000 | ±1.09% (83442-85285) | 17.73 |
| 2026-12-31 (monthly) | 16.1 | 84363 | 1.053 | 84500 | 84000 | 85000 | ±2.4% (82338-86389) | 14.2 |

- **Weekly, last 30 min**: `PCR up · put writing · walls same · near call wall`. Seen 3 times before; Sensex was up after it 67% of the time, average +0.52%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 130 times before; Sensex was up after it 65% of the time, average +0.16%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 59 times before; Sensex was up after it 52% of the time, average +0.00%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 9 times before; Sensex was up after it 38% of the time, average -0.22%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 3 times before; Sensex was up after it 67% of the time, average -0.39%. Too few outcomes (3/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · mid walls`. Seen 23 times before; Sensex was up after it 68% of the time, average +0.18%. No direction and the walls have not held reliably: no structure.
  - Writers: `writers even · few weak writers`. Seen 175 times before; Sensex was up after it 58% of the time, average +0.05%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 81 times before; Sensex was up after it 54% of the time, average -0.05%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR up · call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 14 times before; Sensex was up after it 36% of the time, average -0.10%. Too few outcomes (14/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 7 times before; Sensex was up after it 43% of the time, average -0.28%. Too few outcomes (7/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 85000, strongest put writers at 83000; weakest call writers at 83500, weakest put writers at 85000. Covers 92% of near-money call OI and 90% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83100 | 7660 | 7191 | 1221.5 | 83941 | 1366.8 | 84322 | -42 | -145.2 | weak |
| Call | 83200 | 8280 | 7786 | 1156.2 | 84039 | 1282.2 | 84356 | -7 | -126.0 | weak |
| Call | 83300 | 10080 | 8768 | 1043.7 | 83861 | 1170.0 | 84344 | -20 | -126.3 | weak |
| Call | 83400 | 41280 | 39206 | 1013.5 | 83902 | 1094.1 | 84413 | +50 | -80.7 | weak |
| Call | 83500 | 79340 | 72130 | 954.7 | 83961 | 1016.1 | 84455 | +91 | -61.4 | weak |
| Call | 83600 | 39780 | 38770 | 866.0 | 83886 | 944.6 | 84466 | +103 | -78.6 | weak |
| Call | 83700 | 48480 | 47102 | 769.3 | 83847 | 866.8 | 84469 | +106 | -97.4 | weak |
| Call | 83800 | 63940 | 59868 | 743.0 | 83948 | 791.1 | 84543 | +180 | -48.1 | weak |
| Call | 83900 | 73380 | 62703 | 688.9 | 83971 | 722.4 | 84589 | +226 | -33.5 | medium |
| Call | 84000 | 250760 | 163123 | 652.0 | 84115 | 656.6 | 84652 | +289 | -4.6 | medium |
| Call | 84100 | 101370 | 81837 | 587.3 | 84126 | 598.6 | 84687 | +324 | -11.3 | medium |
| Call | 84200 | 234180 | 226505 | 542.4 | 84247 | 540.1 | 84742 | +379 | +2.3 | medium |
| Call | 84300 | 396620 | 384129 | 496.2 | 84273 | 487.0 | 84796 | +433 | +9.2 | strong |
| Call | 84400 | 487880 | 469268 | 471.6 | 84304 | 437.4 | 84872 | +508 | +34.2 | strong |
| Call | 84500 | 1077760 | 986143 | 474.3 | 84365 | 391.0 | 84974 | +611 | +83.3 | strong |
| Call | 84600 | 649580 | 624917 | 478.2 | 84440 | 348.8 | 85078 | +715 | +129.4 | strong |
| Call | 84700 | 634860 | 612971 | 433.7 | 84443 | 307.8 | 85134 | +770 | +125.9 | strong |
| Call | 84800 | 705400 | 687057 | 358.8 | 84403 | 272.4 | 85159 | +795 | +86.4 | strong |
| Call | 84900 | 500820 | 483236 | 330.8 | 84410 | 239.0 | 85231 | +867 | +91.8 | strong |
| Call | 85000 | 1470660 | 1332074 | 300.9 | 84414 | 210.2 | 85301 | +938 | +90.7 | strong |
| Call | 85100 | 383600 | 371755 | 253.2 | 84403 | 182.4 | 85353 | +990 | +70.8 | strong |
| Call | 85200 | 357760 | 343528 | 238.1 | 84414 | 159.0 | 85438 | +1075 | +79.1 | strong |
| Call | 85300 | 298080 | 287658 | 200.9 | 84383 | 138.7 | 85501 | +1138 | +62.3 | strong |
| Call | 85400 | 232620 | 212127 | 193.4 | 84357 | 119.7 | 85593 | +1230 | +73.8 | strong |
| Call | 85500 | 872760 | 806607 | 158.5 | 84343 | 102.5 | 85658 | +1295 | +56.0 | strong |
| Call | 85600 | 241520 | 234404 | 133.5 | 84324 | 88.0 | 85733 | +1370 | +45.5 | strong |
| Put | 83100 | 183160 | 176084 | 211.3 | 84181 | 83.9 | 82889 | +1475 | +127.4 | strong |
| Put | 83200 | 208000 | 201067 | 258.7 | 84154 | 100.1 | 82941 | +1422 | +158.6 | strong |
| Put | 83300 | 198800 | 192305 | 262.0 | 84210 | 115.5 | 83038 | +1325 | +146.5 | strong |
| Put | 83400 | 221240 | 212900 | 285.4 | 84209 | 135.1 | 83115 | +1249 | +150.3 | strong |
| Put | 83500 | 458960 | 420017 | 307.9 | 84197 | 156.4 | 83192 | +1171 | +151.5 | strong |
| Put | 83600 | 204420 | 190301 | 407.8 | 84081 | 178.6 | 83192 | +1171 | +229.2 | strong |
| Put | 83700 | 267800 | 257378 | 386.1 | 84152 | 204.8 | 83314 | +1049 | +181.2 | strong |
| Put | 83800 | 321340 | 301943 | 467.6 | 84090 | 233.8 | 83332 | +1031 | +233.8 | strong |
| Put | 83900 | 280600 | 255353 | 502.3 | 84103 | 268.4 | 83398 | +966 | +234.0 | strong |
| Put | 84000 | 705960 | 575821 | 381.6 | 84378 | 304.8 | 83618 | +745 | +76.9 | strong |
| Put | 84100 | 227340 | 202648 | 418.8 | 84370 | 342.9 | 83681 | +682 | +75.9 | strong |
| Put | 84200 | 297960 | 286844 | 453.9 | 84368 | 384.8 | 83746 | +617 | +69.1 | strong |
| Put | 84300 | 449520 | 432908 | 472.9 | 84390 | 431.4 | 83827 | +536 | +41.5 | strong |
| Put | 84400 | 380140 | 372282 | 512.7 | 84422 | 484.1 | 83887 | +476 | +28.6 | strong |
| Put | 84500 | 663020 | 614715 | 518.5 | 84506 | 531.4 | 83982 | +382 | -12.9 | strong |
| Put | 84600 | 320340 | 301640 | 569.9 | 84501 | 593.6 | 84030 | +333 | -23.7 | medium |
| Put | 84700 | 240960 | 228958 | 583.1 | 84569 | 651.5 | 84117 | +246 | -68.4 | medium |
| Put | 84800 | 171020 | 162787 | 670.1 | 84501 | 716.7 | 84130 | +233 | -46.6 | medium |
| Put | 84900 | 110580 | 105782 | 731.7 | 84487 | 781.5 | 84168 | +195 | -49.8 | medium |
| Put | 85000 | 175760 | 155935 | 782.6 | 84506 | 854.9 | 84217 | +146 | -72.2 | weak |
| Put | 85100 | 38140 | 34446 | 861.7 | 84497 | 926.8 | 84238 | +125 | -65.1 | weak |
| Put | 85200 | 32940 | 30781 | 949.2 | 84495 | 1001.9 | 84251 | +113 | -52.6 | weak |
| Put | 85300 | 24760 | 16593 | 1006.2 | 84505 | 1077.2 | 84294 | +70 | -71.1 | weak |
| Put | 85400 | 12620 | 10122 | 1080.7 | 84506 | 1157.2 | 84319 | +44 | -76.5 | weak |
| Put | 85500 | 27120 | 20180 | 1177.7 | 84465 | 1247.3 | 84322 | +41 | -69.7 | weak |
| Put | 85600 | 7780 | 6271 | 1256.9 | 84454 | 1311.7 | 84343 | +20 | -54.8 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 82700, weakest put writers at 86200. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83100 | 600 | 572 | 1650.1 | 82825 | 2353.9 | 84750 | +387 | -703.8 | strong |
| Call | 83200 | 500 | 432 | 1628.8 | 82967 | 2300.0 | 84829 | +465 | -671.2 | strong |
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +668 | +14.4 | strong |
| Call | 83400 | 920 | 916 | 1710.6 | 83545 | 1947.5 | 85111 | +747 | -236.9 | strong |
| Call | 83500 | 14920 | 14880 | 1889.4 | 83853 | 1716.7 | 85389 | +1026 | +172.8 | strong |
| Call | 83600 | 760 | 760 | 1691.7 | 83798 | 1550.0 | 85292 | +928 | +141.7 | strong |
| Call | 83700 | 1120 | 1120 | 1551.6 | 83772 | 1585.2 | 85252 | +888 | -33.6 | strong |
| Call | 83800 | 780 | 780 | 1456.8 | 83795 | 1582.7 | 85257 | +894 | -125.8 | strong |
| Call | 83900 | 1220 | 1217 | 1456.3 | 83927 | 1350.6 | 85356 | +993 | +105.7 | strong |
| Call | 84000 | 42840 | 42840 | 1527.7 | 83970 | 1353.2 | 85528 | +1164 | +174.5 | strong |
| Call | 84100 | 1660 | 1660 | 1395.8 | 84138 | 1277.6 | 85496 | +1132 | +118.2 | strong |
| Call | 84200 | 2360 | 2358 | 1499.5 | 84196 | 1211.0 | 85699 | +1336 | +288.5 | strong |
| Call | 84300 | 1020 | 1020 | 1291.8 | 84229 | 1190.0 | 85592 | +1228 | +101.8 | strong |
| Call | 84400 | 1800 | 1800 | 1221.6 | 84174 | 1130.7 | 85622 | +1258 | +90.9 | strong |
| Call | 84500 | 48760 | 48760 | 1311.3 | 84025 | 1100.0 | 85811 | +1448 | +211.3 | strong |
| Call | 84600 | 7240 | 7240 | 1378.5 | 84366 | 1017.0 | 85979 | +1615 | +361.5 | strong |
| Call | 84700 | 1900 | 1900 | 1143.4 | 84366 | 975.0 | 85843 | +1480 | +168.4 | strong |
| Call | 84800 | 1700 | 1700 | 1148.5 | 84421 | 881.7 | 85948 | +1585 | +266.8 | strong |
| Call | 84900 | 1740 | 1740 | 1079.7 | 84392 | 893.7 | 85980 | +1616 | +186.0 | strong |
| Call | 85000 | 59180 | 59180 | 1046.0 | 84132 | 835.0 | 86046 | +1683 | +211.0 | strong |
| Call | 85100 | 1440 | 1440 | 1121.5 | 84514 | 800.0 | 86222 | +1858 | +321.5 | strong |
| Call | 85200 | 980 | 980 | 1009.5 | 84401 | 989.5 | 86210 | +1846 | +20.1 | strong |
| Call | 85300 | 900 | 900 | 895.3 | 83986 | 735.0 | 86195 | +1832 | +160.3 | strong |
| Call | 85400 | 1160 | 1160 | 869.8 | 84083 | 722.2 | 86270 | +1906 | +147.6 | strong |
| Call | 85500 | 9040 | 9040 | 822.9 | 84325 | 645.4 | 86323 | +1960 | +177.6 | strong |
| Call | 85600 | 1520 | 1520 | 676.6 | 84284 | 655.4 | 86277 | +1913 | +21.3 | strong |
| Put | 83100 | 1080 | 1080 | 683.0 | 84065 | 403.6 | 82417 | +1946 | +279.4 | strong |
| Put | 83200 | 1080 | 1080 | 642.9 | 84183 | 326.6 | 82557 | +1806 | +316.2 | strong |
| Put | 83300 | 680 | 680 | 763.1 | 84162 | 522.5 | 82537 | +1826 | +240.6 | strong |
| Put | 83400 | 1380 | 1380 | 839.3 | 83910 | 519.8 | 82561 | +1803 | +319.5 | strong |
| Put | 83500 | 21280 | 21166 | 873.1 | 84050 | 555.5 | 82627 | +1736 | +317.5 | strong |
| Put | 83600 | 1180 | 1180 | 915.1 | 83892 | 592.7 | 82685 | +1678 | +322.4 | strong |
| Put | 83700 | 940 | 940 | 1107.7 | 83711 | 640.1 | 82592 | +1771 | +467.6 | strong |
| Put | 83800 | 1020 | 1020 | 952.6 | 84051 | 624.2 | 82847 | +1516 | +328.4 | strong |
| Put | 83900 | 880 | 878 | 1032.9 | 83950 | 694.9 | 82867 | +1496 | +338.1 | strong |
| Put | 84000 | 53400 | 53400 | 1085.2 | 84060 | 729.0 | 82915 | +1449 | +356.2 | strong |
| Put | 84100 | 1660 | 1660 | 1041.0 | 84131 | 732.0 | 83059 | +1304 | +309.1 | strong |
| Put | 84200 | 1220 | 1220 | 1019.1 | 84117 | 785.5 | 83181 | +1182 | +233.6 | strong |
| Put | 84300 | 1660 | 1660 | 1087.0 | 84162 | 856.6 | 83213 | +1150 | +230.4 | strong |
| Put | 84400 | 1420 | 1420 | 1103.0 | 84238 | 894.5 | 83297 | +1066 | +208.5 | strong |
| Put | 84500 | 48880 | 48880 | 1303.5 | 84086 | 926.2 | 83197 | +1167 | +377.2 | strong |
| Put | 84600 | 6620 | 6620 | 1175.8 | 84381 | 976.3 | 83424 | +939 | +199.5 | strong |
| Put | 84700 | 1360 | 1360 | 1109.6 | 84448 | 1106.8 | 83590 | +773 | +2.8 | strong |
| Put | 84800 | 1560 | 1560 | 1209.2 | 84390 | 1040.0 | 83591 | +772 | +169.2 | strong |
| Put | 84900 | 1200 | 1200 | 1197.1 | 84404 | 1090.0 | 83703 | +660 | +107.1 | strong |
| Put | 85000 | 41320 | 41320 | 1397.0 | 84328 | 1190.0 | 83603 | +760 | +207.0 | strong |
| Put | 85100 | 1460 | 1460 | 1364.2 | 84543 | 1345.8 | 83736 | +628 | +18.4 | strong |
| Put | 85200 | 1140 | 1140 | 1258.8 | 84731 | 1266.2 | 83941 | +422 | -7.4 | strong |
| Put | 85300 | 1500 | 1500 | 1673.1 | 84232 | 1414.4 | 83627 | +736 | +258.7 | strong |
| Put | 85400 | 660 | 660 | 1717.9 | 84123 | 1531.6 | 83682 | +681 | +186.3 | strong |
| Put | 85500 | 3540 | 3540 | 1486.0 | 84390 | 1570.5 | 84014 | +349 | -84.5 | medium |
| Put | 85600 | 1000 | 1000 | 1818.4 | 84342 | 1660.0 | 83782 | +582 | +158.4 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 27 | 86% | +0.23% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 24 | 68% | +0.18% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 15 | 53% | -0.05% | -0.69 to +1.20% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 12 | 42% | -0.15% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| weekly | PCR down · call writing · walls same · near put wall | 7 | 71% | +0.07% | -0.56 to +0.56% | 0% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 0% of 2 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 50% | -0.16% | -0.63 to +0.24% | 100% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 60% | -0.03% | -0.29 to +0.25% | 33% of 3 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 5 | 80% | +0.07% | -0.40 to +0.65% | 33% of 3 | too few (5/10) |
| weekly | PCR up · put writing · walls up · near put wall | 5 | 60% | +0.21% | -0.33 to +0.80% | 0% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.58% | -0.15 to +1.20% | 0% of 1 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 1 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 67% | +0.52% | -0.10 to +1.01% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 3 | 100% | +0.23% | +0.06 to +0.54% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 67% | +0.34% | -0.16 to +1.00% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 3 | 67% | +0.10% | -0.69 to +0.67% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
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
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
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
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.28% | -0.28 to -0.28% |  | too few (1/10) |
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
| intraday | monthly | writers even · few weak writers | 176 | 58% | +0.05% | up |
| intraday | weekly | writers even · few weak writers | 131 | 65% | +0.16% | up |
| intraday | weekly | call writers stronger · few weak writers | 37 | 56% | -0.07% | no clear direction |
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
| day | monthly | writers even · few weak writers | 15 | 36% | -0.10% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 38% | -0.22% | too few (8/10) |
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
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 86 | 62% | +0.12% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 82 | 54% | -0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 68 | 78% | +0.31% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 60 | 52% | +0.00% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 24 | 65% | +0.07% | no clear direction |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.14% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.07% | too few (4/10) |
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
