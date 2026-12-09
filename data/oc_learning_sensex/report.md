# Sensex option chain pattern log
Updated 2026-12-09 10:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 171 snapshots over 14 trading days
- 337 patterns logged; 124 different patterns so far

## Latest read (2026-12-09 10:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 1.2 | 84451 | 0.94 | 84600 | 84000 | 86000 | ±0.89% (83696-85205) | 19.49 |
| 2026-12-31 (monthly) | 22.2 | 84451 | 1.117 | 84500 | 84000 | 84500 | ±2.8% (82084-86818) | 14.05 |

- **Weekly, last 30 min**: `PCR up · call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · few weak writers`. Seen 27 times before; Sensex was up after it 42% of the time, average -0.14%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 6 times before; Sensex was up after it 17% of the time, average -0.60%. Too few outcomes (6/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR up · put and call writing · walls down · near call wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.05%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 120 times before; Sensex was up after it 58% of the time, average +0.06%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 79 times before; Sensex was up after it 53% of the time, average -0.05%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 10 times before; Sensex was up after it 40% of the time, average -0.14%. Too few outcomes (10/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 7 times before; Sensex was up after it 43% of the time, average -0.29%. Too few outcomes (7/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 84000, weakest put writers at 84700. Covers 93% of near-money call OI and 89% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 31100 | 3645 | 1050.4 | 83919 | 1311.6 | 84250 | -200 | -261.2 | weak |
| Call | 83300 | 39940 | 3453 | 972.5 | 83920 | 1210.5 | 84273 | -178 | -237.9 | weak |
| Call | 83400 | 64420 | 7045 | 899.4 | 83891 | 1142.7 | 84299 | -151 | -243.3 | weak |
| Call | 83500 | 98140 | 17570 | 919.0 | 84003 | 1054.2 | 84419 | -32 | -135.3 | weak |
| Call | 83600 | 57520 | 14393 | 753.0 | 83869 | 957.5 | 84353 | -98 | -204.5 | weak |
| Call | 83700 | 47780 | 15832 | 727.0 | 83937 | 880.0 | 84427 | -24 | -153.0 | weak |
| Call | 83800 | 60860 | 31120 | 707.2 | 84021 | 806.3 | 84507 | +57 | -99.1 | weak |
| Call | 83900 | 64440 | 46710 | 623.8 | 83939 | 727.7 | 84524 | +73 | -103.9 | weak |
| Call | 84000 | 347680 | 239024 | 626.2 | 84134 | 655.0 | 84626 | +176 | -28.9 | weak |
| Call | 84100 | 93780 | 61003 | 657.6 | 84252 | 588.4 | 84758 | +307 | +69.2 | medium |
| Call | 84200 | 133840 | 105820 | 596.8 | 84321 | 525.5 | 84797 | +346 | +71.3 | medium |
| Call | 84300 | 205560 | 168212 | 535.3 | 84399 | 464.0 | 84835 | +385 | +71.3 | strong |
| Call | 84400 | 408720 | 391094 | 490.1 | 84502 | 409.9 | 84890 | +439 | +80.2 | strong |
| Call | 84500 | 1281760 | 1218404 | 451.7 | 84532 | 358.4 | 84952 | +501 | +93.3 | strong |
| Call | 84600 | 1262800 | 1247786 | 395.8 | 84557 | 311.4 | 84996 | +545 | +84.5 | strong |
| Call | 84700 | 1786220 | 1767493 | 396.4 | 84669 | 268.5 | 85096 | +646 | +127.9 | strong |
| Call | 84800 | 1658720 | 1611956 | 377.5 | 84715 | 231.0 | 85178 | +727 | +146.5 | strong |
| Call | 84900 | 1487500 | 1456819 | 322.2 | 84708 | 197.0 | 85222 | +772 | +125.2 | strong |
| Call | 85000 | 2804480 | 2646601 | 275.9 | 84648 | 168.2 | 85276 | +825 | +107.7 | strong |
| Call | 85100 | 1126980 | 1103580 | 279.9 | 84755 | 142.3 | 85380 | +929 | +137.5 | strong |
| Call | 85200 | 1362180 | 1331377 | 231.1 | 84707 | 119.0 | 85431 | +980 | +112.0 | strong |
| Call | 85300 | 1053200 | 1013744 | 188.4 | 84670 | 99.2 | 85488 | +1038 | +89.3 | strong |
| Call | 85400 | 884080 | 854982 | 166.4 | 84722 | 82.3 | 85566 | +1116 | +84.1 | strong |
| Call | 85500 | 2042380 | 1896426 | 131.3 | 84632 | 68.4 | 85631 | +1181 | +63.0 | strong |
| Call | 85600 | 1026700 | 979716 | 117.1 | 84698 | 55.9 | 85717 | +1266 | +61.2 | strong |
| Call | 85700 | 786340 | 736498 | 93.9 | 84675 | 46.0 | 85794 | +1343 | +47.9 | strong |
| Put | 83200 | 1010560 | 524689 | 69.2 | 84605 | 48.6 | 83131 | +1320 | +20.6 | strong |
| Put | 83300 | 788340 | 684027 | 61.4 | 84656 | 58.4 | 83239 | +1212 | +3.1 | strong |
| Put | 83400 | 671240 | 567727 | 87.7 | 84616 | 70.5 | 83312 | +1138 | +17.2 | strong |
| Put | 83500 | 1787680 | 1445358 | 100.6 | 84624 | 84.2 | 83399 | +1051 | +16.4 | strong |
| Put | 83600 | 774100 | 603909 | 128.0 | 84520 | 100.6 | 83472 | +979 | +27.4 | strong |
| Put | 83700 | 956380 | 816560 | 118.2 | 84636 | 119.4 | 83582 | +869 | -1.2 | strong |
| Put | 83800 | 938120 | 838273 | 155.2 | 84589 | 140.3 | 83645 | +806 | +14.8 | strong |
| Put | 83900 | 795680 | 708708 | 198.5 | 84535 | 165.3 | 83701 | +749 | +33.2 | strong |
| Put | 84000 | 2656560 | 2488317 | 191.8 | 84620 | 193.5 | 83808 | +642 | -1.7 | strong |
| Put | 84100 | 744740 | 711592 | 217.5 | 84614 | 225.8 | 83883 | +568 | -8.3 | strong |
| Put | 84200 | 970080 | 932643 | 237.6 | 84599 | 261.4 | 83962 | +488 | -23.8 | strong |
| Put | 84300 | 982880 | 967758 | 235.2 | 84705 | 302.8 | 84065 | +386 | -67.6 | strong |
| Put | 84400 | 1221120 | 1203834 | 281.7 | 84671 | 347.6 | 84118 | +332 | -66.0 | medium |
| Put | 84500 | 2218940 | 2189598 | 294.6 | 84726 | 395.8 | 84205 | +245 | -101.2 | medium |
| Put | 84600 | 1263520 | 1258994 | 324.7 | 84728 | 449.1 | 84275 | +175 | -124.4 | weak |
| Put | 84700 | 1296480 | 1294032 | 361.4 | 84732 | 507.1 | 84339 | +112 | -145.6 | weak |
| Put | 84800 | 697860 | 695280 | 405.1 | 84756 | 569.4 | 84395 | +56 | -164.3 | weak |
| Put | 84900 | 260440 | 259417 | 447.6 | 84772 | 633.4 | 84452 | -2 | -185.8 | weak |
| Put | 85000 | 633100 | 620477 | 481.8 | 84839 | 704.0 | 84518 | -68 | -222.2 | weak |
| Put | 85100 | 135200 | 134513 | 466.2 | 84986 | 777.4 | 84634 | -183 | -311.2 | weak |
| Put | 85200 | 151660 | 150890 | 511.0 | 84992 | 853.5 | 84689 | -238 | -342.5 | weak |
| Put | 85300 | 74020 | 71551 | 582.9 | 84959 | 928.1 | 84717 | -267 | -345.2 | weak |
| Put | 85400 | 34500 | 33335 | 649.7 | 84952 | 1020.6 | 84750 | -300 | -370.9 | weak |
| Put | 85500 | 74360 | 66557 | 757.8 | 84893 | 1106.7 | 84742 | -292 | -348.9 | weak |
| Put | 85600 | 20360 | 20080 | 786.2 | 84933 | 1181.8 | 84814 | -363 | -395.6 | weak |
| Put | 85700 | 12560 | 12299 | 868.4 | 84930 | 1283.0 | 84832 | -381 | -414.6 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82700, weakest put writers at 86200. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +384 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +601 | -182.9 | strong |
| Call | 83400 | 1120 | 1114 | 1708.6 | 83491 | 2494.4 | 85109 | +658 | -785.9 | strong |
| Call | 83500 | 14980 | 14936 | 1918.9 | 83836 | 2110.1 | 85419 | +968 | -191.2 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +883 | -642.7 | strong |
| Call | 83700 | 980 | 980 | 1572.7 | 83566 | 1982.8 | 85273 | +822 | -410.1 | strong |
| Call | 83800 | 620 | 620 | 1472.3 | 83474 | 1806.3 | 85272 | +822 | -334.0 | strong |
| Call | 83900 | 1360 | 1352 | 1517.1 | 83775 | 1820.0 | 85417 | +966 | -302.9 | strong |
| Call | 84000 | 51180 | 51180 | 1563.1 | 83936 | 1691.2 | 85563 | +1113 | -128.1 | strong |
| Call | 84100 | 900 | 900 | 1549.6 | 84079 | 1670.0 | 85650 | +1199 | -120.4 | strong |
| Call | 84200 | 2320 | 2317 | 1597.0 | 84185 | 1552.7 | 85797 | +1346 | +44.3 | strong |
| Call | 84300 | 740 | 740 | 1399.3 | 83990 | 1700.0 | 85699 | +1249 | -300.7 | strong |
| Call | 84400 | 820 | 820 | 1356.2 | 83846 | 1571.6 | 85756 | +1306 | -215.4 | strong |
| Call | 84500 | 46640 | 46640 | 1365.1 | 83950 | 1382.2 | 85865 | +1415 | -17.1 | strong |
| Call | 84600 | 5860 | 5860 | 1479.1 | 84377 | 1324.8 | 86079 | +1628 | +154.4 | strong |
| Call | 84700 | 1000 | 1000 | 1292.5 | 84342 | 1400.0 | 85992 | +1542 | -107.5 | strong |
| Call | 84800 | 840 | 840 | 1320.5 | 84511 | 1202.0 | 86121 | +1670 | +118.5 | strong |
| Call | 84900 | 1060 | 1060 | 1217.3 | 84346 | 1166.5 | 86117 | +1667 | +50.8 | strong |
| Call | 85000 | 37780 | 37780 | 1145.3 | 84017 | 1103.4 | 86145 | +1695 | +42.0 | strong |
| Call | 85100 | 1240 | 1240 | 1193.8 | 84557 | 1098.8 | 86294 | +1843 | +95.0 | strong |
| Call | 85200 | 920 | 920 | 1114.1 | 84497 | 1022.3 | 86314 | +1863 | +91.8 | strong |
| Call | 85300 | 700 | 700 | 921.0 | 83926 | 960.3 | 86221 | +1770 | -39.3 | strong |
| Call | 85400 | 920 | 920 | 952.6 | 84003 | 1084.1 | 86353 | +1902 | -131.5 | strong |
| Call | 85500 | 7900 | 7900 | 941.0 | 84356 | 874.0 | 86441 | +1990 | +66.9 | strong |
| Call | 85600 | 580 | 580 | 987.7 | 84542 | 984.8 | 86588 | +2137 | +2.9 | strong |
| Call | 85700 | 740 | 740 | 825.0 | 84076 | 1007.1 | 86525 | +2074 | -182.1 | strong |
| Put | 83200 | 560 | 560 | 875.0 | 83930 | 533.5 | 82325 | +2126 | +341.5 | strong |
| Put | 83300 | 620 | 620 | 835.2 | 84107 | 502.8 | 82465 | +1986 | +332.4 | strong |
| Put | 83400 | 740 | 740 | 1049.4 | 83724 | 600.0 | 82351 | +2100 | +449.4 | strong |
| Put | 83500 | 17740 | 17573 | 1014.2 | 83966 | 627.2 | 82486 | +1965 | +387.0 | strong |
| Put | 83600 | 860 | 860 | 1114.5 | 83736 | 582.0 | 82486 | +1965 | +532.5 | strong |
| Put | 83700 | 740 | 740 | 1275.2 | 83575 | 599.5 | 82425 | +2026 | +675.7 | strong |
| Put | 83800 | 680 | 680 | 1127.3 | 83945 | 596.5 | 82673 | +1778 | +530.7 | strong |
| Put | 83900 | 1040 | 1037 | 1067.7 | 83935 | 683.5 | 82832 | +1618 | +384.2 | strong |
| Put | 84000 | 56500 | 56500 | 1128.8 | 84063 | 794.3 | 82871 | +1579 | +334.6 | strong |
| Put | 84100 | 1380 | 1380 | 1122.0 | 84192 | 681.5 | 82978 | +1473 | +440.6 | strong |
| Put | 84200 | 1400 | 1400 | 1191.6 | 84109 | 863.5 | 83008 | +1442 | +328.1 | strong |
| Put | 84300 | 1100 | 1100 | 1387.8 | 84012 | 793.0 | 82912 | +1538 | +594.9 | strong |
| Put | 84400 | 1700 | 1700 | 1333.8 | 84063 | 950.4 | 83066 | +1384 | +383.4 | strong |
| Put | 84500 | 46760 | 46760 | 1442.1 | 83990 | 984.7 | 83058 | +1393 | +457.4 | strong |
| Put | 84600 | 5660 | 5660 | 1268.8 | 84389 | 1003.0 | 83331 | +1119 | +265.8 | strong |
| Put | 84700 | 1040 | 1040 | 1220.8 | 84389 | 945.4 | 83479 | +971 | +275.4 | strong |
| Put | 84800 | 1700 | 1700 | 1271.1 | 84441 | 1101.6 | 83529 | +922 | +169.5 | strong |
| Put | 84900 | 940 | 940 | 1472.1 | 84159 | 1082.4 | 83428 | +1023 | +389.7 | strong |
| Put | 85000 | 36900 | 36900 | 1472.4 | 84303 | 1216.0 | 83528 | +923 | +256.4 | strong |
| Put | 85100 | 1400 | 1400 | 1383.3 | 84544 | 1143.5 | 83717 | +734 | +239.8 | strong |
| Put | 85200 | 1280 | 1280 | 1262.1 | 84738 | 1280.0 | 83938 | +513 | -17.9 | strong |
| Put | 85300 | 1440 | 1440 | 1717.6 | 84201 | 1139.7 | 83582 | +868 | +578.0 | strong |
| Put | 85400 | 600 | 600 | 1750.6 | 84110 | 1380.0 | 83649 | +801 | +370.6 | strong |
| Put | 85500 | 6700 | 6700 | 1506.8 | 84377 | 1471.0 | 83993 | +457 | +35.8 | strong |
| Put | 85600 | 680 | 680 | 1972.9 | 84282 | 1402.7 | 83627 | +824 | +570.2 | strong |
| Put | 85700 | 780 | 780 | 1981.1 | 84326 | 1337.7 | 83719 | +732 | +643.4 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 12 | 58% | +0.28% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 9 | 33% | -0.16% | -0.70 to +0.77% | 50% of 2 | too few (9/10) |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | -0.01% | -0.86 to +0.47% | 0% of 2 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 1 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 6 | 33% | -0.28% | -0.61 to +0.11% |  | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 4 | 25% | -0.33% | -0.95 to +0.44% | 50% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 3 | 67% | +0.27% | -0.33 to +0.80% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.31 to +1.08% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 0% | -0.57% | -0.57 to -0.57% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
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
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 121 | 58% | +0.06% | no clear direction |
| intraday | weekly | writers even · few weak writers | 100 | 65% | +0.16% | up |
| intraday | weekly | call writers stronger · few weak writers | 28 | 42% | -0.14% | no clear direction |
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
| day | monthly | writers even · few weak writers | 11 | 40% | -0.14% | no clear direction |
| day | weekly | writers even · few weak writers | 7 | 50% | -0.13% | too few (6/10) |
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
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 80 | 53% | -0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 40 | 96% | +0.53% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 37 | 74% | +0.33% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 16 | 53% | +0.03% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 7 | 17% | -0.60% | too few (6/10) |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 43% | -0.29% | too few (7/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.42% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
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
