# Sensex option chain pattern log
Updated 2026-12-31 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 403 snapshots over 30 trading days
- 798 patterns logged; 201 different patterns so far

## Latest read (2026-12-31 14:46:00)

Sensex trend: weekly **bullish**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-31 (weekly) | 0.0 | 81947 | 1.024 | 82000 | 81800 | 82000 | ±0.14% (81833-82062) | 16.48 |
| 2027-01-28 (monthly) | 28.0 | 81954 | 0.988 | 82500 | 80000 | 82500 | ±2.81% (79651-84257) | 12.46 |

- **Weekly, last 30 min**: `PCR flat · unwinding · walls up · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · weak on both sides`. Seen 14 times before; Sensex was up after it 62% of the time, average +0.10%. Too few outcomes (13/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 1 times before; Sensex was up after it 100% of the time, average +0.18%. Too few outcomes (1/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls same · near call wall`. Seen 2 times before; Sensex was up after it 50% of the time, average -0.84%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · weak on both sides`. Seen 1 times before; Sensex was up after it 0% of the time, average -1.17%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · put writing · walls same · near call wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.24%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 223 times before; Sensex was up after it 51% of the time, average -0.03%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 8 times before; Sensex was up after it 17% of the time, average -0.30%. Too few outcomes (6/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 18 times before; Sensex was up after it 28% of the time, average -0.23%. Too few outcomes (18/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 2 times before; Sensex was up after it 0% of the time, average -0.43%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-31

Strongest call writers at 82500, strongest put writers at 81500; weakest call writers at 82000, weakest put writers at 81900. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 80800 | 6200 | 6200 | 854.1 | 81641 | 1171.7 | 81654 | -293 | -317.6 | weak |
| Call | 80900 | 12140 | 12140 | 820.0 | 81698 | 1075.2 | 81720 | -227 | -255.2 | weak |
| Call | 81000 | 104900 | 104900 | 773.7 | 81723 | 960.3 | 81774 | -174 | -186.6 | weak |
| Call | 81100 | 22340 | 22340 | 651.9 | 81706 | 860.4 | 81752 | -195 | -208.5 | weak |
| Call | 81200 | 49840 | 49840 | 502.6 | 81660 | 756.1 | 81703 | -245 | -253.5 | weak |
| Call | 81300 | 110340 | 110340 | 414.8 | 81665 | 660.9 | 81715 | -233 | -246.1 | weak |
| Call | 81400 | 489300 | 489300 | 300.8 | 81637 | 558.6 | 81701 | -247 | -257.8 | weak |
| Call | 81500 | 702300 | 702297 | 230.9 | 81633 | 460.5 | 81731 | -216 | -229.6 | weak |
| Call | 81600 | 707660 | 707660 | 177.2 | 81638 | 360.7 | 81777 | -170 | -183.5 | weak |
| Call | 81700 | 1369000 | 1369000 | 175.2 | 81729 | 261.4 | 81875 | -72 | -86.2 | weak |
| Call | 81800 | 1744360 | 1744360 | 131.3 | 81809 | 167.5 | 81931 | -16 | -36.2 | weak |
| Call | 81900 | 3636460 | 3636460 | 82.5 | 81821 | 87.1 | 81982 | +35 | -4.6 | weak |
| Call | 82000 | 11243900 | 11243899 | 61.7 | 81811 | 34.8 | 82062 | +114 | +27.0 | weak |
| Call | 82100 | 8906660 | 8906656 | 46.6 | 81856 | 11.2 | 82147 | +199 | +35.3 | medium |
| Call | 82200 | 7725420 | 7725419 | 60.8 | 81862 | 4.0 | 82261 | +313 | +56.9 | medium |
| Call | 82300 | 4873260 | 4873260 | 80.5 | 81904 | 1.9 | 82380 | +433 | +78.6 | strong |
| Call | 82400 | 3502600 | 3502600 | 68.1 | 81922 | 1.1 | 82468 | +521 | +66.9 | strong |
| Call | 82500 | 5029180 | 5029179 | 94.4 | 81933 | 1.0 | 82594 | +647 | +93.4 | strong |
| Call | 82600 | 2807000 | 2807000 | 85.2 | 81990 | 0.7 | 82685 | +738 | +84.5 | strong |
| Call | 82700 | 2012620 | 2012615 | 113.3 | 82093 | 0.6 | 82813 | +866 | +112.7 | strong |
| Call | 82800 | 2429260 | 2429255 | 129.4 | 82153 | 0.6 | 82929 | +982 | +128.8 | strong |
| Call | 82900 | 1545680 | 1545679 | 133.0 | 82300 | 0.7 | 83033 | +1086 | +132.4 | strong |
| Call | 83000 | 4212180 | 4212177 | 101.6 | 82225 | 0.6 | 83102 | +1154 | +101.1 | strong |
| Call | 83100 | 1300080 | 1300079 | 97.5 | 82246 | 0.5 | 83197 | +1250 | +97.0 | strong |
| Put | 80800 | 1546660 | 1546660 | 14.5 | 81858 | 0.4 | 80786 | +1162 | +14.1 | strong |
| Put | 80900 | 1324820 | 1324820 | 17.8 | 81777 | 0.5 | 80882 | +1065 | +17.4 | strong |
| Put | 81000 | 4283440 | 4283440 | 24.8 | 81829 | 0.5 | 80975 | +972 | +24.3 | strong |
| Put | 81100 | 1742220 | 1742220 | 28.4 | 81795 | 0.5 | 81072 | +876 | +28.0 | strong |
| Put | 81200 | 1975420 | 1975420 | 37.4 | 81785 | 0.6 | 81163 | +785 | +36.8 | strong |
| Put | 81300 | 2579540 | 2579540 | 52.9 | 81785 | 0.7 | 81247 | +700 | +52.2 | strong |
| Put | 81400 | 3537300 | 3537300 | 61.5 | 81786 | 0.7 | 81339 | +609 | +60.8 | strong |
| Put | 81500 | 7319280 | 7319270 | 65.9 | 81824 | 0.9 | 81434 | +513 | +65.0 | strong |
| Put | 81600 | 5274600 | 5274600 | 77.9 | 81846 | 1.1 | 81522 | +425 | +76.8 | strong |
| Put | 81700 | 7393420 | 7393420 | 70.9 | 81903 | 2.2 | 81629 | +318 | +68.7 | medium |
| Put | 81800 | 10191140 | 10191140 | 50.1 | 81945 | 7.7 | 81750 | +198 | +42.5 | medium |
| Put | 81900 | 8860760 | 8860760 | 46.0 | 81956 | 27.4 | 81854 | +93 | +18.6 | weak |
| Put | 82000 | 5578300 | 5578299 | 94.7 | 81970 | 76.0 | 81905 | +42 | +18.7 | weak |
| Put | 82100 | 1304440 | 1304440 | 159.2 | 81991 | 151.3 | 81941 | +7 | +7.9 | weak |
| Put | 82200 | 784180 | 784180 | 225.8 | 82083 | 244.4 | 81974 | -27 | -18.6 | weak |
| Put | 82300 | 375340 | 375340 | 243.2 | 82286 | 343.4 | 82057 | -109 | -100.2 | weak |
| Put | 82400 | 214680 | 214680 | 267.5 | 82396 | 444.1 | 82133 | -185 | -176.6 | weak |
| Put | 82500 | 558760 | 558760 | 394.9 | 82246 | 543.8 | 82105 | -158 | -148.8 | weak |
| Put | 82600 | 230940 | 230940 | 203.1 | 82782 | 642.7 | 82397 | -450 | -439.6 | weak |
| Put | 82700 | 165480 | 165480 | 208.4 | 82836 | 739.9 | 82492 | -544 | -531.5 | weak |
| Put | 82800 | 170460 | 170460 | 250.4 | 82825 | 834.8 | 82550 | -602 | -584.4 | weak |
| Put | 82900 | 228440 | 228440 | 281.6 | 82841 | 945.5 | 82618 | -671 | -663.9 | weak |
| Put | 83000 | 196580 | 196578 | 580.7 | 82559 | 1044.0 | 82419 | -472 | -463.3 | weak |
| Put | 83100 | 49260 | 49260 | 420.1 | 82808 | 1129.0 | 82680 | -733 | -708.9 | weak |

## Strong vs weak writers, monthly 2027-01-28

Strongest call writers at 82500, strongest put writers at 82000; weakest call writers at -, weakest put writers at 84000. Covers 84% of near-money call OI and 89% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81000 | 1400 | 1400 | 1934.7 | 81730 | 2050.0 | 82935 | +981 | -115.3 | strong |
| Call | 81100 | 225 | 225 | 1996.7 | 81991 | 1996.7 | 83097 | +1142 | +0.0 | strong |
| Call | 81500 | 1350 | 1350 | 1749.3 | 81903 | 1682.8 | 83249 | +1295 | +66.5 | strong |
| Call | 81800 | 1350 | 1350 | 1610.2 | 82020 | 1448.0 | 83410 | +1456 | +162.2 | strong |
| Call | 81900 | 1425 | 1425 | 1358.4 | 81748 | 1445.9 | 83258 | +1304 | -87.5 | strong |
| Call | 82000 | 19050 | 19050 | 1530.7 | 82069 | 1376.2 | 83531 | +1576 | +154.5 | strong |
| Call | 82100 | 1575 | 1575 | 1302.4 | 81784 | 1263.3 | 83402 | +1448 | +39.1 | strong |
| Call | 82200 | 2375 | 2375 | 1385.2 | 82030 | 1267.6 | 83585 | +1631 | +117.7 | strong |
| Call | 82300 | 2350 | 2302 | 1204.0 | 81788 | 1163.5 | 83504 | +1550 | +40.5 | strong |
| Call | 82400 | 2325 | 2311 | 1178.6 | 81842 | 1123.0 | 83579 | +1624 | +55.6 | strong |
| Call | 82500 | 20975 | 19104 | 1158.9 | 81886 | 1123.0 | 83659 | +1705 | +35.9 | strong |
| Call | 82600 | 1600 | 1587 | 1184.4 | 82029 | 1012.4 | 83784 | +1830 | +172.0 | strong |
| Call | 82700 | 1475 | 1215 | 1206.3 | 82145 | 1005.0 | 83906 | +1952 | +201.3 | strong |
| Call | 82800 | 1400 | 700 | 1108.2 | 82018 | 1068.1 | 83908 | +1954 | +40.1 | strong |
| Call | 82900 | 1375 | 579 | 1099.4 | 82160 | 792.0 | 83999 | +2045 | +307.4 | strong |
| Call | 83000 | 15200 | 9679 | 997.9 | 82023 | 884.6 | 83998 | +2044 | +113.3 | strong |
| Call | 83100 | 1100 | 411 | 1034.3 | 82212 | 927.3 | 84134 | +2180 | +107.0 | strong |
| Put | 80800 | 75 | 75 | 462.6 | 82193 | 560.2 | 80337 | +1617 | -97.7 | strong |
| Put | 80900 | 100 | 100 | 546.7 | 82159 | 337.4 | 80353 | +1601 | +209.2 | strong |
| Put | 81000 | 7925 | 5445 | 620.4 | 81908 | 596.0 | 80380 | +1575 | +24.3 | strong |
| Put | 81100 | 1625 | 1625 | 521.8 | 82256 | 650.5 | 80578 | +1376 | -128.6 | strong |
| Put | 81200 | 1875 | 1875 | 590.5 | 82102 | 612.0 | 80610 | +1345 | -21.5 | strong |
| Put | 81300 | 1425 | 1425 | 727.7 | 81891 | 685.0 | 80572 | +1382 | +42.7 | strong |
| Put | 81400 | 275 | 275 | 526.6 | 82459 | 466.9 | 80873 | +1081 | +59.7 | strong |
| Put | 81500 | 3375 | 3375 | 778.1 | 81869 | 749.6 | 80722 | +1232 | +28.6 | strong |
| Put | 81600 | 1150 | 1150 | 771.2 | 81919 | 933.0 | 80829 | +1125 | -161.7 | strong |
| Put | 81700 | 875 | 875 | 818.7 | 81917 | 870.0 | 80881 | +1073 | -51.3 | strong |
| Put | 81800 | 1650 | 1650 | 860.9 | 82064 | 862.4 | 80939 | +1015 | -1.5 | strong |
| Put | 81900 | 1875 | 1875 | 795.5 | 82341 | 1072.0 | 81105 | +850 | -276.5 | strong |
| Put | 82000 | 17825 | 17240 | 859.9 | 82147 | 927.0 | 81140 | +814 | -67.1 | strong |
| Put | 82100 | 825 | 825 | 871.6 | 82299 | 1038.8 | 81228 | +726 | -167.2 | strong |
| Put | 82200 | 900 | 889 | 957.0 | 82197 | 1024.6 | 81243 | +711 | -67.5 | strong |
| Put | 82300 | 925 | 925 | 1046.5 | 82018 | 1070.0 | 81254 | +701 | -23.5 | strong |
| Put | 82400 | 1950 | 1672 | 1070.6 | 82107 | 725.0 | 81329 | +625 | +345.6 | strong |
| Put | 82500 | 11775 | 10547 | 1124.0 | 81992 | 1162.0 | 81376 | +578 | -38.1 | strong |
| Put | 82600 | 850 | 835 | 1045.7 | 82061 | 1175.9 | 81554 | +400 | -130.2 | strong |
| Put | 82700 | 1025 | 997 | 1128.2 | 82191 | 1235.8 | 81572 | +382 | -107.6 | strong |
| Put | 82800 | 525 | 494 | 1176.0 | 82188 | 1196.5 | 81624 | +330 | -20.5 | medium |
| Put | 82900 | 850 | 824 | 1203.5 | 82301 | 958.4 | 81697 | +258 | +245.1 | medium |
| Put | 83000 | 13650 | 10666 | 1305.1 | 82216 | 1400.1 | 81695 | +259 | -95.0 | medium |
| Put | 83100 | 1425 | 1385 | 1226.4 | 82451 | 994.2 | 81874 | +81 | +232.2 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 45 | 70% | +0.19% | -0.56 to +0.97% | 0% of 1 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% | 0% of 1 | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 25 | 50% | +0.00% | -1.29 to +1.17% | 0% of 1 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 25 | 44% | -0.09% | -1.25 to +0.77% | 20% of 5 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 23 | 70% | -0.04% | -0.94 to +0.47% | 0% of 1 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 19 | 47% | -0.06% | -0.69 to +1.20% | 0% of 1 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · near call wall | 16 | 67% | -0.01% | -0.32 to +0.24% | 50% of 4 | too few (3/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 15 | 0% | -0.16% | -0.22 to -0.10% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put writing · walls same · mid walls | 15 | 53% | +0.06% | -0.64 to +0.97% | 50% of 6 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near call wall | 14 | 85% | +0.11% | -0.40 to +0.65% | 50% of 6 | up |
| weekly | PCR down · call writing · walls same · near put wall | 12 | 50% | -0.11% | -0.87 to +0.56% | 0% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 12 | 75% | +0.01% | -0.86 to +0.47% | 0% of 4 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 12 | 45% | -0.11% | -1.15 to +0.66% | 67% of 3 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · mid walls | 12 | 36% | -0.13% | -0.53 to +0.26% | 0% of 1 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 12 | 50% | +0.10% | -0.21 to +0.69% | 0% of 1 | no clear direction |
| weekly | PCR down · put and call writing · walls same · mid walls | 12 | 50% | -0.08% | -0.63 to +0.24% | 40% of 5 | no clear direction |
| weekly | PCR up · put writing · walls same · near call wall | 11 | 91% | +0.33% | -0.10 to +1.01% | 20% of 5 | up |
| weekly | PCR up · put and call writing · walls same · near put wall | 10 | 70% | +0.24% | -0.69 to +1.05% | 17% of 6 | no clear direction |
| weekly | PCR down · call writing · walls down · near call wall | 9 | 56% | +0.11% | -1.14 to +1.17% | 50% of 4 | too few (9/10) |
| weekly | PCR down · call writing · walls same · near call wall | 9 | 44% | -0.05% | -0.52 to +1.23% | 25% of 4 | too few (9/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 9 | 44% | -0.13% | -0.74 to +0.47% | 50% of 2 | too few (9/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 9 | 100% | +0.37% | +0.02 to +0.63% | 50% of 4 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 9 | 44% | -0.25% | -0.94 to +0.61% | 0% of 3 | too few (9/10) |
| weekly | PCR up · put writing · walls up · mid walls | 8 | 38% | +0.03% | -0.80 to +1.05% | 100% of 3 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 8 | 71% | -0.05% | -1.66 to +0.56% | 100% of 2 | too few (7/10) |
| monthly | PCR down · call writing · walls same · near put wall | 8 | 62% | -0.19% | -1.25 to +0.25% | 0% of 1 | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 8 | 88% | +0.45% | -0.15 to +1.20% | 33% of 3 | too few (8/10) |
| monthly | PCR down · call writing · walls same · near call wall | 8 | 67% | +0.09% | -0.52 to +0.72% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put writing · walls up · near put wall | 7 | 57% | +0.13% | -0.33 to +0.80% | 0% of 4 | too few (7/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 7 | 43% | -0.04% | -0.29 to +0.25% | 40% of 5 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 7 | 43% | +0.16% | -0.22 to +0.89% | 0% of 1 | too few (7/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 7 | 57% | +0.12% | -0.12 to +0.54% | 0% of 1 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% | 0% of 1 | too few (5/10) |
| weekly | PCR down · call writing · walls down · mid walls | 7 | 43% | -0.17% | -0.95 to +0.44% | 67% of 3 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 7 | 25% | -0.04% | -0.11 to +0.06% | 67% of 3 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 7 | 33% | -0.18% | -0.50 to +0.34% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.27% | -0.28 to +1.00% | 0% of 3 | too few (6/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 6 | 60% | +0.08% | -0.44 to +0.58% | 60% of 5 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 5 | 80% | +0.11% | -0.69 to +0.67% | 33% of 3 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 5 | 60% | +0.16% | -0.31 to +1.08% | 25% of 4 | too few (5/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 5 | 50% | -0.16% | -0.51 to +0.07% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 5 | 40% | +0.03% | -0.21 to +0.26% | 0% of 1 | too few (5/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 5 | 75% | +0.09% | -1.14 to +0.86% | 0% of 1 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 75% | +0.09% | -0.25 to +0.32% | 33% of 3 | too few (4/10) |
| monthly | PCR up · put writing · walls same · near call wall | 5 | 80% | +0.06% | -0.04 to +0.14% | 0% of 1 | too few (5/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 5 | 33% | -0.19% | -0.69 to +0.13% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 5 | 100% | +0.27% | +0.05 to +0.59% | 0% of 1 | too few (5/10) |
| monthly | PCR up · put writing · walls same · mid walls | 4 | 75% | +0.15% | -0.22 to +0.54% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 4 | 50% | -0.24% | -1.42 to +0.46% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 4 | 50% | -0.03% | -0.51 to +0.54% | 50% of 2 | too few (4/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 4 | 50% | -0.02% | -0.10 to +0.06% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 4 | 33% | -0.59% | -1.66 to +0.27% | 33% of 3 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 4 | 75% | +0.08% | -0.54 to +0.80% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls down · near call wall | 3 | 33% | -0.13% | -0.26 to +0.08% | 100% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 3 | 0% | -0.08% | -0.15 to -0.01% | 100% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% | 0% of 1 | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% | 0% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls down · near call wall | 3 | 33% | -0.00% | -0.06 to +0.12% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 3 | 33% | -0.29% | -0.62 to +0.28% | 33% of 3 | too few (3/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 3 | 100% | +0.23% | +0.13 to +0.41% | 0% of 2 | too few (3/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 3 | 67% | +0.17% | -0.20 to +0.55% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 50% | +0.16% | -0.69 to +1.00% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 3 | 33% | +0.17% | -0.12 to +0.62% | 50% of 2 | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 3 | 50% | -0.05% | -0.22 to +0.11% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% | 0% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 2 | 50% | -0.03% | -0.07 to +0.02% | 0% of 2 | too few (2/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.15% | -0.11 to +0.42% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 2 | 100% | +0.39% | +0.24 to +0.53% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 2 | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 2 | 50% | +0.04% | -0.14 to +0.21% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.80% | +0.51 to +1.09% | 0% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% | 0% of 1 | too few (2/10) |
| monthly | PCR up · call writing · walls down · mid walls | 2 | 0% | -0.05% | -0.05 to -0.05% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.03% | -0.03 to -0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 2 | 100% | +0.44% | +0.21 to +0.67% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 2 | 100% | +0.24% | +0.24 to +0.24% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.57% | +0.54 to +0.61% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% | 0% of 1 | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% | 0% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 0% | -0.35% | -0.35 to -0.35% | 100% of 2 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 0% | -0.49% | -0.87 to -0.10% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% | 0% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near put wall | 2 | 50% | -0.05% | -0.42 to +0.32% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · near call wall | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.34% | +0.34 to +0.34% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls up · near put wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 0% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% | 0% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls same · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · unwinding · walls down · mid walls | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · near put wall | 1 | 100% | +0.16% | +0.16 to +0.16% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 1 | 100% | +0.44% | +0.44 to +0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.42% | -1.42 to -1.42% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.11% | +0.11 to +0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.38% | +0.38 to +0.38% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 1 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 0% | -0.49% | -0.77 to -0.17% | 100% of 3 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 33% | -0.26% | -1.17 to +1.33% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 2 | 100% | +0.08% | +0.08 to +0.08% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 2 | 50% | +0.03% | -0.41 to +0.46% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 0% | -0.98% | -1.01 to -0.95% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.45% | -0.45 to -0.45% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.77% | -0.77 to -0.77% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 100% | +0.50% | +0.50 to +0.50% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.50% | +0.50 to +0.50% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.41% | +0.41 to +0.41% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 0% | -0.41% | -0.41 to -0.41% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 224 | 51% | -0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 191 | 61% | +0.10% | up |
| intraday | monthly | call writers stronger · weak puts | 92 | 69% | +0.17% | up |
| intraday | weekly | call writers stronger · weak puts | 67 | 53% | +0.09% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers | 57 | 49% | -0.08% | no clear direction |
| intraday | monthly | writers even · weak puts | 30 | 55% | +0.08% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 18 | 47% | -0.13% | no clear direction |
| intraday | weekly | writers even · weak calls | 18 | 59% | -0.22% | no clear direction |
| intraday | weekly | writers even · weak puts | 17 | 73% | -0.01% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 15 | 62% | +0.10% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers | 13 | 92% | +0.22% | up |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak on both sides | 7 | 0% | -0.16% | too few (6/10) |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 19 | 28% | -0.23% | no clear direction |
| day | weekly | writers even · few weak writers | 15 | 29% | -0.37% | no clear direction |
| day | monthly | call writers stronger · weak puts | 7 | 83% | +0.27% | too few (6/10) |
| day | weekly | call writers stronger · weak puts | 3 | 100% | +0.61% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.18% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | writers even · weak on both sides | 2 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | writers even · weak puts | 1 | 0% | -0.95% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides | 1 |  |  | too few (0/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak calls | 1 | 100% | +0.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 95 | 56% | +0.09% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 50% | -0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 72 | 72% | +0.27% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 48% | -0.04% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 54 | 70% | +0.17% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 47 | 62% | +0.12% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 26 | 91% | +0.19% | up |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.24% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m down | 16 | 40% | -0.46% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 16 | 29% | -0.18% | no clear direction |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m down | 11 | 100% | +0.26% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 9 | 22% | -0.11% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 9 | 17% | -0.30% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 9 | 78% | +0.01% | too few (9/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 9 | 38% | -0.12% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m down | 9 | 78% | -0.04% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly bullish · 125m sideways | 6 | 80% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 80% | +0.54% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly bullish · 125m down | 5 | 80% | +0.08% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly bullish · 125m down | 5 | 0% | -0.11% | too few (4/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m sideways | 3 | 0% | -0.23% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 3 | 67% | +0.14% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.18% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak calls · weekly bullish · 125m down | 2 | 50% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly bullish · 125m sideways | 2 | 100% | +0.18% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.32% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.26% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.51% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m down | 1 | 0% | -1.66% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly bullish · 125m sideways | 1 | 100% | +0.02% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bullish · 125m down | 1 | 0% | -0.05% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 100% | +0.16% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 4 | 67% | +0.04% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.49% | too few (3/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 3 | 0% | -0.43% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m down | 3 | 33% | -0.38% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 2 | 100% | +0.46% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 2 | 0% | -0.68% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m down | 1 | 0% | -0.77% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 0% | -0.95% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 100% | +0.08% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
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
