# Sensex option chain pattern log
Updated 2026-12-10 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 191 snapshots over 15 trading days
- 377 patterns logged; 133 different patterns so far

## Latest read (2026-12-10 13:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 0.1 | 84127 | 0.783 | 84200 | 84000 | 84500 | ±0.24% (83923-84332) | 21.37 |
| 2026-12-31 (monthly) | 21.1 | 84125 | 1.025 | 84500 | 84000 | 84500 | ±2.95% (81644-86605) | 15.11 |

- **Weekly, last 30 min**: `PCR down · unwinding · walls same · near put wall`. Seen 4 times before; Sensex was up after it 100% of the time, average +0.22%. Too few outcomes (3/20) to trade on.
  - Writers: `call writers stronger · weak on both sides`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak on both sides`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near put wall`. Seen 25 times before; Sensex was up after it 92% of the time, average +0.26%. Too few outcomes (12/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 140 times before; Sensex was up after it 54% of the time, average +0.03%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 55 times before; Sensex was up after it 58% of the time, average +0.18%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR flat · call writing · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 11 times before; Sensex was up after it 36% of the time, average -0.16%. Too few outcomes (11/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 33% of the time, average +0.18%. Too few outcomes (3/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 84500, strongest put writers at 83500; weakest call writers at 84200, weakest put writers at 84100. Covers 99% of near-money call OI and 97% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82900 | 6700 | 3483 | 1286.8 | 84093 | 1206.9 | 84187 | +59 | +79.9 | weak |
| Call | 83000 | 29940 | 15212 | 1252.5 | 84209 | 1114.2 | 84252 | +125 | +138.3 | weak |
| Call | 83100 | 18880 | 7117 | 1162.0 | 83990 | 1023.9 | 84262 | +135 | +138.1 | weak |
| Call | 83200 | 33380 | 12122 | 1113.5 | 84218 | 920.0 | 84314 | +186 | +193.5 | medium |
| Call | 83300 | 29860 | 9298 | 1037.0 | 84220 | 815.4 | 84337 | +210 | +221.6 | medium |
| Call | 83400 | 42040 | 9085 | 832.4 | 84050 | 714.3 | 84232 | +105 | +118.1 | weak |
| Call | 83500 | 207260 | 151619 | 733.4 | 84195 | 616.1 | 84233 | +106 | +117.3 | weak |
| Call | 83600 | 75840 | 46443 | 635.7 | 84127 | 517.4 | 84236 | +108 | +118.3 | weak |
| Call | 83700 | 174100 | 154517 | 492.6 | 84156 | 422.9 | 84193 | +65 | +69.8 | weak |
| Call | 83800 | 260000 | 248795 | 431.2 | 84194 | 330.3 | 84231 | +104 | +100.9 | weak |
| Call | 83900 | 389360 | 381129 | 346.5 | 84188 | 245.8 | 84247 | +119 | +100.7 | weak |
| Call | 84000 | 2004920 | 1960126 | 265.5 | 84190 | 169.8 | 84266 | +138 | +95.7 | weak |
| Call | 84100 | 3563640 | 3552305 | 147.6 | 84170 | 106.7 | 84248 | +120 | +41.0 | weak |
| Call | 84200 | 8165980 | 8160229 | 110.7 | 84193 | 62.4 | 84311 | +183 | +48.3 | weak |
| Call | 84300 | 7922980 | 7917210 | 124.3 | 84269 | 35.0 | 84424 | +297 | +89.3 | medium |
| Call | 84400 | 7617420 | 7615313 | 145.8 | 84339 | 19.8 | 84546 | +418 | +126.0 | strong |
| Call | 84500 | 9228560 | 9202027 | 147.3 | 84374 | 12.4 | 84647 | +520 | +134.9 | strong |
| Call | 84600 | 5189080 | 5183653 | 146.3 | 84449 | 8.0 | 84746 | +619 | +138.3 | strong |
| Call | 84700 | 4440340 | 4434827 | 125.5 | 84461 | 5.3 | 84825 | +698 | +120.1 | strong |
| Call | 84800 | 4035300 | 4020649 | 109.9 | 84474 | 4.2 | 84910 | +782 | +105.7 | strong |
| Call | 84900 | 2525140 | 2517139 | 97.5 | 84490 | 3.5 | 84997 | +870 | +94.0 | strong |
| Call | 85000 | 6241960 | 6195547 | 74.0 | 84468 | 3.1 | 85074 | +947 | +70.9 | strong |
| Call | 85100 | 1977500 | 1971512 | 73.6 | 84501 | 2.6 | 85174 | +1046 | +70.9 | strong |
| Call | 85200 | 2844720 | 2830703 | 72.5 | 84521 | 2.5 | 85272 | +1145 | +70.0 | strong |
| Call | 85300 | 1965860 | 1953884 | 48.7 | 84447 | 2.4 | 85349 | +1221 | +46.3 | strong |
| Put | 82900 | 848140 | 813478 | 18.1 | 84498 | 1.2 | 82882 | +1246 | +16.9 | strong |
| Put | 83000 | 3171260 | 2971934 | 24.9 | 84513 | 1.4 | 82975 | +1152 | +23.5 | strong |
| Put | 83100 | 897320 | 859485 | 18.7 | 84503 | 1.4 | 83081 | +1046 | +17.2 | strong |
| Put | 83200 | 1481700 | 1241404 | 22.2 | 84505 | 1.8 | 83178 | +950 | +20.4 | strong |
| Put | 83300 | 1747780 | 1703067 | 20.6 | 84495 | 1.9 | 83279 | +848 | +18.7 | strong |
| Put | 83400 | 2726000 | 2674789 | 19.1 | 84418 | 2.7 | 83381 | +747 | +16.4 | strong |
| Put | 83500 | 4223040 | 4050562 | 30.6 | 84462 | 4.3 | 83469 | +658 | +26.3 | strong |
| Put | 83600 | 2806380 | 2715968 | 28.8 | 84404 | 6.5 | 83571 | +556 | +22.2 | strong |
| Put | 83700 | 3609400 | 3543410 | 32.5 | 84400 | 11.2 | 83667 | +460 | +21.3 | strong |
| Put | 83800 | 4877500 | 4827899 | 38.8 | 84344 | 19.6 | 83761 | +366 | +19.2 | medium |
| Put | 83900 | 4635580 | 4590703 | 51.7 | 84367 | 34.9 | 83848 | +279 | +16.9 | medium |
| Put | 84000 | 10108840 | 10036629 | 70.1 | 84446 | 60.0 | 83930 | +198 | +10.1 | medium |
| Put | 84100 | 6014180 | 6000556 | 85.7 | 84361 | 97.7 | 84014 | +113 | -12.0 | weak |
| Put | 84200 | 4126460 | 4114553 | 109.6 | 84425 | 152.2 | 84090 | +37 | -42.6 | weak |
| Put | 84300 | 2713760 | 2710950 | 141.7 | 84435 | 224.5 | 84158 | -31 | -82.8 | weak |
| Put | 84400 | 1445240 | 1443850 | 170.4 | 84463 | 309.8 | 84230 | -102 | -139.3 | weak |
| Put | 84500 | 1487760 | 1484864 | 238.4 | 84520 | 402.9 | 84262 | -134 | -164.5 | weak |
| Put | 84600 | 840800 | 840596 | 294.3 | 84501 | 499.6 | 84306 | -178 | -205.3 | weak |
| Put | 84700 | 483740 | 483636 | 359.1 | 84517 | 596.0 | 84341 | -214 | -236.9 | weak |
| Put | 84800 | 285840 | 285649 | 429.4 | 84530 | 695.0 | 84371 | -243 | -265.5 | weak |
| Put | 84900 | 151620 | 151449 | 491.4 | 84577 | 792.0 | 84409 | -281 | -300.6 | weak |
| Put | 85000 | 244980 | 242744 | 540.4 | 84645 | 892.1 | 84460 | -332 | -351.8 | weak |
| Put | 85100 | 44040 | 43884 | 527.0 | 84845 | 990.1 | 84573 | -446 | -463.1 | weak |
| Put | 85200 | 55680 | 55425 | 532.7 | 84947 | 1094.4 | 84667 | -540 | -561.7 | weak |
| Put | 85300 | 28480 | 27589 | 598.4 | 84932 | 1197.0 | 84702 | -574 | -598.6 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82200, weakest put writers at 85500. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82900 | 340 | 312 | 1777.1 | 82912 | 2772.2 | 84677 | +552 | -995.1 | strong |
| Call | 83000 | 4960 | 4920 | 2050.8 | 83624 | 2101.0 | 85051 | +926 | -50.2 | strong |
| Call | 83100 | 620 | 591 | 1650.1 | 82825 | 2150.0 | 84750 | +625 | -499.9 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +710 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +927 | -182.9 | strong |
| Call | 83400 | 1120 | 1115 | 1726.2 | 83535 | 2147.3 | 85126 | +1002 | -421.1 | strong |
| Call | 83500 | 14980 | 14937 | 1917.4 | 83841 | 1730.0 | 85417 | +1293 | +187.4 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +1209 | -642.7 | strong |
| Call | 83700 | 1100 | 1100 | 1612.4 | 83689 | 1741.6 | 85312 | +1188 | -129.2 | strong |
| Call | 83800 | 520 | 520 | 1472.3 | 83474 | 1830.0 | 85272 | +1148 | -357.7 | strong |
| Call | 83900 | 1260 | 1254 | 1537.6 | 83852 | 1830.5 | 85438 | +1313 | -292.9 | strong |
| Call | 84000 | 53120 | 53120 | 1562.7 | 83953 | 1432.6 | 85563 | +1438 | +130.1 | strong |
| Call | 84100 | 940 | 940 | 1552.1 | 84095 | 1610.0 | 85652 | +1528 | -57.9 | strong |
| Call | 84200 | 2520 | 2517 | 1569.2 | 84191 | 1317.3 | 85769 | +1645 | +251.8 | strong |
| Call | 84300 | 940 | 940 | 1396.5 | 84079 | 1299.7 | 85697 | +1572 | +96.8 | strong |
| Call | 84400 | 1540 | 1540 | 1343.3 | 84097 | 1187.8 | 85743 | +1619 | +155.5 | strong |
| Call | 84500 | 51080 | 51080 | 1364.7 | 83995 | 1140.2 | 85865 | +1740 | +224.5 | strong |
| Call | 84600 | 7000 | 7000 | 1442.3 | 84375 | 1093.1 | 86042 | +1918 | +349.2 | strong |
| Call | 84700 | 1880 | 1880 | 1237.1 | 84362 | 1044.7 | 85937 | +1812 | +192.5 | strong |
| Call | 84800 | 1440 | 1440 | 1265.0 | 84491 | 995.3 | 86065 | +1940 | +269.7 | strong |
| Call | 84900 | 1860 | 1860 | 1144.4 | 84352 | 1002.4 | 86044 | +1920 | +142.0 | strong |
| Call | 85000 | 42320 | 42320 | 1124.8 | 84062 | 899.9 | 86125 | +2000 | +224.9 | strong |
| Call | 85100 | 1580 | 1580 | 1153.9 | 84527 | 926.7 | 86254 | +2129 | +227.2 | strong |
| Call | 85200 | 1640 | 1640 | 1033.9 | 84432 | 819.1 | 86234 | +2109 | +214.8 | strong |
| Call | 85300 | 820 | 820 | 926.9 | 83997 | 1031.7 | 86227 | +2102 | -104.8 | strong |
| Put | 82900 | 880 | 880 | 688.4 | 84003 | 489.5 | 82212 | +1913 | +198.9 | strong |
| Put | 83000 | 14700 | 14531 | 821.7 | 83972 | 503.0 | 82178 | +1946 | +318.7 | strong |
| Put | 83100 | 900 | 900 | 747.2 | 83957 | 461.4 | 82353 | +1772 | +285.8 | strong |
| Put | 83200 | 600 | 600 | 729.8 | 84123 | 562.6 | 82470 | +1654 | +167.2 | strong |
| Put | 83300 | 600 | 600 | 835.2 | 84107 | 511.1 | 82465 | +1660 | +324.1 | strong |
| Put | 83400 | 860 | 860 | 965.4 | 83823 | 592.1 | 82435 | +1690 | +373.2 | strong |
| Put | 83500 | 18480 | 18320 | 981.8 | 83998 | 655.2 | 82518 | +1606 | +326.6 | strong |
| Put | 83600 | 1000 | 1000 | 1015.2 | 83876 | 612.5 | 82585 | +1540 | +402.8 | strong |
| Put | 83700 | 680 | 680 | 1257.9 | 83600 | 633.1 | 82442 | +1683 | +624.8 | strong |
| Put | 83800 | 700 | 700 | 1101.1 | 83975 | 721.5 | 82699 | +1426 | +379.6 | strong |
| Put | 83900 | 1080 | 1077 | 1034.6 | 83981 | 736.4 | 82865 | +1259 | +298.2 | strong |
| Put | 84000 | 56120 | 56120 | 1117.0 | 84075 | 835.0 | 82883 | +1242 | +282.0 | strong |
| Put | 84100 | 1340 | 1340 | 1081.9 | 84221 | 870.1 | 83018 | +1107 | +211.7 | strong |
| Put | 84200 | 1380 | 1380 | 1105.8 | 84132 | 925.0 | 83094 | +1030 | +180.9 | strong |
| Put | 84300 | 1000 | 1000 | 1197.5 | 84148 | 959.4 | 83102 | +1022 | +238.2 | strong |
| Put | 84400 | 1380 | 1380 | 1242.5 | 84125 | 968.1 | 83157 | +967 | +274.4 | strong |
| Put | 84500 | 48020 | 48020 | 1381.3 | 84043 | 1047.5 | 83119 | +1006 | +333.7 | strong |
| Put | 84600 | 5720 | 5720 | 1236.2 | 84400 | 1081.5 | 83364 | +761 | +154.7 | strong |
| Put | 84700 | 1000 | 1000 | 1192.0 | 84405 | 1108.1 | 83508 | +617 | +83.9 | strong |
| Put | 84800 | 1220 | 1220 | 1203.5 | 84460 | 1140.0 | 83596 | +528 | +63.5 | strong |
| Put | 84900 | 1020 | 1020 | 1237.0 | 84355 | 1220.0 | 83663 | +462 | +17.0 | strong |
| Put | 85000 | 34980 | 34980 | 1461.7 | 84305 | 1285.7 | 83538 | +586 | +176.1 | strong |
| Put | 85100 | 1380 | 1380 | 1372.2 | 84542 | 1110.0 | 83728 | +397 | +262.2 | strong |
| Put | 85200 | 1240 | 1240 | 1258.8 | 84731 | 1325.0 | 83941 | +183 | -66.2 | weak |
| Put | 85300 | 1460 | 1460 | 1707.6 | 84207 | 1436.3 | 83592 | +532 | +271.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 26 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 15 | 53% | +0.23% | -0.44 to +0.97% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 11 | 36% | -0.21% | -0.61 to +0.19% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 11 | 36% | -0.15% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | -0.01% | -0.86 to +0.47% | 33% of 3 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 100% of 3 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.19% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls same · near put wall | 6 | 67% | +0.10% | -0.22 to +0.29% | 50% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 50% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls down · mid walls | 5 | 40% | -0.25% | -0.95 to +0.44% | 67% of 3 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 67% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 4 | 25% | -0.23% | -0.63 to +0.07% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 4 | 0% | -0.31% | -0.40 to -0.20% |  | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.02% | -0.40 to +0.20% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | +0.02% | -0.09 to +0.16% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR up · put writing · walls up · near put wall | 3 | 67% | +0.27% | -0.33 to +0.80% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 67% of 3 | too few (3/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.51% | -0.57 to -0.44% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 1 | 100% | +0.03% | +0.03 to +0.03% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.40% | -0.40 to -0.40% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 100% | +0.12% | +0.12 to +0.12% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 100% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.55% | -0.63 to -0.46% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | +0.00% | -0.46 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 141 | 54% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 111 | 60% | +0.12% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers | 32 | 48% | -0.11% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 12 | 42% | +0.11% | no clear direction |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.28% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | +0.02% | too few (4/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.69% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers | 12 | 36% | -0.16% | no clear direction |
| day | weekly | writers even · few weak writers | 8 | 43% | -0.16% | too few (7/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides | 1 |  |  | too few (0/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 56 | 58% | +0.18% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 51 | 74% | +0.32% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 19 | 56% | +0.04% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 7 | 14% | -0.11% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.47% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.24% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.35% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.18% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.12% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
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
