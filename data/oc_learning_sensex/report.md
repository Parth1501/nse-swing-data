# Sensex option chain pattern log
Updated 2027-01-01 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 411 snapshots over 31 trading days
- 813 patterns logged; 202 different patterns so far

## Latest read (2027-01-01 11:45:00)

Sensex trend: weekly **bullish**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2027-01-07 (weekly) | 6.2 | 82193 | 1.173 | 82200 | 82000 | 82500 | ±1.29% (81130-83257) | 12.43 |
| 2027-01-28 (monthly) | 27.2 | 82193 | 0.931 | 82300 | 82000 | 82500 | ±2.78% (79908-84479) | 12.54 |

- **Weekly, last 30 min**: `PCR up · put writing · walls same · mid walls`. Seen 15 times before; Sensex was up after it 53% of the time, average +0.06%. Too few outcomes (15/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 195 times before; Sensex was up after it 61% of the time, average +0.11%. History points to a bull call debit spread, ATM to about the call wall 82500.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 10 times before; Sensex was up after it 22% of the time, average -0.18%. Too few outcomes (9/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 15 times before; Sensex was up after it 29% of the time, average -0.37%. Too few outcomes (14/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.41%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · mid walls`. Seen 46 times before; Sensex was up after it 68% of the time, average +0.20%. History points to a bull call debit spread, ATM to about the call wall 82500.
  - Writers: `writers even · few weak writers`. Seen 231 times before; Sensex was up after it 52% of the time, average -0.02%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 15 times before; Sensex was up after it 46% of the time, average -0.03%. Too few outcomes (13/20) to trade on.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 19 times before; Sensex was up after it 26% of the time, average -0.22%. Too few outcomes (19/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 2 times before; Sensex was up after it 0% of the time, average -0.24%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2027-01-07

Strongest call writers at 82300, strongest put writers at 82000; weakest call writers at 81500, weakest put writers at 83000. Covers 63% of near-money call OI and 67% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81000 | 22675 | 5572 | 1195.3 | 81903 | 1425.0 | 82195 | +2 | -229.7 | weak |
| Call | 81100 | 3350 | 2108 | 1117.5 | 81910 | 1355.5 | 82218 | +24 | -237.9 | weak |
| Call | 81200 | 4700 | 1967 | 1134.2 | 82030 | 1273.2 | 82334 | +141 | -138.9 | weak |
| Call | 81300 | 4775 | 1847 | 1002.6 | 81956 | 1165.1 | 82303 | +109 | -162.5 | weak |
| Call | 81400 | 13700 | 5679 | 997.9 | 82054 | 1090.3 | 82398 | +205 | -92.5 | medium |
| Call | 81500 | 81275 | 27542 | 863.5 | 81949 | 1020.0 | 82364 | +170 | -156.5 | weak |
| Call | 81600 | 36300 | 9325 | 822.8 | 81989 | 948.6 | 82423 | +230 | -125.8 | medium |
| Call | 81700 | 64600 | 25392 | 710.4 | 81908 | 874.2 | 82410 | +217 | -163.8 | medium |
| Call | 81800 | 96600 | 56925 | 645.4 | 81897 | 809.6 | 82445 | +252 | -164.3 | medium |
| Call | 81900 | 157300 | 122051 | 586.7 | 81896 | 746.5 | 82487 | +293 | -159.8 | medium |
| Call | 82000 | 492400 | 280533 | 534.5 | 81896 | 684.7 | 82534 | +341 | -150.2 | medium |
| Call | 82100 | 246400 | 164316 | 515.9 | 81957 | 626.4 | 82616 | +423 | -110.5 | strong |
| Call | 82200 | 304425 | 183675 | 524.3 | 82071 | 571.1 | 82724 | +531 | -46.8 | strong |
| Call | 82300 | 356350 | 306131 | 513.3 | 82157 | 518.7 | 82813 | +620 | -5.4 | strong |
| Call | 82400 | 251025 | 205425 | 415.4 | 82041 | 469.5 | 82815 | +622 | -54.0 | strong |
| Call | 82500 | 489725 | 303477 | 327.1 | 81925 | 425.1 | 82827 | +634 | -98.0 | strong |
| Call | 82600 | 202875 | 165400 | 347.3 | 82075 | 380.1 | 82947 | +754 | -32.7 | strong |
| Call | 82700 | 186950 | 119772 | 320.7 | 82104 | 340.9 | 83021 | +827 | -20.1 | strong |
| Call | 82800 | 197375 | 148832 | 289.9 | 82115 | 304.4 | 83090 | +897 | -14.4 | strong |
| Call | 82900 | 165200 | 129106 | 247.1 | 82077 | 269.8 | 83147 | +954 | -22.7 | strong |
| Call | 83000 | 465700 | 225658 | 188.9 | 81962 | 239.5 | 83189 | +996 | -50.6 | strong |
| Call | 83100 | 107650 | 87100 | 193.5 | 82080 | 210.0 | 83294 | +1100 | -16.5 | strong |
| Call | 83200 | 159200 | 91571 | 160.5 | 82028 | 184.6 | 83361 | +1167 | -24.1 | strong |
| Call | 83300 | 103400 | 76566 | 149.9 | 82080 | 162.4 | 83450 | +1257 | -12.5 | strong |
| Call | 83400 | 107625 | 85518 | 131.4 | 82079 | 141.2 | 83531 | +1338 | -9.8 | strong |
| Put | 81000 | 484350 | 313060 | 170.4 | 82021 | 134.7 | 80830 | +1364 | +35.7 | strong |
| Put | 81100 | 113125 | 81750 | 186.7 | 82045 | 151.6 | 80913 | +1280 | +35.1 | strong |
| Put | 81200 | 161975 | 130625 | 210.8 | 82036 | 170.3 | 80989 | +1204 | +40.5 | strong |
| Put | 81300 | 154300 | 124675 | 233.0 | 82046 | 191.7 | 81067 | +1126 | +41.3 | strong |
| Put | 81400 | 178275 | 127275 | 266.5 | 82017 | 214.2 | 81133 | +1060 | +52.3 | strong |
| Put | 81500 | 490950 | 295745 | 321.6 | 81927 | 240.4 | 81178 | +1015 | +81.2 | strong |
| Put | 81600 | 231475 | 171150 | 326.5 | 82030 | 268.0 | 81274 | +920 | +58.5 | strong |
| Put | 81700 | 308700 | 186625 | 354.5 | 82049 | 298.9 | 81345 | +848 | +55.7 | strong |
| Put | 81800 | 426175 | 339350 | 401.1 | 82020 | 331.6 | 81399 | +794 | +69.4 | strong |
| Put | 81900 | 480900 | 418833 | 478.2 | 81930 | 367.1 | 81422 | +771 | +111.1 | strong |
| Put | 82000 | 1001225 | 659450 | 482.0 | 82033 | 407.0 | 81518 | +675 | +75.0 | strong |
| Put | 82100 | 370825 | 292200 | 498.0 | 82104 | 447.5 | 81602 | +591 | +50.5 | strong |
| Put | 82200 | 420525 | 339700 | 509.2 | 82180 | 492.6 | 81691 | +502 | +16.6 | strong |
| Put | 82300 | 296125 | 236300 | 551.4 | 82190 | 540.9 | 81749 | +445 | +10.6 | strong |
| Put | 82400 | 138025 | 110075 | 605.2 | 82187 | 591.0 | 81795 | +398 | +14.3 | strong |
| Put | 82500 | 230850 | 112475 | 687.5 | 82142 | 646.5 | 81812 | +381 | +41.0 | strong |
| Put | 82600 | 76425 | 55150 | 707.3 | 82204 | 702.5 | 81893 | +301 | +4.8 | medium |
| Put | 82700 | 56550 | 43678 | 755.0 | 82231 | 762.4 | 81945 | +248 | -7.4 | medium |
| Put | 82800 | 47575 | 24275 | 802.2 | 82241 | 826.3 | 81998 | +195 | -24.1 | medium |
| Put | 82900 | 13825 | 4750 | 875.5 | 82232 | 894.9 | 82025 | +169 | -19.4 | weak |
| Put | 83000 | 125400 | 23799 | 953.7 | 82221 | 961.5 | 82046 | +147 | -7.8 | weak |
| Put | 83100 | 8100 | 3200 | 1030.5 | 82209 | 1035.8 | 82070 | +124 | -5.3 | weak |
| Put | 83200 | 11525 | 6175 | 1088.1 | 82230 | 1110.2 | 82112 | +81 | -22.2 | weak |
| Put | 83300 | 5025 | 1350 | 1151.5 | 82242 | 1185.9 | 82149 | +45 | -34.5 | weak |
| Put | 83400 | 2175 | 325 | 1213.7 | 82276 | 1235.0 | 82186 | +7 | -21.4 | weak |

## Strong vs weak writers, monthly 2027-01-28

Strongest call writers at 82500, strongest put writers at 82000; weakest call writers at -, weakest put writers at 84000. Covers 88% of near-money call OI and 91% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81000 | 1700 | 1700 | 1952.5 | 81768 | 2169.0 | 82952 | +759 | -216.5 | strong |
| Call | 81100 | 225 | 225 | 1996.7 | 81991 | 1996.7 | 83097 | +903 | +0.0 | strong |
| Call | 81200 | 375 | 375 | 1853.7 | 81900 | 1853.7 | 83054 | +860 | +0.0 | strong |
| Call | 81300 | 600 | 600 | 1791.4 | 81944 | 1945.0 | 83091 | +898 | -153.6 | strong |
| Call | 81400 | 600 | 600 | 1755.2 | 81900 | 1755.2 | 83155 | +962 | +0.0 | strong |
| Call | 81500 | 2600 | 2600 | 1704.2 | 81914 | 1794.5 | 83204 | +1011 | -90.3 | strong |
| Call | 81600 | 475 | 475 | 1601.7 | 81900 | 1601.7 | 83202 | +1008 | +0.0 | strong |
| Call | 81700 | 2300 | 2300 | 1536.0 | 81906 | 1626.5 | 83236 | +1043 | -90.4 | strong |
| Call | 81800 | 3525 | 3525 | 1519.6 | 81943 | 1650.0 | 83320 | +1126 | -130.4 | strong |
| Call | 81900 | 2900 | 2900 | 1390.9 | 81839 | 1538.5 | 83291 | +1098 | -147.7 | strong |
| Call | 82000 | 20675 | 20675 | 1510.4 | 82062 | 1489.3 | 83510 | +1317 | +21.0 | strong |
| Call | 82100 | 2825 | 2825 | 1318.1 | 81842 | 1425.4 | 83418 | +1225 | -107.3 | strong |
| Call | 82200 | 5775 | 5775 | 1312.5 | 81956 | 1397.5 | 83512 | +1319 | -85.0 | strong |
| Call | 82300 | 3150 | 3103 | 1228.8 | 81898 | 1331.1 | 83529 | +1336 | -102.3 | strong |
| Call | 82400 | 2900 | 2886 | 1183.0 | 81916 | 1259.2 | 83583 | +1390 | -76.2 | strong |
| Call | 82500 | 24475 | 22626 | 1153.7 | 81906 | 1185.0 | 83654 | +1460 | -31.3 | strong |
| Call | 82600 | 2625 | 2612 | 1151.1 | 82048 | 1140.0 | 83751 | +1558 | +11.1 | strong |
| Call | 82700 | 2175 | 1920 | 1155.4 | 82152 | 1129.7 | 83855 | +1662 | +25.8 | strong |
| Call | 82800 | 2025 | 1325 | 1089.6 | 82127 | 1072.7 | 83890 | +1696 | +16.9 | strong |
| Call | 82900 | 2000 | 1204 | 1049.1 | 82202 | 1027.5 | 83949 | +1756 | +21.6 | strong |
| Call | 83000 | 19675 | 14209 | 967.6 | 82033 | 945.0 | 83968 | +1774 | +22.6 | strong |
| Call | 83100 | 1575 | 886 | 960.1 | 82202 | 895.9 | 84060 | +1867 | +64.3 | strong |
| Call | 83200 | 1625 | 927 | 960.5 | 82128 | 758.1 | 84160 | +1967 | +202.3 | strong |
| Call | 83300 | 1475 | 450 | 942.6 | 82193 | 883.2 | 84243 | +2049 | +59.4 | strong |
| Call | 83400 | 1450 | 825 | 812.1 | 82151 | 767.5 | 84212 | +2019 | +44.6 | strong |
| Put | 81000 | 9775 | 7340 | 601.2 | 81959 | 504.5 | 80399 | +1794 | +96.7 | strong |
| Put | 81100 | 2150 | 2150 | 546.8 | 82169 | 624.2 | 80553 | +1640 | -77.4 | strong |
| Put | 81200 | 2775 | 2775 | 605.9 | 82038 | 571.0 | 80594 | +1599 | +34.9 | strong |
| Put | 81300 | 1650 | 1650 | 720.5 | 81892 | 674.7 | 80580 | +1614 | +45.8 | strong |
| Put | 81400 | 1025 | 1025 | 659.4 | 82086 | 613.2 | 80741 | +1453 | +46.1 | strong |
| Put | 81500 | 5125 | 5125 | 752.5 | 81980 | 656.4 | 80748 | +1446 | +96.1 | strong |
| Put | 81600 | 1675 | 1675 | 774.8 | 81930 | 697.4 | 80825 | +1368 | +77.4 | strong |
| Put | 81700 | 1925 | 1925 | 812.8 | 81947 | 748.6 | 80887 | +1306 | +64.2 | strong |
| Put | 81800 | 2325 | 2325 | 844.7 | 82035 | 745.0 | 80955 | +1238 | +99.6 | strong |
| Put | 81900 | 2450 | 2450 | 803.1 | 82297 | 795.0 | 81097 | +1096 | +8.1 | strong |
| Put | 82000 | 30150 | 29577 | 874.7 | 82104 | 831.8 | 81125 | +1068 | +42.9 | strong |
| Put | 82100 | 1100 | 1100 | 869.5 | 82285 | 850.0 | 81231 | +963 | +19.5 | strong |
| Put | 82200 | 1050 | 1039 | 961.0 | 82177 | 888.0 | 81239 | +954 | +73.0 | strong |
| Put | 82300 | 1000 | 1000 | 1039.6 | 82036 | 936.0 | 81260 | +933 | +103.6 | strong |
| Put | 82400 | 3600 | 3370 | 1102.7 | 81985 | 995.5 | 81297 | +896 | +107.2 | strong |
| Put | 82500 | 13975 | 12778 | 1106.9 | 82034 | 1026.0 | 81393 | +800 | +80.9 | strong |
| Put | 82600 | 1000 | 985 | 1061.1 | 82079 | 1129.9 | 81539 | +654 | -68.8 | strong |
| Put | 82700 | 1125 | 1097 | 1133.5 | 82184 | 1113.2 | 81567 | +627 | +20.3 | strong |
| Put | 82800 | 1050 | 1019 | 1231.2 | 82067 | 1160.6 | 81569 | +624 | +70.6 | strong |
| Put | 82900 | 925 | 900 | 1211.0 | 82295 | 1220.3 | 81689 | +504 | -9.3 | strong |
| Put | 83000 | 13650 | 10901 | 1307.2 | 82217 | 1270.7 | 81693 | +500 | +36.6 | strong |
| Put | 83100 | 1425 | 1385 | 1226.4 | 82451 | 994.2 | 81874 | +320 | +232.2 | medium |
| Put | 83200 | 450 | 431 | 1200.8 | 82530 | 1024.0 | 81999 | +194 | +176.8 | medium |
| Put | 83300 | 400 | 337 | 1511.5 | 82091 | 1475.3 | 81789 | +405 | +36.2 | strong |
| Put | 83400 | 575 | 537 | 1507.4 | 82200 | 1509.0 | 81893 | +301 | -1.6 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 47 | 68% | +0.20% | -0.56 to +0.97% | 0% of 1 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% | 0% of 1 | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 25 | 50% | +0.00% | -1.29 to +1.17% | 0% of 1 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 25 | 44% | -0.04% | -1.25 to +0.82% | 20% of 5 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 23 | 70% | -0.04% | -0.94 to +0.47% | 0% of 1 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 19 | 47% | -0.04% | -0.69 to +1.20% | 0% of 1 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · near call wall | 16 | 67% | -0.01% | -0.32 to +0.24% | 50% of 4 | too few (3/10) |
| weekly | PCR up · put writing · walls same · mid walls | 16 | 53% | +0.06% | -0.64 to +0.97% | 50% of 6 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 15 | 0% | -0.16% | -0.22 to -0.10% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 15 | 86% | +0.13% | -0.40 to +0.65% | 50% of 6 | up |
| monthly | PCR flat · put and call writing · walls same · mid walls | 13 | 36% | -0.13% | -0.53 to +0.26% | 0% of 1 | no clear direction |
| weekly | PCR down · call writing · walls same · near put wall | 12 | 50% | -0.11% | -0.87 to +0.56% | 0% of 4 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 12 | 45% | -0.08% | -1.15 to +0.66% | 67% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 12 | 75% | +0.01% | -0.86 to +0.47% | 0% of 4 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 12 | 50% | +0.13% | -0.21 to +0.69% | 0% of 1 | no clear direction |
| weekly | PCR down · put and call writing · walls same · mid walls | 12 | 50% | -0.08% | -0.63 to +0.24% | 40% of 5 | no clear direction |
| weekly | PCR up · put writing · walls same · near call wall | 11 | 91% | +0.36% | -0.10 to +1.01% | 20% of 5 | up |
| weekly | PCR up · put and call writing · walls same · near put wall | 10 | 70% | +0.24% | -0.69 to +1.05% | 17% of 6 | no clear direction |
| weekly | PCR down · call writing · walls down · near call wall | 9 | 56% | +0.11% | -1.14 to +1.17% | 50% of 4 | too few (9/10) |
| weekly | PCR down · call writing · walls same · near call wall | 9 | 44% | -0.05% | -0.52 to +1.23% | 25% of 4 | too few (9/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 9 | 44% | -0.08% | -0.74 to +0.84% | 50% of 2 | too few (9/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 9 | 100% | +0.37% | +0.02 to +0.63% | 50% of 4 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 9 | 44% | -0.25% | -0.94 to +0.61% | 0% of 3 | too few (9/10) |
| weekly | PCR up · put writing · walls up · mid walls | 8 | 50% | +0.08% | -0.80 to +1.05% | 100% of 3 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 8 | 71% | -0.05% | -1.66 to +0.56% | 100% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 50% | +0.18% | -0.22 to +0.89% | 0% of 1 | too few (8/10) |
| monthly | PCR down · call writing · walls same · near put wall | 8 | 62% | -0.19% | -1.25 to +0.25% | 0% of 1 | too few (8/10) |
| monthly | PCR down · call writing · walls same · near call wall | 8 | 67% | +0.15% | -0.52 to +0.72% | 0% of 1 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 8 | 88% | +0.50% | -0.15 to +1.20% | 33% of 3 | too few (8/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 7 | 43% | -0.04% | -0.29 to +0.25% | 40% of 5 | too few (7/10) |
| weekly | PCR up · put writing · walls up · near put wall | 7 | 57% | +0.13% | -0.33 to +0.80% | 0% of 4 | too few (7/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 7 | 57% | +0.12% | -0.12 to +0.54% | 0% of 1 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% | 0% of 1 | too few (5/10) |
| weekly | PCR down · call writing · walls down · mid walls | 7 | 43% | -0.12% | -0.95 to +0.55% | 67% of 3 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 7 | 25% | -0.04% | -0.11 to +0.06% | 67% of 3 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 7 | 33% | -0.18% | -0.50 to +0.34% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.27% | -0.28 to +1.00% | 0% of 3 | too few (6/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 6 | 80% | +0.08% | -1.14 to +0.86% | 0% of 1 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 6 | 83% | +0.27% | -0.12 to +0.61% | 0% of 1 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 6 | 60% | +0.08% | -0.44 to +0.58% | 60% of 5 | too few (5/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 5 | 60% | +0.16% | -0.31 to +1.08% | 25% of 4 | too few (5/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 5 | 80% | +0.19% | -0.69 to +0.67% | 33% of 3 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 5 | 40% | +0.10% | -0.21 to +0.61% | 0% of 1 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 75% | +0.09% | -0.25 to +0.32% | 33% of 3 | too few (4/10) |
| monthly | PCR up · put writing · walls same · near call wall | 5 | 100% | +0.13% | +0.05 to +0.31% | 0% of 1 | too few (5/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 5 | 50% | -0.16% | -0.51 to +0.07% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 5 | 40% | -0.05% | -0.51 to +0.54% | 50% of 2 | too few (5/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 5 | 33% | -0.19% | -0.69 to +0.13% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 4 | 50% | -0.15% | -1.42 to +0.82% | 0% of 1 | too few (4/10) |
| monthly | PCR up · put writing · walls same · mid walls | 4 | 75% | +0.15% | -0.22 to +0.54% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 4 | 67% | +0.02% | -0.22 to +0.17% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 4 | 50% | -0.02% | -0.10 to +0.06% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 4 | 25% | -0.24% | -0.62 to +0.28% | 33% of 3 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 4 | 67% | +0.12% | -0.01 to +0.20% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 4 | 75% | +0.17% | -0.54 to +0.80% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 4 | 33% | -0.59% | -1.66 to +0.27% | 67% of 3 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls down · near call wall | 3 | 33% | -0.00% | -0.06 to +0.12% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 3 | 0% | -0.08% | -0.15 to -0.01% | 100% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 3 | 33% | -0.13% | -0.26 to +0.08% | 100% of 1 | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% | 0% of 1 | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 50% | +0.16% | -0.69 to +1.00% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 3 | 33% | +0.17% | -0.12 to +0.62% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 3 | 100% | +0.23% | +0.13 to +0.41% | 0% of 2 | too few (3/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 3 | 67% | +0.17% | -0.20 to +0.55% | 0% of 1 | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 2 | 50% | +0.01% | -0.01 to +0.03% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.15% | -0.11 to +0.42% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 2 | 100% | +0.39% | +0.24 to +0.53% | 100% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 2 | 50% | -0.03% | -0.07 to +0.02% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 50% of 2 | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 2 | 50% | +0.04% | -0.14 to +0.21% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.80% | +0.51 to +1.09% | 0% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% | 0% of 1 | too few (2/10) |
| monthly | PCR up · call writing · walls down · mid walls | 2 | 0% | -0.05% | -0.05 to -0.05% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.03% | -0.03 to -0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 2 | 100% | +0.44% | +0.21 to +0.67% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 2 | 100% | +0.30% | +0.24 to +0.36% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.57% | +0.54 to +0.61% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% | 0% of 1 | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% | 0% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 0% | -0.35% | -0.35 to -0.35% | 100% of 2 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 0% | -0.49% | -0.87 to -0.10% | 0% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near put wall | 2 | 50% | -0.05% | -0.42 to +0.32% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · near call wall | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls up · near put wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 0% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% | 0% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls same · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.34% | +0.34 to +0.34% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · unwinding · walls down · mid walls | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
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
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 1 | 100% | +0.44% | +0.44 to +0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.42% | -1.42 to -1.42% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.11% | +0.11 to +0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.38% | +0.38 to +0.38% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · near put wall | 1 | 100% | +0.16% | +0.16 to +0.16% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% |  | too few (1/10) |
| weekly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 0% | -0.49% | -0.77 to -0.17% | 100% of 3 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 33% | -0.26% | -1.17 to +1.33% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 2 | 50% | +0.03% | -0.41 to +0.46% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 2 | 100% | +0.08% | +0.08 to +0.08% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 2 | 0% | -0.24% | -0.41 to -0.07% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 0% | -0.98% | -1.01 to -0.95% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.45% | -0.45 to -0.45% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.77% | -0.77 to -0.77% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.41% | +0.41 to +0.41% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 232 | 52% | -0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 196 | 61% | +0.11% | up |
| intraday | monthly | call writers stronger · weak puts | 92 | 69% | +0.20% | up |
| intraday | weekly | call writers stronger · weak puts | 67 | 53% | +0.10% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers | 57 | 49% | -0.08% | no clear direction |
| intraday | monthly | writers even · weak puts | 30 | 55% | +0.11% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 18 | 47% | -0.13% | no clear direction |
| intraday | weekly | writers even · weak calls | 18 | 59% | -0.17% | no clear direction |
| intraday | weekly | writers even · weak puts | 17 | 73% | +0.07% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 16 | 73% | +0.17% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers | 13 | 92% | +0.22% | up |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 8 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | call writers stronger · weak on both sides | 7 | 0% | -0.16% | too few (6/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 20 | 26% | -0.22% | down |
| day | weekly | writers even · few weak writers | 16 | 29% | -0.37% | no clear direction |
| day | monthly | call writers stronger · weak puts | 7 | 83% | +0.33% | too few (6/10) |
| day | weekly | call writers stronger · weak puts | 3 | 100% | +0.73% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.18% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | put writers stronger · weak calls | 2 | 0% | -0.35% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | writers even · weak puts | 1 | 0% | -0.95% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides | 1 |  |  | too few (0/10) |
| day | weekly | writers even · weak calls | 1 | 100% | +0.08% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 96 | 56% | +0.09% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 50% | -0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 82 | 68% | +0.22% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 48% | -0.04% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 61 | 80% | +0.19% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 32 | 48% | +0.01% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 32 | 53% | +0.03% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 20 | 80% | +0.29% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 18 | 65% | +0.13% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 16 | 64% | +0.37% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m down | 16 | 47% | -0.44% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 16 | 46% | -0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 16 | 100% | +0.31% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 16 | 77% | +0.28% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 15 | 33% | +0.08% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 13 | 75% | +0.05% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 13 | 8% | -0.20% | down |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m down | 11 | 100% | +0.26% | up |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 11 | 22% | -0.18% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 10 | 38% | -0.12% | too few (8/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 7 | 29% | -0.00% | too few (7/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 7 | 100% | +0.23% | too few (6/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m down | 5 | 60% | -0.06% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m down | 4 | 0% | -0.11% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly bullish · 125m down | 3 | 67% | +0.18% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 3 | 67% | +0.14% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly bullish · 125m sideways | 3 | 100% | +0.36% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 3 | 33% | -0.22% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 2 | 0% | -0.54% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak calls · weekly bullish · 125m down | 2 | 50% | -0.22% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.26% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.32% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 100% | +0.55% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m down | 1 | 0% | -1.66% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly bullish · 125m sideways | 1 | 100% | +0.39% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bullish · 125m down | 1 | 100% | +0.32% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 7 | 29% | +0.07% | too few (7/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 20% | -0.22% | too few (5/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 80% | +0.22% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 3 | 0% | -0.24% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 3 | 33% | -0.23% | too few (3/10) |
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 2 | 100% | +0.86% | too few (1/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 2 | 100% | +0.64% | too few (2/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 0% | -0.23% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 2 | 0% | -0.41% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m down | 1 | 0% | -0.77% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.95% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly bullish · 125m sideways | 1 | 0% | -0.07% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m down | 1 | 0% | -0.77% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 100% | +0.08% | too few (1/10) |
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
