# Sensex option chain pattern log
Updated 2026-12-02 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 127 snapshots over 10 trading days
- 250 patterns logged; 103 different patterns so far

## Latest read (2026-12-02 15:47:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 1.0 | 83631 | 0.711 | 83600 | 81000 | 85000 | ±0.8% (82964-84297) | 19.11 |
| 2026-12-31 (monthly) | 29.0 | 83631 | 1.002 | 84500 | 83500 | 84500 | ±3.23% (80925-86336) | 14.21 |

- **Weekly, last 30 min**: `PCR down · unwinding · walls down · mid walls`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.02%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 76 times before; Sensex was up after it 69% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 5 times before; Sensex was up after it 50% of the time, average -0.12%. Too few outcomes (4/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR down · put and call writing · walls up · near put wall`. Seen 3 times before; Sensex was up after it 67% of the time, average -0.06%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 87 times before; Sensex was up after it 64% of the time, average +0.08%. History points to a bull call debit spread, ATM to about the call wall 84500.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 7 times before; Sensex was up after it 43% of the time, average -0.15%. Too few outcomes (7/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 85000, strongest put writers at 82000; weakest call writers at 83400, weakest put writers at 84000. Covers 99% of near-money call OI and 98% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82400 | 9340 | 9238 | 1141.3 | 83442 | 1180.3 | 83541 | -89 | -39.0 | weak |
| Call | 82500 | 24960 | 20483 | 1158.8 | 83537 | 1076.0 | 83659 | +28 | +82.8 | weak |
| Call | 82600 | 8120 | 7817 | 934.3 | 83390 | 997.9 | 83534 | -96 | -63.6 | weak |
| Call | 82700 | 9160 | 8665 | 850.8 | 83375 | 921.2 | 83551 | -80 | -70.4 | weak |
| Call | 82800 | 19520 | 18909 | 798.8 | 83424 | 835.9 | 83599 | -32 | -37.1 | weak |
| Call | 82900 | 25580 | 24662 | 745.0 | 83409 | 735.2 | 83645 | +14 | +9.7 | weak |
| Call | 83000 | 151200 | 146085 | 653.4 | 83427 | 672.9 | 83653 | +23 | -19.5 | weak |
| Call | 83100 | 72120 | 71683 | 568.2 | 83385 | 591.0 | 83668 | +38 | -22.8 | weak |
| Call | 83200 | 143040 | 142326 | 481.3 | 83351 | 520.0 | 83681 | +51 | -38.7 | weak |
| Call | 83300 | 312520 | 312284 | 432.4 | 83359 | 451.3 | 83732 | +102 | -18.9 | weak |
| Call | 83400 | 660180 | 659857 | 399.2 | 83398 | 397.2 | 83799 | +169 | +1.9 | weak |
| Call | 83500 | 1508040 | 1500144 | 386.1 | 83463 | 343.5 | 83886 | +255 | +42.6 | medium |
| Call | 83600 | 1046840 | 1045982 | 366.0 | 83535 | 299.0 | 83966 | +335 | +67.0 | medium |
| Call | 83700 | 885600 | 884202 | 334.5 | 83554 | 259.1 | 84034 | +404 | +75.4 | strong |
| Call | 83800 | 991640 | 990117 | 288.6 | 83544 | 220.6 | 84089 | +458 | +68.1 | strong |
| Call | 83900 | 706140 | 704003 | 258.8 | 83544 | 187.4 | 84159 | +528 | +71.4 | strong |
| Call | 84000 | 2160220 | 2133265 | 239.9 | 83568 | 162.0 | 84240 | +609 | +77.9 | strong |
| Call | 84100 | 620620 | 615035 | 253.6 | 83657 | 138.5 | 84354 | +723 | +115.1 | strong |
| Call | 84200 | 871400 | 868293 | 200.6 | 83609 | 116.2 | 84401 | +770 | +84.4 | strong |
| Call | 84300 | 783420 | 773025 | 201.5 | 83655 | 100.3 | 84501 | +871 | +101.2 | strong |
| Call | 84400 | 874560 | 868270 | 244.3 | 83789 | 83.2 | 84644 | +1014 | +161.1 | strong |
| Call | 84500 | 1786700 | 1766837 | 188.2 | 83727 | 71.2 | 84688 | +1058 | +117.0 | strong |
| Call | 84600 | 801200 | 796186 | 233.6 | 83867 | 60.0 | 84834 | +1203 | +173.6 | strong |
| Call | 84700 | 910820 | 905091 | 194.5 | 83801 | 51.5 | 84894 | +1264 | +143.0 | strong |
| Call | 84800 | 1376360 | 1369340 | 163.3 | 83787 | 42.3 | 84963 | +1333 | +121.0 | strong |
| Put | 82400 | 559720 | 554585 | 66.3 | 83677 | 36.9 | 82334 | +1297 | +29.5 | strong |
| Put | 82500 | 1331060 | 1300947 | 77.9 | 83776 | 48.4 | 82422 | +1209 | +29.5 | strong |
| Put | 82600 | 825080 | 820654 | 85.2 | 83665 | 56.9 | 82515 | +1116 | +28.3 | strong |
| Put | 82700 | 608360 | 604630 | 95.2 | 83753 | 71.4 | 82605 | +1026 | +23.8 | strong |
| Put | 82800 | 705800 | 701139 | 130.4 | 83658 | 90.0 | 82670 | +961 | +40.4 | strong |
| Put | 82900 | 467880 | 465870 | 144.0 | 83761 | 108.5 | 82756 | +875 | +35.5 | strong |
| Put | 83000 | 1511380 | 1479156 | 168.0 | 83797 | 132.1 | 82832 | +799 | +35.9 | strong |
| Put | 83100 | 924240 | 922129 | 210.0 | 83565 | 155.6 | 82890 | +741 | +54.4 | strong |
| Put | 83200 | 695560 | 691202 | 270.1 | 83561 | 187.3 | 82930 | +701 | +82.8 | strong |
| Put | 83300 | 724940 | 722957 | 299.6 | 83557 | 222.4 | 83000 | +630 | +77.2 | strong |
| Put | 83400 | 898480 | 896309 | 333.7 | 83539 | 262.9 | 83066 | +564 | +70.8 | strong |
| Put | 83500 | 1600360 | 1586786 | 336.6 | 83660 | 312.9 | 83163 | +467 | +23.7 | strong |
| Put | 83600 | 540100 | 539173 | 391.5 | 83580 | 367.4 | 83208 | +422 | +24.1 | strong |
| Put | 83700 | 253000 | 251559 | 441.4 | 83651 | 421.6 | 83259 | +372 | +19.8 | medium |
| Put | 83800 | 191060 | 189160 | 439.4 | 83845 | 488.8 | 83361 | +270 | -49.4 | medium |
| Put | 83900 | 146160 | 142049 | 475.6 | 83930 | 559.7 | 83424 | +206 | -84.1 | medium |
| Put | 84000 | 344600 | 325784 | 429.5 | 84226 | 628.0 | 83570 | +60 | -198.5 | weak |
| Put | 84100 | 120040 | 116819 | 524.9 | 84157 | 698.8 | 83575 | +56 | -173.8 | weak |
| Put | 84200 | 84000 | 82954 | 581.0 | 84131 | 774.5 | 83619 | +12 | -193.5 | weak |
| Put | 84300 | 172120 | 165842 | 474.9 | 84398 | 856.1 | 83825 | -194 | -381.2 | weak |
| Put | 84400 | 194000 | 189265 | 472.9 | 84445 | 937.8 | 83927 | -296 | -464.9 | weak |
| Put | 84500 | 240340 | 232546 | 539.3 | 84458 | 1026.8 | 83961 | -330 | -487.5 | weak |
| Put | 84600 | 288620 | 287634 | 638.4 | 84392 | 1119.0 | 83962 | -331 | -480.6 | weak |
| Put | 84700 | 136820 | 136000 | 551.4 | 84605 | 1206.7 | 84149 | -518 | -655.2 | weak |
| Put | 84800 | 103180 | 102315 | 616.6 | 84639 | 1301.3 | 84183 | -553 | -684.8 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 86000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82400 | 120 | 120 | 1994.6 | 82762 | 2765.2 | 84395 | +764 | -770.6 | strong |
| Call | 82500 | 780 | 760 | 2483.3 | 83605 | 2214.7 | 84983 | +1353 | +268.7 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +748 | -10.9 | strong |
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2148.9 | 84546 | +915 | -303.4 | strong |
| Call | 82800 | 1560 | 1487 | 2302.3 | 83528 | 2251.6 | 85102 | +1472 | +50.7 | strong |
| Call | 82900 | 240 | 206 | 1636.4 | 82540 | 1891.2 | 84536 | +906 | -254.8 | strong |
| Call | 83000 | 6280 | 6191 | 2134.1 | 83649 | 1919.7 | 85134 | +1503 | +214.4 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +1096 | -663.0 | strong |
| Call | 83200 | 500 | 421 | 1630.4 | 82879 | 1794.2 | 84830 | +1200 | -163.7 | strong |
| Call | 83300 | 460 | 460 | 1764.3 | 83338 | 1692.5 | 85064 | +1434 | +71.8 | strong |
| Call | 83400 | 1080 | 1072 | 1739.6 | 83528 | 1671.2 | 85140 | +1509 | +68.4 | strong |
| Call | 83500 | 13380 | 13318 | 2097.1 | 84011 | 1629.0 | 85597 | +1966 | +468.1 | strong |
| Call | 83600 | 860 | 860 | 1730.4 | 83634 | 1545.1 | 85330 | +1700 | +185.3 | strong |
| Call | 83700 | 1280 | 1280 | 1591.0 | 83515 | 1509.0 | 85291 | +1660 | +82.1 | strong |
| Call | 83800 | 640 | 640 | 1485.0 | 83450 | 1405.0 | 85285 | +1654 | +80.0 | strong |
| Call | 83900 | 1040 | 1023 | 1455.5 | 83464 | 1400.0 | 85356 | +1725 | +55.5 | strong |
| Call | 84000 | 40320 | 40320 | 1585.0 | 83830 | 1354.0 | 85585 | +1954 | +231.0 | strong |
| Call | 84100 | 800 | 800 | 1515.3 | 83759 | 1287.5 | 85615 | +1985 | +227.9 | strong |
| Call | 84200 | 2060 | 2056 | 1656.7 | 84227 | 1233.3 | 85857 | +2226 | +423.3 | strong |
| Call | 84300 | 560 | 560 | 1520.2 | 83927 | 1191.0 | 85820 | +2190 | +329.2 | strong |
| Call | 84400 | 660 | 660 | 1395.3 | 83777 | 1160.1 | 85795 | +2165 | +235.2 | strong |
| Call | 84500 | 53180 | 53180 | 1360.4 | 83852 | 1126.8 | 85860 | +2230 | +233.6 | strong |
| Call | 84600 | 5200 | 5200 | 1575.2 | 84494 | 1060.4 | 86175 | +2545 | +514.8 | strong |
| Call | 84700 | 320 | 320 | 1294.4 | 83783 | 1021.5 | 85994 | +2364 | +272.9 | strong |
| Call | 84800 | 520 | 520 | 1311.4 | 84024 | 979.1 | 86111 | +2481 | +332.2 | strong |
| Put | 82400 | 1320 | 1320 | 909.8 | 83650 | 761.1 | 81490 | +2140 | +148.7 | strong |
| Put | 82500 | 2920 | 2878 | 852.5 | 83727 | 755.9 | 81648 | +1983 | +96.5 | strong |
| Put | 82600 | 1220 | 1220 | 879.7 | 83786 | 888.8 | 81720 | +1910 | -9.1 | strong |
| Put | 82700 | 1060 | 1060 | 875.7 | 83636 | 831.4 | 81824 | +1806 | +44.3 | strong |
| Put | 82800 | 580 | 580 | 840.9 | 84030 | 515.0 | 81959 | +1672 | +325.9 | strong |
| Put | 82900 | 600 | 600 | 866.8 | 83792 | 895.2 | 82033 | +1597 | -28.5 | strong |
| Put | 83000 | 13080 | 12814 | 962.1 | 83884 | 915.3 | 82038 | +1593 | +46.8 | strong |
| Put | 83100 | 380 | 380 | 866.4 | 84222 | 580.0 | 82234 | +1397 | +286.4 | strong |
| Put | 83200 | 440 | 440 | 1123.2 | 83731 | 630.5 | 82077 | +1554 | +492.7 | strong |
| Put | 83300 | 760 | 760 | 1123.8 | 83662 | 1050.0 | 82176 | +1454 | +73.8 | strong |
| Put | 83400 | 1140 | 1140 | 1253.4 | 83448 | 1085.5 | 82147 | +1484 | +168.0 | strong |
| Put | 83500 | 16320 | 16088 | 1041.7 | 84089 | 1131.5 | 82458 | +1172 | -89.7 | strong |
| Put | 83600 | 4820 | 4820 | 1210.7 | 83592 | 1160.3 | 82389 | +1241 | +50.3 | strong |
| Put | 83700 | 760 | 760 | 1347.0 | 83519 | 1200.0 | 82353 | +1278 | +147.1 | strong |
| Put | 83800 | 800 | 800 | 1279.5 | 83799 | 1285.2 | 82520 | +1110 | -5.6 | strong |
| Put | 83900 | 640 | 633 | 1366.2 | 83630 | 1324.0 | 82534 | +1097 | +42.2 | strong |
| Put | 84000 | 40080 | 40080 | 1272.9 | 83950 | 1346.0 | 82727 | +904 | -73.2 | strong |
| Put | 84100 | 1100 | 1100 | 1418.2 | 83950 | 1368.0 | 82682 | +949 | +50.1 | strong |
| Put | 84200 | 900 | 900 | 1335.2 | 84046 | 1360.0 | 82865 | +766 | -24.8 | strong |
| Put | 84300 | 900 | 900 | 1554.6 | 83860 | 1507.3 | 82745 | +885 | +47.2 | strong |
| Put | 84400 | 1140 | 1140 | 1583.7 | 83850 | 1613.3 | 82816 | +814 | -29.6 | strong |
| Put | 84500 | 47380 | 47380 | 1490.1 | 83967 | 1615.2 | 83010 | +621 | -125.2 | strong |
| Put | 84600 | 5880 | 5880 | 1290.0 | 84382 | 1640.8 | 83310 | +321 | -350.8 | medium |
| Put | 84700 | 620 | 620 | 1552.6 | 84168 | 1718.7 | 83147 | +483 | -166.1 | strong |
| Put | 84800 | 1140 | 1140 | 1609.7 | 84093 | 1752.5 | 83190 | +440 | -142.9 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 19 | 100% | +0.35% | +0.20 to +0.52% |  | too few (6/10) |
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put writing · walls same · mid walls | 6 | 50% | +0.14% | -0.64 to +0.97% | 100% of 1 | too few (6/10) |
| weekly | PCR up · put writing · walls same · near put wall | 6 | 100% | +0.21% | +0.03 to +0.47% | 0% of 1 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 4 | 50% | -0.13% | -0.70 to +0.23% | 100% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% |  | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.15% | -1.15 to +0.66% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% |  | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 3 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 100% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 0% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 2 | 100% | +0.22% | +0.20 to +0.24% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.28% | -0.63 to +0.07% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% |  | too few (1/10) |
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
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 88 | 64% | +0.08% | up |
| intraday | weekly | writers even · few weak writers | 77 | 69% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 22 | 43% | -0.15% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | writers even · weak puts | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · weak puts | 7 | 29% | +0.11% | too few (7/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 3 | 50% | +0.16% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 8 | 43% | -0.15% | too few (7/10) |
| day | weekly | writers even · few weak writers | 6 | 50% | -0.12% | too few (4/10) |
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
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 28 | 92% | +0.43% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 24 | 59% | +0.16% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 16 | 53% | +0.03% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.09% | too few (5/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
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
