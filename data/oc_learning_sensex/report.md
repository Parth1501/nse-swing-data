# Sensex option chain pattern log
Updated 2026-12-02 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 125 snapshots over 10 trading days
- 246 patterns logged; 103 different patterns so far

## Latest read (2026-12-02 14:47:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 1.0 | 83570 | 0.825 | 83600 | 83000 | 85000 | ±0.81% (82896-84245) | 19.04 |
| 2026-12-31 (monthly) | 29.0 | 83570 | 0.993 | 84500 | 83500 | 84500 | ±3.23% (80869-86272) | 14.16 |

- **Weekly, last 30 min**: `PCR down · unwinding · walls same · near put wall`. Seen 3 times before; Sensex was up after it 100% of the time, average +0.29%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 74 times before; Sensex was up after it 66% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 26 times before; Sensex was up after it 80% of the time, average +0.46%. Too few outcomes (10/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 5 times before; Sensex was up after it 50% of the time, average -0.14%. Too few outcomes (4/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 50% of the time, average +0.37%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR down · call writing · walls up · near put wall`. Seen 3 times before; Sensex was up after it 33% of the time, average -0.06%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 86 times before; Sensex was up after it 62% of the time, average +0.08%. History points to a bull call debit spread, ATM to about the call wall 84500.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 23 times before; Sensex was up after it 52% of the time, average +0.15%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 7 times before; Sensex was up after it 43% of the time, average -0.16%. Too few outcomes (7/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.47%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 85000, strongest put writers at 83500; weakest call writers at 83300, weakest put writers at 84000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82400 | 11180 | 11058 | 1141.3 | 83442 | 1250.0 | 83541 | -29 | -108.7 | weak |
| Call | 82500 | 39940 | 32776 | 1158.8 | 83537 | 1162.9 | 83659 | +88 | -4.1 | weak |
| Call | 82600 | 10360 | 9974 | 934.3 | 83390 | 1072.8 | 83534 | -36 | -138.6 | weak |
| Call | 82700 | 10700 | 10114 | 850.5 | 83374 | 990.5 | 83551 | -20 | -140.0 | weak |
| Call | 82800 | 24280 | 23520 | 798.8 | 83424 | 903.0 | 83599 | +28 | -104.2 | weak |
| Call | 82900 | 30080 | 29001 | 745.0 | 83409 | 820.0 | 83645 | +75 | -75.0 | weak |
| Call | 83000 | 244300 | 236036 | 653.4 | 83427 | 740.3 | 83653 | +83 | -86.9 | weak |
| Call | 83100 | 121640 | 120904 | 568.2 | 83385 | 665.5 | 83668 | +98 | -97.3 | weak |
| Call | 83200 | 294320 | 292851 | 481.3 | 83351 | 590.2 | 83681 | +111 | -109.0 | weak |
| Call | 83300 | 571520 | 571088 | 432.4 | 83359 | 518.0 | 83732 | +162 | -85.7 | weak |
| Call | 83400 | 1163820 | 1163251 | 399.2 | 83398 | 455.7 | 83799 | +229 | -56.5 | medium |
| Call | 83500 | 2283620 | 2271664 | 386.1 | 83463 | 396.1 | 83886 | +316 | -10.0 | medium |
| Call | 83600 | 1922680 | 1921104 | 366.0 | 83535 | 343.9 | 83966 | +396 | +22.1 | strong |
| Call | 83700 | 1702080 | 1699394 | 334.5 | 83554 | 296.2 | 84034 | +464 | +38.3 | strong |
| Call | 83800 | 1683940 | 1681354 | 288.6 | 83544 | 252.8 | 84089 | +518 | +35.8 | strong |
| Call | 83900 | 1340360 | 1336303 | 258.8 | 83544 | 215.1 | 84159 | +588 | +43.8 | strong |
| Call | 84000 | 3413240 | 3370651 | 239.9 | 83568 | 181.8 | 84240 | +669 | +58.1 | strong |
| Call | 84100 | 987680 | 978791 | 253.6 | 83657 | 153.7 | 84354 | +783 | +99.9 | strong |
| Call | 84200 | 1183700 | 1179479 | 200.6 | 83609 | 130.2 | 84401 | +830 | +70.4 | strong |
| Call | 84300 | 1029180 | 1014032 | 213.7 | 83680 | 108.8 | 84514 | +943 | +104.9 | strong |
| Call | 84400 | 1082360 | 1074576 | 244.3 | 83789 | 92.0 | 84644 | +1074 | +152.3 | strong |
| Call | 84500 | 2962540 | 2929605 | 188.2 | 83727 | 76.8 | 84688 | +1118 | +111.4 | strong |
| Call | 84600 | 1141720 | 1134575 | 233.6 | 83867 | 64.8 | 84834 | +1263 | +168.9 | strong |
| Call | 84700 | 1186880 | 1179415 | 194.5 | 83801 | 53.2 | 84894 | +1324 | +141.2 | strong |
| Call | 84800 | 1438060 | 1430435 | 168.2 | 83801 | 44.5 | 84968 | +1398 | +123.6 | strong |
| Put | 82400 | 822640 | 815094 | 66.3 | 83677 | 42.1 | 82334 | +1237 | +24.2 | strong |
| Put | 82500 | 2020400 | 1974692 | 77.9 | 83776 | 51.0 | 82422 | +1148 | +26.9 | strong |
| Put | 82600 | 1073760 | 1068001 | 85.2 | 83665 | 61.2 | 82515 | +1056 | +24.0 | strong |
| Put | 82700 | 1041320 | 1034935 | 95.2 | 83753 | 72.9 | 82605 | +966 | +22.3 | strong |
| Put | 82800 | 969380 | 962889 | 130.6 | 83662 | 88.0 | 82669 | +901 | +42.6 | strong |
| Put | 82900 | 782600 | 779238 | 144.0 | 83761 | 106.0 | 82756 | +814 | +38.0 | strong |
| Put | 83000 | 2774120 | 2714974 | 168.0 | 83797 | 126.7 | 82832 | +738 | +41.3 | strong |
| Put | 83100 | 1736220 | 1732254 | 210.0 | 83565 | 148.4 | 82890 | +680 | +61.5 | strong |
| Put | 83200 | 1264340 | 1256418 | 270.1 | 83561 | 176.0 | 82930 | +640 | +94.1 | strong |
| Put | 83300 | 1601500 | 1597120 | 299.6 | 83557 | 208.2 | 83000 | +570 | +91.4 | strong |
| Put | 83400 | 1790560 | 1786233 | 333.7 | 83539 | 244.1 | 83066 | +504 | +89.6 | strong |
| Put | 83500 | 2748440 | 2725128 | 336.6 | 83660 | 283.9 | 83163 | +407 | +52.8 | strong |
| Put | 83600 | 1201160 | 1199098 | 391.5 | 83580 | 330.2 | 83208 | +362 | +61.3 | medium |
| Put | 83700 | 577400 | 574112 | 441.4 | 83651 | 382.9 | 83259 | +312 | +58.5 | medium |
| Put | 83800 | 363460 | 359845 | 439.4 | 83845 | 440.4 | 83361 | +210 | -1.0 | medium |
| Put | 83900 | 206380 | 200576 | 475.6 | 83930 | 501.9 | 83424 | +146 | -26.3 | weak |
| Put | 84000 | 549940 | 519912 | 429.5 | 84226 | 568.0 | 83570 | -0 | -138.5 | weak |
| Put | 84100 | 167080 | 162596 | 524.9 | 84157 | 641.0 | 83575 | -5 | -116.1 | weak |
| Put | 84200 | 110420 | 109045 | 581.0 | 84131 | 716.8 | 83619 | -49 | -135.8 | weak |
| Put | 84300 | 177600 | 171122 | 474.9 | 84398 | 796.8 | 83825 | -255 | -321.9 | weak |
| Put | 84400 | 303020 | 295624 | 472.9 | 84445 | 875.7 | 83927 | -357 | -402.8 | weak |
| Put | 84500 | 261820 | 253330 | 539.3 | 84458 | 965.5 | 83961 | -390 | -426.2 | weak |
| Put | 84600 | 290980 | 289986 | 638.4 | 84392 | 1059.8 | 83962 | -391 | -421.4 | weak |
| Put | 84700 | 148080 | 147192 | 551.4 | 84605 | 1137.5 | 84149 | -578 | -586.1 | weak |
| Put | 84800 | 108120 | 107214 | 616.6 | 84639 | 1223.7 | 84183 | -613 | -607.1 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 86000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82400 | 120 | 120 | 1994.6 | 82762 | 2765.2 | 84395 | +824 | -770.6 | strong |
| Call | 82500 | 780 | 760 | 2483.3 | 83605 | 2299.4 | 84983 | +1413 | +183.9 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +808 | -10.9 | strong |
| Call | 82700 | 380 | 149 | 1845.6 | 82665 | 2577.9 | 84546 | +975 | -732.3 | strong |
| Call | 82800 | 1560 | 1487 | 2302.3 | 83528 | 2251.6 | 85102 | +1532 | +50.7 | strong |
| Call | 82900 | 240 | 206 | 1636.4 | 82540 | 1891.2 | 84536 | +966 | -254.8 | strong |
| Call | 83000 | 6300 | 6210 | 2134.1 | 83649 | 1965.3 | 85134 | +1564 | +168.8 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +1156 | -663.0 | strong |
| Call | 83200 | 460 | 381 | 1617.4 | 82822 | 1867.2 | 84817 | +1247 | -249.9 | strong |
| Call | 83300 | 460 | 460 | 1764.3 | 83338 | 1692.5 | 85064 | +1494 | +71.8 | strong |
| Call | 83400 | 1100 | 1092 | 1739.6 | 83528 | 1718.2 | 85140 | +1569 | +21.3 | strong |
| Call | 83500 | 13320 | 13258 | 2099.3 | 84014 | 1680.2 | 85599 | +2029 | +419.1 | strong |
| Call | 83600 | 860 | 860 | 1730.4 | 83634 | 1586.9 | 85330 | +1760 | +143.5 | strong |
| Call | 83700 | 1260 | 1260 | 1592.3 | 83513 | 1550.2 | 85292 | +1722 | +42.1 | strong |
| Call | 83800 | 580 | 580 | 1493.2 | 83452 | 1498.0 | 85293 | +1723 | -4.8 | strong |
| Call | 83900 | 1020 | 1003 | 1456.6 | 83465 | 1354.7 | 85357 | +1786 | +101.9 | strong |
| Call | 84000 | 40280 | 40280 | 1587.2 | 83832 | 1407.0 | 85587 | +2017 | +180.2 | strong |
| Call | 84100 | 780 | 780 | 1521.2 | 83768 | 1290.0 | 85621 | +2051 | +231.2 | strong |
| Call | 84200 | 2000 | 1996 | 1669.4 | 84251 | 1237.1 | 85869 | +2299 | +432.3 | strong |
| Call | 84300 | 560 | 560 | 1520.2 | 83927 | 1181.3 | 85820 | +2250 | +338.9 | strong |
| Call | 84400 | 620 | 620 | 1410.5 | 83787 | 1120.0 | 85810 | +2240 | +290.5 | strong |
| Call | 84500 | 53360 | 53360 | 1360.4 | 83852 | 1135.2 | 85860 | +2290 | +225.2 | strong |
| Call | 84600 | 5220 | 5220 | 1575.2 | 84494 | 1045.0 | 86175 | +2605 | +530.3 | strong |
| Call | 84700 | 320 | 320 | 1294.4 | 83783 | 971.2 | 85994 | +2424 | +323.2 | strong |
| Call | 84800 | 540 | 540 | 1311.4 | 84024 | 959.9 | 86111 | +2541 | +351.5 | strong |
| Put | 82400 | 1320 | 1320 | 909.8 | 83650 | 761.1 | 81490 | +2080 | +148.7 | strong |
| Put | 82500 | 2860 | 2818 | 854.2 | 83733 | 734.2 | 81646 | +1925 | +120.0 | strong |
| Put | 82600 | 1220 | 1220 | 879.7 | 83786 | 888.8 | 81720 | +1850 | -9.1 | strong |
| Put | 82700 | 1080 | 1080 | 875.7 | 83636 | 836.2 | 81824 | +1746 | +39.5 | strong |
| Put | 82800 | 580 | 580 | 840.9 | 84030 | 515.0 | 81959 | +1611 | +325.9 | strong |
| Put | 82900 | 440 | 440 | 846.7 | 83926 | 879.5 | 82053 | +1517 | -32.8 | strong |
| Put | 83000 | 14600 | 14303 | 962.1 | 83884 | 899.5 | 82038 | +1533 | +62.6 | strong |
| Put | 83100 | 380 | 380 | 866.4 | 84222 | 580.0 | 82234 | +1337 | +286.4 | strong |
| Put | 83200 | 440 | 440 | 1123.2 | 83731 | 630.5 | 82077 | +1494 | +492.7 | strong |
| Put | 83300 | 700 | 700 | 1129.4 | 83677 | 1099.3 | 82171 | +1400 | +30.1 | strong |
| Put | 83400 | 1220 | 1220 | 1253.4 | 83448 | 1101.0 | 82147 | +1424 | +152.4 | strong |
| Put | 83500 | 16400 | 16165 | 1040.8 | 84095 | 1082.0 | 82459 | +1111 | -41.2 | strong |
| Put | 83600 | 1160 | 1160 | 1373.1 | 83465 | 1115.0 | 82227 | +1344 | +258.1 | strong |
| Put | 83700 | 760 | 760 | 1347.0 | 83519 | 1200.0 | 82353 | +1217 | +147.1 | strong |
| Put | 83800 | 800 | 800 | 1279.5 | 83799 | 1267.2 | 82520 | +1050 | +12.3 | strong |
| Put | 83900 | 640 | 633 | 1366.2 | 83630 | 1324.0 | 82534 | +1037 | +42.2 | strong |
| Put | 84000 | 36960 | 36960 | 1266.4 | 83980 | 1304.3 | 82734 | +837 | -38.0 | strong |
| Put | 84100 | 1100 | 1100 | 1418.2 | 83950 | 1338.5 | 82682 | +889 | +79.7 | strong |
| Put | 84200 | 900 | 900 | 1335.2 | 84046 | 1360.0 | 82865 | +706 | -24.8 | strong |
| Put | 84300 | 900 | 900 | 1554.6 | 83860 | 1507.3 | 82745 | +825 | +47.2 | strong |
| Put | 84400 | 1140 | 1140 | 1583.7 | 83850 | 1613.3 | 82816 | +754 | -29.6 | strong |
| Put | 84500 | 47460 | 47460 | 1490.1 | 83967 | 1533.9 | 83010 | +560 | -43.8 | strong |
| Put | 84600 | 5880 | 5880 | 1290.0 | 84382 | 1640.8 | 83310 | +260 | -350.8 | medium |
| Put | 84700 | 620 | 620 | 1552.6 | 84168 | 1718.7 | 83147 | +423 | -166.1 | strong |
| Put | 84800 | 1240 | 1240 | 1609.7 | 84093 | 1724.8 | 83190 | +380 | -115.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 19 | 100% | +0.29% | +0.13 to +0.52% |  | too few (6/10) |
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.19% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.58% | +0.11 to +0.97% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put writing · walls same · mid walls | 6 | 50% | +0.14% | -0.64 to +0.97% | 100% of 1 | too few (6/10) |
| weekly | PCR up · put writing · walls same · near put wall | 6 | 83% | +0.18% | -0.00 to +0.47% | 0% of 1 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 4 | 50% | -0.15% | -0.70 to +0.16% | 100% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.15% | -1.15 to +0.66% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% |  | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 33% | -0.06% | -0.15 to +0.07% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.27% | -0.95 to +0.37% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 3 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR down · call writing · walls same · near put wall | 2 | 100% | +0.18% | +0.13 to +0.24% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.58% | +0.07 to +1.08% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.32% | -0.63 to +0.00% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 50% | +0.27% | -0.00 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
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
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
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
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.08% | -1.08 to -1.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.08% | -1.08 to -1.08% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 87 | 62% | +0.08% | up |
| intraday | weekly | writers even · few weak writers | 75 | 66% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 22 | 43% | -0.17% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 7 | 29% | +0.10% | too few (7/10) |
| intraday | monthly | writers even · weak puts | 6 | 83% | +0.10% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 3 | 50% | +0.13% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts | 2 | 100% | +0.35% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 8 | 43% | -0.16% | too few (7/10) |
| day | weekly | writers even · few weak writers | 6 | 50% | -0.14% | too few (4/10) |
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
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 27 | 80% | +0.46% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 24 | 52% | +0.15% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 16 | 53% | -0.00% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 6 | 83% | +0.10% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.11% | too few (5/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.35% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.29% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 50% | +0.37% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.47% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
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
