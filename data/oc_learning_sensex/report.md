# Sensex option chain pattern log
Updated 2026-12-09 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 169 snapshots over 13 trading days
- 333 patterns logged; 121 different patterns so far

## Latest read (2026-12-08 15:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 2.0 | 84407 | 1.027 | 84600 | 82000 | 88000 | ±1.06% (83512-85302) | 18.05 |
| 2026-12-31 (monthly) | 23.0 | 84407 | 1.119 | 84500 | 84000 | 84500 | ±3.08% (81804-87009) | 14.92 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls down · mid walls`. Seen 5 times before; Sensex was up after it 25% of the time, average -0.31%. Too few outcomes (4/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 98 times before; Sensex was up after it 66% of the time, average +0.17%. History points to a bull call debit spread, ATM to about the call wall 88000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 57 times before; Sensex was up after it 53% of the time, average +0.01%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 40% of the time, average -0.16%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR up · call writing · walls down · near call wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.01%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 118 times before; Sensex was up after it 59% of the time, average +0.06%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 77 times before; Sensex was up after it 54% of the time, average -0.05%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 9 times before; Sensex was up after it 33% of the time, average -0.16%. Too few outcomes (9/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 6 times before; Sensex was up after it 33% of the time, average -0.35%. Too few outcomes (6/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 86000, strongest put writers at 82000; weakest call writers at 83900, weakest put writers at 85000. Covers 83% of near-money call OI and 76% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 30800 | 3166 | 1008.9 | 83834 | 1537.5 | 84209 | -198 | -528.7 | weak |
| Call | 83300 | 40580 | 3472 | 969.7 | 83914 | 1450.2 | 84270 | -137 | -480.5 | weak |
| Call | 83400 | 65640 | 7178 | 899.4 | 83891 | 1354.8 | 84299 | -108 | -455.4 | weak |
| Call | 83500 | 105680 | 18547 | 915.7 | 83992 | 1262.5 | 84416 | +9 | -346.9 | weak |
| Call | 83600 | 58320 | 13661 | 734.4 | 83817 | 1188.4 | 84334 | -73 | -454.0 | weak |
| Call | 83700 | 48020 | 14770 | 709.3 | 83877 | 1099.2 | 84409 | +2 | -390.0 | weak |
| Call | 83800 | 58980 | 27065 | 684.1 | 83920 | 1015.0 | 84484 | +77 | -330.9 | weak |
| Call | 83900 | 64000 | 46039 | 621.0 | 83925 | 930.4 | 84521 | +114 | -309.4 | weak |
| Call | 84000 | 274800 | 166144 | 599.1 | 83977 | 865.0 | 84599 | +192 | -265.9 | medium |
| Call | 84100 | 84240 | 51463 | 670.1 | 84215 | 783.2 | 84770 | +363 | -113.1 | medium |
| Call | 84200 | 92960 | 64940 | 591.9 | 84170 | 716.1 | 84792 | +385 | -124.2 | strong |
| Call | 84300 | 113780 | 76432 | 551.7 | 84235 | 649.6 | 84852 | +445 | -97.9 | strong |
| Call | 84400 | 145660 | 128034 | 576.6 | 84482 | 585.0 | 84977 | +570 | -8.4 | strong |
| Call | 84500 | 467980 | 404624 | 509.7 | 84475 | 523.5 | 85010 | +603 | -13.8 | strong |
| Call | 84600 | 310600 | 295586 | 495.7 | 84576 | 471.9 | 85096 | +689 | +23.8 | strong |
| Call | 84700 | 333940 | 315213 | 482.6 | 84649 | 418.9 | 85183 | +776 | +63.6 | strong |
| Call | 84800 | 442420 | 395656 | 460.8 | 84700 | 369.1 | 85261 | +854 | +91.7 | strong |
| Call | 84900 | 340300 | 309619 | 430.3 | 84758 | 322.3 | 85330 | +923 | +108.0 | strong |
| Call | 85000 | 986940 | 829061 | 352.3 | 84621 | 282.0 | 85352 | +945 | +70.3 | strong |
| Call | 85100 | 409820 | 385942 | 384.3 | 84817 | 244.3 | 85484 | +1077 | +140.0 | strong |
| Call | 85200 | 487500 | 456697 | 341.1 | 84808 | 207.9 | 85541 | +1134 | +133.2 | strong |
| Call | 85300 | 378780 | 339324 | 280.6 | 84739 | 178.4 | 85581 | +1174 | +102.2 | strong |
| Call | 85400 | 314360 | 283141 | 236.3 | 84721 | 151.4 | 85636 | +1229 | +84.8 | strong |
| Call | 85500 | 801220 | 655266 | 189.1 | 84599 | 126.0 | 85689 | +1282 | +63.1 | strong |
| Call | 85600 | 381020 | 332817 | 165.2 | 84648 | 104.8 | 85765 | +1358 | +60.4 | strong |
| Put | 83200 | 700040 | 214169 | 118.7 | 84528 | 61.2 | 83081 | +1326 | +57.5 | strong |
| Put | 83300 | 264960 | 160647 | 131.5 | 84570 | 71.7 | 83168 | +1238 | +59.9 | strong |
| Put | 83400 | 308900 | 205387 | 155.7 | 84520 | 83.4 | 83244 | +1163 | +72.3 | strong |
| Put | 83500 | 945440 | 603118 | 165.2 | 84502 | 94.2 | 83335 | +1072 | +70.9 | strong |
| Put | 83600 | 330380 | 160189 | 275.3 | 84181 | 111.6 | 83325 | +1082 | +163.7 | strong |
| Put | 83700 | 338760 | 198940 | 247.2 | 84383 | 127.8 | 83453 | +954 | +119.5 | strong |
| Put | 83800 | 362000 | 256435 | 315.9 | 84259 | 146.4 | 83484 | +923 | +169.6 | strong |
| Put | 83900 | 322740 | 235768 | 352.7 | 84291 | 167.0 | 83547 | +860 | +185.7 | strong |
| Put | 84000 | 1024140 | 851892 | 321.2 | 84415 | 192.0 | 83679 | +728 | +129.2 | strong |
| Put | 84100 | 268060 | 234912 | 339.7 | 84451 | 216.3 | 83760 | +647 | +123.4 | strong |
| Put | 84200 | 360060 | 322623 | 315.1 | 84496 | 245.4 | 83885 | +522 | +69.7 | strong |
| Put | 84300 | 348000 | 332878 | 292.9 | 84675 | 279.9 | 84007 | +400 | +12.9 | strong |
| Put | 84400 | 378060 | 360774 | 322.3 | 84707 | 310.1 | 84078 | +329 | +12.3 | medium |
| Put | 84500 | 753900 | 723109 | 341.2 | 84733 | 350.0 | 84159 | +248 | -8.8 | medium |
| Put | 84600 | 331000 | 325699 | 362.4 | 84746 | 391.1 | 84238 | +169 | -28.7 | weak |
| Put | 84700 | 255960 | 252241 | 385.1 | 84797 | 436.4 | 84315 | +92 | -51.2 | weak |
| Put | 84800 | 243620 | 239550 | 399.3 | 84875 | 492.3 | 84401 | +6 | -93.0 | weak |
| Put | 84900 | 114800 | 112876 | 400.5 | 84935 | 538.8 | 84500 | -93 | -138.3 | weak |
| Put | 85000 | 393280 | 379118 | 451.4 | 84937 | 604.2 | 84549 | -142 | -152.8 | weak |
| Put | 85100 | 149700 | 148865 | 454.8 | 85012 | 663.0 | 84645 | -238 | -208.3 | weak |
| Put | 85200 | 148560 | 147705 | 492.9 | 85028 | 736.4 | 84707 | -300 | -243.5 | weak |
| Put | 85300 | 65800 | 63037 | 546.6 | 85022 | 812.7 | 84753 | -346 | -266.1 | weak |
| Put | 85400 | 33060 | 31709 | 618.8 | 85002 | 877.7 | 84781 | -374 | -258.9 | weak |
| Put | 85500 | 61680 | 53435 | 723.8 | 84946 | 959.4 | 84776 | -369 | -235.5 | weak |
| Put | 85600 | 17080 | 16769 | 732.9 | 85003 | 1018.0 | 84867 | -460 | -285.1 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82700, weakest put writers at 86200. Covers 99% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +427 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +645 | -182.9 | strong |
| Call | 83400 | 1120 | 1114 | 1708.6 | 83491 | 2494.4 | 85109 | +702 | -785.9 | strong |
| Call | 83500 | 15060 | 15016 | 1918.9 | 83836 | 2177.1 | 85419 | +1012 | -258.2 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +926 | -642.7 | strong |
| Call | 83700 | 1080 | 1080 | 1572.7 | 83566 | 2158.0 | 85273 | +866 | -585.3 | strong |
| Call | 83800 | 620 | 620 | 1472.3 | 83474 | 2086.8 | 85272 | +865 | -614.5 | strong |
| Call | 83900 | 1380 | 1372 | 1507.8 | 83755 | 1906.8 | 85408 | +1001 | -398.9 | strong |
| Call | 84000 | 50680 | 50680 | 1561.0 | 83929 | 1808.8 | 85561 | +1154 | -247.8 | strong |
| Call | 84100 | 980 | 980 | 1544.9 | 84066 | 1827.0 | 85645 | +1238 | -282.1 | strong |
| Call | 84200 | 2160 | 2157 | 1599.0 | 84163 | 1942.2 | 85799 | +1392 | -343.2 | strong |
| Call | 84300 | 720 | 720 | 1391.0 | 83969 | 1741.9 | 85691 | +1284 | -350.9 | strong |
| Call | 84400 | 860 | 860 | 1356.2 | 83846 | 1773.3 | 85756 | +1349 | -417.1 | strong |
| Call | 84500 | 45920 | 45920 | 1364.5 | 83941 | 1487.3 | 85865 | +1458 | -122.8 | strong |
| Call | 84600 | 5840 | 5840 | 1482.9 | 84375 | 1450.0 | 86083 | +1676 | +32.9 | strong |
| Call | 84700 | 640 | 640 | 1232.0 | 84128 | 1505.0 | 85932 | +1525 | -273.0 | strong |
| Call | 84800 | 620 | 620 | 1334.0 | 84472 | 1298.4 | 86134 | +1727 | +35.6 | strong |
| Call | 84900 | 1040 | 1040 | 1213.8 | 84332 | 1250.0 | 86114 | +1707 | -36.2 | strong |
| Call | 85000 | 35380 | 35380 | 1149.2 | 83977 | 1201.5 | 86149 | +1742 | -52.4 | strong |
| Call | 85100 | 1260 | 1260 | 1193.8 | 84557 | 1133.2 | 86294 | +1887 | +60.7 | strong |
| Call | 85200 | 900 | 900 | 1116.1 | 84498 | 1095.3 | 86316 | +1909 | +20.8 | strong |
| Call | 85300 | 720 | 720 | 921.0 | 83926 | 1059.7 | 86221 | +1814 | -138.7 | strong |
| Call | 85400 | 1000 | 1000 | 952.6 | 84003 | 1115.5 | 86353 | +1946 | -162.9 | strong |
| Call | 85500 | 6780 | 6780 | 949.5 | 84330 | 947.5 | 86450 | +2043 | +2.1 | strong |
| Call | 85600 | 580 | 580 | 987.7 | 84542 | 956.9 | 86588 | +2181 | +30.8 | strong |
| Put | 83200 | 380 | 380 | 1042.9 | 83611 | 484.4 | 82157 | +2250 | +558.5 | strong |
| Put | 83300 | 380 | 380 | 1045.2 | 83718 | 487.6 | 82255 | +2152 | +557.6 | strong |
| Put | 83400 | 780 | 780 | 1049.4 | 83724 | 545.1 | 82351 | +2056 | +504.3 | strong |
| Put | 83500 | 17820 | 17652 | 1014.2 | 83966 | 572.1 | 82486 | +1921 | +442.1 | strong |
| Put | 83600 | 920 | 920 | 1114.5 | 83736 | 749.8 | 82486 | +1921 | +364.7 | strong |
| Put | 83700 | 740 | 740 | 1275.2 | 83575 | 599.5 | 82425 | +1982 | +675.7 | strong |
| Put | 83800 | 700 | 700 | 1127.3 | 83945 | 648.0 | 82673 | +1734 | +479.3 | strong |
| Put | 83900 | 980 | 977 | 1090.0 | 83887 | 603.2 | 82810 | +1597 | +486.8 | strong |
| Put | 84000 | 56740 | 56740 | 1131.4 | 84060 | 716.8 | 82869 | +1538 | +414.6 | strong |
| Put | 84100 | 1400 | 1400 | 1122.0 | 84192 | 751.4 | 82978 | +1429 | +370.6 | strong |
| Put | 84200 | 1260 | 1260 | 1234.1 | 84053 | 772.1 | 82966 | +1441 | +462.0 | strong |
| Put | 84300 | 1100 | 1100 | 1387.8 | 84012 | 793.0 | 82912 | +1495 | +594.9 | strong |
| Put | 84400 | 1300 | 1300 | 1456.4 | 83935 | 829.2 | 82944 | +1463 | +627.2 | strong |
| Put | 84500 | 47500 | 47500 | 1442.1 | 83990 | 896.4 | 83058 | +1349 | +545.8 | strong |
| Put | 84600 | 5640 | 5640 | 1270.1 | 84388 | 854.6 | 83330 | +1077 | +415.5 | strong |
| Put | 84700 | 860 | 860 | 1278.4 | 84338 | 972.9 | 83422 | +985 | +305.6 | strong |
| Put | 84800 | 1380 | 1380 | 1326.7 | 84388 | 1014.8 | 83473 | +934 | +311.9 | strong |
| Put | 84900 | 880 | 880 | 1500.4 | 84120 | 1058.8 | 83400 | +1007 | +441.6 | strong |
| Put | 85000 | 35840 | 35840 | 1483.9 | 84291 | 1109.0 | 83516 | +891 | +374.9 | strong |
| Put | 85100 | 1400 | 1400 | 1383.3 | 84544 | 1146.1 | 83717 | +690 | +237.2 | strong |
| Put | 85200 | 1220 | 1220 | 1268.9 | 84739 | 1216.6 | 83931 | +476 | +52.3 | strong |
| Put | 85300 | 1440 | 1440 | 1717.6 | 84201 | 1206.7 | 83582 | +825 | +511.0 | strong |
| Put | 85400 | 640 | 640 | 1750.6 | 84110 | 1285.2 | 83649 | +758 | +465.5 | strong |
| Put | 85500 | 4260 | 4260 | 1539.0 | 84309 | 1344.8 | 83961 | +446 | +194.2 | strong |
| Put | 85600 | 680 | 680 | 1972.9 | 84282 | 1242.4 | 83627 | +780 | +730.5 | strong |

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
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 1 | too few (6/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 6 | 33% | -0.28% | -0.61 to +0.11% |  | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 4 | 25% | -0.33% | -0.95 to +0.44% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · near put wall | 3 | 67% | +0.27% | -0.33 to +0.80% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.31 to +1.08% | 50% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 0% | -0.57% | -0.57 to -0.57% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 119 | 59% | +0.06% | no clear direction |
| intraday | weekly | writers even · few weak writers | 99 | 66% | +0.17% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 42% | -0.14% | no clear direction |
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
| day | monthly | writers even · few weak writers | 10 | 33% | -0.16% | too few (9/10) |
| day | weekly | writers even · few weak writers | 7 | 40% | -0.16% | too few (5/10) |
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
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 78 | 54% | -0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 58 | 53% | +0.01% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 40 | 96% | +0.53% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 37 | 74% | +0.33% | up |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 33% | -0.35% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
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
