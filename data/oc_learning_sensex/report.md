# Sensex option chain pattern log
Updated 2026-12-03 10:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 131 snapshots over 11 trading days
- 258 patterns logged; 104 different patterns so far

## Latest read (2026-12-03 10:46:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 0.2 | 83319 | 0.734 | 83500 | 83000 | 84000 | ±0.5% (82905-83733) | 26.3 |
| 2026-12-31 (monthly) | 28.2 | 83319 | 1.116 | 84500 | 83000 | 84500 | ±3.17% (80680-85959) | 14.02 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls same · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.97%. Too few outcomes (2/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 24 times before; Sensex was up after it 39% of the time, average -0.16%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 2 times before; Sensex was up after it 0% of the time, average -0.27%. Too few outcomes (2/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near put wall`. Seen 19 times before; Sensex was up after it 100% of the time, average +0.35%. Too few outcomes (6/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.42%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 84000, strongest put writers at 83000; weakest call writers at 82800, weakest put writers at 83400. Covers 100% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82100 | 2400 | 1640 | 1580.5 | 83643 | 1243.2 | 83680 | +361 | +337.2 | medium |
| Call | 82200 | 3840 | 3320 | 1424.7 | 83572 | 1142.7 | 83625 | +306 | +282.1 | medium |
| Call | 82300 | 5260 | 4830 | 1302.7 | 83545 | 1040.0 | 83603 | +284 | +262.7 | medium |
| Call | 82400 | 9940 | 9851 | 1120.0 | 83433 | 945.0 | 83520 | +201 | +175.1 | medium |
| Call | 82500 | 46180 | 41931 | 1060.8 | 83490 | 855.6 | 83561 | +242 | +205.1 | medium |
| Call | 82600 | 15560 | 15371 | 913.6 | 83430 | 758.2 | 83514 | +194 | +155.3 | medium |
| Call | 82700 | 21160 | 20774 | 790.1 | 83393 | 670.5 | 83490 | +171 | +119.6 | weak |
| Call | 82800 | 58660 | 58296 | 650.8 | 83371 | 579.4 | 83451 | +132 | +71.4 | weak |
| Call | 82900 | 54000 | 53256 | 632.1 | 83402 | 488.6 | 83532 | +213 | +143.6 | medium |
| Call | 83000 | 467400 | 463301 | 530.6 | 83405 | 418.1 | 83531 | +211 | +112.5 | medium |
| Call | 83100 | 201140 | 200825 | 443.9 | 83384 | 341.0 | 83544 | +225 | +102.9 | medium |
| Call | 83200 | 481920 | 481329 | 369.2 | 83376 | 279.9 | 83569 | +250 | +89.3 | medium |
| Call | 83300 | 1166220 | 1166083 | 286.4 | 83368 | 220.8 | 83586 | +267 | +65.6 | medium |
| Call | 83400 | 2874440 | 2874269 | 235.8 | 83380 | 173.0 | 83636 | +317 | +62.8 | medium |
| Call | 83500 | 4707220 | 4701419 | 231.3 | 83414 | 136.0 | 83731 | +412 | +95.3 | strong |
| Call | 83600 | 3291580 | 3291009 | 198.3 | 83438 | 103.8 | 83798 | +479 | +94.5 | strong |
| Call | 83700 | 3320760 | 3319698 | 195.4 | 83504 | 82.2 | 83895 | +576 | +113.1 | strong |
| Call | 83800 | 3588320 | 3587070 | 180.0 | 83541 | 64.1 | 83980 | +661 | +115.9 | strong |
| Call | 83900 | 3473160 | 3471418 | 151.7 | 83573 | 50.4 | 84052 | +733 | +101.3 | strong |
| Call | 84000 | 9783540 | 9757893 | 124.8 | 83548 | 39.9 | 84125 | +806 | +84.9 | strong |
| Call | 84100 | 4012500 | 4006915 | 145.8 | 83720 | 31.8 | 84246 | +927 | +114.0 | strong |
| Call | 84200 | 4155660 | 4152807 | 120.2 | 83709 | 25.7 | 84320 | +1001 | +94.5 | strong |
| Call | 84300 | 2965620 | 2955863 | 107.6 | 83718 | 20.4 | 84408 | +1088 | +87.1 | strong |
| Call | 84400 | 2669880 | 2663735 | 113.4 | 83714 | 17.0 | 84513 | +1194 | +96.4 | strong |
| Call | 84500 | 6505560 | 6486315 | 82.0 | 83702 | 14.2 | 84582 | +1263 | +67.8 | strong |
| Put | 82100 | 934720 | 931953 | 22.0 | 83680 | 5.3 | 82078 | +1241 | +16.6 | strong |
| Put | 82200 | 1300100 | 1296204 | 22.2 | 83605 | 6.8 | 82178 | +1141 | +15.4 | strong |
| Put | 82300 | 2010740 | 2007947 | 19.1 | 83576 | 9.2 | 82281 | +1038 | +9.8 | strong |
| Put | 82400 | 1481100 | 1476203 | 30.3 | 83588 | 12.8 | 82370 | +949 | +17.5 | strong |
| Put | 82500 | 3654700 | 3624587 | 35.6 | 83674 | 17.9 | 82464 | +855 | +17.7 | strong |
| Put | 82600 | 2072940 | 2068514 | 44.9 | 83585 | 24.1 | 82555 | +764 | +20.8 | strong |
| Put | 82700 | 2139020 | 2135338 | 46.5 | 83553 | 33.3 | 82653 | +666 | +13.2 | strong |
| Put | 82800 | 2541520 | 2536859 | 62.2 | 83539 | 46.4 | 82738 | +581 | +15.8 | strong |
| Put | 82900 | 2798400 | 2796390 | 61.2 | 83569 | 62.5 | 82839 | +480 | -1.4 | strong |
| Put | 83000 | 6463420 | 6431196 | 82.9 | 83625 | 88.0 | 82917 | +402 | -5.1 | strong |
| Put | 83100 | 2520780 | 2518806 | 127.3 | 83519 | 115.4 | 82973 | +346 | +11.9 | medium |
| Put | 83200 | 2578320 | 2573962 | 135.6 | 83620 | 151.8 | 83064 | +255 | -16.1 | medium |
| Put | 83300 | 2896300 | 2894317 | 172.9 | 83549 | 193.0 | 83127 | +192 | -20.1 | medium |
| Put | 83400 | 3277180 | 3275009 | 226.2 | 83514 | 245.7 | 83174 | +145 | -19.5 | weak |
| Put | 83500 | 3196500 | 3184313 | 220.8 | 83713 | 310.0 | 83279 | +40 | -89.2 | weak |
| Put | 83600 | 1078460 | 1077863 | 236.0 | 83681 | 376.6 | 83364 | -45 | -140.6 | weak |
| Put | 83700 | 817300 | 816723 | 235.5 | 83712 | 457.8 | 83464 | -145 | -222.2 | weak |
| Put | 83800 | 624880 | 624214 | 264.5 | 83757 | 536.3 | 83535 | -216 | -271.8 | weak |
| Put | 83900 | 435660 | 434449 | 310.5 | 83772 | 625.0 | 83590 | -270 | -314.5 | weak |
| Put | 84000 | 768340 | 760319 | 293.4 | 83978 | 709.3 | 83707 | -387 | -415.9 | weak |
| Put | 84100 | 282700 | 281545 | 248.4 | 84123 | 806.4 | 83852 | -532 | -557.9 | weak |
| Put | 84200 | 167280 | 166861 | 318.1 | 84120 | 900.0 | 83882 | -563 | -581.9 | weak |
| Put | 84300 | 175720 | 171666 | 425.7 | 84275 | 990.0 | 83874 | -555 | -564.3 | weak |
| Put | 84400 | 159920 | 156582 | 457.6 | 84396 | 1090.0 | 83942 | -623 | -632.4 | weak |
| Put | 84500 | 245260 | 239174 | 545.7 | 84341 | 1185.0 | 83954 | -635 | -639.3 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 160 | 120 | 2106.2 | 82925 | 2016.4 | 84306 | +987 | +89.8 | strong |
| Call | 82300 | 100 | 100 | 2104.6 | 82925 | 2300.0 | 84405 | +1085 | -195.4 | strong |
| Call | 82400 | 120 | 120 | 1994.6 | 82762 | 2765.2 | 84395 | +1075 | -770.6 | strong |
| Call | 82500 | 780 | 760 | 2483.3 | 83605 | 2214.7 | 84983 | +1664 | +268.7 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +1059 | -10.9 | strong |
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2148.9 | 84546 | +1226 | -303.4 | strong |
| Call | 82800 | 1560 | 1487 | 2302.3 | 83528 | 2251.6 | 85102 | +1783 | +50.7 | strong |
| Call | 82900 | 240 | 206 | 1636.4 | 82540 | 1891.2 | 84536 | +1217 | -254.8 | strong |
| Call | 83000 | 6220 | 6146 | 2083.7 | 83602 | 1800.0 | 85084 | +1765 | +283.7 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +1407 | -663.0 | strong |
| Call | 83200 | 520 | 441 | 1636.2 | 82899 | 1756.9 | 84836 | +1517 | -120.7 | strong |
| Call | 83300 | 460 | 460 | 1764.3 | 83338 | 1692.5 | 85064 | +1745 | +71.8 | strong |
| Call | 83400 | 1260 | 1253 | 1702.5 | 83483 | 1570.0 | 85102 | +1783 | +132.5 | strong |
| Call | 83500 | 15280 | 15219 | 2026.4 | 83931 | 1508.0 | 85526 | +2207 | +518.4 | strong |
| Call | 83600 | 880 | 880 | 1720.3 | 83625 | 1508.6 | 85320 | +2001 | +211.7 | strong |
| Call | 83700 | 1420 | 1420 | 1563.4 | 83487 | 1394.8 | 85263 | +1944 | +168.6 | strong |
| Call | 83800 | 640 | 640 | 1472.3 | 83446 | 1383.5 | 85272 | +1953 | +88.8 | strong |
| Call | 83900 | 1060 | 1044 | 1452.3 | 83462 | 1325.5 | 85352 | +2033 | +126.9 | strong |
| Call | 84000 | 40180 | 40180 | 1561.0 | 83800 | 1250.0 | 85561 | +2242 | +311.0 | strong |
| Call | 84100 | 740 | 740 | 1515.3 | 83759 | 1284.9 | 85615 | +2296 | +230.4 | strong |
| Call | 84200 | 2060 | 2056 | 1656.7 | 84227 | 1235.7 | 85857 | +2538 | +421.0 | strong |
| Call | 84300 | 340 | 340 | 1520.2 | 83927 | 1147.5 | 85820 | +2501 | +372.7 | strong |
| Call | 84400 | 660 | 660 | 1395.3 | 83777 | 1159.5 | 85795 | +2476 | +235.9 | strong |
| Call | 84500 | 53700 | 53700 | 1354.8 | 83843 | 1010.0 | 85855 | +2536 | +344.8 | strong |
| Put | 82100 | 500 | 500 | 708.8 | 83759 | 632.8 | 81391 | +1928 | +76.1 | strong |
| Put | 82200 | 640 | 640 | 763.8 | 83598 | 517.4 | 81436 | +1883 | +246.4 | strong |
| Put | 82300 | 900 | 900 | 887.8 | 83615 | 726.8 | 81412 | +1907 | +161.1 | strong |
| Put | 82400 | 1320 | 1320 | 909.8 | 83650 | 761.1 | 81490 | +1829 | +148.7 | strong |
| Put | 82500 | 2820 | 2783 | 826.9 | 83762 | 797.2 | 81673 | +1646 | +29.7 | strong |
| Put | 82600 | 1200 | 1200 | 875.0 | 83791 | 690.8 | 81725 | +1594 | +184.2 | strong |
| Put | 82700 | 1060 | 1060 | 875.7 | 83636 | 831.4 | 81824 | +1495 | +44.3 | strong |
| Put | 82800 | 560 | 560 | 840.9 | 84030 | 664.1 | 81959 | +1360 | +176.8 | strong |
| Put | 82900 | 600 | 600 | 866.8 | 83792 | 895.2 | 82033 | +1286 | -28.5 | strong |
| Put | 83000 | 13880 | 13615 | 960.8 | 83850 | 960.5 | 82039 | +1280 | +0.2 | strong |
| Put | 83100 | 260 | 260 | 866.4 | 84222 | 797.5 | 82234 | +1086 | +68.8 | strong |
| Put | 83200 | 800 | 800 | 1057.0 | 83617 | 1023.9 | 82143 | +1176 | +33.1 | strong |
| Put | 83300 | 680 | 680 | 1118.9 | 83674 | 947.0 | 82181 | +1138 | +171.9 | strong |
| Put | 83400 | 1060 | 1060 | 1229.2 | 83445 | 1113.9 | 82171 | +1148 | +115.3 | strong |
| Put | 83500 | 18420 | 18194 | 1051.1 | 83995 | 1150.0 | 82449 | +870 | -98.9 | strong |
| Put | 83600 | 3180 | 3180 | 1210.7 | 83592 | 1208.7 | 82389 | +930 | +2.0 | strong |
| Put | 83700 | 760 | 760 | 1336.6 | 83506 | 1218.8 | 82363 | +956 | +117.8 | strong |
| Put | 83800 | 820 | 820 | 1276.9 | 83790 | 1171.7 | 82523 | +796 | +105.3 | strong |
| Put | 83900 | 720 | 713 | 1347.2 | 83595 | 1255.5 | 82553 | +766 | +91.6 | strong |
| Put | 84000 | 39080 | 39080 | 1275.3 | 83934 | 1387.0 | 82725 | +594 | -111.7 | strong |
| Put | 84100 | 1280 | 1280 | 1406.5 | 83876 | 1409.7 | 82694 | +626 | -3.1 | strong |
| Put | 84200 | 900 | 900 | 1335.2 | 84046 | 1360.0 | 82865 | +454 | -24.8 | strong |
| Put | 84300 | 900 | 900 | 1547.5 | 83865 | 1529.3 | 82753 | +567 | +18.2 | strong |
| Put | 84400 | 1140 | 1140 | 1583.7 | 83850 | 1613.3 | 82816 | +503 | -29.6 | strong |
| Put | 84500 | 49700 | 49700 | 1492.0 | 83946 | 1650.0 | 83008 | +311 | -158.0 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 20 | 100% | +0.35% | +0.20 to +0.52% |  | too few (6/10) |
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls same · mid walls | 6 | 50% | +0.14% | -0.64 to +0.97% | 100% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls same · near put wall | 6 | 100% | +0.21% | +0.03 to +0.47% | 0% of 2 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 4 | 50% | -0.13% | -0.70 to +0.23% | 50% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.15% | -1.15 to +0.66% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 4 | 0% | -0.71% | -1.30 to -0.41% | 100% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.23% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 3 | 100% | +0.97% | +0.90 to +1.05% | 0% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 50% of 2 | too few (2/10) |
| weekly | PCR down · call writing · walls same · near put wall | 2 | 100% | +0.22% | +0.20 to +0.24% | 0% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.06% | -0.41 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.06% | -0.13 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.80% | +0.80 to +0.80% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.37% | -0.37 to -0.37% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.37% | -0.37 to -0.37% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 90 | 62% | +0.06% | up |
| intraday | weekly | writers even · few weak writers | 77 | 69% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 25 | 39% | -0.16% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.28% | too few (9/10) |
| intraday | monthly | writers even · weak puts | 8 | 75% | +0.14% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 7 | 29% | +0.11% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts | 3 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 3 | 50% | +0.16% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 8 | 38% | -0.17% | too few (8/10) |
| day | weekly | writers even · few weak writers | 6 | 40% | -0.17% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +2.02% | too few (1/10) |
| day | monthly | call writers stronger · weak puts | 1 |  |  | too few (0/10) |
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
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 3 | 0% | -0.68% | too few (2/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 3 | 0% | -0.27% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 1 | 0% | -0.13% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.95% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.37% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.37% | too few (1/10) |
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
