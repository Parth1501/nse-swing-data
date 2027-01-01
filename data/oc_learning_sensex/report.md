# Sensex option chain pattern log
Updated 2027-01-01 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 415 snapshots over 31 trading days
- 821 patterns logged; 202 different patterns so far

## Latest read (2027-01-01 13:46:00)

Sensex trend: weekly **bullish**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2027-01-07 (weekly) | 6.1 | 82115 | 1.259 | 82200 | 82000 | 83000 | ±1.24% (81096-83134) | 11.99 |
| 2027-01-28 (monthly) | 27.1 | 82115 | 0.945 | 82300 | 82000 | 82500 | ±2.8% (79815-84416) | 12.66 |

- **Weekly, last 30 min**: `PCR up · put writing · walls down · near put wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.24%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 199 times before; Sensex was up after it 59% of the time, average +0.10%. History points to a bull call debit spread, ATM to about the call wall 83000.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 14 times before; Sensex was up after it 8% of the time, average -0.22%. Too few outcomes (13/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 15 times before; Sensex was up after it 29% of the time, average -0.37%. Too few outcomes (14/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.41%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near put wall`. Seen 32 times before; Sensex was up after it 63% of the time, average +0.14%. Too few outcomes (19/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 235 times before; Sensex was up after it 50% of the time, average -0.03%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 19 times before; Sensex was up after it 29% of the time, average -0.10%. Too few outcomes (17/20) to trade on.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls same · near put wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -1.17%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 19 times before; Sensex was up after it 26% of the time, average -0.22%. Too few outcomes (19/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 2 times before; Sensex was up after it 0% of the time, average -0.29%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2027-01-07

Strongest call writers at 82300, strongest put writers at 82000; weakest call writers at 81000, weakest put writers at 82700. Covers 66% of near-money call OI and 70% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 80900 | 3750 | 487 | 1292.6 | 81930 | 1580.9 | 82193 | +77 | -288.3 | weak |
| Call | 81000 | 23300 | 6235 | 1224.1 | 81941 | 1336.6 | 82224 | +109 | -112.5 | weak |
| Call | 81100 | 3375 | 2161 | 1128.8 | 81924 | 1311.7 | 82229 | +114 | -182.9 | weak |
| Call | 81200 | 4800 | 2207 | 1159.9 | 82074 | 1157.7 | 82360 | +245 | +2.2 | medium |
| Call | 81300 | 4750 | 2075 | 1046.5 | 82021 | 1088.5 | 82346 | +231 | -42.0 | medium |
| Call | 81400 | 13300 | 5776 | 998.8 | 82059 | 1009.7 | 82399 | +284 | -10.9 | medium |
| Call | 81500 | 79325 | 27278 | 868.0 | 81956 | 939.1 | 82368 | +253 | -71.1 | medium |
| Call | 81600 | 36550 | 10728 | 846.6 | 82030 | 862.4 | 82447 | +331 | -15.8 | medium |
| Call | 81700 | 60850 | 24404 | 718.6 | 81921 | 799.6 | 82419 | +303 | -81.0 | medium |
| Call | 81800 | 89075 | 52491 | 645.4 | 81897 | 731.0 | 82445 | +330 | -85.7 | medium |
| Call | 81900 | 138250 | 107611 | 589.9 | 81902 | 669.6 | 82490 | +375 | -79.7 | strong |
| Call | 82000 | 456950 | 264531 | 537.5 | 81904 | 614.7 | 82537 | +422 | -77.2 | strong |
| Call | 82100 | 234700 | 160253 | 518.8 | 81968 | 558.0 | 82619 | +504 | -39.2 | strong |
| Call | 82200 | 276200 | 174460 | 535.7 | 82097 | 504.2 | 82736 | +620 | +31.5 | strong |
| Call | 82300 | 442875 | 392656 | 509.8 | 82163 | 456.6 | 82810 | +695 | +53.2 | strong |
| Call | 82400 | 306250 | 262887 | 441.6 | 82110 | 408.1 | 82842 | +726 | +33.6 | strong |
| Call | 82500 | 495425 | 312146 | 333.2 | 81942 | 366.9 | 82833 | +718 | -33.7 | strong |
| Call | 82600 | 224700 | 187225 | 353.0 | 82098 | 326.0 | 82953 | +838 | +27.0 | strong |
| Call | 82700 | 192800 | 126134 | 320.0 | 82108 | 290.1 | 83020 | +905 | +29.9 | strong |
| Call | 82800 | 215000 | 168172 | 292.8 | 82133 | 256.2 | 83093 | +978 | +36.6 | strong |
| Call | 82900 | 197175 | 161081 | 247.1 | 82097 | 224.2 | 83147 | +1032 | +22.9 | strong |
| Call | 83000 | 506850 | 270236 | 192.8 | 81996 | 197.6 | 83193 | +1078 | -4.8 | strong |
| Call | 83100 | 118875 | 100827 | 200.8 | 82124 | 171.5 | 83301 | +1186 | +29.3 | strong |
| Call | 83200 | 153000 | 90317 | 163.5 | 82046 | 150.3 | 83364 | +1248 | +13.2 | strong |
| Call | 83300 | 122100 | 95976 | 151.7 | 82111 | 130.6 | 83452 | +1336 | +21.1 | strong |
| Put | 80900 | 129625 | 110100 | 140.6 | 82086 | 119.3 | 80759 | +1356 | +21.3 | strong |
| Put | 81000 | 519700 | 355536 | 161.0 | 82067 | 135.7 | 80839 | +1276 | +25.3 | strong |
| Put | 81100 | 118100 | 87110 | 183.2 | 82057 | 153.0 | 80917 | +1198 | +30.2 | strong |
| Put | 81200 | 175675 | 144924 | 205.3 | 82052 | 173.1 | 80995 | +1121 | +32.3 | strong |
| Put | 81300 | 162325 | 133649 | 228.6 | 82057 | 194.6 | 81071 | +1044 | +34.0 | strong |
| Put | 81400 | 196750 | 147860 | 252.9 | 82062 | 217.6 | 81147 | +968 | +35.4 | strong |
| Put | 81500 | 500425 | 309585 | 313.6 | 81952 | 244.3 | 81186 | +929 | +69.3 | strong |
| Put | 81600 | 249125 | 189956 | 316.9 | 82055 | 274.1 | 81283 | +832 | +42.8 | strong |
| Put | 81700 | 332725 | 211089 | 342.8 | 82080 | 304.9 | 81357 | +758 | +37.9 | strong |
| Put | 81800 | 435625 | 359369 | 380.7 | 82070 | 340.0 | 81419 | +696 | +40.7 | strong |
| Put | 81900 | 496950 | 435279 | 472.1 | 81944 | 378.1 | 81428 | +687 | +94.0 | strong |
| Put | 82000 | 1055800 | 721412 | 468.3 | 82062 | 416.9 | 81532 | +584 | +51.4 | strong |
| Put | 82100 | 414000 | 335640 | 483.3 | 82131 | 460.8 | 81617 | +499 | +22.5 | strong |
| Put | 82200 | 456150 | 376819 | 500.8 | 82194 | 509.8 | 81699 | +416 | -9.0 | strong |
| Put | 82300 | 352775 | 297779 | 530.2 | 82223 | 560.0 | 81770 | +345 | -29.8 | medium |
| Put | 82400 | 190750 | 162800 | 579.5 | 82224 | 610.0 | 81821 | +295 | -30.6 | medium |
| Put | 82500 | 252750 | 137620 | 663.3 | 82177 | 670.0 | 81837 | +279 | -6.7 | medium |
| Put | 82600 | 90925 | 69650 | 695.4 | 82216 | 730.5 | 81905 | +211 | -35.1 | medium |
| Put | 82700 | 60000 | 47128 | 751.4 | 82234 | 791.0 | 81949 | +167 | -39.6 | weak |
| Put | 82800 | 59550 | 36250 | 793.8 | 82244 | 859.4 | 82006 | +109 | -65.5 | weak |
| Put | 82900 | 19200 | 10338 | 842.7 | 82266 | 929.0 | 82057 | +58 | -86.3 | weak |
| Put | 83000 | 124050 | 24505 | 949.5 | 82226 | 1000.4 | 82051 | +65 | -50.9 | weak |
| Put | 83100 | 9500 | 4967 | 997.5 | 82251 | 1086.8 | 82102 | +13 | -89.2 | weak |
| Put | 83200 | 19450 | 14325 | 1081.1 | 82228 | 1164.5 | 82119 | -4 | -83.3 | weak |
| Put | 83300 | 6525 | 3171 | 1108.9 | 82285 | 1217.3 | 82191 | -76 | -108.4 | weak |

## Strong vs weak writers, monthly 2027-01-28

Strongest call writers at 82500, strongest put writers at 82000; weakest call writers at -, weakest put writers at 84000. Covers 88% of near-money call OI and 92% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81000 | 1650 | 1650 | 1952.5 | 81768 | 2176.9 | 82952 | +837 | -224.5 | strong |
| Call | 81100 | 225 | 225 | 1996.7 | 81991 | 1996.7 | 83097 | +981 | +0.0 | strong |
| Call | 81200 | 350 | 350 | 1853.7 | 81900 | 2064.1 | 83054 | +938 | -210.4 | strong |
| Call | 81300 | 600 | 600 | 1791.4 | 81944 | 1945.0 | 83091 | +976 | -153.6 | strong |
| Call | 81400 | 600 | 600 | 1755.2 | 81900 | 1755.2 | 83155 | +1040 | +0.0 | strong |
| Call | 81500 | 2625 | 2625 | 1704.8 | 81916 | 1770.0 | 83205 | +1090 | -65.2 | strong |
| Call | 81600 | 475 | 475 | 1601.7 | 81900 | 1601.7 | 83202 | +1086 | +0.0 | strong |
| Call | 81700 | 2325 | 2325 | 1537.3 | 81908 | 1659.7 | 83237 | +1122 | -122.3 | strong |
| Call | 81800 | 3525 | 3525 | 1519.6 | 81943 | 1650.0 | 83320 | +1204 | -130.4 | strong |
| Call | 81900 | 2900 | 2900 | 1390.9 | 81839 | 1538.0 | 83291 | +1176 | -147.1 | strong |
| Call | 82000 | 20525 | 20525 | 1510.0 | 82062 | 1423.6 | 83510 | +1395 | +86.3 | strong |
| Call | 82100 | 2825 | 2825 | 1318.1 | 81842 | 1450.3 | 83418 | +1303 | -132.2 | strong |
| Call | 82200 | 5700 | 5700 | 1312.5 | 81958 | 1321.3 | 83513 | +1397 | -8.8 | strong |
| Call | 82300 | 3300 | 3253 | 1231.2 | 81912 | 1267.1 | 83531 | +1416 | -35.9 | strong |
| Call | 82400 | 3075 | 3061 | 1189.2 | 81931 | 1284.5 | 83589 | +1474 | -95.3 | strong |
| Call | 82500 | 24775 | 22930 | 1154.5 | 81911 | 1137.4 | 83655 | +1539 | +17.1 | strong |
| Call | 82600 | 2600 | 2587 | 1151.1 | 82048 | 1160.0 | 83751 | +1636 | -8.9 | strong |
| Call | 82700 | 2250 | 1995 | 1152.8 | 82155 | 1057.8 | 83853 | +1738 | +95.0 | strong |
| Call | 82800 | 2325 | 1625 | 1085.4 | 82136 | 1080.0 | 83885 | +1770 | +5.4 | strong |
| Call | 82900 | 2325 | 1529 | 1041.2 | 82226 | 1011.7 | 83941 | +1826 | +29.4 | strong |
| Call | 83000 | 19100 | 13794 | 967.6 | 82033 | 900.0 | 83968 | +1852 | +67.6 | strong |
| Call | 83100 | 1675 | 986 | 955.6 | 82212 | 915.1 | 84056 | +1940 | +40.4 | strong |
| Call | 83200 | 1975 | 1277 | 942.6 | 82179 | 896.5 | 84143 | +2027 | +46.1 | strong |
| Call | 83300 | 2000 | 975 | 879.4 | 82250 | 820.0 | 84179 | +2064 | +59.5 | strong |
| Put | 80900 | 100 | 100 | 546.7 | 82159 | 337.4 | 80353 | +1762 | +209.2 | strong |
| Put | 81000 | 10425 | 7990 | 591.7 | 81987 | 495.8 | 80408 | +1707 | +95.9 | strong |
| Put | 81100 | 2150 | 2150 | 546.8 | 82169 | 624.2 | 80553 | +1562 | -77.4 | strong |
| Put | 81200 | 2775 | 2775 | 605.9 | 82038 | 571.0 | 80594 | +1521 | +34.9 | strong |
| Put | 81300 | 1625 | 1625 | 720.5 | 81892 | 588.8 | 80580 | +1536 | +131.7 | strong |
| Put | 81400 | 1025 | 1025 | 659.4 | 82086 | 613.2 | 80741 | +1375 | +46.1 | strong |
| Put | 81500 | 4875 | 4875 | 752.5 | 81980 | 650.9 | 80748 | +1368 | +101.6 | strong |
| Put | 81600 | 1700 | 1700 | 773.5 | 81936 | 688.0 | 80826 | +1289 | +85.5 | strong |
| Put | 81700 | 1525 | 1525 | 812.8 | 81947 | 668.6 | 80887 | +1228 | +144.2 | strong |
| Put | 81800 | 2925 | 2925 | 816.3 | 82093 | 706.2 | 80984 | +1132 | +110.1 | strong |
| Put | 81900 | 2600 | 2600 | 797.7 | 82280 | 764.9 | 81102 | +1013 | +32.8 | strong |
| Put | 82000 | 30175 | 29614 | 873.0 | 82108 | 852.6 | 81127 | +988 | +20.3 | strong |
| Put | 82100 | 1100 | 1100 | 869.5 | 82285 | 850.0 | 81231 | +885 | +19.5 | strong |
| Put | 82200 | 975 | 965 | 961.0 | 82177 | 920.0 | 81239 | +876 | +41.0 | strong |
| Put | 82300 | 1075 | 1075 | 1027.0 | 82057 | 890.0 | 81273 | +842 | +137.0 | strong |
| Put | 82400 | 3675 | 3445 | 1098.7 | 81988 | 918.2 | 81301 | +814 | +180.4 | strong |
| Put | 82500 | 14825 | 13646 | 1097.8 | 82055 | 1060.3 | 81402 | +713 | +37.5 | strong |
| Put | 82600 | 1000 | 985 | 1061.1 | 82079 | 1129.9 | 81539 | +576 | -68.8 | strong |
| Put | 82700 | 1150 | 1122 | 1132.2 | 82187 | 1076.2 | 81568 | +547 | +56.0 | strong |
| Put | 82800 | 1075 | 1044 | 1228.0 | 82073 | 1095.0 | 81572 | +543 | +133.0 | strong |
| Put | 82900 | 1000 | 975 | 1206.7 | 82297 | 1155.0 | 81693 | +422 | +51.8 | strong |
| Put | 83000 | 13550 | 10832 | 1306.8 | 82218 | 1301.0 | 81693 | +422 | +5.8 | strong |
| Put | 83100 | 1425 | 1385 | 1226.4 | 82451 | 994.2 | 81874 | +242 | +232.2 | medium |
| Put | 83200 | 450 | 431 | 1200.8 | 82530 | 1024.0 | 81999 | +116 | +176.8 | weak |
| Put | 83300 | 400 | 337 | 1511.5 | 82091 | 1475.3 | 81789 | +327 | +36.2 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 50 | 60% | +0.16% | -0.56 to +0.97% | 0% of 1 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 33 | 63% | +0.14% | -0.34 to +0.52% | 0% of 1 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 25 | 44% | -0.04% | -1.25 to +0.82% | 20% of 5 | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 25 | 50% | +0.00% | -1.29 to +1.17% | 0% of 1 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 23 | 70% | -0.04% | -0.94 to +0.47% | 0% of 1 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 19 | 47% | -0.04% | -0.69 to +1.20% | 0% of 1 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · near call wall | 16 | 67% | -0.01% | -0.32 to +0.24% | 50% of 4 | too few (3/10) |
| weekly | PCR up · put writing · walls same · mid walls | 16 | 50% | +0.05% | -0.64 to +0.97% | 50% of 6 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 15 | 0% | -0.16% | -0.22 to -0.10% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 15 | 86% | +0.12% | -0.40 to +0.65% | 50% of 6 | up |
| monthly | PCR flat · put and call writing · walls same · mid walls | 13 | 36% | -0.13% | -0.53 to +0.26% | 0% of 1 | no clear direction |
| weekly | PCR down · put and call writing · walls same · mid walls | 13 | 46% | -0.09% | -0.63 to +0.24% | 40% of 5 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 12 | 75% | +0.01% | -0.86 to +0.47% | 0% of 4 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 12 | 45% | -0.08% | -1.15 to +0.66% | 67% of 3 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 12 | 50% | +0.13% | -0.21 to +0.69% | 0% of 1 | no clear direction |
| weekly | PCR down · call writing · walls same · near put wall | 12 | 50% | -0.11% | -0.87 to +0.56% | 0% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near call wall | 11 | 91% | +0.36% | -0.10 to +1.01% | 20% of 5 | up |
| weekly | PCR up · put and call writing · walls same · near put wall | 10 | 70% | +0.24% | -0.69 to +1.05% | 17% of 6 | no clear direction |
| weekly | PCR down · call writing · walls down · near call wall | 9 | 56% | +0.11% | -1.14 to +1.17% | 50% of 4 | too few (9/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 9 | 44% | -0.25% | -0.94 to +0.61% | 0% of 3 | too few (9/10) |
| weekly | PCR down · call writing · walls same · near call wall | 9 | 44% | -0.05% | -0.52 to +1.23% | 25% of 4 | too few (9/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 9 | 44% | -0.08% | -0.74 to +0.84% | 50% of 2 | too few (9/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 9 | 100% | +0.37% | +0.02 to +0.63% | 50% of 4 | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 8 | 50% | +0.08% | -0.80 to +1.05% | 100% of 3 | too few (8/10) |
| weekly | PCR up · put writing · walls up · near put wall | 8 | 50% | +0.08% | -0.33 to +0.80% | 0% of 4 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 8 | 71% | -0.05% | -1.66 to +0.56% | 100% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 50% | +0.17% | -0.22 to +0.89% | 0% of 1 | too few (8/10) |
| monthly | PCR down · call writing · walls same · near call wall | 8 | 67% | +0.15% | -0.52 to +0.72% | 0% of 1 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 8 | 62% | -0.19% | -1.25 to +0.25% | 0% of 1 | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 8 | 88% | +0.50% | -0.15 to +1.20% | 33% of 3 | too few (8/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 7 | 43% | -0.04% | -0.29 to +0.25% | 40% of 5 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% | 0% of 1 | too few (5/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 7 | 57% | +0.12% | -0.12 to +0.54% | 0% of 1 | too few (7/10) |
| weekly | PCR down · call writing · walls down · mid walls | 7 | 43% | -0.12% | -0.95 to +0.55% | 67% of 3 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 7 | 25% | -0.04% | -0.11 to +0.06% | 67% of 3 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 7 | 33% | -0.18% | -0.50 to +0.34% | 0% of 1 | too few (6/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 6 | 60% | +0.06% | -1.14 to +0.86% | 0% of 1 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.27% | -0.28 to +1.00% | 0% of 3 | too few (6/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 6 | 83% | +0.25% | -0.21 to +0.61% | 0% of 1 | too few (6/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 6 | 60% | +0.08% | -0.44 to +0.58% | 60% of 5 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 5 | 80% | +0.19% | -0.69 to +0.67% | 33% of 3 | too few (5/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 5 | 40% | -0.07% | -0.51 to +0.54% | 50% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 5 | 100% | +0.13% | +0.05 to +0.31% | 0% of 1 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 5 | 40% | +0.10% | -0.21 to +0.61% | 0% of 1 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 75% | +0.09% | -0.25 to +0.32% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 5 | 60% | +0.16% | -0.31 to +1.08% | 25% of 4 | too few (5/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 5 | 33% | -0.19% | -0.69 to +0.13% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 5 | 50% | -0.16% | -0.51 to +0.07% | 0% of 1 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 4 | 67% | +0.12% | -0.01 to +0.20% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 4 | 50% | -0.02% | -0.10 to +0.06% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 4 | 50% | -0.15% | -1.42 to +0.82% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 4 | 67% | +0.02% | -0.22 to +0.17% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put writing · walls same · mid walls | 4 | 75% | +0.15% | -0.22 to +0.54% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 4 | 25% | -0.26% | -0.62 to +0.28% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 4 | 75% | +0.17% | -0.54 to +0.80% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 4 | 33% | -0.59% | -1.66 to +0.27% | 67% of 3 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 3 | 0% | -0.08% | -0.15 to -0.01% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 3 | 67% | +0.17% | -0.20 to +0.55% | 0% of 1 | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% | 0% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 3 | 33% | -0.13% | -0.26 to +0.08% | 100% of 1 | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls down · near call wall | 3 | 33% | -0.00% | -0.06 to +0.12% | 50% of 2 | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 50% | +0.16% | -0.69 to +1.00% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 3 | 100% | +0.23% | +0.13 to +0.41% | 0% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 3 | 33% | +0.17% | -0.12 to +0.62% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls down · near put wall | 2 | 0% | -0.24% | -0.24 to -0.24% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.15% | -0.11 to +0.42% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 2 | 50% | -0.03% | -0.07 to +0.02% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 2 | 100% | +0.39% | +0.24 to +0.53% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 2 | 50% | +0.04% | -0.14 to +0.21% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.80% | +0.51 to +1.09% | 0% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.57% | +0.54 to +0.61% | 100% of 1 | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 2 | 100% | +0.44% | +0.21 to +0.67% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.03% | -0.03 to -0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 2 | 100% | +0.30% | +0.24 to +0.36% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% | 0% of 1 | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% | 0% of 1 | too few (2/10) |
| monthly | PCR up · call writing · walls down · mid walls | 2 | 0% | -0.05% | -0.05 to -0.05% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 0% | -0.35% | -0.35 to -0.35% | 100% of 2 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 0% | -0.49% | -0.87 to -0.10% | 0% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near put wall | 2 | 50% | -0.05% | -0.42 to +0.32% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.04% | -0.06 to -0.01% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · near call wall | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls up · near put wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% | 0% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls same · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.34% | +0.34 to +0.34% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · unwinding · walls down · mid walls | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.42% | -1.42 to -1.42% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.11% | +0.11 to +0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 1 | 100% | +0.44% | +0.44 to +0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.38% | +0.38 to +0.38% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · near put wall | 1 | 100% | +0.16% | +0.16 to +0.16% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 0% | -0.49% | -0.77 to -0.17% | 100% of 3 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 33% | -0.26% | -1.17 to +1.33% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 2 | 100% | +0.08% | +0.08 to +0.08% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 2 | 0% | -0.29% | -0.41 to -0.16% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 2 | 0% | -1.17% | -1.17 to -1.17% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 2 | 50% | +0.03% | -0.41 to +0.46% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 0% | -0.98% | -1.01 to -0.95% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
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
| intraday | monthly | writers even · few weak writers | 236 | 50% | -0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 200 | 59% | +0.10% | up |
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
| day | weekly | put writers stronger · weak calls | 2 | 0% | -0.40% | too few (2/10) |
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
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 20 | 29% | -0.10% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 20 | 80% | +0.29% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 18 | 65% | +0.13% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 16 | 64% | +0.37% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m down | 16 | 47% | -0.44% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 16 | 100% | +0.31% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 16 | 77% | +0.28% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 15 | 33% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 15 | 8% | -0.22% | down |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 13 | 75% | +0.05% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 13 | 8% | -0.20% | down |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m down | 11 | 100% | +0.26% | up |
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
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 3 | 0% | -0.29% | too few (2/10) |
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
| day | weekly | put writers stronger · weak calls · weekly bullish · 125m sideways | 1 | 0% | -0.16% | too few (1/10) |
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
