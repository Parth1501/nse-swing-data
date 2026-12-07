# Sensex option chain pattern log
Updated 2026-12-07 09:55 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 143 snapshots over 12 trading days
- 281 patterns logged; 107 different patterns so far

## Latest read (2026-12-07 09:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 3.2 | 84067 | 1.224 | 84000 | 83500 | 87000 | ±1.36% (82922-85212) | 18.06 |
| 2026-12-31 (monthly) | 24.2 | 84069 | 1.04 | 84500 | 84000 | 84500 | ±3.02% (81529-86609) | 14.57 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls same · near put wall`. Seen 3 times before; Sensex was up after it 100% of the time, average +0.67%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 77 times before; Sensex was up after it 69% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 87000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 28 times before; Sensex was up after it 92% of the time, average +0.43%. Too few outcomes (12/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 40% of the time, average -0.16%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 50% of the time, average +0.41%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near put wall`. Seen 24 times before; Sensex was up after it 91% of the time, average +0.24%. Too few outcomes (11/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 92 times before; Sensex was up after it 62% of the time, average +0.06%. History points to a bull call debit spread, ATM to about the call wall 84500.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 25 times before; Sensex was up after it 61% of the time, average +0.15%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR down · quiet OI · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 38% of the time, average -0.17%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.50%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85000. Covers 30% of near-money call OI and 29% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83400 | 86920 | 420 | 1040.0 | 84067 | 1040.0 | 84440 | +373 | +0.0 | medium |
| Call | 83800 | 212340 | 2800 | 777.0 | 84067 | 777.0 | 84577 | +510 | +0.0 | strong |
| Call | 83900 | 205560 | 57600 | 714.2 | 84067 | 714.2 | 84614 | +547 | +0.0 | strong |
| Call | 84000 | 670220 | 228300 | 658.6 | 84067 | 658.6 | 84659 | +592 | +0.0 | strong |
| Call | 84100 | 344040 | 151020 | 603.1 | 84067 | 603.1 | 84703 | +636 | +0.0 | strong |
| Call | 84200 | 222740 | 102440 | 551.7 | 84067 | 551.7 | 84752 | +685 | +0.0 | strong |
| Call | 84300 | 184960 | 67440 | 502.0 | 84067 | 502.0 | 84802 | +735 | +0.0 | strong |
| Call | 84400 | 128600 | 60780 | 455.0 | 84067 | 455.0 | 84855 | +788 | +0.0 | strong |
| Call | 84500 | 454020 | 178580 | 413.1 | 84067 | 413.1 | 84913 | +846 | +0.0 | strong |
| Call | 84600 | 165180 | 90340 | 372.1 | 84067 | 372.1 | 84972 | +905 | +0.0 | strong |
| Call | 84700 | 161960 | 82280 | 334.2 | 84067 | 334.2 | 85034 | +967 | +0.0 | strong |
| Call | 84800 | 161260 | 36240 | 299.0 | 84067 | 299.0 | 85099 | +1032 | +0.0 | strong |
| Call | 84900 | 115280 | 7340 | 266.6 | 84067 | 266.6 | 85167 | +1100 | +0.0 | strong |
| Call | 85000 | 455380 | 166420 | 238.1 | 84067 | 238.1 | 85238 | +1171 | +0.0 | strong |
| Call | 85100 | 97980 | 39280 | 210.6 | 84067 | 210.6 | 85311 | +1244 | +0.0 | strong |
| Call | 85200 | 120420 | 41840 | 186.8 | 84067 | 186.8 | 85387 | +1320 | +0.0 | strong |
| Call | 85300 | 111540 | 31820 | 164.4 | 84067 | 164.4 | 85464 | +1398 | +0.0 | strong |
| Put | 82900 | 158820 | 61200 | 166.9 | 84067 | 166.9 | 82733 | +1334 | +0.0 | strong |
| Put | 83000 | 585900 | 128260 | 186.2 | 84067 | 186.2 | 82814 | +1253 | +0.0 | strong |
| Put | 83100 | 144060 | 26000 | 207.8 | 84067 | 207.8 | 82892 | +1174 | +0.0 | strong |
| Put | 83200 | 642260 | 27380 | 230.0 | 84067 | 230.0 | 82970 | +1097 | +0.0 | strong |
| Put | 83300 | 212860 | 43660 | 254.2 | 84067 | 254.2 | 83046 | +1021 | +0.0 | strong |
| Put | 83400 | 281200 | 74540 | 283.7 | 84067 | 283.7 | 83116 | +950 | +0.0 | strong |
| Put | 83500 | 909620 | 280080 | 310.8 | 84067 | 310.8 | 83189 | +878 | +0.0 | strong |
| Put | 83600 | 323360 | 75040 | 343.9 | 84067 | 343.9 | 83256 | +811 | +0.0 | strong |
| Put | 83700 | 291880 | 69620 | 376.5 | 84067 | 376.5 | 83324 | +743 | +0.0 | strong |
| Put | 83800 | 331340 | 112340 | 414.5 | 84067 | 414.5 | 83386 | +681 | +0.0 | strong |
| Put | 83900 | 377820 | 178580 | 455.6 | 84067 | 455.6 | 83444 | +622 | +0.0 | strong |
| Put | 84000 | 764720 | 387940 | 496.1 | 84067 | 496.1 | 83504 | +563 | +0.0 | strong |
| Put | 84100 | 296200 | 168180 | 541.7 | 84067 | 541.7 | 83558 | +508 | +0.0 | strong |
| Put | 84200 | 174620 | 79660 | 591.1 | 84067 | 591.1 | 83609 | +458 | +0.0 | strong |
| Put | 84300 | 69220 | 29140 | 646.0 | 84067 | 646.0 | 83654 | +413 | +0.0 | strong |
| Put | 84400 | 51040 | 18960 | 700.2 | 84067 | 700.2 | 83700 | +367 | +0.0 | medium |
| Put | 84500 | 135100 | 61520 | 750.7 | 84067 | 750.7 | 83749 | +317 | +0.0 | medium |
| Put | 84600 | 24320 | 8060 | 817.4 | 84067 | 817.4 | 83783 | +284 | +0.0 | medium |
| Put | 84700 | 17660 | 4940 | 869.8 | 84067 | 869.8 | 83830 | +236 | +0.0 | medium |
| Put | 84800 | 15600 | 3400 | 939.8 | 84067 | 939.8 | 83860 | +206 | +0.0 | medium |
| Put | 84900 | 7720 | 240 | 1007.0 | 84067 | 1007.0 | 83893 | +174 | +0.0 | weak |
| Put | 85000 | 52920 | 15180 | 1084.0 | 84067 | 1084.0 | 83916 | +151 | +0.0 | weak |
| Put | 85100 | 3400 | 540 | 1119.3 | 84067 | 1119.3 | 83981 | +86 | +0.0 | weak |
| Put | 85200 | 4360 | 840 | 1205.2 | 84067 | 1205.2 | 83995 | +72 | +0.0 | weak |
| Put | 85300 | 17440 | 660 | 1284.5 | 84067 | 1284.5 | 84016 | +51 | +0.0 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 86200. Covers 99% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82900 | 360 | 331 | 1777.1 | 82912 | 1735.8 | 84677 | +608 | +41.3 | strong |
| Call | 83000 | 4820 | 4773 | 2026.3 | 83528 | 2189.8 | 85026 | +957 | -163.5 | strong |
| Call | 83100 | 640 | 611 | 1650.1 | 82825 | 1550.0 | 84750 | +681 | +100.1 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +765 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +982 | -182.9 | strong |
| Call | 83400 | 1140 | 1134 | 1690.4 | 83460 | 1875.0 | 85090 | +1021 | -184.6 | strong |
| Call | 83500 | 15380 | 15328 | 1946.3 | 83829 | 1822.0 | 85446 | +1377 | +124.4 | strong |
| Call | 83600 | 920 | 920 | 1704.9 | 83603 | 1749.9 | 85305 | +1236 | -45.0 | strong |
| Call | 83700 | 1080 | 1080 | 1557.4 | 83494 | 1696.8 | 85257 | +1188 | -139.4 | strong |
| Call | 83800 | 740 | 740 | 1468.4 | 83450 | 1670.0 | 85268 | +1199 | -201.6 | strong |
| Call | 83900 | 1980 | 1967 | 1503.8 | 83729 | 1568.0 | 85404 | +1335 | -64.2 | strong |
| Call | 84000 | 47260 | 47260 | 1518.9 | 83766 | 1545.3 | 85519 | +1450 | -26.4 | strong |
| Call | 84100 | 1120 | 1120 | 1482.0 | 83835 | 1486.5 | 85582 | +1513 | -4.6 | strong |
| Call | 84200 | 2260 | 2256 | 1597.4 | 84157 | 1387.0 | 85797 | +1728 | +210.4 | strong |
| Call | 84300 | 500 | 500 | 1448.3 | 83964 | 1282.3 | 85748 | +1679 | +166.0 | strong |
| Call | 84400 | 820 | 820 | 1363.8 | 83816 | 1246.8 | 85764 | +1695 | +117.0 | strong |
| Call | 84500 | 57040 | 57040 | 1340.9 | 83859 | 1263.2 | 85841 | +1772 | +77.7 | strong |
| Call | 84600 | 5340 | 5340 | 1558.6 | 84471 | 1203.5 | 86159 | +2090 | +355.2 | strong |
| Call | 84700 | 440 | 440 | 1239.8 | 83859 | 1096.3 | 85940 | +1871 | +143.5 | strong |
| Call | 84800 | 440 | 440 | 1286.6 | 84028 | 1038.4 | 86087 | +2018 | +248.2 | strong |
| Call | 84900 | 660 | 660 | 1168.4 | 83958 | 1050.2 | 86068 | +1999 | +118.2 | strong |
| Call | 85000 | 35620 | 35620 | 1145.6 | 83921 | 1015.5 | 86146 | +2077 | +130.1 | strong |
| Call | 85100 | 620 | 620 | 961.8 | 83722 | 959.7 | 86062 | +1993 | +2.0 | strong |
| Call | 85200 | 600 | 600 | 1013.7 | 83792 | 904.5 | 86214 | +2145 | +109.2 | strong |
| Call | 85300 | 760 | 760 | 867.7 | 83756 | 849.8 | 86168 | +2099 | +17.9 | strong |
| Put | 82900 | 580 | 580 | 865.9 | 83759 | 748.0 | 82034 | +2035 | +117.9 | strong |
| Put | 83000 | 13820 | 13603 | 956.0 | 83748 | 673.8 | 82044 | +2025 | +282.3 | strong |
| Put | 83100 | 760 | 760 | 980.3 | 83476 | 961.0 | 82120 | +1949 | +19.3 | strong |
| Put | 83200 | 860 | 860 | 1042.9 | 83611 | 820.1 | 82157 | +1912 | +222.8 | strong |
| Put | 83300 | 640 | 640 | 1106.4 | 83603 | 814.9 | 82194 | +1875 | +291.5 | strong |
| Put | 83400 | 1060 | 1060 | 1177.8 | 83497 | 862.2 | 82222 | +1847 | +315.6 | strong |
| Put | 83500 | 18700 | 18510 | 1047.4 | 83918 | 828.5 | 82453 | +1616 | +219.0 | strong |
| Put | 83600 | 1360 | 1360 | 1130.7 | 83703 | 923.4 | 82469 | +1600 | +207.3 | strong |
| Put | 83700 | 800 | 800 | 1295.1 | 83540 | 1030.0 | 82405 | +1664 | +265.1 | strong |
| Put | 83800 | 880 | 880 | 1203.8 | 83844 | 935.9 | 82596 | +1473 | +267.9 | strong |
| Put | 83900 | 1040 | 1035 | 1208.4 | 83777 | 973.5 | 82692 | +1377 | +234.9 | strong |
| Put | 84000 | 49140 | 49140 | 1257.6 | 83869 | 1016.1 | 82742 | +1327 | +241.4 | strong |
| Put | 84100 | 1440 | 1440 | 1333.4 | 83901 | 1053.7 | 82767 | +1302 | +279.7 | strong |
| Put | 84200 | 1040 | 1040 | 1326.4 | 83996 | 1098.1 | 82874 | +1195 | +228.3 | strong |
| Put | 84300 | 920 | 920 | 1529.4 | 83877 | 1270.8 | 82771 | +1298 | +258.6 | strong |
| Put | 84400 | 1240 | 1240 | 1548.9 | 83861 | 1183.5 | 82851 | +1218 | +365.4 | strong |
| Put | 84500 | 49880 | 49880 | 1488.1 | 83943 | 1226.3 | 83012 | +1057 | +261.8 | strong |
| Put | 84600 | 5820 | 5820 | 1291.9 | 84376 | 1378.0 | 83308 | +761 | -86.0 | strong |
| Put | 84700 | 720 | 720 | 1570.4 | 84059 | 1643.7 | 83130 | +939 | -73.2 | strong |
| Put | 84800 | 960 | 960 | 1613.2 | 84064 | 1471.9 | 83187 | +882 | +141.3 | strong |
| Put | 84900 | 700 | 700 | 2031.2 | 83501 | 1612.2 | 82869 | +1200 | +419.0 | strong |
| Put | 85000 | 27960 | 27960 | 1701.3 | 84007 | 1470.0 | 83299 | +770 | +231.3 | strong |
| Put | 85100 | 820 | 820 | 1706.3 | 84148 | 1541.7 | 83394 | +675 | +164.6 | strong |
| Put | 85200 | 880 | 880 | 1866.1 | 83994 | 1873.8 | 83334 | +735 | -7.8 | strong |
| Put | 85300 | 1320 | 1320 | 1961.8 | 83915 | 1781.5 | 83338 | +731 | +180.3 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 91% | +0.24% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 14 | 69% | -0.07% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| weekly | PCR up · put writing · walls same · near put wall | 7 | 100% | +0.20% | +0.03 to +0.47% | 0% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR down · call writing · walls same · mid walls | 5 | 40% | -0.14% | -0.70 to +0.23% | 50% of 2 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.67% | +0.06 to +1.05% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 4 | 0% | -0.69% | -1.30 to -0.36% | 100% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 50% of 2 | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.80% | +0.80 to +0.80% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.43% | +0.84 to +2.02% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -1.17 to +0.84% |  | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 93 | 62% | +0.06% | up |
| intraday | weekly | writers even · few weak writers | 78 | 69% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 42% | -0.14% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 5 | 67% | +0.11% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 9 | 38% | -0.17% | too few (8/10) |
| day | weekly | writers even · few weak writers | 7 | 40% | -0.16% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +0.96% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +0.84% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 63 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 29 | 92% | +0.43% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 26 | 61% | +0.15% | no clear direction |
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
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 50% | +0.41% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.50% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.84% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m down | 1 | 100% | +0.84% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +1.08% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
