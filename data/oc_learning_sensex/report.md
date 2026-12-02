# Sensex option chain pattern log
Updated 2026-12-02 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 123 snapshots over 10 trading days
- 242 patterns logged; 102 different patterns so far

## Latest read (2026-12-02 13:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 1.1 | 83436 | 0.933 | 83500 | 83000 | 85000 | ±0.86% (82716-84157) | 19.98 |
| 2026-12-31 (monthly) | 29.1 | 83436 | 1.1 | 84500 | 83000 | 84500 | ±3.35% (80642-86231) | 14.65 |

- **Weekly, last 30 min**: `PCR up · put writing · walls same · near put wall`. Seen 5 times before; Sensex was up after it 80% of the time, average +0.12%. Too few outcomes (5/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 72 times before; Sensex was up after it 65% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 24 times before; Sensex was up after it 75% of the time, average +0.52%. Too few outcomes (8/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 5 times before; Sensex was up after it 50% of the time, average -0.18%. Too few outcomes (4/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 50% of the time, average +0.29%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR up · unwinding · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · weak puts`. Seen 4 times before; Sensex was up after it 75% of the time, average -0.04%. Too few outcomes (4/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 4 times before; Sensex was up after it 75% of the time, average -0.04%. Too few outcomes (4/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 85000, strongest put writers at 83000; weakest call writers at 82800, weakest put writers at 84000. Covers 99% of near-money call OI and 98% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 3500 | 2769 | 1567.8 | 83704 | 1305.0 | 83768 | +331 | +262.8 | medium |
| Call | 82300 | 3000 | 2357 | 1310.2 | 83508 | 1200.3 | 83610 | +174 | +109.8 | weak |
| Call | 82400 | 6640 | 6508 | 1110.6 | 83426 | 1127.5 | 83511 | +74 | -16.8 | weak |
| Call | 82500 | 40420 | 33170 | 1158.8 | 83537 | 1027.8 | 83659 | +222 | +131.0 | medium |
| Call | 82600 | 10380 | 9939 | 927.2 | 83380 | 943.8 | 83527 | +91 | -16.6 | weak |
| Call | 82700 | 12460 | 11778 | 850.5 | 83374 | 859.5 | 83551 | +114 | -9.0 | weak |
| Call | 82800 | 26560 | 25727 | 798.8 | 83424 | 781.7 | 83599 | +162 | +17.1 | weak |
| Call | 82900 | 32440 | 31272 | 745.0 | 83409 | 706.0 | 83645 | +209 | +39.0 | medium |
| Call | 83000 | 288840 | 278854 | 653.0 | 83426 | 636.0 | 83653 | +217 | +17.0 | medium |
| Call | 83100 | 128800 | 128016 | 568.0 | 83385 | 567.2 | 83668 | +232 | +0.8 | medium |
| Call | 83200 | 305400 | 303636 | 474.0 | 83334 | 500.7 | 83674 | +238 | -26.7 | medium |
| Call | 83300 | 597060 | 596566 | 429.5 | 83349 | 440.4 | 83729 | +293 | -11.0 | medium |
| Call | 83400 | 1248520 | 1247822 | 398.6 | 83389 | 384.8 | 83799 | +362 | +13.8 | medium |
| Call | 83500 | 2507260 | 2492917 | 389.5 | 83463 | 336.0 | 83889 | +453 | +53.5 | strong |
| Call | 83600 | 1834020 | 1832444 | 368.9 | 83538 | 290.1 | 83969 | +532 | +78.8 | strong |
| Call | 83700 | 1741460 | 1738639 | 336.5 | 83557 | 249.6 | 84037 | +600 | +86.9 | strong |
| Call | 83800 | 1651060 | 1648276 | 295.4 | 83552 | 213.8 | 84095 | +659 | +81.6 | strong |
| Call | 83900 | 1519840 | 1515164 | 260.0 | 83546 | 181.6 | 84160 | +724 | +78.4 | strong |
| Call | 84000 | 3490820 | 3445637 | 242.9 | 83572 | 155.9 | 84243 | +806 | +87.0 | strong |
| Call | 84100 | 944540 | 935619 | 259.5 | 83667 | 131.2 | 84359 | +923 | +128.2 | strong |
| Call | 84200 | 915260 | 911039 | 223.1 | 83631 | 111.7 | 84423 | +987 | +111.5 | strong |
| Call | 84300 | 992740 | 977592 | 217.7 | 83685 | 94.3 | 84518 | +1081 | +123.4 | strong |
| Call | 84400 | 1010400 | 1002616 | 255.7 | 83809 | 79.4 | 84656 | +1219 | +176.3 | strong |
| Call | 84500 | 2995180 | 2959883 | 195.5 | 83743 | 67.6 | 84696 | +1259 | +127.9 | strong |
| Call | 84600 | 1121120 | 1113857 | 239.6 | 83877 | 56.2 | 84840 | +1403 | +183.4 | strong |
| Put | 82200 | 741420 | 735963 | 43.0 | 83784 | 45.5 | 82157 | +1279 | -2.6 | strong |
| Put | 82300 | 778700 | 774314 | 52.1 | 83789 | 54.5 | 82248 | +1189 | -2.4 | strong |
| Put | 82400 | 756460 | 748709 | 68.0 | 83703 | 65.5 | 82332 | +1104 | +2.5 | strong |
| Put | 82500 | 2083400 | 2033489 | 78.8 | 83795 | 78.2 | 82421 | +1015 | +0.7 | strong |
| Put | 82600 | 1140800 | 1134464 | 85.6 | 83672 | 93.2 | 82514 | +922 | -7.6 | strong |
| Put | 82700 | 815680 | 809295 | 99.4 | 83818 | 111.2 | 82601 | +836 | -11.8 | strong |
| Put | 82800 | 1002980 | 995809 | 133.5 | 83668 | 132.2 | 82666 | +770 | +1.3 | strong |
| Put | 82900 | 812680 | 809059 | 145.4 | 83768 | 156.0 | 82755 | +682 | -10.6 | strong |
| Put | 83000 | 2900600 | 2838757 | 168.0 | 83797 | 183.9 | 82832 | +604 | -15.9 | strong |
| Put | 83100 | 1482040 | 1478074 | 218.3 | 83572 | 214.4 | 82882 | +555 | +3.9 | strong |
| Put | 83200 | 1435700 | 1426705 | 270.1 | 83561 | 250.1 | 82930 | +507 | +20.0 | strong |
| Put | 83300 | 1582200 | 1577655 | 302.4 | 83562 | 289.6 | 82998 | +439 | +12.8 | strong |
| Put | 83400 | 2039700 | 2034770 | 333.7 | 83539 | 335.3 | 83066 | +370 | -1.6 | medium |
| Put | 83500 | 2628140 | 2604383 | 340.1 | 83666 | 384.3 | 83160 | +277 | -44.2 | medium |
| Put | 83600 | 1031080 | 1028793 | 409.5 | 83583 | 439.9 | 83190 | +246 | -30.4 | medium |
| Put | 83700 | 498080 | 494629 | 454.2 | 83669 | 498.5 | 83246 | +191 | -44.3 | medium |
| Put | 83800 | 344780 | 341067 | 439.4 | 83868 | 564.9 | 83361 | +76 | -125.5 | weak |
| Put | 83900 | 175180 | 169376 | 468.2 | 84001 | 633.8 | 83432 | +5 | -165.6 | weak |
| Put | 84000 | 528820 | 498037 | 419.8 | 84272 | 704.9 | 83580 | -144 | -285.1 | weak |
| Put | 84100 | 162520 | 158036 | 521.1 | 84175 | 784.1 | 83579 | -142 | -263.1 | weak |
| Put | 84200 | 113800 | 112383 | 581.0 | 84131 | 863.1 | 83619 | -183 | -282.2 | weak |
| Put | 84300 | 192280 | 185266 | 474.9 | 84398 | 945.1 | 83825 | -389 | -470.2 | weak |
| Put | 84400 | 310540 | 302960 | 472.9 | 84445 | 1026.8 | 83927 | -491 | -553.9 | weak |
| Put | 84500 | 272440 | 263605 | 539.3 | 84458 | 1123.3 | 83961 | -524 | -584.0 | weak |
| Put | 84600 | 292120 | 291122 | 638.1 | 84392 | 1209.0 | 83962 | -525 | -570.9 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 85000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 160 | 120 | 2106.2 | 82925 | 2016.4 | 84306 | +870 | +89.8 | strong |
| Call | 82300 | 100 | 100 | 2104.6 | 82925 | 2300.0 | 84405 | +968 | -195.4 | strong |
| Call | 82400 | 120 | 120 | 1994.6 | 82762 | 2765.2 | 84395 | +958 | -770.6 | strong |
| Call | 82500 | 780 | 760 | 2483.3 | 83605 | 2248.9 | 84983 | +1547 | +234.4 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +942 | -10.9 | strong |
| Call | 82700 | 380 | 149 | 1845.6 | 82665 | 2577.9 | 84546 | +1109 | -732.3 | strong |
| Call | 82800 | 1560 | 1487 | 2302.3 | 83528 | 2251.6 | 85102 | +1666 | +50.7 | strong |
| Call | 82900 | 240 | 206 | 1636.4 | 82540 | 1891.2 | 84536 | +1100 | -254.8 | strong |
| Call | 83000 | 6320 | 6230 | 2134.1 | 83649 | 1868.8 | 85134 | +1698 | +265.3 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +1290 | -663.0 | strong |
| Call | 83200 | 480 | 397 | 1617.4 | 82822 | 1789.2 | 84817 | +1381 | -171.9 | strong |
| Call | 83300 | 460 | 460 | 1764.3 | 83338 | 1692.5 | 85064 | +1628 | +71.8 | strong |
| Call | 83400 | 1060 | 1052 | 1740.4 | 83527 | 1688.2 | 85140 | +1704 | +52.2 | strong |
| Call | 83500 | 13120 | 13058 | 2106.9 | 84023 | 1584.8 | 85607 | +2170 | +522.1 | strong |
| Call | 83600 | 880 | 880 | 1730.4 | 83634 | 1546.9 | 85330 | +1894 | +183.5 | strong |
| Call | 83700 | 1240 | 1240 | 1594.5 | 83514 | 1455.0 | 85294 | +1858 | +139.5 | strong |
| Call | 83800 | 580 | 580 | 1497.7 | 83451 | 1367.5 | 85298 | +1861 | +130.3 | strong |
| Call | 83900 | 940 | 923 | 1465.5 | 83465 | 1380.7 | 85365 | +1929 | +84.8 | strong |
| Call | 84000 | 39220 | 39220 | 1596.7 | 83846 | 1322.8 | 85597 | +2160 | +274.0 | strong |
| Call | 84100 | 780 | 780 | 1521.2 | 83768 | 1269.2 | 85621 | +2185 | +252.0 | strong |
| Call | 84200 | 2000 | 1996 | 1669.4 | 84251 | 1237.1 | 85869 | +2433 | +432.3 | strong |
| Call | 84300 | 560 | 560 | 1520.2 | 83927 | 1181.3 | 85820 | +2384 | +338.9 | strong |
| Call | 84400 | 700 | 700 | 1410.5 | 83787 | 1080.0 | 85810 | +2374 | +330.5 | strong |
| Call | 84500 | 53260 | 53260 | 1360.9 | 83852 | 1076.4 | 85861 | +2424 | +284.5 | strong |
| Call | 84600 | 5220 | 5220 | 1575.2 | 84494 | 1077.0 | 86175 | +2739 | +498.2 | strong |
| Put | 82200 | 640 | 640 | 763.8 | 83598 | 682.8 | 81436 | +2000 | +81.0 | strong |
| Put | 82300 | 960 | 960 | 887.8 | 83615 | 435.0 | 81412 | +2024 | +452.8 | strong |
| Put | 82400 | 1320 | 1320 | 909.8 | 83650 | 761.1 | 81490 | +1946 | +148.7 | strong |
| Put | 82500 | 2820 | 2778 | 855.9 | 83736 | 791.9 | 81644 | +1792 | +64.0 | strong |
| Put | 82600 | 1220 | 1220 | 879.7 | 83786 | 888.8 | 81720 | +1716 | -9.1 | strong |
| Put | 82700 | 1080 | 1080 | 875.7 | 83636 | 836.2 | 81824 | +1612 | +39.5 | strong |
| Put | 82800 | 580 | 580 | 840.9 | 84030 | 515.0 | 81959 | +1477 | +325.9 | strong |
| Put | 82900 | 440 | 440 | 846.7 | 83926 | 879.5 | 82053 | +1383 | -32.8 | strong |
| Put | 83000 | 14700 | 14399 | 962.4 | 83887 | 975.0 | 82038 | +1399 | -12.6 | strong |
| Put | 83100 | 380 | 380 | 866.4 | 84222 | 580.0 | 82234 | +1203 | +286.4 | strong |
| Put | 83200 | 440 | 440 | 1123.2 | 83731 | 630.5 | 82077 | +1360 | +492.7 | strong |
| Put | 83300 | 680 | 680 | 1130.3 | 83683 | 1022.1 | 82170 | +1267 | +108.2 | strong |
| Put | 83400 | 1180 | 1180 | 1259.0 | 83448 | 1106.4 | 82141 | +1295 | +152.6 | strong |
| Put | 83500 | 16460 | 16224 | 1040.8 | 84095 | 1167.2 | 82459 | +977 | -126.4 | strong |
| Put | 83600 | 1120 | 1120 | 1381.1 | 83464 | 1151.3 | 82219 | +1218 | +229.7 | strong |
| Put | 83700 | 760 | 760 | 1347.0 | 83519 | 1200.0 | 82353 | +1083 | +147.1 | strong |
| Put | 83800 | 800 | 800 | 1279.5 | 83799 | 1267.2 | 82520 | +916 | +12.3 | strong |
| Put | 83900 | 640 | 633 | 1366.2 | 83630 | 1324.0 | 82534 | +903 | +42.2 | strong |
| Put | 84000 | 37500 | 37500 | 1266.1 | 83982 | 1375.0 | 82734 | +703 | -108.9 | strong |
| Put | 84100 | 1100 | 1100 | 1418.2 | 83950 | 1420.7 | 82682 | +755 | -2.5 | strong |
| Put | 84200 | 900 | 900 | 1335.2 | 84046 | 1360.0 | 82865 | +572 | -24.8 | strong |
| Put | 84300 | 900 | 900 | 1554.6 | 83860 | 1507.3 | 82745 | +691 | +47.2 | strong |
| Put | 84400 | 1140 | 1140 | 1583.7 | 83850 | 1613.3 | 82816 | +620 | -29.6 | strong |
| Put | 84500 | 47480 | 47480 | 1490.0 | 83967 | 1652.2 | 83010 | +426 | -162.2 | strong |
| Put | 84600 | 5880 | 5880 | 1290.0 | 84382 | 1640.8 | 83310 | +126 | -350.8 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 18 | 100% | +0.19% | +0.01 to +0.52% |  | too few (5/10) |
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 60% | +0.16% | -0.16 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.55% | +0.11 to +0.97% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put writing · walls same · mid walls | 6 | 50% | +0.14% | -0.64 to +0.97% | 100% of 1 | too few (6/10) |
| weekly | PCR up · put writing · walls same · near put wall | 6 | 80% | +0.12% | -0.16 to +0.47% | 0% of 1 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 4 | 25% | -0.19% | -0.70 to +0.09% | 100% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% |  | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.15% | -1.15 to +0.66% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 3 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.32% | -0.95 to +0.21% | 100% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 3 | 0% | -0.12% | -0.15 to -0.09% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 3 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 0% | -0.40% | -0.63 to -0.16% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 50% | +0.50% | -0.09 to +1.08% | 0% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 50% | +0.19% | -0.16 to +0.54% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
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
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.24% | -1.24 to -1.24% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.24% | -1.24 to -1.24% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 86 | 59% | +0.07% | no clear direction |
| intraday | weekly | writers even · few weak writers | 73 | 65% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 22 | 29% | -0.22% | down |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 7 | 29% | +0.08% | too few (7/10) |
| intraday | monthly | writers even · weak puts | 5 | 75% | -0.04% | too few (4/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 3 | 50% | +0.05% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts | 2 | 100% | +0.19% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 7 | 43% | -0.18% | too few (7/10) |
| day | weekly | writers even · few weak writers | 6 | 50% | -0.18% | too few (4/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · weak puts | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 63 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 25 | 75% | +0.52% | too few (8/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 23 | 43% | +0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 16 | 33% | -0.07% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 5 | 75% | -0.04% | too few (4/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.14% | too few (5/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.19% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 50% | +0.29% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.39% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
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
