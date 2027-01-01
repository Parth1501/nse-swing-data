# Sensex option chain pattern log
Updated 2027-01-01 10:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 409 snapshots over 31 trading days
- 809 patterns logged; 202 different patterns so far

## Latest read (2027-01-01 10:46:00)

Sensex trend: weekly **bullish**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2027-01-07 (weekly) | 6.2 | 82260 | 1.083 | 82100 | 82000 | 85000 | ±1.32% (81176-83345) | 12.63 |
| 2027-01-28 (monthly) | 27.2 | 82251 | 0.917 | 82200 | 82000 | 82500 | ±2.69% (80042-84459) | 12.14 |

- **Weekly, last 30 min**: `PCR flat · put and call writing · walls up · near put wall`. Seen 3 times before; Sensex was up after it 33% of the time, average -0.29%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 193 times before; Sensex was up after it 62% of the time, average +0.11%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 8 times before; Sensex was up after it 29% of the time, average -0.18%. Too few outcomes (7/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 15 times before; Sensex was up after it 29% of the time, average -0.37%. Too few outcomes (14/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.41%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · mid walls`. Seen 45 times before; Sensex was up after it 70% of the time, average +0.21%. History points to a bull call debit spread, ATM to about the call wall 82500.
  - Writers: `writers even · few weak writers`. Seen 229 times before; Sensex was up after it 52% of the time, average -0.02%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 13 times before; Sensex was up after it 55% of the time, average +0.00%. Too few outcomes (11/20) to trade on.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 19 times before; Sensex was up after it 32% of the time, average -0.21%. Too few outcomes (19/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.20%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2027-01-07

Strongest call writers at 82500, strongest put writers at 82000; weakest call writers at 81500, weakest put writers at 83500. Covers 60% of near-money call OI and 62% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81100 | 3650 | 2256 | 1105.7 | 81896 | 1369.2 | 82206 | -54 | -263.4 | weak |
| Call | 81200 | 6475 | 2710 | 1134.2 | 82030 | 1286.6 | 82334 | +74 | -152.3 | weak |
| Call | 81300 | 4425 | 1497 | 960.9 | 81896 | 1202.2 | 82261 | +1 | -241.3 | weak |
| Call | 81400 | 10850 | 2829 | 893.0 | 81896 | 1145.3 | 82293 | +33 | -252.4 | weak |
| Call | 81500 | 83275 | 27294 | 851.8 | 81931 | 1068.8 | 82352 | +92 | -217.0 | weak |
| Call | 81600 | 35475 | 7205 | 777.9 | 81916 | 998.1 | 82378 | +118 | -220.2 | weak |
| Call | 81700 | 66025 | 25466 | 703.0 | 81896 | 926.0 | 82403 | +143 | -222.9 | weak |
| Call | 81800 | 101400 | 59702 | 644.9 | 81896 | 860.1 | 82445 | +185 | -215.2 | medium |
| Call | 81900 | 182325 | 141468 | 586.7 | 81896 | 794.8 | 82487 | +227 | -208.1 | medium |
| Call | 82000 | 509950 | 290532 | 534.5 | 81896 | 729.9 | 82534 | +274 | -195.4 | medium |
| Call | 82100 | 250350 | 166950 | 515.9 | 81957 | 671.6 | 82616 | +356 | -155.8 | medium |
| Call | 82200 | 294575 | 173825 | 519.1 | 82060 | 616.1 | 82719 | +459 | -97.0 | strong |
| Call | 82300 | 311150 | 255600 | 493.7 | 82114 | 562.2 | 82794 | +534 | -68.5 | strong |
| Call | 82400 | 229075 | 183475 | 403.2 | 82012 | 510.6 | 82803 | +543 | -107.4 | strong |
| Call | 82500 | 470525 | 284277 | 317.8 | 81902 | 462.6 | 82818 | +558 | -144.7 | strong |
| Call | 82600 | 181950 | 144475 | 339.1 | 82051 | 417.1 | 82939 | +679 | -77.9 | strong |
| Call | 82700 | 155000 | 87822 | 301.3 | 82045 | 375.6 | 83001 | +741 | -74.3 | strong |
| Call | 82800 | 165950 | 115200 | 271.0 | 82055 | 336.2 | 83071 | +811 | -65.2 | strong |
| Call | 82900 | 135675 | 99581 | 231.7 | 82019 | 301.2 | 83132 | +872 | -69.5 | strong |
| Call | 83000 | 455100 | 206347 | 177.8 | 81918 | 268.1 | 83178 | +918 | -90.4 | strong |
| Call | 83100 | 89350 | 68800 | 184.0 | 82034 | 238.9 | 83284 | +1024 | -55.0 | strong |
| Call | 83200 | 163975 | 93375 | 160.0 | 82024 | 210.2 | 83360 | +1100 | -50.2 | strong |
| Call | 83300 | 108850 | 79075 | 149.0 | 82072 | 186.1 | 83449 | +1189 | -37.0 | strong |
| Call | 83400 | 95375 | 72200 | 123.0 | 82028 | 164.2 | 83523 | +1263 | -41.2 | strong |
| Put | 81100 | 106150 | 74775 | 190.0 | 82031 | 145.6 | 80910 | +1350 | +44.4 | strong |
| Put | 81200 | 134825 | 103475 | 224.6 | 81976 | 163.8 | 80975 | +1285 | +60.8 | strong |
| Put | 81300 | 134300 | 104675 | 242.5 | 82010 | 184.1 | 81057 | +1203 | +58.4 | strong |
| Put | 81400 | 154000 | 103000 | 280.6 | 81967 | 206.7 | 81119 | +1141 | +73.9 | strong |
| Put | 81500 | 467800 | 271261 | 329.5 | 81901 | 232.2 | 81170 | +1090 | +97.3 | strong |
| Put | 81600 | 212650 | 152325 | 335.8 | 82002 | 258.6 | 81264 | +996 | +77.2 | strong |
| Put | 81700 | 278225 | 156150 | 367.1 | 82015 | 287.9 | 81333 | +927 | +79.1 | strong |
| Put | 81800 | 357725 | 270900 | 419.2 | 81974 | 320.6 | 81381 | +879 | +98.7 | strong |
| Put | 81900 | 470125 | 407200 | 484.3 | 81915 | 354.8 | 81416 | +844 | +129.5 | strong |
| Put | 82000 | 906675 | 564900 | 499.4 | 81993 | 393.2 | 81501 | +760 | +106.2 | strong |
| Put | 82100 | 321575 | 242950 | 510.2 | 82080 | 433.4 | 81590 | +670 | +76.8 | strong |
| Put | 82200 | 344325 | 263500 | 514.4 | 82176 | 475.9 | 81686 | +575 | +38.5 | strong |
| Put | 82300 | 211525 | 151700 | 569.8 | 82159 | 522.3 | 81730 | +530 | +47.5 | strong |
| Put | 82400 | 101350 | 73400 | 629.0 | 82148 | 572.6 | 81771 | +489 | +56.3 | strong |
| Put | 82500 | 214500 | 96125 | 701.6 | 82120 | 624.2 | 81798 | +462 | +77.4 | strong |
| Put | 82600 | 59450 | 38175 | 729.2 | 82171 | 672.8 | 81871 | +389 | +56.4 | strong |
| Put | 82700 | 59025 | 44275 | 761.3 | 82223 | 737.4 | 81939 | +321 | +23.9 | medium |
| Put | 82800 | 31200 | 7900 | 827.0 | 82217 | 800.4 | 81973 | +287 | +26.6 | medium |
| Put | 82900 | 11775 | 2700 | 867.0 | 82252 | 861.9 | 82033 | +227 | +5.2 | medium |
| Put | 83000 | 122375 | 16500 | 979.5 | 82187 | 928.8 | 82020 | +240 | +50.7 | medium |
| Put | 83100 | 6825 | 1925 | 1029.6 | 82214 | 1001.3 | 82070 | +190 | +28.3 | medium |
| Put | 83200 | 7950 | 2600 | 1100.2 | 82221 | 1074.8 | 82100 | +160 | +25.4 | weak |
| Put | 83300 | 4050 | 375 | 1145.2 | 82242 | 1150.5 | 82155 | +105 | -5.2 | weak |
| Put | 83400 | 2450 | 175 | 1235.2 | 82260 | 1235.2 | 82165 | +95 | +0.0 | weak |

## Strong vs weak writers, monthly 2027-01-28

Strongest call writers at 82500, strongest put writers at 82000; weakest call writers at -, weakest put writers at 84500. Covers 88% of near-money call OI and 91% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81100 | 225 | 225 | 1996.7 | 81991 | 1996.7 | 83097 | +846 | +0.0 | strong |
| Call | 81200 | 375 | 375 | 1853.7 | 81900 | 1853.7 | 83054 | +803 | +0.0 | strong |
| Call | 81300 | 600 | 600 | 1791.4 | 81944 | 1945.0 | 83091 | +841 | -153.6 | strong |
| Call | 81400 | 600 | 600 | 1755.2 | 81900 | 1755.2 | 83155 | +904 | +0.0 | strong |
| Call | 81500 | 2650 | 2650 | 1704.2 | 81914 | 1825.4 | 83204 | +954 | -121.2 | strong |
| Call | 81600 | 475 | 475 | 1601.7 | 81900 | 1601.7 | 83202 | +951 | +0.0 | strong |
| Call | 81700 | 2300 | 2300 | 1536.0 | 81906 | 1626.5 | 83236 | +985 | -90.4 | strong |
| Call | 81800 | 3525 | 3525 | 1519.6 | 81943 | 1650.0 | 83320 | +1069 | -130.4 | strong |
| Call | 81900 | 2950 | 2950 | 1390.9 | 81839 | 1575.5 | 83291 | +1040 | -184.6 | strong |
| Call | 82000 | 21125 | 21125 | 1510.4 | 82062 | 1510.0 | 83510 | +1260 | +0.4 | strong |
| Call | 82100 | 2850 | 2850 | 1318.1 | 81842 | 1439.8 | 83418 | +1167 | -121.7 | strong |
| Call | 82200 | 5825 | 5825 | 1312.1 | 81955 | 1416.8 | 83512 | +1261 | -104.7 | strong |
| Call | 82300 | 2950 | 2903 | 1221.5 | 81877 | 1272.0 | 83522 | +1271 | -50.5 | strong |
| Call | 82400 | 2900 | 2886 | 1183.0 | 81916 | 1259.2 | 83583 | +1332 | -76.2 | strong |
| Call | 82500 | 24475 | 22623 | 1153.5 | 81905 | 1230.0 | 83654 | +1403 | -76.5 | strong |
| Call | 82600 | 2625 | 2612 | 1151.1 | 82048 | 1140.0 | 83751 | +1500 | +11.1 | strong |
| Call | 82700 | 2150 | 1895 | 1155.8 | 82150 | 1091.7 | 83856 | +1605 | +64.1 | strong |
| Call | 82800 | 1875 | 1175 | 1091.2 | 82112 | 1069.7 | 83891 | +1640 | +21.5 | strong |
| Call | 82900 | 1900 | 1104 | 1051.0 | 82203 | 997.8 | 83951 | +1700 | +53.2 | strong |
| Call | 83000 | 19750 | 14249 | 967.6 | 82032 | 983.0 | 83968 | +1717 | -15.4 | strong |
| Call | 83100 | 1100 | 411 | 1034.3 | 82212 | 927.3 | 84134 | +1884 | +107.0 | strong |
| Call | 83200 | 1625 | 927 | 960.5 | 82128 | 758.1 | 84160 | +1910 | +202.3 | strong |
| Call | 83300 | 1475 | 450 | 942.6 | 82193 | 883.2 | 84243 | +1992 | +59.4 | strong |
| Call | 83400 | 1050 | 425 | 854.2 | 82112 | 698.4 | 84254 | +2003 | +155.8 | strong |
| Put | 81100 | 2150 | 2150 | 546.8 | 82169 | 624.2 | 80553 | +1698 | -77.4 | strong |
| Put | 81200 | 2750 | 2750 | 606.2 | 82036 | 569.2 | 80594 | +1657 | +37.0 | strong |
| Put | 81300 | 1650 | 1650 | 720.5 | 81892 | 674.7 | 80580 | +1671 | +45.8 | strong |
| Put | 81400 | 925 | 925 | 664.5 | 82066 | 722.8 | 80736 | +1515 | -58.3 | strong |
| Put | 81500 | 5150 | 5150 | 753.1 | 81978 | 653.3 | 80747 | +1504 | +99.8 | strong |
| Put | 81600 | 1600 | 1600 | 781.2 | 81908 | 679.2 | 80819 | +1432 | +102.0 | strong |
| Put | 81700 | 1925 | 1925 | 812.8 | 81947 | 748.6 | 80887 | +1364 | +64.2 | strong |
| Put | 81800 | 2250 | 2250 | 848.0 | 82027 | 738.3 | 80952 | +1299 | +109.7 | strong |
| Put | 81900 | 2450 | 2450 | 803.1 | 82297 | 795.0 | 81097 | +1154 | +8.1 | strong |
| Put | 82000 | 30100 | 29520 | 875.8 | 82101 | 820.0 | 81124 | +1126 | +55.8 | strong |
| Put | 82100 | 1075 | 1075 | 870.0 | 82285 | 850.0 | 81230 | +1021 | +19.9 | strong |
| Put | 82200 | 1025 | 1014 | 962.8 | 82174 | 916.1 | 81237 | +1014 | +46.6 | strong |
| Put | 82300 | 975 | 975 | 1042.2 | 82030 | 936.6 | 81258 | +993 | +105.6 | strong |
| Put | 82400 | 3850 | 3604 | 1102.7 | 81985 | 990.0 | 81297 | +953 | +112.7 | strong |
| Put | 82500 | 13025 | 11807 | 1117.8 | 82008 | 1026.4 | 81382 | +868 | +91.3 | strong |
| Put | 82600 | 1000 | 985 | 1061.1 | 82079 | 1129.9 | 81539 | +712 | -68.8 | strong |
| Put | 82700 | 1125 | 1097 | 1133.5 | 82184 | 1110.0 | 81567 | +684 | +23.5 | strong |
| Put | 82800 | 1050 | 1019 | 1231.2 | 82067 | 1309.5 | 81569 | +682 | -78.3 | strong |
| Put | 82900 | 950 | 924 | 1211.0 | 82295 | 1364.8 | 81689 | +562 | -153.8 | strong |
| Put | 83000 | 13650 | 10896 | 1307.4 | 82217 | 1252.1 | 81693 | +558 | +55.3 | strong |
| Put | 83100 | 1425 | 1385 | 1226.4 | 82451 | 994.2 | 81874 | +377 | +232.2 | strong |
| Put | 83200 | 450 | 431 | 1200.8 | 82530 | 1024.0 | 81999 | +252 | +176.8 | medium |
| Put | 83300 | 400 | 337 | 1511.5 | 82091 | 1475.3 | 81789 | +462 | +36.2 | strong |
| Put | 83400 | 700 | 654 | 1507.4 | 82200 | 1661.6 | 81893 | +358 | -154.2 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 46 | 70% | +0.21% | -0.56 to +0.97% | 0% of 1 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% | 0% of 1 | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 25 | 50% | +0.00% | -1.29 to +1.17% | 0% of 1 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 25 | 44% | -0.04% | -1.25 to +0.82% | 20% of 5 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 23 | 70% | -0.04% | -0.94 to +0.47% | 0% of 1 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 19 | 47% | -0.04% | -0.69 to +1.20% | 0% of 1 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · near call wall | 16 | 67% | -0.01% | -0.32 to +0.24% | 50% of 4 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 15 | 86% | +0.13% | -0.40 to +0.65% | 50% of 6 | up |
| weekly | PCR flat · quiet OI · walls same · mid walls | 15 | 0% | -0.16% | -0.22 to -0.10% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put writing · walls same · mid walls | 15 | 53% | +0.06% | -0.64 to +0.97% | 50% of 6 | no clear direction |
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
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 50% | +0.19% | -0.22 to +0.89% | 0% of 1 | too few (8/10) |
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
| monthly | PCR down · put and call writing · walls up · near put wall | 6 | 80% | +0.09% | -1.14 to +0.86% | 0% of 1 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 6 | 60% | +0.08% | -0.44 to +0.58% | 60% of 5 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 5 | 80% | +0.19% | -0.69 to +0.67% | 33% of 3 | too few (5/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 5 | 60% | +0.16% | -0.31 to +1.08% | 25% of 4 | too few (5/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 5 | 50% | -0.16% | -0.51 to +0.07% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 5 | 40% | +0.10% | -0.21 to +0.61% | 0% of 1 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 75% | +0.09% | -0.25 to +0.32% | 33% of 3 | too few (4/10) |
| monthly | PCR up · put writing · walls same · near call wall | 5 | 100% | +0.13% | +0.05 to +0.31% | 0% of 1 | too few (5/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 5 | 33% | -0.19% | -0.69 to +0.13% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 5 | 100% | +0.34% | +0.05 to +0.61% | 0% of 1 | too few (5/10) |
| monthly | PCR up · put writing · walls same · mid walls | 4 | 75% | +0.15% | -0.22 to +0.54% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 4 | 50% | -0.15% | -1.42 to +0.82% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 4 | 50% | -0.03% | -0.51 to +0.54% | 50% of 2 | too few (4/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 4 | 67% | +0.02% | -0.22 to +0.17% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 4 | 50% | -0.02% | -0.10 to +0.06% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 4 | 33% | -0.29% | -0.62 to +0.28% | 33% of 3 | too few (3/10) |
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
| weekly | PCR down · put and call writing · walls up · mid walls | 2 | 50% | +0.05% | -0.01 to +0.11% | 0% of 1 | too few (2/10) |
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
| weekly | PCR up · put and call writing · walls up · near put wall | 2 | 50% | -0.20% | -0.41 to +0.00% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 0% | -0.98% | -1.01 to -0.95% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.00% | +0.00 to +0.00% |  | too few (1/10) |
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
| intraday | monthly | writers even · few weak writers | 230 | 52% | -0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 194 | 62% | +0.11% | up |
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
| day | monthly | writers even · few weak writers | 20 | 32% | -0.21% | no clear direction |
| day | weekly | writers even · few weak writers | 16 | 29% | -0.37% | no clear direction |
| day | monthly | call writers stronger · weak puts | 7 | 83% | +0.33% | too few (6/10) |
| day | weekly | call writers stronger · weak puts | 3 | 100% | +0.73% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.18% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | put writers stronger · weak calls | 2 | 50% | -0.32% | too few (2/10) |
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
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 16 | 100% | +0.31% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 16 | 77% | +0.28% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 15 | 33% | +0.08% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 14 | 55% | +0.00% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 13 | 75% | +0.05% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 13 | 8% | -0.20% | down |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m down | 11 | 100% | +0.26% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 10 | 38% | -0.12% | too few (8/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 9 | 29% | -0.18% | too few (7/10) |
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
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 3 | 50% | -0.20% | too few (2/10) |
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
| day | weekly | put writers stronger · weak calls · weekly bullish · 125m sideways | 1 | 100% | +0.00% | too few (1/10) |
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
