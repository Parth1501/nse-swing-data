# Sensex option chain pattern log
Updated 2026-12-17 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 261 snapshots over 20 trading days
- 516 patterns logged; 162 different patterns so far

## Latest read (2026-12-17 13:46:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 0.1 | 83550 | 1.007 | 83500 | 83000 | 84000 | ±0.2% (83383-83717) | 17.43 |
| 2026-12-31 (monthly) | 14.1 | 83550 | 0.902 | 84300 | 81000 | 85000 | ±2.1% (81798-85303) | 13.31 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls same · mid walls`. Seen 6 times before; Sensex was up after it 50% of the time, average -0.16%. Too few outcomes (6/20) to trade on.
  - Writers: `writers even · weak calls`. Seen 12 times before; Sensex was up after it 58% of the time, average -0.25%. Too few outcomes (12/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 3 times before; Sensex was up after it 67% of the time, average -0.23%. Too few outcomes (3/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls same · mid walls`. Seen 2 times before; Sensex was up after it 50% of the time, average +0.08%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · weak calls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR down · unwinding · walls same · mid walls`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.21%. Too few outcomes (2/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 23 times before; Sensex was up after it 86% of the time, average +0.27%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 17 times before; Sensex was up after it 100% of the time, average +0.23%. Too few outcomes (15/20) to trade on.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.67%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 2 times before; Sensex was up after it 100% of the time, average +0.67%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 84000, strongest put writers at 83000; weakest call writers at 83500, weakest put writers at 83600. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82300 | 11900 | 11900 | 916.2 | 83197 | 1262.0 | 83216 | -334 | -345.8 | weak |
| Call | 82400 | 17320 | 17320 | 890.1 | 83268 | 1168.3 | 83290 | -260 | -278.2 | weak |
| Call | 82500 | 37140 | 36439 | 674.9 | 83148 | 1065.0 | 83175 | -375 | -390.1 | weak |
| Call | 82600 | 29420 | 29420 | 597.4 | 83169 | 967.4 | 83197 | -353 | -370.0 | weak |
| Call | 82700 | 66640 | 66629 | 467.3 | 83116 | 868.3 | 83167 | -383 | -401.0 | weak |
| Call | 82800 | 78060 | 78060 | 364.8 | 83095 | 769.6 | 83165 | -385 | -404.9 | weak |
| Call | 82900 | 121960 | 121960 | 334.3 | 83150 | 667.1 | 83234 | -316 | -332.8 | weak |
| Call | 83000 | 446520 | 445212 | 243.6 | 83116 | 567.0 | 83244 | -307 | -323.4 | weak |
| Call | 83100 | 468060 | 468039 | 171.0 | 83097 | 469.6 | 83271 | -279 | -298.6 | weak |
| Call | 83200 | 728860 | 728834 | 164.0 | 83177 | 374.1 | 83364 | -186 | -210.0 | weak |
| Call | 83300 | 1367700 | 1367568 | 146.1 | 83253 | 279.5 | 83446 | -104 | -133.4 | weak |
| Call | 83400 | 3031700 | 3031355 | 126.4 | 83322 | 193.8 | 83526 | -24 | -67.5 | weak |
| Call | 83500 | 7752500 | 7751226 | 95.1 | 83348 | 119.5 | 83595 | +45 | -24.3 | weak |
| Call | 83600 | 7415220 | 7414810 | 83.8 | 83383 | 66.5 | 83684 | +134 | +17.4 | weak |
| Call | 83700 | 7239460 | 7239059 | 67.2 | 83387 | 34.2 | 83767 | +217 | +32.9 | medium |
| Call | 83800 | 5571200 | 5570111 | 72.3 | 83345 | 17.4 | 83872 | +322 | +54.8 | medium |
| Call | 83900 | 3839860 | 3837509 | 80.7 | 83378 | 9.3 | 83981 | +431 | +71.4 | strong |
| Call | 84000 | 8110740 | 8071874 | 84.2 | 83351 | 6.0 | 84084 | +534 | +78.3 | strong |
| Call | 84100 | 2271960 | 2266908 | 92.7 | 83444 | 4.0 | 84193 | +643 | +88.7 | strong |
| Call | 84200 | 3036960 | 3035091 | 80.1 | 83407 | 2.8 | 84280 | +730 | +77.3 | strong |
| Call | 84300 | 1987740 | 1985758 | 88.2 | 83483 | 2.2 | 84388 | +838 | +85.9 | strong |
| Call | 84400 | 1675180 | 1672464 | 76.4 | 83490 | 2.0 | 84476 | +926 | +74.4 | strong |
| Call | 84500 | 3500480 | 3461562 | 136.3 | 83640 | 1.7 | 84636 | +1086 | +134.6 | strong |
| Call | 84600 | 1326880 | 1318567 | 140.2 | 83685 | 1.4 | 84740 | +1190 | +138.8 | strong |
| Call | 84700 | 1472980 | 1462272 | 142.2 | 83773 | 1.4 | 84842 | +1292 | +140.9 | strong |
| Call | 84800 | 1295500 | 1289338 | 103.5 | 83726 | 1.1 | 84904 | +1353 | +102.4 | strong |
| Put | 82300 | 1300620 | 1296748 | 15.8 | 83403 | 1.9 | 82284 | +1266 | +14.0 | strong |
| Put | 82400 | 1294980 | 1292503 | 19.3 | 83315 | 1.9 | 82381 | +1169 | +17.3 | strong |
| Put | 82500 | 2864360 | 2827549 | 25.6 | 83343 | 2.1 | 82474 | +1076 | +23.5 | strong |
| Put | 82600 | 1707640 | 1705120 | 31.9 | 83297 | 2.2 | 82568 | +982 | +29.6 | strong |
| Put | 82700 | 2350380 | 2346240 | 43.1 | 83279 | 2.5 | 82657 | +893 | +40.7 | strong |
| Put | 82800 | 3174680 | 3170955 | 54.3 | 83293 | 2.8 | 82746 | +804 | +51.5 | strong |
| Put | 82900 | 3586840 | 3584488 | 71.3 | 83252 | 3.3 | 82829 | +721 | +68.0 | strong |
| Put | 83000 | 10218280 | 10168616 | 81.5 | 83351 | 4.3 | 82919 | +632 | +77.1 | strong |
| Put | 83100 | 5515100 | 5512372 | 120.4 | 83293 | 5.5 | 82980 | +570 | +114.9 | strong |
| Put | 83200 | 7119280 | 7117449 | 103.5 | 83385 | 8.2 | 83097 | +454 | +95.3 | strong |
| Put | 83300 | 7958660 | 7955644 | 96.9 | 83456 | 13.8 | 83203 | +347 | +83.1 | medium |
| Put | 83400 | 7443820 | 7441122 | 98.0 | 83487 | 27.4 | 83302 | +248 | +70.5 | medium |
| Put | 83500 | 5113900 | 5107315 | 138.0 | 83511 | 54.8 | 83362 | +188 | +83.2 | medium |
| Put | 83600 | 1882840 | 1881662 | 196.8 | 83500 | 100.8 | 83403 | +147 | +96.0 | weak |
| Put | 83700 | 838020 | 837257 | 260.9 | 83548 | 169.1 | 83439 | +111 | +91.8 | weak |
| Put | 83800 | 475680 | 474420 | 341.8 | 83588 | 252.7 | 83458 | +92 | +89.1 | weak |
| Put | 83900 | 183660 | 182637 | 376.5 | 83727 | 346.9 | 83523 | +27 | +29.7 | weak |
| Put | 84000 | 466340 | 456995 | 443.6 | 83727 | 441.6 | 83556 | -6 | +2.0 | weak |
| Put | 84100 | 80800 | 79896 | 475.5 | 83838 | 540.9 | 83625 | -74 | -65.4 | weak |
| Put | 84200 | 129240 | 127930 | 532.2 | 83935 | 638.0 | 83668 | -118 | -105.8 | weak |
| Put | 84300 | 80720 | 78494 | 480.1 | 84298 | 736.0 | 83820 | -270 | -255.9 | weak |
| Put | 84400 | 64760 | 63928 | 528.5 | 84294 | 833.8 | 83871 | -321 | -305.2 | weak |
| Put | 84500 | 184820 | 177551 | 432.5 | 84545 | 935.4 | 84067 | -517 | -502.8 | weak |
| Put | 84600 | 117800 | 114086 | 501.4 | 84518 | 1031.3 | 84099 | -549 | -530.0 | weak |
| Put | 84700 | 108840 | 106019 | 521.9 | 84578 | 1129.6 | 84178 | -628 | -607.7 | weak |
| Put | 84800 | 86640 | 84212 | 611.0 | 84526 | 1235.4 | 84189 | -639 | -624.4 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82300 | 120 | 120 | 2138.9 | 83193 | 1641.4 | 84439 | +889 | +497.5 | strong |
| Call | 82400 | 180 | 180 | 1979.0 | 83081 | 1974.8 | 84379 | +829 | +4.2 | strong |
| Call | 82500 | 960 | 943 | 2280.1 | 83611 | 1600.2 | 84780 | +1230 | +679.9 | strong |
| Call | 82600 | 140 | 140 | 1727.8 | 82536 | 1423.8 | 84328 | +778 | +304.0 | strong |
| Call | 82700 | 420 | 201 | 1817.2 | 83006 | 1337.7 | 84517 | +967 | +479.5 | strong |
| Call | 82800 | 1880 | 1824 | 2110.7 | 83599 | 1325.0 | 84911 | +1361 | +785.7 | strong |
| Call | 82900 | 480 | 462 | 1468.6 | 83041 | 1306.8 | 84369 | +818 | +161.8 | strong |
| Call | 83000 | 9560 | 9537 | 1684.6 | 83602 | 1344.0 | 84685 | +1134 | +340.6 | strong |
| Call | 83100 | 840 | 819 | 1413.3 | 83004 | 1351.5 | 84513 | +963 | +61.8 | strong |
| Call | 83200 | 840 | 797 | 1226.5 | 83051 | 1194.8 | 84427 | +876 | +31.7 | strong |
| Call | 83300 | 640 | 640 | 1514.1 | 83341 | 1170.3 | 84814 | +1264 | +343.8 | strong |
| Call | 83400 | 1360 | 1357 | 1412.0 | 83424 | 1107.2 | 84812 | +1262 | +304.8 | strong |
| Call | 83500 | 22380 | 22345 | 1518.2 | 83635 | 1050.0 | 85018 | +1468 | +468.2 | strong |
| Call | 83600 | 2460 | 2460 | 1231.1 | 83559 | 992.8 | 84831 | +1281 | +238.3 | strong |
| Call | 83700 | 2660 | 2660 | 1219.7 | 83627 | 910.0 | 84920 | +1370 | +309.7 | strong |
| Call | 83800 | 2480 | 2480 | 1136.4 | 83703 | 840.0 | 84936 | +1386 | +296.4 | strong |
| Call | 83900 | 1940 | 1937 | 1258.5 | 83831 | 767.5 | 85158 | +1608 | +490.9 | strong |
| Call | 84000 | 71740 | 71740 | 1207.0 | 83705 | 785.0 | 85207 | +1657 | +422.0 | strong |
| Call | 84100 | 3220 | 3220 | 1138.1 | 83932 | 793.0 | 85238 | +1688 | +345.1 | strong |
| Call | 84200 | 3540 | 3538 | 1243.1 | 83949 | 711.0 | 85443 | +1893 | +532.1 | strong |
| Call | 84300 | 1820 | 1820 | 1067.0 | 83966 | 624.5 | 85367 | +1817 | +442.5 | strong |
| Call | 84400 | 2120 | 2120 | 1085.6 | 84031 | 550.0 | 85486 | +1935 | +535.6 | strong |
| Call | 84500 | 55920 | 55920 | 1196.2 | 83952 | 575.0 | 85696 | +2146 | +621.2 | strong |
| Call | 84600 | 7000 | 7000 | 1273.4 | 84260 | 514.5 | 85873 | +2323 | +759.0 | strong |
| Call | 84700 | 2560 | 2560 | 1027.1 | 84257 | 482.4 | 85727 | +2177 | +544.8 | strong |
| Call | 84800 | 2380 | 2380 | 932.7 | 84103 | 466.5 | 85733 | +2183 | +466.2 | strong |
| Put | 82300 | 1780 | 1780 | 617.5 | 83688 | 343.5 | 81683 | +1868 | +273.9 | strong |
| Put | 82400 | 1580 | 1580 | 676.4 | 83780 | 415.3 | 81724 | +1826 | +261.1 | strong |
| Put | 82500 | 8580 | 8570 | 457.5 | 83823 | 363.4 | 82042 | +1508 | +94.1 | strong |
| Put | 82600 | 1300 | 1300 | 613.7 | 83906 | 405.7 | 81986 | +1564 | +208.0 | strong |
| Put | 82700 | 1280 | 1280 | 630.9 | 83811 | 433.3 | 82069 | +1481 | +197.6 | strong |
| Put | 82800 | 1520 | 1520 | 616.8 | 83905 | 447.2 | 82183 | +1367 | +169.6 | strong |
| Put | 82900 | 1300 | 1300 | 590.4 | 83736 | 500.0 | 82310 | +1241 | +90.4 | strong |
| Put | 83000 | 21420 | 21313 | 665.7 | 83954 | 510.0 | 82334 | +1216 | +155.7 | strong |
| Put | 83100 | 2120 | 2120 | 672.9 | 83676 | 614.5 | 82427 | +1123 | +58.4 | strong |
| Put | 83200 | 2120 | 2120 | 645.3 | 83788 | 608.9 | 82555 | +995 | +36.4 | strong |
| Put | 83300 | 1620 | 1620 | 729.5 | 83752 | 623.1 | 82571 | +980 | +106.4 | strong |
| Put | 83400 | 1720 | 1720 | 787.4 | 83729 | 680.0 | 82613 | +938 | +107.4 | strong |
| Put | 83500 | 24780 | 24679 | 861.9 | 83896 | 715.8 | 82638 | +912 | +146.1 | strong |
| Put | 83600 | 1640 | 1640 | 831.4 | 83755 | 759.8 | 82769 | +782 | +71.6 | strong |
| Put | 83700 | 860 | 860 | 903.0 | 83623 | 881.0 | 82797 | +753 | +22.1 | strong |
| Put | 83800 | 680 | 680 | 963.0 | 83800 | 871.0 | 82837 | +713 | +92.0 | strong |
| Put | 83900 | 1040 | 1039 | 948.6 | 83761 | 906.4 | 82951 | +599 | +42.2 | strong |
| Put | 84000 | 62200 | 62200 | 1057.5 | 83941 | 962.0 | 82942 | +608 | +95.5 | strong |
| Put | 84100 | 1460 | 1460 | 1035.5 | 83887 | 1078.0 | 83065 | +486 | -42.5 | strong |
| Put | 84200 | 680 | 680 | 964.3 | 84074 | 1021.2 | 83236 | +314 | -57.0 | medium |
| Put | 84300 | 900 | 900 | 1071.2 | 84170 | 1130.0 | 83229 | +321 | -58.8 | medium |
| Put | 84400 | 880 | 880 | 1084.6 | 84249 | 1492.2 | 83315 | +235 | -407.7 | medium |
| Put | 84500 | 57980 | 57980 | 1257.2 | 83977 | 1230.0 | 83243 | +307 | +27.2 | medium |
| Put | 84600 | 5520 | 5520 | 1144.7 | 84387 | 1745.2 | 83455 | +95 | -600.5 | weak |
| Put | 84700 | 740 | 740 | 1104.9 | 84447 | 1190.0 | 83595 | -45 | -85.2 | weak |
| Put | 84800 | 1980 | 1980 | 1087.0 | 84363 | 1675.0 | 83713 | -163 | -588.0 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 29 | 75% | +0.20% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 28 | 73% | +0.19% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 17 | 47% | -0.08% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 16 | 44% | -0.13% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 16 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 12 | 58% | +0.08% | -0.64 to +0.97% | 75% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.36% | -0.94 to +0.57% | 0% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 50% of 4 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 7 | 50% | -0.16% | -0.63 to +0.24% | 67% of 3 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 7 | 86% | +0.47% | -0.05 to +1.05% | 25% of 4 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 33% of 3 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 3 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.60% | -0.15 to +1.20% | 0% of 2 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 2 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.42% | -0.10 to +1.01% | 0% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 4 | 75% | +0.20% | -0.01 to +0.54% |  | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.27% | +0.05 to +0.59% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 4 | 100% | +0.02% | +0.02 to +0.02% | 100% of 4 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR up · put writing · walls same · mid walls | 3 | 67% | -0.01% | -0.22 to +0.11% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · near call wall | 3 | 0% | -0.44% | -0.52 to -0.37% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 67% | +0.38% | -0.04 to +1.00% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.21% | +0.01 to +0.41% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 0% | -0.18% | -0.21 to -0.15% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.52% | +0.52 to +0.52% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.08% | -0.21 to +0.06% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 2 | 0% | -0.37% | -0.37 to -0.37% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 50% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.21% | -0.21 to -0.21% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.57% | +0.57 to +0.57% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 1 | 100% | +0.32% | +0.32 to +0.32% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.15% | -0.31 to +0.02% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 189 | 56% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 143 | 61% | +0.12% | up |
| intraday | weekly | call writers stronger · few weak writers | 47 | 44% | -0.08% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 24 | 86% | +0.27% | up |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 18 | 44% | +0.13% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 17 | 44% | +0.09% | no clear direction |
| intraday | weekly | writers even · weak calls | 13 | 58% | -0.25% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides | 10 | 67% | +0.10% | too few (9/10) |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak puts | 7 | 60% | +0.01% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 15 | 33% | -0.16% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 33% | -0.30% | too few (9/10) |
| day | monthly | call writers stronger · weak puts | 3 | 100% | +0.67% | too few (2/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.02% | too few (2/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak calls | 1 |  |  | too few (0/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 50% | -0.08% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 87 | 62% | +0.12% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 48% | -0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 69 | 76% | +0.30% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 18 | 100% | +0.23% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 7 | 57% | +0.12% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.38% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 4 | 67% | -0.23% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 3 | 100% | +1.00% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.16% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.33% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.67% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.02% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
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
