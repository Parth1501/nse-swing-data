# Sensex option chain pattern log
Updated 2026-12-11 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 203 snapshots over 16 trading days
- 400 patterns logged; 141 different patterns so far

## Latest read (2026-12-11 12:46:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 6.1 | 84247 | 1.108 | 84000 | 84000 | 86500 | ±1.59% (82910-85584) | 15.23 |
| 2026-12-31 (monthly) | 20.1 | 84248 | 1.07 | 84500 | 84000 | 84500 | ±2.5% (82141-86355) | 13.16 |

- **Weekly, last 30 min**: `PCR up · put writing · walls up · near put wall`. Seen 4 times before; Sensex was up after it 50% of the time, average +0.16%. Too few outcomes (4/20) to trade on.
  - Writers: `put writers stronger · few weak writers`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.09%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `put writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.08%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · unwinding · walls up · mid walls`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.34%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 149 times before; Sensex was up after it 54% of the time, average +0.02%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 6 times before; Sensex was up after it 40% of the time, average -0.06%. Too few outcomes (5/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · put writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 12 times before; Sensex was up after it 42% of the time, average -0.13%. Too few outcomes (12/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.31%. Too few outcomes (1/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 86500, strongest put writers at 83000; weakest call writers at 83500, weakest put writers at 85500. Covers 59% of near-money call OI and 69% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83000 | 50440 | 18599 | 1231.3 | 83812 | 1579.1 | 84231 | -16 | -347.8 | weak |
| Call | 83100 | 8660 | 7959 | 1138.1 | 83775 | 1500.0 | 84238 | -9 | -361.9 | weak |
| Call | 83200 | 10280 | 9019 | 1086.1 | 83794 | 1427.4 | 84286 | +39 | -341.3 | weak |
| Call | 83300 | 16580 | 14156 | 1035.0 | 83812 | 1350.0 | 84335 | +88 | -315.0 | weak |
| Call | 83400 | 59040 | 55768 | 996.8 | 83856 | 1256.5 | 84397 | +150 | -259.7 | weak |
| Call | 83500 | 132560 | 117174 | 931.1 | 83849 | 1196.3 | 84431 | +184 | -265.2 | weak |
| Call | 83600 | 111540 | 107987 | 814.8 | 83755 | 1125.1 | 84415 | +168 | -310.3 | weak |
| Call | 83700 | 150340 | 145007 | 750.3 | 83737 | 1058.5 | 84450 | +203 | -308.2 | medium |
| Call | 83800 | 204860 | 186061 | 718.4 | 83778 | 997.8 | 84518 | +271 | -279.4 | medium |
| Call | 83900 | 248800 | 195278 | 661.3 | 83766 | 930.4 | 84561 | +314 | -269.1 | medium |
| Call | 84000 | 564140 | 204155 | 611.0 | 83759 | 870.1 | 84611 | +364 | -259.1 | medium |
| Call | 84100 | 170040 | 89163 | 577.4 | 83783 | 810.0 | 84677 | +430 | -232.6 | strong |
| Call | 84200 | 178220 | 117421 | 616.0 | 83962 | 753.9 | 84816 | +569 | -137.9 | strong |
| Call | 84300 | 166420 | 85723 | 556.2 | 83934 | 696.6 | 84856 | +609 | -140.4 | strong |
| Call | 84400 | 154340 | 60542 | 496.5 | 83892 | 646.4 | 84896 | +649 | -149.9 | strong |
| Call | 84500 | 401320 | 130424 | 412.1 | 83781 | 597.1 | 84912 | +665 | -185.0 | strong |
| Call | 84600 | 149660 | 84711 | 378.2 | 83791 | 550.0 | 84978 | +731 | -171.7 | strong |
| Call | 84700 | 115080 | 69147 | 330.5 | 83747 | 504.7 | 85031 | +784 | -174.2 | strong |
| Call | 84800 | 123620 | 88248 | 302.4 | 83748 | 462.9 | 85102 | +855 | -160.5 | strong |
| Call | 84900 | 97040 | 61528 | 291.4 | 83804 | 422.9 | 85191 | +944 | -131.5 | strong |
| Call | 85000 | 419320 | 161971 | 258.3 | 83787 | 384.3 | 85258 | +1011 | -126.0 | strong |
| Call | 85100 | 69220 | 41500 | 233.8 | 83794 | 349.6 | 85334 | +1087 | -115.8 | strong |
| Call | 85200 | 91460 | 56836 | 224.9 | 83848 | 315.8 | 85425 | +1178 | -90.8 | strong |
| Call | 85300 | 69140 | 49811 | 185.6 | 83770 | 287.5 | 85486 | +1239 | -101.9 | strong |
| Call | 85400 | 114740 | 66421 | 172.3 | 83797 | 255.0 | 85572 | +1325 | -82.7 | strong |
| Call | 85500 | 345560 | 215538 | 154.6 | 83791 | 232.1 | 85655 | +1408 | -77.4 | strong |
| Put | 83000 | 632000 | 413822 | 318.1 | 83901 | 210.8 | 82682 | +1565 | +107.4 | strong |
| Put | 83100 | 168880 | 153340 | 374.3 | 83839 | 231.2 | 82726 | +1521 | +143.1 | strong |
| Put | 83200 | 222260 | 207141 | 408.7 | 83825 | 252.1 | 82791 | +1456 | +156.6 | strong |
| Put | 83300 | 217540 | 202580 | 411.8 | 83909 | 277.2 | 82888 | +1359 | +134.6 | strong |
| Put | 83400 | 220200 | 200418 | 476.9 | 83844 | 303.4 | 82923 | +1324 | +173.5 | strong |
| Put | 83500 | 492500 | 396016 | 515.4 | 83847 | 330.9 | 82985 | +1262 | +184.4 | strong |
| Put | 83600 | 331140 | 293427 | 564.0 | 83813 | 359.1 | 83036 | +1211 | +204.9 | strong |
| Put | 83700 | 359940 | 328144 | 602.4 | 83812 | 390.6 | 83098 | +1149 | +211.7 | strong |
| Put | 83800 | 354820 | 317977 | 612.1 | 83879 | 424.9 | 83188 | +1059 | +187.2 | strong |
| Put | 83900 | 272520 | 230767 | 635.9 | 83916 | 460.4 | 83264 | +983 | +175.5 | strong |
| Put | 84000 | 697440 | 345930 | 570.0 | 84112 | 500.1 | 83430 | +817 | +69.8 | strong |
| Put | 84100 | 160280 | 100444 | 588.7 | 84161 | 541.9 | 83511 | +736 | +46.8 | strong |
| Put | 84200 | 132080 | 102444 | 633.4 | 84164 | 583.2 | 83567 | +680 | +50.2 | strong |
| Put | 84300 | 88460 | 39233 | 663.5 | 84194 | 630.6 | 83637 | +610 | +32.9 | strong |
| Put | 84400 | 56380 | 33049 | 760.5 | 84124 | 679.7 | 83640 | +607 | +80.8 | strong |
| Put | 84500 | 153000 | 23556 | 775.2 | 84166 | 726.5 | 83725 | +522 | +48.7 | strong |
| Put | 84600 | 51760 | 2444 | 1127.7 | 83718 | 781.5 | 83472 | +775 | +346.2 | strong |
| Put | 84700 | 29880 | 4617 | 1096.0 | 83864 | 837.1 | 83604 | +643 | +258.9 | strong |
| Put | 84800 | 25680 | 5302 | 1226.4 | 83802 | 900.0 | 83574 | +673 | +326.4 | strong |
| Put | 84900 | 19580 | 4898 | 1202.0 | 83908 | 954.5 | 83698 | +549 | +247.5 | strong |
| Put | 85000 | 86500 | 7535 | 1114.0 | 84120 | 1014.3 | 83886 | +361 | +99.7 | medium |
| Put | 85100 | 9320 | 742 | 1340.4 | 83943 | 1074.0 | 83760 | +487 | +266.4 | strong |
| Put | 85200 | 6060 | 1212 | 1571.2 | 83755 | 1153.3 | 83629 | +618 | +417.9 | strong |
| Put | 85300 | 17820 | 200 | 1270.9 | 84247 | 1270.9 | 84029 | +218 | +0.0 | medium |
| Put | 85400 | 4300 | 260 | 1323.3 | 84210 | 1299.0 | 84077 | +170 | +24.3 | weak |
| Put | 85500 | 15440 | 1699 | 1384.1 | 84242 | 1380.0 | 84116 | +131 | +4.1 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82600, weakest put writers at 86000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83000 | 5860 | 5822 | 2013.7 | 83663 | 2094.9 | 85014 | +766 | -81.2 | strong |
| Call | 83100 | 620 | 591 | 1650.1 | 82825 | 2150.0 | 84750 | +502 | -499.9 | strong |
| Call | 83200 | 540 | 467 | 1628.8 | 82967 | 1570.0 | 84829 | +581 | +58.8 | strong |
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +784 | +14.4 | strong |
| Call | 83400 | 980 | 976 | 1710.6 | 83545 | 1718.7 | 85111 | +863 | -8.1 | strong |
| Call | 83500 | 15380 | 15338 | 1896.7 | 83836 | 1756.7 | 85397 | +1149 | +140.1 | strong |
| Call | 83600 | 900 | 900 | 1696.8 | 83707 | 1600.0 | 85297 | +1049 | +96.8 | strong |
| Call | 83700 | 1280 | 1280 | 1545.8 | 83738 | 1610.2 | 85246 | +998 | -64.3 | strong |
| Call | 83800 | 820 | 820 | 1393.8 | 83629 | 1562.3 | 85194 | +946 | -168.6 | strong |
| Call | 83900 | 1380 | 1376 | 1467.3 | 83859 | 1500.0 | 85367 | +1119 | -32.7 | strong |
| Call | 84000 | 56100 | 56100 | 1527.5 | 83940 | 1487.0 | 85528 | +1280 | +40.5 | strong |
| Call | 84100 | 1700 | 1700 | 1432.2 | 84057 | 1378.0 | 85532 | +1284 | +54.2 | strong |
| Call | 84200 | 2680 | 2677 | 1539.3 | 84169 | 1165.1 | 85739 | +1491 | +374.2 | strong |
| Call | 84300 | 900 | 900 | 1350.2 | 84049 | 1159.5 | 85650 | +1402 | +190.7 | strong |
| Call | 84400 | 1340 | 1340 | 1283.5 | 84043 | 1194.6 | 85684 | +1436 | +88.9 | strong |
| Call | 84500 | 53860 | 53860 | 1327.6 | 83986 | 1166.3 | 85828 | +1580 | +161.3 | strong |
| Call | 84600 | 7000 | 7000 | 1419.8 | 84347 | 1101.3 | 86020 | +1772 | +318.5 | strong |
| Call | 84700 | 1440 | 1440 | 1207.4 | 84317 | 1074.1 | 85907 | +1659 | +133.3 | strong |
| Call | 84800 | 1200 | 1200 | 1219.2 | 84411 | 758.4 | 86019 | +1771 | +460.8 | strong |
| Call | 84900 | 1220 | 1220 | 1130.4 | 84328 | 970.0 | 86030 | +1782 | +160.4 | strong |
| Call | 85000 | 44860 | 44860 | 1097.2 | 84043 | 929.0 | 86097 | +1849 | +168.3 | strong |
| Call | 85100 | 1320 | 1320 | 1153.9 | 84527 | 756.8 | 86254 | +2006 | +397.1 | strong |
| Call | 85200 | 1060 | 1060 | 1011.0 | 84396 | 638.1 | 86211 | +1963 | +372.9 | strong |
| Call | 85300 | 880 | 880 | 899.0 | 83978 | 620.0 | 86199 | +1951 | +279.0 | strong |
| Call | 85400 | 1220 | 1220 | 874.7 | 84061 | 720.0 | 86275 | +2027 | +154.7 | strong |
| Call | 85500 | 7700 | 7700 | 838.4 | 84292 | 718.6 | 86338 | +2090 | +119.7 | strong |
| Put | 83000 | 20780 | 20616 | 760.2 | 83958 | 540.0 | 82240 | +2008 | +220.2 | strong |
| Put | 83100 | 900 | 900 | 747.2 | 83957 | 461.4 | 82353 | +1895 | +285.8 | strong |
| Put | 83200 | 860 | 860 | 696.6 | 84061 | 627.2 | 82503 | +1745 | +69.4 | strong |
| Put | 83300 | 600 | 600 | 835.2 | 84107 | 511.1 | 82465 | +1783 | +324.1 | strong |
| Put | 83400 | 1280 | 1280 | 880.8 | 83829 | 719.5 | 82519 | +1729 | +161.3 | strong |
| Put | 83500 | 20700 | 20551 | 954.7 | 83968 | 700.0 | 82545 | +1703 | +254.7 | strong |
| Put | 83600 | 1560 | 1560 | 947.7 | 83825 | 738.4 | 82652 | +1596 | +209.3 | strong |
| Put | 83700 | 980 | 980 | 1148.0 | 83640 | 874.2 | 82552 | +1696 | +273.8 | strong |
| Put | 83800 | 1260 | 1260 | 1005.6 | 83983 | 814.4 | 82794 | +1454 | +191.2 | strong |
| Put | 83900 | 1100 | 1098 | 1032.9 | 83950 | 857.5 | 82867 | +1381 | +175.4 | strong |
| Put | 84000 | 64840 | 64840 | 1099.5 | 84045 | 859.9 | 82901 | +1347 | +239.6 | strong |
| Put | 84100 | 1840 | 1840 | 1060.9 | 84107 | 915.5 | 83039 | +1209 | +145.4 | strong |
| Put | 84200 | 1660 | 1660 | 1086.2 | 84007 | 942.0 | 83114 | +1134 | +144.2 | strong |
| Put | 84300 | 1360 | 1360 | 1175.4 | 84050 | 1132.8 | 83125 | +1123 | +42.5 | strong |
| Put | 84400 | 1680 | 1680 | 1261.1 | 84028 | 1030.0 | 83139 | +1109 | +231.1 | strong |
| Put | 84500 | 51460 | 51460 | 1364.7 | 84028 | 1070.0 | 83135 | +1113 | +294.7 | strong |
| Put | 84600 | 5740 | 5740 | 1259.3 | 84340 | 1130.0 | 83341 | +907 | +129.3 | strong |
| Put | 84700 | 680 | 680 | 1192.0 | 84405 | 1186.1 | 83508 | +740 | +5.9 | strong |
| Put | 84800 | 1420 | 1420 | 1262.3 | 84325 | 1550.8 | 83538 | +710 | -288.5 | strong |
| Put | 84900 | 1000 | 1000 | 1237.0 | 84355 | 1382.8 | 83663 | +585 | -145.8 | strong |
| Put | 85000 | 34140 | 34140 | 1462.9 | 84294 | 1320.0 | 83537 | +711 | +142.9 | strong |
| Put | 85100 | 1380 | 1380 | 1372.2 | 84542 | 1654.5 | 83728 | +520 | -282.2 | strong |
| Put | 85200 | 1140 | 1140 | 1258.8 | 84731 | 1532.2 | 83941 | +307 | -273.3 | medium |
| Put | 85300 | 1460 | 1460 | 1707.6 | 84207 | 1436.3 | 83592 | +655 | +271.2 | strong |
| Put | 85400 | 660 | 660 | 1717.9 | 84123 | 1531.6 | 83682 | +566 | +186.3 | strong |
| Put | 85500 | 5660 | 5660 | 1496.5 | 84339 | 1736.2 | 84004 | +244 | -239.7 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 26 | 85% | +0.21% | -0.34 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 15 | 53% | +0.18% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 13 | 46% | -0.15% | -0.69 to +0.78% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 11 | 36% | -0.18% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | -0.01% | -0.86 to +0.47% | 0% of 3 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · call writing · walls same · near put wall | 6 | 67% | -0.01% | -0.56 to +0.29% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 5 | 50% | +0.16% | -0.33 to +0.80% | 0% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.18% | -0.52 to +0.81% | 0% of 1 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 4 | 0% | -0.39% | -0.53 to -0.26% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 75% | +0.48% | -0.15 to +0.78% | 0% of 1 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 4 | 25% | -0.31% | -0.63 to +0.07% | 100% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls same · near call wall | 3 | 67% | +0.38% | -0.10 to +0.65% | 0% of 2 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.23% | -0.15 to +0.81% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 33% of 3 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | -0.06% | -0.69 to +0.57% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 100% | +0.38% | +0.19 to +0.57% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.55% | +0.55 to +0.55% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 100% | +0.12% | +0.12 to +0.12% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 150 | 54% | +0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 117 | 62% | +0.14% | up |
| intraday | weekly | call writers stronger · few weak writers | 32 | 48% | -0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | writers even · weak puts | 13 | 62% | +0.20% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 10 | 100% | +0.30% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers | 5 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.69% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 13 | 42% | -0.13% | no clear direction |
| day | weekly | writers even · few weak writers | 8 | 43% | -0.21% | too few (7/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.08% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.49% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 62 | 55% | +0.11% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 55 | 76% | +0.32% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 19 | 56% | +0.02% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 9 | 89% | +0.31% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 7 | 40% | -0.06% | too few (5/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 3 | 100% | +0.61% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 3 | 100% | +0.57% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 50% | +0.17% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.01% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 2 | 0% | -0.31% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.49% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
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
