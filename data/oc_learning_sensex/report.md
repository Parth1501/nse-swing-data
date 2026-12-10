# Sensex option chain pattern log
Updated 2026-12-10 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 183 snapshots over 15 trading days
- 361 patterns logged; 131 different patterns so far

## Latest read (2026-12-10 09:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 0.2 | 84494 | 0.955 | 84600 | 84000 | 85000 | ±0.49% (84076-84912) | 24.31 |
| 2026-12-31 (monthly) | 21.2 | 84498 | 1.013 | 84500 | 84000 | 84500 | ±2.72% (82200-86796) | 13.96 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls same · mid walls`. Seen 5 times before; Sensex was up after it 50% of the time, average -0.12%. Too few outcomes (4/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 108 times before; Sensex was up after it 62% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 48 times before; Sensex was up after it 81% of the time, average +0.40%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls same · mid walls`. Seen 2 times before; Sensex was up after it 50% of the time, average +0.08%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 43% of the time, average -0.10%. Too few outcomes (7/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 4 times before; Sensex was up after it 33% of the time, average +0.27%. Too few outcomes (3/20) to trade on.
- **Monthly, last 30 min**: `PCR up · unwinding · walls down · near call wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.57%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 132 times before; Sensex was up after it 58% of the time, average +0.06%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 47 times before; Sensex was up after it 68% of the time, average +0.27%. History points to a bull call debit spread, ATM to about the call wall 84500.
- **Monthly, today vs previous day**: `PCR flat · unwinding · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 11 times before; Sensex was up after it 36% of the time, average -0.12%. Too few outcomes (11/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 33% of the time, average +0.33%. Too few outcomes (3/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 84300, weakest put writers at 84700. Covers 97% of near-money call OI and 96% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 35600 | 7997 | 1129.0 | 84236 | 1160.9 | 84429 | -65 | -31.9 | weak |
| Call | 83400 | 53600 | 6679 | 931.7 | 83967 | 1067.8 | 84332 | -163 | -136.1 | weak |
| Call | 83500 | 85420 | 24894 | 938.6 | 84153 | 967.9 | 84439 | -56 | -29.2 | weak |
| Call | 83600 | 48640 | 15696 | 782.8 | 84006 | 865.2 | 84383 | -112 | -82.4 | weak |
| Call | 83700 | 42440 | 20326 | 736.7 | 84103 | 779.5 | 84437 | -58 | -42.8 | weak |
| Call | 83800 | 39200 | 26517 | 698.5 | 84166 | 681.8 | 84498 | +4 | +16.7 | weak |
| Call | 83900 | 74040 | 62433 | 623.0 | 84170 | 601.0 | 84523 | +29 | +22.0 | weak |
| Call | 84000 | 358760 | 305951 | 589.5 | 84281 | 517.4 | 84590 | +95 | +72.1 | weak |
| Call | 84100 | 133520 | 119963 | 500.1 | 84370 | 436.6 | 84600 | +106 | +63.4 | weak |
| Call | 84200 | 221920 | 215953 | 412.3 | 84404 | 362.9 | 84612 | +118 | +49.4 | weak |
| Call | 84300 | 437140 | 431037 | 352.1 | 84386 | 296.2 | 84652 | +158 | +55.9 | weak |
| Call | 84400 | 904680 | 902573 | 286.8 | 84414 | 236.6 | 84687 | +192 | +50.2 | medium |
| Call | 84500 | 2989940 | 2962542 | 264.4 | 84463 | 186.0 | 84764 | +270 | +78.4 | medium |
| Call | 84600 | 3743760 | 3737338 | 190.0 | 84499 | 143.8 | 84790 | +296 | +46.3 | medium |
| Call | 84700 | 3449020 | 3441378 | 176.3 | 84529 | 111.3 | 84876 | +382 | +65.0 | strong |
| Call | 84800 | 3212360 | 3191532 | 156.7 | 84543 | 85.4 | 84957 | +462 | +71.3 | strong |
| Call | 84900 | 2370400 | 2358473 | 133.1 | 84538 | 65.0 | 85033 | +539 | +68.0 | strong |
| Call | 85000 | 5973640 | 5899322 | 105.5 | 84516 | 49.5 | 85106 | +611 | +56.0 | strong |
| Call | 85100 | 2195980 | 2186413 | 96.7 | 84543 | 36.8 | 85197 | +702 | +60.0 | strong |
| Call | 85200 | 2515500 | 2498683 | 92.2 | 84551 | 27.4 | 85292 | +798 | +64.9 | strong |
| Call | 85300 | 2026200 | 2006327 | 72.9 | 84504 | 20.1 | 85373 | +878 | +52.7 | strong |
| Call | 85400 | 1733140 | 1717983 | 59.7 | 84558 | 15.1 | 85460 | +965 | +44.6 | strong |
| Call | 85500 | 4257240 | 4175653 | 49.0 | 84532 | 11.3 | 85549 | +1054 | +37.6 | strong |
| Call | 85600 | 2070280 | 2041924 | 42.7 | 84549 | 8.7 | 85643 | +1148 | +34.0 | strong |
| Call | 85700 | 1814700 | 1774476 | 38.0 | 84554 | 6.9 | 85738 | +1244 | +31.1 | strong |
| Put | 83300 | 1765620 | 1714449 | 22.8 | 84519 | 8.2 | 83277 | +1217 | +14.6 | strong |
| Put | 83400 | 1492000 | 1438318 | 32.0 | 84507 | 10.9 | 83368 | +1126 | +21.1 | strong |
| Put | 83500 | 3646400 | 3450888 | 38.7 | 84524 | 14.1 | 83461 | +1033 | +24.6 | strong |
| Put | 83600 | 1559780 | 1466325 | 47.5 | 84500 | 18.9 | 83552 | +942 | +28.6 | strong |
| Put | 83700 | 2179180 | 2106277 | 50.4 | 84514 | 25.0 | 83650 | +845 | +25.4 | strong |
| Put | 83800 | 2104600 | 2051822 | 67.3 | 84512 | 33.9 | 83733 | +762 | +33.5 | strong |
| Put | 83900 | 1688040 | 1643163 | 89.3 | 84504 | 46.3 | 83811 | +684 | +43.0 | strong |
| Put | 84000 | 6815080 | 6733603 | 88.7 | 84519 | 62.4 | 83911 | +583 | +26.4 | strong |
| Put | 84100 | 1946620 | 1932620 | 111.3 | 84513 | 82.8 | 83989 | +506 | +28.5 | strong |
| Put | 84200 | 2694260 | 2676280 | 140.3 | 84507 | 109.2 | 84060 | +435 | +31.1 | strong |
| Put | 84300 | 2374460 | 2368559 | 172.5 | 84517 | 142.8 | 84128 | +367 | +29.7 | medium |
| Put | 84400 | 2443080 | 2437545 | 209.6 | 84519 | 182.3 | 84190 | +304 | +27.3 | medium |
| Put | 84500 | 4279540 | 4269082 | 251.8 | 84546 | 232.0 | 84248 | +246 | +19.8 | medium |
| Put | 84600 | 3039700 | 3038852 | 298.2 | 84519 | 290.6 | 84302 | +193 | +7.6 | medium |
| Put | 84700 | 1563480 | 1563120 | 358.7 | 84528 | 356.7 | 84341 | +153 | +2.0 | weak |
| Put | 84800 | 733440 | 732858 | 428.0 | 84556 | 433.4 | 84372 | +122 | -5.3 | weak |
| Put | 84900 | 288620 | 288277 | 489.0 | 84587 | 510.9 | 84411 | +84 | -21.9 | weak |
| Put | 85000 | 467100 | 462104 | 527.2 | 84691 | 596.3 | 84473 | +22 | -69.1 | weak |
| Put | 85100 | 96360 | 96018 | 527.0 | 84845 | 684.9 | 84573 | -79 | -157.9 | weak |
| Put | 85200 | 110620 | 110114 | 532.7 | 84947 | 766.9 | 84667 | -173 | -234.2 | weak |
| Put | 85300 | 45240 | 43821 | 597.0 | 84933 | 864.0 | 84703 | -208 | -266.9 | weak |
| Put | 85400 | 21680 | 21130 | 723.2 | 84841 | 968.2 | 84677 | -182 | -245.0 | weak |
| Put | 85500 | 72840 | 67361 | 835.3 | 84782 | 1051.0 | 84665 | -170 | -215.7 | weak |
| Put | 85600 | 13120 | 12973 | 847.1 | 84854 | 1150.0 | 84753 | -258 | -302.9 | weak |
| Put | 85700 | 8740 | 8607 | 972.8 | 84810 | 1246.3 | 84727 | -233 | -273.6 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82900, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +553 | -182.9 | strong |
| Call | 83400 | 1120 | 1115 | 1726.2 | 83535 | 2147.3 | 85126 | +628 | -421.1 | strong |
| Call | 83500 | 14820 | 14777 | 1919.2 | 83838 | 1987.4 | 85419 | +921 | -68.2 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +835 | -642.7 | strong |
| Call | 83700 | 1120 | 1120 | 1612.4 | 83689 | 1963.7 | 85312 | +814 | -351.2 | strong |
| Call | 83800 | 520 | 520 | 1472.3 | 83474 | 1830.0 | 85272 | +774 | -357.7 | strong |
| Call | 83900 | 1260 | 1254 | 1537.6 | 83852 | 1830.5 | 85438 | +939 | -292.9 | strong |
| Call | 84000 | 51480 | 51480 | 1564.8 | 83943 | 1630.0 | 85565 | +1067 | -65.2 | strong |
| Call | 84100 | 940 | 940 | 1552.1 | 84095 | 1610.0 | 85652 | +1154 | -57.9 | strong |
| Call | 84200 | 2320 | 2317 | 1591.0 | 84192 | 1585.1 | 85791 | +1293 | +5.9 | strong |
| Call | 84300 | 760 | 760 | 1405.3 | 84023 | 1549.2 | 85705 | +1207 | -143.8 | strong |
| Call | 84400 | 1040 | 1040 | 1372.6 | 83999 | 1400.9 | 85773 | +1274 | -28.3 | strong |
| Call | 84500 | 49920 | 49920 | 1367.3 | 83987 | 1373.2 | 85867 | +1369 | -5.9 | strong |
| Call | 84600 | 6620 | 6620 | 1459.2 | 84384 | 1320.5 | 86059 | +1561 | +138.7 | strong |
| Call | 84700 | 1240 | 1240 | 1291.9 | 84376 | 1226.0 | 85992 | +1494 | +65.9 | strong |
| Call | 84800 | 1320 | 1320 | 1283.6 | 84505 | 1176.1 | 86084 | +1585 | +107.5 | strong |
| Call | 84900 | 1260 | 1260 | 1202.0 | 84364 | 1099.1 | 86102 | +1604 | +102.9 | strong |
| Call | 85000 | 37600 | 37600 | 1143.8 | 84031 | 1058.0 | 86144 | +1646 | +85.9 | strong |
| Call | 85100 | 1500 | 1500 | 1166.0 | 84537 | 1114.2 | 86266 | +1768 | +51.8 | strong |
| Call | 85200 | 1120 | 1120 | 1090.8 | 84462 | 1070.3 | 86291 | +1793 | +20.5 | strong |
| Call | 85300 | 820 | 820 | 926.9 | 83997 | 1031.7 | 86227 | +1729 | -104.8 | strong |
| Call | 85400 | 800 | 800 | 952.6 | 84003 | 930.0 | 86353 | +1854 | +22.7 | strong |
| Call | 85500 | 8040 | 8040 | 920.5 | 84428 | 845.2 | 86421 | +1922 | +75.3 | strong |
| Call | 85600 | 380 | 380 | 987.7 | 84542 | 842.4 | 86588 | +2090 | +145.3 | strong |
| Call | 85700 | 740 | 740 | 825.0 | 84076 | 1007.1 | 86525 | +2027 | -182.1 | strong |
| Put | 83300 | 600 | 600 | 835.2 | 84107 | 511.1 | 82465 | +2033 | +324.1 | strong |
| Put | 83400 | 860 | 860 | 974.2 | 83816 | 550.0 | 82426 | +2072 | +424.2 | strong |
| Put | 83500 | 17660 | 17497 | 1005.6 | 83977 | 572.7 | 82494 | +2004 | +432.9 | strong |
| Put | 83600 | 840 | 840 | 1090.7 | 83771 | 609.3 | 82509 | +1989 | +481.4 | strong |
| Put | 83700 | 680 | 680 | 1257.9 | 83600 | 641.3 | 82442 | +2056 | +616.6 | strong |
| Put | 83800 | 660 | 660 | 1127.3 | 83945 | 663.5 | 82673 | +1825 | +463.8 | strong |
| Put | 83900 | 1140 | 1137 | 1034.6 | 83981 | 716.8 | 82865 | +1633 | +317.8 | strong |
| Put | 84000 | 56000 | 56000 | 1122.5 | 84070 | 726.0 | 82877 | +1621 | +396.5 | strong |
| Put | 84100 | 1440 | 1440 | 1092.8 | 84216 | 772.2 | 83007 | +1491 | +320.6 | strong |
| Put | 84200 | 1180 | 1180 | 1177.6 | 84123 | 786.5 | 83022 | +1476 | +391.1 | strong |
| Put | 84300 | 1140 | 1140 | 1332.5 | 84069 | 816.5 | 82968 | +1531 | +516.0 | strong |
| Put | 84400 | 1260 | 1260 | 1297.4 | 84097 | 869.0 | 83103 | +1396 | +428.4 | strong |
| Put | 84500 | 47120 | 47120 | 1401.8 | 84031 | 925.0 | 83098 | +1400 | +476.8 | strong |
| Put | 84600 | 5840 | 5840 | 1238.4 | 84401 | 958.1 | 83362 | +1137 | +280.3 | strong |
| Put | 84700 | 1000 | 1000 | 1196.1 | 84407 | 1011.4 | 83504 | +994 | +184.7 | strong |
| Put | 84800 | 1260 | 1260 | 1205.1 | 84463 | 1070.0 | 83595 | +903 | +135.1 | strong |
| Put | 84900 | 1020 | 1020 | 1289.3 | 84313 | 1051.0 | 83611 | +887 | +238.2 | strong |
| Put | 85000 | 35080 | 35080 | 1469.0 | 84306 | 1180.5 | 83531 | +967 | +288.6 | strong |
| Put | 85100 | 1380 | 1380 | 1372.2 | 84542 | 1110.0 | 83728 | +770 | +262.2 | strong |
| Put | 85200 | 1260 | 1260 | 1258.8 | 84731 | 1160.0 | 83941 | +557 | +98.8 | strong |
| Put | 85300 | 1460 | 1460 | 1711.4 | 84206 | 1265.5 | 83589 | +910 | +445.9 | strong |
| Put | 85400 | 600 | 600 | 1736.5 | 84122 | 1326.7 | 83663 | +835 | +409.9 | strong |
| Put | 85500 | 4100 | 4100 | 1475.0 | 84386 | 1425.2 | 84025 | +473 | +49.8 | strong |
| Put | 85600 | 840 | 840 | 1865.5 | 84344 | 1409.0 | 83734 | +764 | +456.6 | strong |
| Put | 85700 | 840 | 840 | 1885.4 | 84368 | 1468.2 | 83815 | +684 | +417.1 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 13 | 62% | +0.29% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 10 | 40% | -0.13% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | -0.01% | -0.86 to +0.47% | 33% of 3 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 100% of 3 | too few (9/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 8 | 50% | -0.18% | -0.61 to +0.19% |  | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 6 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls down · mid walls | 5 | 40% | -0.25% | -0.95 to +0.44% | 67% of 3 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near put wall | 4 | 100% | +0.25% | +0.20 to +0.29% | 50% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 67% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · near put wall | 3 | 67% | +0.27% | -0.33 to +0.80% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 2 | 50% | +0.07% | -0.02 to +0.16% | 100% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.57% | -0.57 to -0.57% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 1 | 100% | +0.03% | +0.03 to +0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 100% | +0.12% | +0.12 to +0.12% |  | too few (1/10) |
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
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | +0.22% | -0.02 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.32% | -0.63 to -0.02% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 133 | 58% | +0.06% | no clear direction |
| intraday | weekly | writers even · few weak writers | 109 | 62% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 31 | 50% | -0.10% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.69% | too few (4/10) |
| intraday | weekly | writers even · weak puts | 5 | 67% | +0.11% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 12 | 36% | -0.12% | no clear direction |
| day | weekly | writers even · few weak writers | 9 | 43% | -0.10% | too few (7/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 49 | 81% | +0.40% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 48 | 68% | +0.27% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 18 | 59% | +0.05% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.09% | too few (5/10) |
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
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 33% | +0.27% | too few (3/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.33% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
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
