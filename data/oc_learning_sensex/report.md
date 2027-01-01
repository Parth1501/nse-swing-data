# Sensex option chain pattern log
Updated 2027-01-01 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 417 snapshots over 31 trading days
- 825 patterns logged; 203 different patterns so far

## Latest read (2027-01-01 14:46:00)

Sensex trend: weekly **bullish**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2027-01-07 (weekly) | 6.0 | 82178 | 1.042 | 82200 | 82000 | 83000 | ±1.21% (81185-83171) | 11.78 |
| 2027-01-28 (monthly) | 27.0 | 82176 | 0.939 | 82300 | 82000 | 82500 | ±2.68% (79975-84377) | 12.14 |

- **Weekly, last 30 min**: `PCR flat · unwinding · walls same · near put wall`. Seen 7 times before; Sensex was up after it 43% of the time, average -0.04%. Too few outcomes (7/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 201 times before; Sensex was up after it 60% of the time, average +0.10%. History points to a bull call debit spread, ATM to about the call wall 83000.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 16 times before; Sensex was up after it 27% of the time, average -0.14%. Too few outcomes (15/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 15 times before; Sensex was up after it 29% of the time, average -0.37%. Too few outcomes (14/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.41%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · mid walls`. Seen 50 times before; Sensex was up after it 60% of the time, average +0.17%. No direction and the walls have not held reliably: no structure.
  - Writers: `writers even · few weak writers`. Seen 237 times before; Sensex was up after it 51% of the time, average -0.02%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 21 times before; Sensex was up after it 42% of the time, average -0.04%. Too few outcomes (19/20) to trade on.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 19 times before; Sensex was up after it 26% of the time, average -0.22%. Too few outcomes (19/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 2 times before; Sensex was up after it 0% of the time, average -0.25%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2027-01-07

Strongest call writers at 83000, strongest put writers at 82000; weakest call writers at 80000, weakest put writers at 82800. Covers 69% of near-money call OI and 70% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81000 | 23200 | 6208 | 1224.1 | 81941 | 1377.0 | 82224 | +46 | -152.9 | weak |
| Call | 81100 | 5050 | 3836 | 1178.2 | 82019 | 1255.0 | 82278 | +100 | -76.8 | weak |
| Call | 81200 | 5450 | 3234 | 1155.5 | 82088 | 1189.9 | 82355 | +178 | -34.4 | weak |
| Call | 81300 | 4425 | 2302 | 1057.5 | 82046 | 1130.5 | 82357 | +180 | -73.0 | weak |
| Call | 81400 | 16850 | 9326 | 1011.5 | 82093 | 1058.1 | 82411 | +234 | -46.6 | medium |
| Call | 81500 | 84150 | 32103 | 879.5 | 81980 | 977.5 | 82380 | +202 | -97.9 | medium |
| Call | 81600 | 39050 | 13872 | 852.8 | 82050 | 904.1 | 82453 | +275 | -51.3 | medium |
| Call | 81700 | 66600 | 30154 | 737.4 | 81964 | 833.1 | 82437 | +260 | -95.8 | medium |
| Call | 81800 | 92575 | 56774 | 654.0 | 81917 | 777.0 | 82454 | +276 | -122.9 | medium |
| Call | 81900 | 138300 | 110979 | 600.2 | 81930 | 707.0 | 82500 | +322 | -106.8 | medium |
| Call | 82000 | 530300 | 352554 | 558.8 | 81967 | 647.8 | 82559 | +381 | -89.0 | strong |
| Call | 82100 | 301275 | 226828 | 529.4 | 82010 | 589.2 | 82629 | +452 | -59.9 | strong |
| Call | 82200 | 354450 | 252710 | 526.6 | 82105 | 534.1 | 82727 | +549 | -7.6 | strong |
| Call | 82300 | 358650 | 318316 | 509.2 | 82162 | 481.9 | 82809 | +632 | +27.3 | strong |
| Call | 82400 | 276200 | 237092 | 441.6 | 82110 | 432.9 | 82842 | +664 | +8.7 | strong |
| Call | 82500 | 511450 | 334151 | 335.8 | 81958 | 389.9 | 82836 | +658 | -54.1 | strong |
| Call | 82600 | 221400 | 186440 | 350.9 | 82099 | 346.9 | 82951 | +773 | +4.1 | strong |
| Call | 82700 | 184350 | 123712 | 317.3 | 82108 | 308.9 | 83017 | +840 | +8.4 | strong |
| Call | 82800 | 224350 | 179318 | 288.7 | 82130 | 271.9 | 83089 | +911 | +16.8 | strong |
| Call | 82900 | 194025 | 159014 | 246.6 | 82097 | 240.4 | 83147 | +969 | +6.1 | strong |
| Call | 83000 | 611100 | 374486 | 192.9 | 82028 | 210.7 | 83193 | +1015 | -17.8 | strong |
| Call | 83100 | 118625 | 101338 | 199.3 | 82123 | 185.0 | 83299 | +1122 | +14.3 | strong |
| Call | 83200 | 146050 | 87290 | 163.0 | 82047 | 162.3 | 83363 | +1185 | +0.7 | strong |
| Call | 83300 | 122375 | 97428 | 150.2 | 82111 | 140.0 | 83450 | +1273 | +10.2 | strong |
| Call | 83400 | 104575 | 86789 | 127.6 | 82088 | 122.0 | 83528 | +1350 | +5.6 | strong |
| Put | 81000 | 477525 | 336365 | 156.7 | 82077 | 114.0 | 80843 | +1334 | +42.7 | strong |
| Put | 81100 | 123600 | 93517 | 179.4 | 82062 | 129.5 | 80921 | +1257 | +49.9 | strong |
| Put | 81200 | 146575 | 120918 | 205.3 | 82052 | 147.2 | 80995 | +1183 | +58.1 | strong |
| Put | 81300 | 144400 | 118891 | 228.6 | 82057 | 167.0 | 81071 | +1106 | +61.6 | strong |
| Put | 81400 | 162950 | 122459 | 252.9 | 82062 | 188.2 | 81147 | +1031 | +64.7 | strong |
| Put | 81500 | 485925 | 307937 | 307.3 | 81966 | 212.9 | 81193 | +985 | +94.4 | strong |
| Put | 81600 | 223525 | 170436 | 316.9 | 82055 | 240.0 | 81283 | +895 | +76.9 | strong |
| Put | 81700 | 280325 | 177845 | 342.8 | 82080 | 269.0 | 81357 | +820 | +73.8 | strong |
| Put | 81800 | 391650 | 323092 | 380.7 | 82070 | 300.0 | 81419 | +758 | +80.7 | strong |
| Put | 81900 | 444650 | 390009 | 470.6 | 81947 | 335.2 | 81429 | +748 | +135.3 | strong |
| Put | 82000 | 947625 | 647498 | 468.3 | 82062 | 373.6 | 81532 | +646 | +94.7 | strong |
| Put | 82100 | 345200 | 282247 | 480.3 | 82133 | 415.0 | 81620 | +558 | +65.3 | strong |
| Put | 82200 | 347550 | 290554 | 497.9 | 82193 | 459.0 | 81702 | +476 | +38.9 | strong |
| Put | 82300 | 232725 | 197091 | 529.8 | 82222 | 508.0 | 81770 | +407 | +21.8 | strong |
| Put | 82400 | 132125 | 113479 | 578.7 | 82222 | 562.3 | 81821 | +356 | +16.4 | medium |
| Put | 82500 | 210325 | 114520 | 663.3 | 82177 | 614.4 | 81837 | +341 | +48.9 | medium |
| Put | 82600 | 68750 | 52710 | 695.4 | 82216 | 675.5 | 81905 | +273 | +19.9 | medium |
| Put | 82700 | 57425 | 45454 | 751.0 | 82232 | 740.2 | 81949 | +229 | +10.8 | medium |
| Put | 82800 | 51375 | 31274 | 793.8 | 82244 | 805.3 | 82006 | +172 | -11.5 | weak |
| Put | 82900 | 15250 | 8465 | 844.7 | 82260 | 873.0 | 82055 | +122 | -28.4 | weak |
| Put | 83000 | 120525 | 23809 | 949.5 | 82226 | 939.5 | 82051 | +127 | +10.0 | weak |
| Put | 83100 | 8675 | 4535 | 997.5 | 82251 | 1037.8 | 82102 | +75 | -40.2 | weak |
| Put | 83200 | 17700 | 13036 | 1081.1 | 82228 | 1095.1 | 82119 | +59 | -14.0 | weak |
| Put | 83300 | 6200 | 3180 | 1119.0 | 82274 | 1208.0 | 82181 | -3 | -89.0 | weak |
| Put | 83400 | 2575 | 1013 | 1232.8 | 82232 | 1288.0 | 82167 | +11 | -55.2 | weak |

## Strong vs weak writers, monthly 2027-01-28

Strongest call writers at 82500, strongest put writers at 82000; weakest call writers at -, weakest put writers at 84000. Covers 89% of near-money call OI and 92% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81000 | 1650 | 1650 | 1952.5 | 81768 | 2176.9 | 82952 | +776 | -224.5 | strong |
| Call | 81100 | 225 | 225 | 1996.7 | 81991 | 1996.7 | 83097 | +921 | +0.0 | strong |
| Call | 81200 | 350 | 350 | 1853.7 | 81900 | 2064.1 | 83054 | +878 | -210.4 | strong |
| Call | 81300 | 600 | 600 | 1791.4 | 81944 | 1945.0 | 83091 | +915 | -153.6 | strong |
| Call | 81400 | 600 | 600 | 1755.2 | 81900 | 1755.2 | 83155 | +979 | +0.0 | strong |
| Call | 81500 | 2625 | 2625 | 1704.8 | 81916 | 1720.0 | 83205 | +1029 | -15.2 | strong |
| Call | 81600 | 475 | 475 | 1601.7 | 81900 | 1601.7 | 83202 | +1026 | +0.0 | strong |
| Call | 81700 | 2400 | 2400 | 1538.9 | 81915 | 1586.0 | 83239 | +1063 | -47.1 | strong |
| Call | 81800 | 3500 | 3500 | 1519.6 | 81943 | 1480.0 | 83320 | +1144 | +39.6 | strong |
| Call | 81900 | 2900 | 2900 | 1390.9 | 81839 | 1538.0 | 83291 | +1115 | -147.1 | strong |
| Call | 82000 | 20675 | 20675 | 1509.3 | 82063 | 1420.0 | 83509 | +1333 | +89.3 | strong |
| Call | 82100 | 2700 | 2700 | 1318.1 | 81842 | 1307.6 | 83418 | +1242 | +10.5 | strong |
| Call | 82200 | 5850 | 5850 | 1312.2 | 81964 | 1301.0 | 83512 | +1336 | +11.2 | strong |
| Call | 82300 | 3275 | 3228 | 1231.2 | 81912 | 1263.4 | 83531 | +1355 | -32.2 | strong |
| Call | 82400 | 3150 | 3136 | 1188.9 | 81936 | 1176.6 | 83589 | +1413 | +12.3 | strong |
| Call | 82500 | 24850 | 23005 | 1154.5 | 81912 | 1143.5 | 83655 | +1478 | +11.0 | strong |
| Call | 82600 | 2675 | 2662 | 1149.2 | 82052 | 1082.7 | 83749 | +1573 | +66.5 | strong |
| Call | 82700 | 2425 | 2170 | 1142.4 | 82155 | 1027.2 | 83842 | +1666 | +115.3 | strong |
| Call | 82800 | 2500 | 1800 | 1075.8 | 82140 | 987.2 | 83876 | +1700 | +88.6 | strong |
| Call | 82900 | 2125 | 1397 | 1041.2 | 82226 | 937.5 | 83941 | +1765 | +103.7 | strong |
| Call | 83000 | 19150 | 13865 | 967.0 | 82034 | 917.9 | 83967 | +1791 | +49.1 | strong |
| Call | 83100 | 1675 | 986 | 955.6 | 82212 | 915.1 | 84056 | +1880 | +40.4 | strong |
| Call | 83200 | 1975 | 1277 | 942.6 | 82179 | 896.5 | 84143 | +1967 | +46.1 | strong |
| Call | 83300 | 2000 | 975 | 879.4 | 82250 | 820.0 | 84179 | +2003 | +59.5 | strong |
| Call | 83400 | 1450 | 825 | 812.1 | 82151 | 795.0 | 84212 | +2036 | +17.2 | strong |
| Put | 81000 | 11575 | 9140 | 581.8 | 82007 | 501.1 | 80418 | +1758 | +80.7 | strong |
| Put | 81100 | 2150 | 2150 | 546.8 | 82169 | 545.6 | 80553 | +1623 | +1.2 | strong |
| Put | 81200 | 2775 | 2775 | 605.9 | 82038 | 571.0 | 80594 | +1582 | +34.9 | strong |
| Put | 81300 | 1625 | 1625 | 720.5 | 81892 | 588.8 | 80580 | +1597 | +131.7 | strong |
| Put | 81400 | 1025 | 1025 | 659.4 | 82086 | 613.2 | 80741 | +1435 | +46.1 | strong |
| Put | 81500 | 4825 | 4825 | 752.5 | 81980 | 633.0 | 80748 | +1428 | +119.5 | strong |
| Put | 81600 | 1725 | 1725 | 772.6 | 81938 | 709.1 | 80827 | +1349 | +63.5 | strong |
| Put | 81700 | 1500 | 1500 | 812.8 | 81947 | 727.5 | 80887 | +1289 | +85.3 | strong |
| Put | 81800 | 2925 | 2925 | 816.3 | 82093 | 826.4 | 80984 | +1192 | -10.1 | strong |
| Put | 81900 | 2500 | 2500 | 798.4 | 82277 | 796.9 | 81102 | +1074 | +1.6 | strong |
| Put | 82000 | 29300 | 28756 | 873.0 | 82108 | 827.0 | 81127 | +1049 | +45.9 | strong |
| Put | 82100 | 1125 | 1125 | 870.1 | 82281 | 898.1 | 81230 | +946 | -28.0 | strong |
| Put | 82200 | 1200 | 1190 | 953.4 | 82174 | 900.0 | 81247 | +929 | +53.4 | strong |
| Put | 82300 | 1075 | 1075 | 1025.0 | 82060 | 940.0 | 81275 | +901 | +85.0 | strong |
| Put | 82400 | 3675 | 3445 | 1098.7 | 81988 | 1000.5 | 81301 | +875 | +98.2 | strong |
| Put | 82500 | 14775 | 13604 | 1097.6 | 82055 | 1038.5 | 81402 | +774 | +59.1 | strong |
| Put | 82600 | 1075 | 1060 | 1062.5 | 82086 | 1080.2 | 81538 | +638 | -17.7 | strong |
| Put | 82700 | 1175 | 1147 | 1132.2 | 82187 | 1131.0 | 81568 | +608 | +1.2 | strong |
| Put | 82800 | 1050 | 1020 | 1228.0 | 82073 | 1245.8 | 81572 | +604 | -17.9 | strong |
| Put | 82900 | 1000 | 975 | 1206.7 | 82297 | 1155.0 | 81693 | +483 | +51.8 | strong |
| Put | 83000 | 13300 | 10637 | 1306.8 | 82218 | 1291.5 | 81693 | +483 | +15.2 | strong |
| Put | 83100 | 1425 | 1385 | 1226.4 | 82451 | 994.2 | 81874 | +302 | +232.2 | medium |
| Put | 83200 | 450 | 431 | 1200.8 | 82530 | 1024.0 | 81999 | +177 | +176.8 | weak |
| Put | 83300 | 400 | 337 | 1511.5 | 82091 | 1548.0 | 81789 | +387 | -36.6 | strong |
| Put | 83400 | 675 | 637 | 1523.6 | 82186 | 1610.7 | 81876 | +300 | -87.1 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 51 | 60% | +0.17% | -0.56 to +0.97% | 0% of 1 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 34 | 67% | +0.14% | -0.34 to +0.52% | 0% of 1 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 25 | 44% | -0.04% | -1.25 to +0.82% | 20% of 5 | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 25 | 50% | +0.00% | -1.29 to +1.17% | 0% of 1 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 23 | 70% | -0.04% | -0.94 to +0.47% | 0% of 1 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 19 | 47% | -0.04% | -0.69 to +1.20% | 0% of 1 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · near call wall | 16 | 67% | -0.01% | -0.32 to +0.24% | 50% of 4 | too few (3/10) |
| weekly | PCR up · put writing · walls same · mid walls | 16 | 50% | +0.05% | -0.64 to +0.97% | 50% of 6 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 15 | 0% | -0.16% | -0.22 to -0.10% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 15 | 86% | +0.13% | -0.40 to +0.65% | 50% of 6 | up |
| monthly | PCR flat · put and call writing · walls same · mid walls | 13 | 36% | -0.13% | -0.53 to +0.26% | 0% of 1 | no clear direction |
| weekly | PCR down · call writing · walls same · near put wall | 13 | 54% | -0.09% | -0.87 to +0.56% | 0% of 4 | no clear direction |
| weekly | PCR down · put and call writing · walls same · mid walls | 13 | 46% | -0.08% | -0.63 to +0.24% | 40% of 5 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 12 | 45% | -0.08% | -1.15 to +0.66% | 67% of 3 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 12 | 50% | +0.13% | -0.21 to +0.69% | 0% of 1 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 12 | 75% | +0.01% | -0.86 to +0.47% | 0% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near call wall | 11 | 91% | +0.36% | -0.10 to +1.01% | 20% of 5 | up |
| weekly | PCR up · put and call writing · walls same · near put wall | 10 | 70% | +0.24% | -0.69 to +1.05% | 17% of 6 | no clear direction |
| weekly | PCR down · call writing · walls down · near call wall | 9 | 56% | +0.11% | -1.14 to +1.17% | 50% of 4 | too few (9/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 9 | 44% | -0.25% | -0.94 to +0.61% | 0% of 3 | too few (9/10) |
| weekly | PCR down · call writing · walls same · near call wall | 9 | 44% | -0.05% | -0.52 to +1.23% | 25% of 4 | too few (9/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 9 | 44% | -0.08% | -0.74 to +0.84% | 50% of 2 | too few (9/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 9 | 100% | +0.37% | +0.02 to +0.63% | 50% of 4 | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 8 | 50% | +0.08% | -0.80 to +1.05% | 100% of 3 | too few (8/10) |
| weekly | PCR up · put writing · walls up · near put wall | 8 | 50% | +0.09% | -0.33 to +0.80% | 0% of 4 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 8 | 71% | -0.05% | -1.66 to +0.56% | 100% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 50% | +0.18% | -0.22 to +0.89% | 0% of 1 | too few (8/10) |
| monthly | PCR down · call writing · walls same · near call wall | 8 | 67% | +0.15% | -0.52 to +0.72% | 0% of 1 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 8 | 62% | -0.19% | -1.25 to +0.25% | 0% of 1 | too few (8/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 8 | 43% | -0.04% | -0.29 to +0.25% | 40% of 5 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 8 | 88% | +0.50% | -0.15 to +1.20% | 33% of 3 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% | 0% of 1 | too few (5/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 7 | 57% | +0.12% | -0.12 to +0.54% | 0% of 1 | too few (7/10) |
| weekly | PCR down · call writing · walls down · mid walls | 7 | 43% | -0.12% | -0.95 to +0.55% | 67% of 3 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 7 | 25% | -0.04% | -0.11 to +0.06% | 67% of 3 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 7 | 33% | -0.18% | -0.50 to +0.34% | 0% of 1 | too few (6/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 6 | 80% | +0.07% | -1.14 to +0.86% | 0% of 1 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.27% | -0.28 to +1.00% | 0% of 3 | too few (6/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 6 | 83% | +0.26% | -0.14 to +0.61% | 0% of 1 | too few (6/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 6 | 60% | +0.08% | -0.44 to +0.58% | 60% of 5 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 5 | 80% | +0.19% | -0.69 to +0.67% | 33% of 3 | too few (5/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 5 | 40% | -0.05% | -0.51 to +0.54% | 50% of 2 | too few (5/10) |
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
| weekly | PCR flat · put and call writing · walls up · near put wall | 4 | 25% | -0.24% | -0.62 to +0.28% | 33% of 3 | too few (4/10) |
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
| weekly | PCR up · put writing · walls down · near put wall | 2 | 50% | -0.04% | -0.16 to +0.08% |  | too few (2/10) |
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
| weekly | PCR down · put and call writing · walls up · mid walls | 2 | 50% | +0.00% | -0.01 to +0.01% | 0% of 1 | too few (2/10) |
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
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 0% | -0.49% | -0.77 to -0.17% | 100% of 3 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 33% | -0.26% | -1.17 to +1.33% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 2 | 50% | +0.03% | -0.41 to +0.46% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 2 | 100% | +0.08% | +0.08 to +0.08% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 2 | 0% | -0.25% | -0.41 to -0.09% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 0% | -0.98% | -1.01 to -0.95% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.09% | -0.09 to -0.09% |  | too few (1/10) |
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
| intraday | monthly | writers even · few weak writers | 238 | 51% | -0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 202 | 60% | +0.10% | up |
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
| day | weekly | put writers stronger · weak calls | 2 | 0% | -0.36% | too few (2/10) |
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
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 22 | 42% | -0.04% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 20 | 80% | +0.29% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 18 | 65% | +0.13% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 17 | 27% | -0.14% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 16 | 64% | +0.37% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m down | 16 | 47% | -0.44% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 16 | 100% | +0.31% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 16 | 77% | +0.28% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 15 | 33% | +0.08% | no clear direction |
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
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 3 | 0% | -0.25% | too few (2/10) |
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
| day | weekly | put writers stronger · weak calls · weekly bullish · 125m sideways | 1 | 0% | -0.09% | too few (1/10) |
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
