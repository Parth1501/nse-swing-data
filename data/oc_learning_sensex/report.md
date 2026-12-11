# Sensex option chain pattern log
Updated 2026-12-11 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 201 snapshots over 16 trading days
- 396 patterns logged; 141 different patterns so far

## Latest read (2026-12-11 11:46:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 6.2 | 83784 | 1.004 | 83900 | 81000 | 84000 | ±1.57% (82471-85098) | 15.15 |
| 2026-12-31 (monthly) | 20.2 | 83784 | 1.085 | 84500 | 80000 | 84500 | ±2.77% (81466-86103) | 14.59 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls same · near call wall`. Seen 3 times before; Sensex was up after it 67% of the time, average +0.28%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 115 times before; Sensex was up after it 61% of the time, average +0.11%. History points to a bull call debit spread, ATM to about the call wall 84000.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before. Too few outcomes (0/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 43% of the time, average -0.21%. Too few outcomes (7/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.31%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls up · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 147 times before; Sensex was up after it 53% of the time, average +0.00%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 4 times before; Sensex was up after it 0% of the time, average -0.47%. Too few outcomes (3/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 12 times before; Sensex was up after it 33% of the time, average -0.18%. Too few outcomes (12/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.31%. Too few outcomes (1/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 83700, strongest put writers at 83500; weakest call writers at 82200, weakest put writers at 84900. Covers 60% of near-money call OI and 63% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82600 | 300 | 300 | 1527.1 | 83801 | 1397.7 | 84127 | +343 | +129.4 | medium |
| Call | 82700 | 1160 | 1080 | 1398.4 | 83714 | 1400.0 | 84098 | +314 | -1.6 | medium |
| Call | 82800 | 3440 | 3440 | 1414.7 | 83830 | 1350.0 | 84215 | +430 | +64.7 | strong |
| Call | 82900 | 6980 | 6980 | 1238.7 | 83713 | 1265.0 | 84139 | +354 | -26.3 | medium |
| Call | 83000 | 58220 | 21467 | 1231.3 | 83812 | 1193.0 | 84231 | +447 | +38.4 | strong |
| Call | 83100 | 11140 | 10236 | 1138.1 | 83775 | 1129.2 | 84238 | +454 | +9.0 | strong |
| Call | 83200 | 14060 | 12336 | 1086.1 | 83794 | 1058.2 | 84286 | +502 | +28.0 | strong |
| Call | 83300 | 25080 | 21413 | 1035.0 | 83812 | 991.7 | 84335 | +551 | +43.3 | strong |
| Call | 83400 | 71220 | 67263 | 997.0 | 83856 | 928.4 | 84397 | +613 | +68.6 | strong |
| Call | 83500 | 166700 | 147351 | 931.1 | 83849 | 867.3 | 84431 | +647 | +63.8 | strong |
| Call | 83600 | 198680 | 192352 | 814.8 | 83755 | 811.5 | 84415 | +630 | +3.2 | strong |
| Call | 83700 | 263900 | 254539 | 750.3 | 83737 | 753.5 | 84450 | +666 | -3.2 | strong |
| Call | 83800 | 281880 | 252120 | 722.0 | 83781 | 699.1 | 84522 | +738 | +22.9 | strong |
| Call | 83900 | 280740 | 218432 | 662.0 | 83766 | 647.0 | 84562 | +778 | +14.9 | strong |
| Call | 84000 | 603060 | 212994 | 611.6 | 83759 | 598.5 | 84612 | +827 | +13.1 | strong |
| Call | 84100 | 173620 | 91040 | 577.4 | 83783 | 552.2 | 84677 | +893 | +25.1 | strong |
| Call | 84200 | 137380 | 76000 | 538.8 | 83803 | 508.1 | 84739 | +954 | +30.6 | strong |
| Call | 84300 | 139220 | 58080 | 488.3 | 83783 | 467.1 | 84788 | +1004 | +21.1 | strong |
| Call | 84400 | 144680 | 49767 | 461.8 | 83810 | 425.9 | 84862 | +1077 | +35.9 | strong |
| Call | 84500 | 446540 | 145120 | 412.1 | 83781 | 391.0 | 84912 | +1128 | +21.1 | strong |
| Call | 84600 | 182280 | 99920 | 380.2 | 83793 | 356.6 | 84980 | +1196 | +23.5 | strong |
| Call | 84700 | 165740 | 98780 | 330.7 | 83746 | 323.3 | 85031 | +1246 | +7.4 | strong |
| Call | 84800 | 177540 | 126740 | 302.4 | 83748 | 294.6 | 85102 | +1318 | +7.8 | strong |
| Call | 84900 | 125480 | 79560 | 291.4 | 83804 | 266.2 | 85191 | +1407 | +25.2 | strong |
| Call | 85000 | 505500 | 195260 | 258.3 | 83787 | 241.3 | 85258 | +1474 | +16.9 | strong |
| Put | 82600 | 80380 | 66854 | 248.5 | 83824 | 215.9 | 82351 | +1433 | +32.6 | strong |
| Put | 82700 | 98520 | 79301 | 269.9 | 83814 | 237.8 | 82430 | +1354 | +32.0 | strong |
| Put | 82800 | 125380 | 110030 | 292.5 | 83828 | 260.9 | 82507 | +1277 | +31.6 | strong |
| Put | 82900 | 114100 | 101116 | 321.2 | 83801 | 286.0 | 82579 | +1206 | +35.2 | strong |
| Put | 83000 | 510260 | 292082 | 345.9 | 83838 | 313.6 | 82654 | +1130 | +32.3 | strong |
| Put | 83100 | 174180 | 158128 | 374.4 | 83839 | 343.2 | 82726 | +1059 | +31.2 | strong |
| Put | 83200 | 226560 | 209895 | 411.9 | 83831 | 374.9 | 82788 | +996 | +36.9 | strong |
| Put | 83300 | 164740 | 149780 | 441.6 | 83858 | 409.9 | 82858 | +926 | +31.6 | strong |
| Put | 83400 | 216760 | 195408 | 480.7 | 83853 | 445.6 | 82919 | +865 | +35.2 | strong |
| Put | 83500 | 496460 | 399200 | 515.4 | 83847 | 485.2 | 82985 | +800 | +30.1 | strong |
| Put | 83600 | 340860 | 302040 | 564.0 | 83813 | 525.1 | 83036 | +748 | +38.9 | strong |
| Put | 83700 | 353500 | 321280 | 603.7 | 83814 | 569.0 | 83096 | +688 | +34.7 | strong |
| Put | 83800 | 262180 | 225337 | 653.8 | 83822 | 614.2 | 83146 | +638 | +39.5 | strong |
| Put | 83900 | 192880 | 151127 | 702.5 | 83806 | 664.5 | 83197 | +587 | +38.1 | strong |
| Put | 84000 | 423580 | 72070 | 763.4 | 83769 | 715.5 | 83237 | +548 | +47.9 | strong |
| Put | 84100 | 74740 | 14904 | 811.4 | 83769 | 767.2 | 83289 | +496 | +44.2 | strong |
| Put | 84200 | 46720 | 17084 | 860.2 | 83797 | 820.8 | 83340 | +445 | +39.4 | strong |
| Put | 84300 | 54020 | 4426 | 924.2 | 83771 | 881.3 | 83376 | +409 | +42.9 | strong |
| Put | 84400 | 32940 | 9279 | 971.4 | 83802 | 939.2 | 83429 | +356 | +32.2 | medium |
| Put | 84500 | 130820 | 1376 | 1053.7 | 83768 | 1009.5 | 83446 | +338 | +44.1 | medium |
| Put | 84600 | 52520 | 2480 | 1127.7 | 83718 | 1077.2 | 83472 | +312 | +50.6 | medium |
| Put | 84700 | 28180 | 2917 | 1170.6 | 83768 | 1136.5 | 83529 | +255 | +34.0 | medium |
| Put | 84800 | 25320 | 4926 | 1251.5 | 83768 | 1200.0 | 83548 | +236 | +51.5 | medium |
| Put | 84900 | 16980 | 2298 | 1298.3 | 83784 | 1299.2 | 83602 | +183 | -1.0 | weak |
| Put | 85000 | 80620 | 1655 | 1399.0 | 83768 | 1353.3 | 83601 | +183 | +45.6 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85500. Covers 99% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +594 | -10.9 | strong |
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2140.3 | 84546 | +761 | -294.7 | strong |
| Call | 82800 | 1360 | 1302 | 2270.6 | 83505 | 2941.4 | 85071 | +1286 | -670.9 | strong |
| Call | 82900 | 340 | 312 | 1777.1 | 82912 | 2772.2 | 84677 | +893 | -995.1 | strong |
| Call | 83000 | 5880 | 5842 | 2013.7 | 83663 | 1748.0 | 85014 | +1229 | +265.8 | strong |
| Call | 83100 | 620 | 591 | 1650.1 | 82825 | 2150.0 | 84750 | +966 | -499.9 | strong |
| Call | 83200 | 540 | 467 | 1628.8 | 82967 | 1570.0 | 84829 | +1044 | +58.8 | strong |
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1540.9 | 85032 | +1247 | +190.8 | strong |
| Call | 83400 | 1040 | 1035 | 1710.6 | 83545 | 1457.3 | 85111 | +1326 | +253.3 | strong |
| Call | 83500 | 15400 | 15357 | 1896.7 | 83836 | 1428.2 | 85397 | +1612 | +468.5 | strong |
| Call | 83600 | 900 | 900 | 1696.8 | 83707 | 1440.0 | 85297 | +1512 | +256.8 | strong |
| Call | 83700 | 1440 | 1440 | 1545.8 | 83738 | 1367.8 | 85246 | +1461 | +178.0 | strong |
| Call | 83800 | 880 | 880 | 1393.8 | 83629 | 1251.1 | 85194 | +1409 | +142.7 | strong |
| Call | 83900 | 1620 | 1615 | 1472.8 | 83862 | 1202.0 | 85373 | +1588 | +270.8 | strong |
| Call | 84000 | 56340 | 56340 | 1527.5 | 83940 | 1205.0 | 85528 | +1743 | +322.5 | strong |
| Call | 84100 | 1540 | 1540 | 1437.9 | 84037 | 1251.5 | 85538 | +1754 | +186.4 | strong |
| Call | 84200 | 2680 | 2677 | 1539.3 | 84169 | 1100.0 | 85739 | +1955 | +439.3 | strong |
| Call | 84300 | 1100 | 1100 | 1350.2 | 84049 | 1024.7 | 85650 | +1866 | +325.5 | strong |
| Call | 84400 | 1400 | 1400 | 1287.6 | 84047 | 930.0 | 85688 | +1903 | +357.6 | strong |
| Call | 84500 | 56440 | 56440 | 1328.0 | 83986 | 902.6 | 85828 | +2044 | +425.4 | strong |
| Call | 84600 | 6960 | 6960 | 1422.8 | 84350 | 910.1 | 86023 | +2238 | +512.6 | strong |
| Call | 84700 | 1460 | 1460 | 1207.4 | 84317 | 823.9 | 85907 | +2123 | +383.6 | strong |
| Call | 84800 | 1200 | 1200 | 1219.2 | 84411 | 758.4 | 86019 | +2235 | +460.8 | strong |
| Call | 84900 | 1260 | 1260 | 1130.4 | 84328 | 767.8 | 86030 | +2246 | +362.6 | strong |
| Call | 85000 | 45040 | 45040 | 1097.7 | 84043 | 741.0 | 86098 | +2313 | +356.7 | strong |
| Put | 82600 | 1680 | 1680 | 724.2 | 83951 | 593.0 | 81876 | +1909 | +131.2 | strong |
| Put | 82700 | 2180 | 2180 | 639.9 | 83787 | 589.1 | 82060 | +1724 | +50.8 | strong |
| Put | 82800 | 1760 | 1760 | 633.4 | 83907 | 548.9 | 82167 | +1618 | +84.5 | strong |
| Put | 82900 | 1120 | 1120 | 656.2 | 83968 | 538.0 | 82244 | +1541 | +118.2 | strong |
| Put | 83000 | 18240 | 18076 | 790.5 | 83920 | 669.9 | 82209 | +1575 | +120.6 | strong |
| Put | 83100 | 900 | 900 | 747.2 | 83957 | 461.4 | 82353 | +1432 | +285.8 | strong |
| Put | 83200 | 860 | 860 | 696.6 | 84061 | 627.2 | 82503 | +1281 | +69.4 | strong |
| Put | 83300 | 600 | 600 | 835.2 | 84107 | 511.1 | 82465 | +1320 | +324.1 | strong |
| Put | 83400 | 1280 | 1280 | 880.8 | 83829 | 719.5 | 82519 | +1265 | +161.3 | strong |
| Put | 83500 | 21720 | 21560 | 957.0 | 83972 | 846.5 | 82543 | +1241 | +110.5 | strong |
| Put | 83600 | 1560 | 1560 | 952.0 | 83830 | 908.1 | 82648 | +1136 | +43.9 | strong |
| Put | 83700 | 920 | 920 | 1165.9 | 83600 | 957.0 | 82534 | +1250 | +208.9 | strong |
| Put | 83800 | 1000 | 1000 | 1052.1 | 83924 | 1067.7 | 82748 | +1036 | -15.6 | strong |
| Put | 83900 | 1100 | 1098 | 1032.9 | 83950 | 1100.0 | 82867 | +917 | -67.1 | strong |
| Put | 84000 | 64340 | 64340 | 1102.1 | 84043 | 1050.6 | 82898 | +886 | +51.5 | strong |
| Put | 84100 | 1880 | 1880 | 1060.9 | 84107 | 1169.3 | 83039 | +745 | -108.4 | strong |
| Put | 84200 | 2100 | 2100 | 1086.2 | 84007 | 1219.2 | 83114 | +671 | -132.9 | strong |
| Put | 84300 | 1360 | 1360 | 1175.4 | 84050 | 1132.8 | 83125 | +660 | +42.5 | strong |
| Put | 84400 | 1620 | 1620 | 1269.7 | 84020 | 1371.8 | 83130 | +654 | -102.2 | strong |
| Put | 84500 | 53780 | 53780 | 1364.7 | 84028 | 1333.0 | 83135 | +649 | +31.7 | strong |
| Put | 84600 | 5880 | 5880 | 1259.3 | 84340 | 1425.3 | 83341 | +444 | -166.0 | strong |
| Put | 84700 | 680 | 680 | 1192.0 | 84405 | 1472.4 | 83508 | +276 | -280.4 | medium |
| Put | 84800 | 1420 | 1420 | 1262.3 | 84325 | 1550.8 | 83538 | +247 | -288.5 | medium |
| Put | 84900 | 1000 | 1000 | 1237.0 | 84355 | 1382.8 | 83663 | +121 | -145.8 | weak |
| Put | 85000 | 34000 | 34000 | 1463.2 | 84295 | 1609.0 | 83537 | +248 | -145.8 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 26 | 85% | +0.21% | -0.34 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 15 | 53% | +0.18% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 12 | 42% | -0.26% | -0.69 to +0.22% |  | no clear direction |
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
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.29% | -0.52 to +0.25% | 0% of 1 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 67% | +0.28% | -0.15 to +0.76% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 4 | 0% | -0.39% | -0.53 to -0.26% |  | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 4 | 25% | -0.31% | -0.63 to +0.07% | 100% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · near put wall | 4 | 50% | +0.16% | -0.33 to +0.80% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.04% | -0.15 to +0.25% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 33% of 3 | too few (3/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | -0.33% | -0.69 to +0.02% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 100% | +0.10% | +0.02 to +0.19% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.09% | -0.09 to -0.09% |  | too few (1/10) |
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
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 100% | +0.12% | +0.12 to +0.12% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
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
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.09% | -0.09 to -0.09% |  | too few (1/10) |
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
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 148 | 53% | +0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers | 116 | 61% | +0.11% | up |
| intraday | weekly | call writers stronger · few weak writers | 32 | 48% | -0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | writers even · weak puts | 13 | 62% | +0.12% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 10 | 100% | +0.24% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.69% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 13 | 33% | -0.18% | no clear direction |
| day | weekly | writers even · few weak writers | 9 | 43% | -0.21% | too few (7/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts | 1 | 0% | -0.07% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 62 | 53% | +0.09% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 55 | 74% | +0.26% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 19 | 56% | +0.02% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 9 | 89% | +0.19% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 5 | 0% | -0.47% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 3 | 100% | +0.42% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 2 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 25% | +0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.01% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 2 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 2 | 0% | -0.31% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.07% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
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
