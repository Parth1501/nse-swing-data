# Sensex option chain pattern log
Updated 2026-12-01 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 113 snapshots over 9 trading days
- 222 patterns logged; 98 different patterns so far

## Latest read (2026-12-01 15:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 2.0 | 84483 | 0.932 | 84500 | 82000 | 88500 | ±1.1% (83553-85413) | 18.71 |
| 2026-12-31 (monthly) | 30.0 | 84483 | 1.044 | 84500 | 84000 | 84500 | ±3.27% (81716-87250) | 14.01 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls down · mid walls`. Seen 2 times before; Sensex was up after it 0% of the time, average -0.86%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 70 times before; Sensex was up after it 66% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 88500.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 22 times before; Sensex was up after it 86% of the time, average +0.62%. Too few outcomes (7/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.17%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 100% of the time, average +1.82%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR up · put and call writing · walls down · near call wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.05%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 81 times before; Sensex was up after it 63% of the time, average +0.08%. History points to a bull call debit spread, ATM to about the call wall 84500.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 18 times before; Sensex was up after it 53% of the time, average +0.20%. Too few outcomes (17/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 50% of the time, average -0.00%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 86000, strongest put writers at 82000; weakest call writers at 83500, weakest put writers at 85000. Covers 94% of near-money call OI and 96% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 42800 | 41650 | 836.4 | 83564 | 1471.8 | 84136 | -347 | -635.4 | weak |
| Call | 83400 | 41920 | 40976 | 794.3 | 83584 | 1385.2 | 84194 | -289 | -590.9 | weak |
| Call | 83500 | 122080 | 105962 | 815.1 | 83740 | 1310.0 | 84315 | -168 | -495.0 | weak |
| Call | 83600 | 74080 | 72144 | 747.9 | 83714 | 1216.5 | 84348 | -135 | -468.6 | weak |
| Call | 83700 | 75320 | 71855 | 740.3 | 83793 | 1133.7 | 84440 | -43 | -393.4 | weak |
| Call | 83800 | 50000 | 46556 | 753.3 | 83949 | 1026.2 | 84553 | +70 | -272.9 | weak |
| Call | 83900 | 69960 | 64655 | 748.9 | 84122 | 966.6 | 84649 | +166 | -217.7 | weak |
| Call | 84000 | 241420 | 190367 | 690.1 | 84013 | 904.0 | 84690 | +207 | -214.0 | medium |
| Call | 84100 | 124200 | 114316 | 683.1 | 84193 | 831.9 | 84783 | +300 | -148.7 | medium |
| Call | 84200 | 157180 | 151470 | 615.0 | 84257 | 760.1 | 84815 | +332 | -145.2 | medium |
| Call | 84300 | 203640 | 186385 | 572.9 | 84335 | 694.5 | 84873 | +390 | -121.7 | strong |
| Call | 84400 | 384000 | 375112 | 532.8 | 84408 | 631.0 | 84933 | +450 | -98.2 | strong |
| Call | 84500 | 673080 | 636822 | 524.3 | 84453 | 568.1 | 85024 | +541 | -43.8 | strong |
| Call | 84600 | 445560 | 437399 | 523.5 | 84558 | 518.9 | 85124 | +640 | +4.6 | strong |
| Call | 84700 | 494520 | 484372 | 482.4 | 84541 | 463.7 | 85182 | +699 | +18.7 | strong |
| Call | 84800 | 425460 | 417389 | 447.7 | 84563 | 415.8 | 85248 | +765 | +31.9 | strong |
| Call | 84900 | 355700 | 350295 | 402.4 | 84589 | 368.0 | 85302 | +819 | +34.4 | strong |
| Call | 85000 | 1184340 | 1107058 | 348.2 | 84478 | 330.0 | 85348 | +865 | +18.2 | strong |
| Call | 85100 | 293760 | 287400 | 321.6 | 84514 | 291.9 | 85422 | +938 | +29.7 | strong |
| Call | 85200 | 339300 | 333505 | 275.8 | 84504 | 256.7 | 85476 | +993 | +19.1 | strong |
| Call | 85300 | 233320 | 224619 | 252.9 | 84516 | 227.5 | 85553 | +1070 | +25.4 | strong |
| Call | 85400 | 288120 | 279403 | 216.6 | 84470 | 196.9 | 85617 | +1134 | +19.7 | strong |
| Call | 85500 | 694680 | 656550 | 193.8 | 84442 | 170.9 | 85694 | +1211 | +22.9 | strong |
| Call | 85600 | 278100 | 264386 | 170.5 | 84415 | 145.8 | 85770 | +1287 | +24.7 | strong |
| Call | 85700 | 243380 | 229402 | 144.0 | 84349 | 124.2 | 85844 | +1361 | +19.8 | strong |
| Put | 83300 | 199540 | 194304 | 275.0 | 84204 | 66.2 | 83025 | +1458 | +208.9 | strong |
| Put | 83400 | 201960 | 194857 | 252.7 | 84307 | 78.6 | 83147 | +1336 | +174.1 | strong |
| Put | 83500 | 898340 | 852536 | 213.1 | 84390 | 90.4 | 83287 | +1196 | +122.7 | strong |
| Put | 83600 | 207600 | 201207 | 379.8 | 84159 | 110.0 | 83220 | +1263 | +269.8 | strong |
| Put | 83700 | 188560 | 180678 | 382.1 | 84200 | 122.1 | 83318 | +1165 | +260.1 | strong |
| Put | 83800 | 246320 | 238240 | 370.8 | 84264 | 145.3 | 83429 | +1054 | +225.5 | strong |
| Put | 83900 | 256220 | 242317 | 415.9 | 84246 | 165.0 | 83484 | +999 | +250.9 | strong |
| Put | 84000 | 1047260 | 981986 | 398.4 | 84333 | 191.6 | 83602 | +881 | +206.8 | strong |
| Put | 84100 | 335740 | 326168 | 512.4 | 84199 | 219.5 | 83588 | +895 | +292.9 | strong |
| Put | 84200 | 353520 | 347976 | 494.9 | 84320 | 250.3 | 83705 | +778 | +244.7 | strong |
| Put | 84300 | 433960 | 418131 | 474.9 | 84398 | 282.5 | 83825 | +658 | +192.4 | strong |
| Put | 84400 | 624840 | 609565 | 472.0 | 84447 | 319.8 | 83928 | +555 | +152.2 | strong |
| Put | 84500 | 762680 | 735518 | 491.7 | 84548 | 361.7 | 84008 | +475 | +130.0 | strong |
| Put | 84600 | 546760 | 544365 | 484.3 | 84650 | 401.4 | 84116 | +367 | +82.9 | medium |
| Put | 84700 | 346740 | 344661 | 551.4 | 84605 | 449.3 | 84149 | +334 | +102.1 | medium |
| Put | 84800 | 188260 | 186658 | 607.5 | 84655 | 507.2 | 84193 | +291 | +100.2 | medium |
| Put | 84900 | 118240 | 116738 | 630.4 | 84728 | 557.4 | 84270 | +213 | +73.0 | medium |
| Put | 85000 | 302180 | 292587 | 678.5 | 84779 | 613.5 | 84321 | +162 | +65.0 | weak |
| Put | 85100 | 40780 | 39057 | 736.0 | 84734 | 681.9 | 84364 | +119 | +54.0 | weak |
| Put | 85200 | 25140 | 23947 | 807.6 | 84679 | 748.1 | 84392 | +91 | +59.5 | weak |
| Put | 85300 | 26420 | 21209 | 855.3 | 84708 | 815.5 | 84445 | +38 | +39.8 | weak |
| Put | 85400 | 16140 | 15331 | 969.8 | 84627 | 889.8 | 84430 | +53 | +80.0 | weak |
| Put | 85500 | 29860 | 29115 | 1114.5 | 84537 | 961.9 | 84386 | +98 | +152.6 | weak |
| Put | 85600 | 8820 | 8500 | 1082.7 | 84674 | 1038.2 | 84517 | -34 | +44.6 | weak |
| Put | 85700 | 4240 | 3726 | 1133.0 | 84725 | 1123.0 | 84567 | -84 | +10.0 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 82900, weakest put writers at 86200. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 420 | 420 | 1782.3 | 83333 | 2494.2 | 85082 | +599 | -711.9 | strong |
| Call | 83400 | 780 | 772 | 1798.1 | 83583 | 2212.8 | 85198 | +715 | -414.7 | strong |
| Call | 83500 | 12460 | 12396 | 2154.5 | 84076 | 2433.1 | 85655 | +1171 | -278.6 | strong |
| Call | 83600 | 680 | 680 | 1811.8 | 83713 | 2153.2 | 85412 | +929 | -341.4 | strong |
| Call | 83700 | 940 | 940 | 1691.3 | 83536 | 2166.8 | 85391 | +908 | -475.6 | strong |
| Call | 83800 | 440 | 440 | 1540.0 | 83472 | 2272.6 | 85340 | +857 | -732.6 | strong |
| Call | 83900 | 660 | 643 | 1490.7 | 83446 | 2111.8 | 85391 | +908 | -621.0 | strong |
| Call | 84000 | 27280 | 27280 | 1727.9 | 83996 | 1990.4 | 85728 | +1245 | -262.5 | strong |
| Call | 84100 | 560 | 560 | 1601.3 | 83856 | 1982.0 | 85701 | +1218 | -380.7 | strong |
| Call | 84200 | 1820 | 1816 | 1713.0 | 84334 | 1789.7 | 85913 | +1430 | -76.6 | strong |
| Call | 84300 | 460 | 460 | 1585.2 | 84007 | 1665.8 | 85885 | +1402 | -80.6 | strong |
| Call | 84400 | 760 | 760 | 1453.1 | 83822 | 1625.3 | 85853 | +1370 | -172.2 | strong |
| Call | 84500 | 42660 | 42660 | 1426.5 | 83932 | 1680.3 | 85926 | +1443 | -253.8 | strong |
| Call | 84600 | 7740 | 7740 | 1580.1 | 84503 | 1620.0 | 86180 | +1697 | -39.9 | strong |
| Call | 84700 | 600 | 600 | 1294.4 | 83783 | 1462.1 | 85994 | +1511 | -167.7 | strong |
| Call | 84800 | 680 | 680 | 1311.4 | 84024 | 1524.0 | 86111 | +1628 | -212.6 | strong |
| Call | 84900 | 940 | 940 | 1243.8 | 83931 | 1431.6 | 86144 | +1661 | -187.8 | strong |
| Call | 85000 | 23180 | 23180 | 1298.5 | 84141 | 1408.1 | 86299 | +1815 | -109.6 | strong |
| Call | 85100 | 640 | 640 | 1013.5 | 83622 | 1343.8 | 86114 | +1630 | -330.2 | strong |
| Call | 85200 | 780 | 780 | 1089.3 | 83899 | 1254.0 | 86289 | +1806 | -164.7 | strong |
| Call | 85300 | 260 | 260 | 1053.7 | 84016 | 1133.0 | 86354 | +1871 | -79.3 | strong |
| Call | 85400 | 680 | 680 | 985.5 | 83758 | 1197.2 | 86386 | +1902 | -211.7 | strong |
| Call | 85500 | 4760 | 4760 | 1078.7 | 84135 | 1152.3 | 86579 | +2096 | -73.6 | strong |
| Call | 85600 | 200 | 200 | 879.8 | 83676 | 1104.5 | 86480 | +1997 | -224.8 | strong |
| Call | 85700 | 700 | 700 | 927.1 | 83969 | 1060.2 | 86627 | +2144 | -133.1 | strong |
| Put | 83300 | 460 | 460 | 1134.7 | 83766 | 696.0 | 82165 | +2318 | +438.6 | strong |
| Put | 83400 | 660 | 660 | 1367.2 | 83446 | 846.6 | 82033 | +2450 | +520.6 | strong |
| Put | 83500 | 14580 | 14342 | 1018.0 | 84196 | 732.3 | 82482 | +2001 | +285.7 | strong |
| Put | 83600 | 920 | 920 | 1422.9 | 83493 | 908.8 | 82177 | +2306 | +514.1 | strong |
| Put | 83700 | 620 | 620 | 1450.0 | 83487 | 798.6 | 82250 | +2233 | +651.4 | strong |
| Put | 83800 | 740 | 740 | 1269.4 | 83916 | 848.2 | 82531 | +1952 | +421.1 | strong |
| Put | 83900 | 400 | 392 | 1402.6 | 83744 | 871.7 | 82497 | +1986 | +530.9 | strong |
| Put | 84000 | 30500 | 30500 | 1232.3 | 84106 | 895.0 | 82768 | +1715 | +337.3 | strong |
| Put | 84100 | 1380 | 1380 | 1418.2 | 83950 | 1023.7 | 82682 | +1801 | +394.5 | strong |
| Put | 84200 | 920 | 920 | 1335.2 | 84046 | 936.9 | 82865 | +1618 | +398.4 | strong |
| Put | 84300 | 980 | 980 | 1555.6 | 83868 | 1078.0 | 82744 | +1739 | +477.7 | strong |
| Put | 84400 | 1200 | 1200 | 1582.6 | 83865 | 1058.2 | 82817 | +1666 | +524.4 | strong |
| Put | 84500 | 43860 | 43860 | 1481.0 | 84014 | 1086.3 | 83019 | +1464 | +394.7 | strong |
| Put | 84600 | 6180 | 6180 | 1292.6 | 84391 | 1126.9 | 83307 | +1176 | +165.7 | strong |
| Put | 84700 | 880 | 880 | 1552.6 | 84168 | 1141.2 | 83147 | +1336 | +411.4 | strong |
| Put | 84800 | 1260 | 1260 | 1497.4 | 84315 | 1211.2 | 83303 | +1180 | +286.2 | strong |
| Put | 84900 | 840 | 840 | 2031.2 | 83501 | 1375.9 | 82869 | +1614 | +655.3 | strong |
| Put | 85000 | 22180 | 22180 | 1588.6 | 84266 | 1301.6 | 83411 | +1072 | +287.0 | strong |
| Put | 85100 | 780 | 780 | 1719.3 | 84154 | 1344.0 | 83381 | +1102 | +375.2 | strong |
| Put | 85200 | 960 | 960 | 1869.5 | 84025 | 1392.4 | 83331 | +1153 | +477.1 | strong |
| Put | 85300 | 1100 | 1100 | 1991.5 | 83912 | 1430.0 | 83308 | +1175 | +561.5 | strong |
| Put | 85400 | 440 | 440 | 1862.7 | 84099 | 1617.3 | 83537 | +946 | +245.4 | strong |
| Put | 85500 | 1520 | 1520 | 2306.0 | 83634 | 1541.8 | 83194 | +1289 | +764.3 | strong |
| Put | 85600 | 840 | 840 | 2077.2 | 84179 | 1594.1 | 83523 | +960 | +483.1 | strong |
| Put | 85700 | 940 | 940 | 2098.6 | 84213 | 1616.2 | 83601 | +882 | +482.4 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 14 | 100% | +0.52% | +0.52 to +0.52% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 6 | 50% | +0.14% | -0.64 to +0.97% | 100% of 1 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 5 | 100% | +0.63% | +0.11 to +0.97% | 0% of 1 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% |  | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.15% | -1.15 to +0.66% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% |  | too few (3/10) |
| weekly | PCR down · call writing · walls same · mid walls | 3 | 33% | -0.25% | -0.70 to +0.09% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 3 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 3 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls same · near put wall | 3 | 100% | +0.24% | +0.03 to +0.47% | 0% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 2 | 0% | -0.58% | -0.95 to -0.22% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · near put wall | 2 | 0% | -0.13% | -0.15 to -0.11% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% |  | too few (1/10) |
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
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 82 | 63% | +0.08% | up |
| intraday | weekly | writers even · few weak writers | 71 | 66% | +0.15% | up |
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
| day | monthly | writers even · few weak writers | 7 | 50% | -0.00% | too few (6/10) |
| day | weekly | writers even · few weak writers | 5 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 63 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 23 | 86% | +0.62% | too few (7/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 19 | 53% | +0.20% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 100% | +1.82% | too few (1/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +2.02% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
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
