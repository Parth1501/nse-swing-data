# Sensex option chain pattern log
Updated 2026-11-30 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 87 snapshots over 8 trading days
- 170 patterns logged; 79 different patterns so far

## Latest read (2026-11-30 09:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 3.2 | 84138 | 0.723 | 84000 | 84000 | 86000 | ±1.43% (82931-85346) | 19.12 |
| 2026-12-31 (monthly) | 31.2 | 84138 | 1.006 | 84500 | 84000 | 84500 | ±3.34% (81325-86952) | 14.18 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls same · near put wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.90%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 47 times before; Sensex was up after it 60% of the time, average +0.02%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 18 times before; Sensex was up after it 67% of the time, average +0.02%. Too few outcomes (3/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.17%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 100% of the time, average +1.82%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR up · put writing · walls same · near put wall`. Seen 12 times before; Sensex was up after it 36% of the time, average -0.30%. Too few outcomes (11/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 55 times before; Sensex was up after it 56% of the time, average -0.07%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 14 times before; Sensex was up after it 38% of the time, average -0.15%. Too few outcomes (13/20) to trade on.
- **Monthly, today vs previous day**: `PCR down · put writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 5 times before; Sensex was up after it 60% of the time, average -0.09%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 100% of the time, average +0.96%. Too few outcomes (1/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 83500, weakest put writers at 85500. Covers 78% of near-money call OI and 82% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82900 | 11400 | 9095 | 1191.4 | 83722 | 1471.8 | 84091 | -47 | -280.4 | weak |
| Call | 83000 | 59560 | 29105 | 1103.0 | 83665 | 1391.5 | 84103 | -35 | -288.5 | weak |
| Call | 83100 | 16600 | 14578 | 987.5 | 83610 | 1332.2 | 84087 | -51 | -344.7 | weak |
| Call | 83200 | 32600 | 26769 | 853.5 | 83488 | 1243.8 | 84054 | -85 | -390.3 | weak |
| Call | 83300 | 69460 | 67299 | 762.0 | 83426 | 1161.7 | 84062 | -76 | -399.7 | weak |
| Call | 83400 | 91540 | 89311 | 761.2 | 83514 | 1103.4 | 84161 | +23 | -342.2 | weak |
| Call | 83500 | 201780 | 171189 | 778.6 | 83647 | 1028.0 | 84279 | +140 | -249.5 | weak |
| Call | 83600 | 131520 | 127638 | 722.9 | 83643 | 965.5 | 84323 | +184 | -242.7 | weak |
| Call | 83700 | 147560 | 139907 | 715.2 | 83719 | 897.2 | 84415 | +277 | -182.0 | medium |
| Call | 83800 | 147080 | 133662 | 703.5 | 83787 | 835.1 | 84504 | +365 | -131.6 | medium |
| Call | 83900 | 174800 | 145899 | 719.7 | 83892 | 778.1 | 84620 | +481 | -58.4 | strong |
| Call | 84000 | 797940 | 577231 | 688.6 | 83926 | 719.5 | 84689 | +550 | -30.8 | strong |
| Call | 84100 | 364160 | 310873 | 704.2 | 84086 | 665.5 | 84804 | +666 | +38.6 | strong |
| Call | 84200 | 445020 | 395267 | 655.4 | 84083 | 611.8 | 84855 | +717 | +43.6 | strong |
| Call | 84300 | 359040 | 232863 | 589.0 | 83988 | 563.5 | 84889 | +751 | +25.5 | strong |
| Call | 84400 | 197440 | 129694 | 496.3 | 83856 | 517.9 | 84896 | +758 | -21.6 | strong |
| Call | 84500 | 579860 | 376447 | 475.3 | 83936 | 474.8 | 84975 | +837 | +0.5 | strong |
| Call | 84600 | 190680 | 153592 | 446.3 | 83975 | 433.1 | 85046 | +908 | +13.1 | strong |
| Call | 84700 | 204700 | 179728 | 409.8 | 84049 | 394.9 | 85110 | +971 | +15.0 | strong |
| Call | 84800 | 185660 | 164053 | 373.9 | 83997 | 359.2 | 85174 | +1036 | +14.8 | strong |
| Call | 84900 | 151480 | 133794 | 335.1 | 83985 | 326.1 | 85235 | +1097 | +9.0 | strong |
| Call | 85000 | 541960 | 383298 | 325.5 | 83919 | 295.1 | 85325 | +1187 | +30.4 | strong |
| Call | 85100 | 131700 | 115702 | 278.9 | 83927 | 265.6 | 85379 | +1240 | +13.3 | strong |
| Call | 85200 | 126360 | 112215 | 272.4 | 84008 | 240.2 | 85472 | +1334 | +32.2 | strong |
| Call | 85300 | 125880 | 102417 | 245.1 | 84027 | 215.4 | 85545 | +1407 | +29.7 | strong |
| Call | 85400 | 94800 | 77460 | 223.9 | 84053 | 193.6 | 85624 | +1485 | +30.4 | strong |
| Put | 82900 | 113800 | 105958 | 236.6 | 84050 | 164.7 | 82663 | +1475 | +72.0 | strong |
| Put | 83000 | 372380 | 283287 | 237.1 | 84123 | 184.2 | 82763 | +1376 | +53.0 | strong |
| Put | 83100 | 100720 | 89954 | 260.1 | 84108 | 205.6 | 82840 | +1298 | +54.5 | strong |
| Put | 83200 | 111480 | 95209 | 342.3 | 83993 | 228.4 | 82858 | +1281 | +113.9 | strong |
| Put | 83300 | 130660 | 122591 | 466.5 | 83835 | 253.4 | 82834 | +1305 | +213.1 | strong |
| Put | 83400 | 126000 | 114165 | 431.0 | 83946 | 281.0 | 82969 | +1169 | +150.0 | strong |
| Put | 83500 | 367780 | 302128 | 425.5 | 84007 | 311.1 | 83075 | +1064 | +114.4 | strong |
| Put | 83600 | 151340 | 140972 | 589.7 | 83831 | 344.1 | 83010 | +1128 | +245.7 | strong |
| Put | 83700 | 138700 | 125601 | 546.1 | 83975 | 378.4 | 83154 | +985 | +167.7 | strong |
| Put | 83800 | 166920 | 151688 | 494.5 | 84077 | 416.6 | 83306 | +833 | +77.9 | strong |
| Put | 83900 | 236420 | 208663 | 515.8 | 84099 | 455.0 | 83384 | +754 | +60.8 | strong |
| Put | 84000 | 921640 | 764531 | 536.7 | 84130 | 499.7 | 83463 | +675 | +37.0 | strong |
| Put | 84100 | 447180 | 420980 | 571.0 | 84126 | 541.6 | 83529 | +610 | +29.4 | strong |
| Put | 84200 | 277920 | 258515 | 631.0 | 84129 | 590.5 | 83569 | +569 | +40.4 | strong |
| Put | 84300 | 150400 | 106854 | 675.0 | 84127 | 640.5 | 83625 | +513 | +34.4 | strong |
| Put | 84400 | 73780 | 38463 | 748.3 | 84128 | 694.6 | 83652 | +487 | +53.7 | strong |
| Put | 84500 | 158680 | 76878 | 775.7 | 84117 | 752.3 | 83724 | +414 | +23.4 | strong |
| Put | 84600 | 26000 | 17620 | 886.7 | 84111 | 812.2 | 83713 | +425 | +74.4 | strong |
| Put | 84700 | 15660 | 10448 | 936.1 | 84111 | 874.3 | 83764 | +375 | +61.9 | medium |
| Put | 84800 | 15740 | 10737 | 1050.9 | 84107 | 937.2 | 83749 | +389 | +113.6 | strong |
| Put | 84900 | 9180 | 5289 | 1150.1 | 84057 | 1012.0 | 83750 | +389 | +138.1 | strong |
| Put | 85000 | 39380 | 19063 | 1141.5 | 84109 | 1078.8 | 83858 | +280 | +62.7 | medium |
| Put | 85100 | 5660 | 1519 | 1173.5 | 84134 | 1153.5 | 83927 | +212 | +19.9 | medium |
| Put | 85200 | 3980 | 1137 | 1352.3 | 84086 | 1219.4 | 83848 | +291 | +132.9 | medium |
| Put | 85300 | 17480 | 402 | 1561.0 | 83966 | 1298.8 | 83739 | +400 | +262.3 | strong |
| Put | 85400 | 1700 | 19 | 1935.0 | 83422 | 1372.1 | 83465 | +673 | +562.9 | strong |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 82200, weakest put writers at 86500. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82900 | 220 | 186 | 1609.0 | 82444 | 2407.8 | 84509 | +371 | -798.9 | medium |
| Call | 83000 | 4420 | 4320 | 2180.2 | 83615 | 2384.8 | 85180 | +1042 | -204.6 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +588 | -663.0 | strong |
| Call | 83200 | 460 | 374 | 1599.7 | 82751 | 2616.2 | 84800 | +661 | -1016.5 | strong |
| Call | 83300 | 460 | 460 | 1771.3 | 83302 | 1995.1 | 85071 | +933 | -223.8 | strong |
| Call | 83400 | 600 | 592 | 1621.0 | 83275 | 1662.0 | 85021 | +883 | -41.0 | strong |
| Call | 83500 | 8660 | 8592 | 2067.1 | 83826 | 2020.5 | 85567 | +1429 | +46.6 | strong |
| Call | 83600 | 700 | 700 | 1790.5 | 83671 | 1968.2 | 85390 | +1252 | -177.7 | strong |
| Call | 83700 | 860 | 860 | 1622.7 | 83374 | 1940.0 | 85323 | +1184 | -317.3 | strong |
| Call | 83800 | 560 | 560 | 1540.0 | 83472 | 1784.6 | 85340 | +1202 | -244.6 | strong |
| Call | 83900 | 680 | 663 | 1490.7 | 83446 | 1373.4 | 85391 | +1252 | +117.3 | strong |
| Call | 84000 | 19940 | 19940 | 1662.8 | 83755 | 1716.3 | 85663 | +1524 | -53.5 | strong |
| Call | 84100 | 620 | 620 | 1578.7 | 83736 | 1600.7 | 85679 | +1540 | -22.0 | strong |
| Call | 84200 | 540 | 536 | 1488.9 | 83645 | 1241.3 | 85689 | +1550 | +247.6 | strong |
| Call | 84300 | 540 | 540 | 1584.1 | 83949 | 1450.0 | 85884 | +1746 | +134.1 | strong |
| Call | 84400 | 660 | 660 | 1446.4 | 83733 | 1482.0 | 85846 | +1708 | -35.6 | strong |
| Call | 84500 | 34540 | 34540 | 1369.0 | 83775 | 1449.9 | 85869 | +1731 | -80.9 | strong |
| Call | 84600 | 580 | 580 | 1371.6 | 83791 | 1312.5 | 85972 | +1833 | +59.1 | strong |
| Call | 84700 | 540 | 540 | 1261.7 | 83626 | 1278.6 | 85962 | +1823 | -16.9 | strong |
| Call | 84800 | 320 | 320 | 1243.1 | 83586 | 1000.2 | 86043 | +1905 | +242.8 | strong |
| Call | 84900 | 520 | 520 | 1163.7 | 83518 | 1194.5 | 86064 | +1925 | -30.9 | strong |
| Call | 85000 | 15900 | 15900 | 1257.8 | 83927 | 1195.0 | 86258 | +2119 | +62.8 | strong |
| Call | 85100 | 440 | 440 | 943.3 | 83294 | 882.9 | 86043 | +1905 | +60.4 | strong |
| Call | 85200 | 500 | 500 | 980.2 | 83498 | 1056.9 | 86180 | +2042 | -76.7 | strong |
| Call | 85300 | 200 | 200 | 1003.2 | 83797 | 1019.5 | 86303 | +2165 | -16.3 | strong |
| Call | 85400 | 680 | 680 | 854.2 | 83301 | 945.9 | 86254 | +2116 | -91.7 | strong |
| Put | 82900 | 160 | 160 | 1015.8 | 83805 | 1034.0 | 81884 | +2254 | -18.1 | strong |
| Put | 83000 | 10900 | 10523 | 1075.8 | 83770 | 793.0 | 81924 | +2214 | +282.8 | strong |
| Put | 83100 | 140 | 140 | 1134.3 | 83624 | 1164.0 | 81966 | +2173 | -29.6 | strong |
| Put | 83200 | 460 | 460 | 1379.9 | 83227 | 984.0 | 81820 | +2318 | +395.9 | strong |
| Put | 83300 | 340 | 340 | 1447.4 | 83169 | 1236.8 | 81853 | +2286 | +210.6 | strong |
| Put | 83400 | 740 | 740 | 1367.2 | 83446 | 896.8 | 82033 | +2106 | +470.4 | strong |
| Put | 83500 | 8620 | 8362 | 1210.2 | 83857 | 952.4 | 82290 | +1849 | +257.9 | strong |
| Put | 83600 | 1060 | 1060 | 1487.1 | 83378 | 1009.1 | 82113 | +2026 | +477.9 | strong |
| Put | 83700 | 620 | 620 | 1552.3 | 83332 | 1080.0 | 82148 | +1991 | +472.4 | strong |
| Put | 83800 | 880 | 880 | 1465.3 | 83587 | 1075.0 | 82335 | +1804 | +390.3 | strong |
| Put | 83900 | 420 | 410 | 1486.8 | 83624 | 1521.7 | 82413 | +1725 | -34.8 | strong |
| Put | 84000 | 19540 | 19540 | 1343.8 | 83953 | 1145.0 | 82656 | +1482 | +198.8 | strong |
| Put | 84100 | 1480 | 1480 | 1462.4 | 83870 | 1212.4 | 82638 | +1501 | +250.0 | strong |
| Put | 84200 | 1800 | 1800 | 1346.9 | 84036 | 1185.0 | 82853 | +1285 | +161.9 | strong |
| Put | 84300 | 1140 | 1140 | 1572.5 | 83837 | 1320.0 | 82728 | +1411 | +252.4 | strong |
| Put | 84400 | 1720 | 1720 | 1693.5 | 83714 | 1303.6 | 82707 | +1432 | +389.9 | strong |
| Put | 84500 | 32840 | 32840 | 1650.9 | 83775 | 1354.0 | 82849 | +1289 | +297.0 | strong |
| Put | 84600 | 940 | 940 | 1691.8 | 83913 | 1458.4 | 82908 | +1230 | +233.4 | strong |
| Put | 84700 | 780 | 780 | 1645.8 | 84081 | 1584.2 | 83054 | +1084 | +61.6 | strong |
| Put | 84800 | 900 | 900 | 1628.9 | 84205 | 1530.0 | 83171 | +967 | +98.9 | strong |
| Put | 84900 | 880 | 880 | 2233.8 | 83202 | 2076.7 | 82666 | +1472 | +157.2 | strong |
| Put | 85000 | 14460 | 14460 | 1752.1 | 84043 | 1597.8 | 83248 | +891 | +154.4 | strong |
| Put | 85100 | 460 | 460 | 1963.2 | 83799 | 2111.7 | 83137 | +1002 | -148.5 | strong |
| Put | 85200 | 800 | 800 | 2068.4 | 83754 | 1680.0 | 83132 | +1007 | +388.4 | strong |
| Put | 85300 | 1180 | 1180 | 2062.3 | 83810 | 1813.7 | 83238 | +901 | +248.6 | strong |
| Put | 85400 | 740 | 740 | 1863.8 | 84101 | 1822.5 | 83536 | +602 | +41.4 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 13 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put writing · walls same · near put wall | 13 | 36% | -0.30% | -1.29 to +0.23% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 12 | 64% | -0.16% | -0.94 to +0.16% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 3 | 0% | -0.46% | -0.80 to -0.08% | 100% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 3 | 33% | -0.61% | -0.94 to +0.01% |  | too few (3/10) |
| weekly | PCR up · put writing · walls same · mid walls | 3 | 0% | -0.36% | -0.64 to -0.21% | 100% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 50% | -0.24% | -1.15 to +0.66% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 3 | 100% | +0.65% | +0.11 to +0.97% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 3 | 0% | -0.38% | -0.44 to -0.32% |  | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 2 | 0% | -0.33% | -0.40 to -0.26% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.90% | +0.90 to +0.90% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near put wall | 2 | 100% | +0.13% | +0.03 to +0.22% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 2 | 50% | -0.45% | -1.14 to +0.23% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 0% | -0.70% | -0.70 to -0.70% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 0% | -0.95% | -0.95 to -0.95% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 1 | 100% | +0.25% | +0.25 to +0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +0.96% | +0.96 to +0.96% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 56 | 56% | -0.07% | no clear direction |
| intraday | weekly | writers even · few weak writers | 48 | 60% | +0.02% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers | 16 | 20% | -0.38% | down |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 6 | 17% | +0.06% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | writers even · weak puts | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls | 1 | 0% | -0.50% | too few (1/10) |
| day | monthly | writers even · few weak writers | 6 | 60% | -0.09% | too few (5/10) |
| day | weekly | writers even · few weak writers | 5 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +0.96% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 41 | 62% | -0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 29 | 59% | +0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 19 | 67% | +0.02% | too few (3/10) |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 15 | 38% | -0.15% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 10 | 22% | -0.23% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 4 | 0% | -0.21% | too few (4/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.35% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 100% | +1.82% | too few (1/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +0.96% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +0.96% | too few (1/10) |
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
