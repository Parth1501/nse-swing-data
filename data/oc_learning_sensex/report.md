# Sensex option chain pattern log
Updated 2026-12-17 10:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 255 snapshots over 20 trading days
- 504 patterns logged; 162 different patterns so far

## Latest read (2026-12-17 10:46:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 0.2 | 83396 | 1.049 | 83300 | 83000 | 84000 | ±0.4% (83063-83728) | 21.46 |
| 2026-12-31 (monthly) | 14.2 | 83395 | 1.021 | 84300 | 81000 | 85000 | ±2.05% (81688-85102) | 12.87 |

- **Weekly, last 30 min**: `PCR up · put writing · walls same · mid walls`. Seen 10 times before; Sensex was up after it 50% of the time, average +0.07%. Too few outcomes (10/20) to trade on.
  - Writers: `writers even · weak calls`. Seen 10 times before; Sensex was up after it 50% of the time, average -0.31%. Too few outcomes (10/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.89%. Too few outcomes (1/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls same · mid walls`. Seen 2 times before; Sensex was up after it 50% of the time, average +0.08%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · weak calls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · put writing · walls same · mid walls`. Seen 3 times before; Sensex was up after it 100% of the time, average +0.29%. Too few outcomes (3/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 17 times before; Sensex was up after it 80% of the time, average +0.28%. Too few outcomes (15/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 11 times before; Sensex was up after it 100% of the time, average +0.22%. Too few outcomes (9/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 2 times before; Sensex was up after it 50% of the time, average +0.58%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.58%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 84000, strongest put writers at 83000; weakest call writers at 83400, weakest put writers at 83400. Covers 100% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 11080 | 11080 | 953.4 | 83150 | 1195.0 | 83153 | -242 | -241.5 | weak |
| Call | 82300 | 10780 | 10780 | 844.4 | 83126 | 1097.2 | 83144 | -251 | -252.8 | weak |
| Call | 82400 | 15280 | 15280 | 840.2 | 83216 | 997.9 | 83240 | -155 | -157.7 | weak |
| Call | 82500 | 80440 | 78921 | 674.9 | 83148 | 900.2 | 83175 | -221 | -225.3 | weak |
| Call | 82600 | 59440 | 59440 | 591.1 | 83162 | 804.1 | 83191 | -204 | -213.0 | weak |
| Call | 82700 | 100440 | 100423 | 467.3 | 83116 | 710.1 | 83167 | -228 | -242.8 | weak |
| Call | 82800 | 158620 | 158620 | 364.8 | 83095 | 614.1 | 83165 | -231 | -249.4 | weak |
| Call | 82900 | 209060 | 209060 | 301.7 | 83108 | 525.6 | 83202 | -194 | -223.9 | weak |
| Call | 83000 | 1012700 | 1009695 | 242.1 | 83113 | 440.1 | 83242 | -154 | -198.0 | weak |
| Call | 83100 | 1211720 | 1211665 | 171.0 | 83097 | 357.6 | 83271 | -125 | -186.6 | weak |
| Call | 83200 | 2072240 | 2072136 | 127.9 | 83093 | 282.6 | 83328 | -68 | -154.7 | weak |
| Call | 83300 | 2467020 | 2466533 | 104.4 | 83107 | 218.4 | 83404 | +9 | -114.0 | weak |
| Call | 83400 | 2665380 | 2664554 | 91.0 | 83122 | 164.8 | 83491 | +95 | -73.8 | weak |
| Call | 83500 | 4987420 | 4985211 | 81.6 | 83140 | 120.2 | 83582 | +186 | -38.6 | medium |
| Call | 83600 | 3036940 | 3036489 | 115.3 | 83238 | 86.7 | 83715 | +320 | +28.7 | medium |
| Call | 83700 | 2799080 | 2798679 | 118.1 | 83292 | 61.0 | 83818 | +423 | +57.2 | strong |
| Call | 83800 | 3193660 | 3192566 | 108.0 | 83291 | 42.0 | 83908 | +512 | +65.9 | strong |
| Call | 83900 | 2706120 | 2703634 | 110.4 | 83338 | 29.4 | 84010 | +615 | +81.1 | strong |
| Call | 84000 | 7126900 | 7084814 | 100.9 | 83339 | 21.1 | 84101 | +705 | +79.8 | strong |
| Call | 84100 | 2197540 | 2190718 | 126.5 | 83460 | 14.9 | 84227 | +831 | +111.6 | strong |
| Call | 84200 | 2651640 | 2649545 | 101.5 | 83418 | 10.8 | 84302 | +906 | +90.7 | strong |
| Call | 84300 | 2107340 | 2104618 | 113.0 | 83523 | 8.1 | 84413 | +1017 | +104.9 | strong |
| Call | 84400 | 1804000 | 1800668 | 86.7 | 83484 | 6.2 | 84487 | +1091 | +80.5 | strong |
| Call | 84500 | 3738700 | 3694012 | 146.5 | 83651 | 5.0 | 84646 | +1251 | +141.5 | strong |
| Call | 84600 | 1614260 | 1602683 | 160.3 | 83743 | 4.1 | 84760 | +1365 | +156.2 | strong |
| Put | 82200 | 1589340 | 1587083 | 11.9 | 83343 | 3.2 | 82188 | +1207 | +8.6 | strong |
| Put | 82300 | 2152540 | 2145906 | 16.3 | 83397 | 3.9 | 82284 | +1112 | +12.5 | strong |
| Put | 82400 | 2286200 | 2281773 | 19.5 | 83312 | 4.5 | 82380 | +1015 | +15.0 | strong |
| Put | 82500 | 3990680 | 3938769 | 25.9 | 83342 | 6.4 | 82474 | +921 | +19.5 | strong |
| Put | 82600 | 2623600 | 2619706 | 32.0 | 83295 | 8.9 | 82568 | +828 | +23.1 | strong |
| Put | 82700 | 3698500 | 3691985 | 43.1 | 83279 | 12.9 | 82657 | +739 | +30.2 | strong |
| Put | 82800 | 3930800 | 3925359 | 62.1 | 83270 | 19.4 | 82738 | +658 | +42.6 | strong |
| Put | 82900 | 3933360 | 3930189 | 83.2 | 83228 | 28.6 | 82817 | +579 | +54.5 | strong |
| Put | 83000 | 8768040 | 8714192 | 93.4 | 83355 | 42.9 | 82907 | +489 | +50.5 | strong |
| Put | 83100 | 4828420 | 4825583 | 134.4 | 83280 | 61.1 | 82966 | +430 | +73.3 | strong |
| Put | 83200 | 4356540 | 4354530 | 143.4 | 83362 | 87.0 | 83057 | +339 | +56.5 | medium |
| Put | 83300 | 3420840 | 3417824 | 137.4 | 83476 | 122.2 | 83163 | +233 | +15.2 | medium |
| Put | 83400 | 1865000 | 1861904 | 176.0 | 83512 | 168.0 | 83224 | +172 | +8.0 | weak |
| Put | 83500 | 1360740 | 1352278 | 216.4 | 83626 | 225.6 | 83284 | +112 | -9.1 | weak |
| Put | 83600 | 666020 | 664303 | 273.1 | 83568 | 291.0 | 83327 | +69 | -17.9 | weak |
| Put | 83700 | 311400 | 310165 | 276.1 | 83843 | 365.8 | 83424 | -28 | -89.8 | weak |
| Put | 83800 | 333560 | 331840 | 376.4 | 83681 | 448.1 | 83424 | -28 | -71.7 | weak |
| Put | 83900 | 142680 | 141403 | 366.4 | 83874 | 535.5 | 83534 | -138 | -169.1 | weak |
| Put | 84000 | 431760 | 416002 | 413.9 | 83929 | 628.9 | 83586 | -191 | -215.0 | weak |
| Put | 84100 | 84420 | 83101 | 430.6 | 83982 | 721.5 | 83669 | -274 | -290.9 | weak |
| Put | 84200 | 130800 | 129214 | 502.8 | 84025 | 818.7 | 83697 | -302 | -315.9 | weak |
| Put | 84300 | 86700 | 84179 | 464.8 | 84341 | 911.9 | 83835 | -440 | -447.1 | weak |
| Put | 84400 | 66920 | 66006 | 504.5 | 84347 | 1011.6 | 83896 | -500 | -507.2 | weak |
| Put | 84500 | 204600 | 196551 | 432.4 | 84546 | 1106.3 | 84068 | -672 | -674.0 | weak |
| Put | 84600 | 120980 | 117117 | 492.6 | 84532 | 1208.5 | 84107 | -712 | -715.9 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at -, weakest put writers at 84500. Covers 99% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 160 | 120 | 2106.2 | 82925 | 2016.4 | 84306 | +911 | +89.8 | strong |
| Call | 82300 | 120 | 120 | 2138.9 | 83193 | 1641.4 | 84439 | +1044 | +497.5 | strong |
| Call | 82400 | 180 | 180 | 1979.0 | 83081 | 1974.8 | 84379 | +984 | +4.2 | strong |
| Call | 82500 | 980 | 962 | 2326.3 | 83615 | 1853.0 | 84826 | +1431 | +473.3 | strong |
| Call | 82600 | 140 | 140 | 1727.8 | 82536 | 1423.8 | 84328 | +933 | +304.0 | strong |
| Call | 82700 | 420 | 201 | 1817.2 | 83006 | 1337.7 | 84517 | +1122 | +479.5 | strong |
| Call | 82800 | 1820 | 1762 | 2156.3 | 83615 | 1386.0 | 84956 | +1561 | +770.3 | strong |
| Call | 82900 | 580 | 558 | 1468.6 | 83041 | 1257.1 | 84369 | +974 | +211.5 | strong |
| Call | 83000 | 10460 | 10433 | 1703.6 | 83611 | 1257.1 | 84704 | +1309 | +446.5 | strong |
| Call | 83100 | 920 | 897 | 1413.3 | 83004 | 1210.0 | 84513 | +1118 | +203.3 | strong |
| Call | 83200 | 1060 | 1005 | 1226.5 | 83051 | 1134.0 | 84427 | +1032 | +92.6 | strong |
| Call | 83300 | 540 | 540 | 1621.1 | 83309 | 957.1 | 84921 | +1526 | +664.0 | strong |
| Call | 83400 | 1520 | 1516 | 1416.5 | 83422 | 950.5 | 84816 | +1421 | +466.0 | strong |
| Call | 83500 | 22900 | 22861 | 1562.5 | 83648 | 991.3 | 85063 | +1668 | +571.2 | strong |
| Call | 83600 | 2320 | 2320 | 1261.0 | 83571 | 893.5 | 84861 | +1466 | +367.5 | strong |
| Call | 83700 | 2560 | 2560 | 1241.2 | 83641 | 900.0 | 84941 | +1546 | +341.3 | strong |
| Call | 83800 | 2200 | 2200 | 1168.7 | 83737 | 755.2 | 84969 | +1574 | +413.5 | strong |
| Call | 83900 | 2180 | 2177 | 1265.7 | 83837 | 966.5 | 85166 | +1771 | +299.1 | strong |
| Call | 84000 | 72060 | 72060 | 1215.1 | 83709 | 746.5 | 85215 | +1820 | +468.6 | strong |
| Call | 84100 | 3160 | 3160 | 1146.5 | 83944 | 670.7 | 85246 | +1851 | +475.8 | strong |
| Call | 84200 | 3660 | 3658 | 1243.1 | 83949 | 627.4 | 85443 | +2048 | +615.7 | strong |
| Call | 84300 | 1920 | 1920 | 1071.9 | 83971 | 606.0 | 85372 | +1977 | +465.9 | strong |
| Call | 84400 | 2060 | 2060 | 1107.9 | 84059 | 509.9 | 85508 | +2113 | +598.0 | strong |
| Call | 84500 | 56340 | 56340 | 1202.3 | 83957 | 548.0 | 85702 | +2307 | +654.3 | strong |
| Call | 84600 | 7100 | 7100 | 1335.8 | 84326 | 466.6 | 85936 | +2541 | +869.2 | strong |
| Put | 82200 | 1340 | 1340 | 513.7 | 83840 | 448.0 | 81686 | +1709 | +65.7 | strong |
| Put | 82300 | 1320 | 1320 | 718.3 | 83754 | 357.9 | 81582 | +1813 | +360.3 | strong |
| Put | 82400 | 1580 | 1580 | 676.4 | 83780 | 415.3 | 81724 | +1671 | +261.1 | strong |
| Put | 82500 | 6960 | 6950 | 475.9 | 83910 | 443.3 | 82024 | +1371 | +32.6 | strong |
| Put | 82600 | 1260 | 1260 | 623.2 | 83930 | 503.8 | 81977 | +1418 | +119.5 | strong |
| Put | 82700 | 1380 | 1380 | 630.9 | 83811 | 604.5 | 82069 | +1326 | +26.4 | strong |
| Put | 82800 | 1520 | 1520 | 619.3 | 83921 | 520.0 | 82181 | +1214 | +99.3 | strong |
| Put | 82900 | 1080 | 1080 | 612.2 | 83782 | 589.7 | 82288 | +1107 | +22.5 | strong |
| Put | 83000 | 19360 | 19253 | 676.3 | 84014 | 600.0 | 82324 | +1071 | +76.3 | strong |
| Put | 83100 | 1780 | 1780 | 681.5 | 83777 | 664.7 | 82418 | +977 | +16.9 | strong |
| Put | 83200 | 1320 | 1320 | 660.4 | 83999 | 684.6 | 82540 | +855 | -24.2 | strong |
| Put | 83300 | 1440 | 1440 | 726.9 | 83855 | 730.9 | 82573 | +822 | -4.0 | strong |
| Put | 83400 | 1180 | 1180 | 803.5 | 83904 | 756.8 | 82596 | +799 | +46.8 | strong |
| Put | 83500 | 25640 | 25533 | 862.6 | 83909 | 812.0 | 82637 | +758 | +50.6 | strong |
| Put | 83600 | 1380 | 1380 | 841.0 | 83814 | 873.0 | 82759 | +636 | -31.9 | strong |
| Put | 83700 | 780 | 780 | 898.3 | 83669 | 930.2 | 82802 | +593 | -31.9 | strong |
| Put | 83800 | 680 | 680 | 961.4 | 83814 | 996.4 | 82839 | +556 | -34.9 | strong |
| Put | 83900 | 680 | 679 | 990.7 | 83912 | 1220.0 | 82909 | +486 | -229.3 | strong |
| Put | 84000 | 61700 | 61700 | 1058.4 | 83945 | 1065.0 | 82942 | +453 | -6.6 | strong |
| Put | 84100 | 1460 | 1460 | 1042.5 | 83948 | 1170.0 | 83058 | +338 | -127.5 | medium |
| Put | 84200 | 700 | 700 | 964.3 | 84074 | 1382.2 | 83236 | +159 | -418.0 | weak |
| Put | 84300 | 900 | 900 | 1071.2 | 84170 | 1130.0 | 83229 | +166 | -58.8 | weak |
| Put | 84400 | 880 | 880 | 1084.6 | 84249 | 1492.2 | 83315 | +80 | -407.7 | weak |
| Put | 84500 | 60140 | 60140 | 1256.3 | 83985 | 1370.5 | 83244 | +151 | -114.2 | weak |
| Put | 84600 | 5520 | 5520 | 1144.7 | 84387 | 1745.2 | 83455 | -60 | -600.5 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 29 | 75% | +0.20% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 26 | 71% | +0.18% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 17 | 47% | -0.08% | -0.69 to +1.20% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 16 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 14 | 36% | -0.16% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 11 | 50% | +0.07% | -0.64 to +0.97% | 75% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 7 | 29% | -0.48% | -0.94 to +0.38% | 0% of 2 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 50% of 4 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 33% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 50% | -0.16% | -0.63 to +0.24% | 67% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 6 | 83% | +0.46% | -0.05 to +1.05% | 25% of 4 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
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
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 4 | 100% | +0.02% | +0.02 to +0.02% | 100% of 4 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · near call wall | 3 | 0% | -0.44% | -0.52 to -0.37% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 67% | +0.38% | -0.04 to +1.00% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 0% | -0.18% | -0.21 to -0.15% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.33% | +0.33 to +0.33% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.08% | -0.21 to +0.06% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 2 | 0% | -0.37% | -0.37 to -0.37% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.21% | -0.21 to -0.21% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.39% | +0.39 to +0.39% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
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
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 0% | -0.24% | -0.31 to -0.17% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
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
| intraday | monthly | call writers stronger · weak puts | 18 | 80% | +0.28% | up |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 18 | 44% | +0.13% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 17 | 44% | +0.06% | no clear direction |
| intraday | weekly | writers even · weak calls | 11 | 50% | -0.31% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 7 | 50% | +0.05% | too few (6/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 15 | 33% | -0.16% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 33% | -0.30% | too few (9/10) |
| day | monthly | call writers stronger · weak puts | 3 | 50% | +0.58% | too few (2/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 50% | +0.92% | too few (2/10) |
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
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 12 | 100% | +0.22% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.31% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 4 | 25% | +0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 3 | 100% | +1.00% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.33% | too few (2/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 2 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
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
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 50% | +0.58% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.17% | too few (1/10) |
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
