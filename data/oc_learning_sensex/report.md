# Sensex option chain pattern log
Updated 2026-12-09 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 179 snapshots over 14 trading days
- 353 patterns logged; 130 different patterns so far

## Latest read (2026-12-09 14:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 1.0 | 84523 | 0.822 | 84500 | 84000 | 86000 | ±0.76% (83877-85169) | 18.03 |
| 2026-12-31 (monthly) | 22.0 | 84523 | 1.025 | 84500 | 84000 | 85000 | ±2.75% (82196-86850) | 13.7 |

- **Weekly, last 30 min**: `PCR up · unwinding · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 104 times before; Sensex was up after it 63% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 86000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 44 times before; Sensex was up after it 86% of the time, average +0.45%. History points to a bull call debit spread, ATM to about the call wall 86000.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 7 times before; Sensex was up after it 50% of the time, average -0.11%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 50% of the time, average +0.41%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR down · call writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 128 times before; Sensex was up after it 58% of the time, average +0.06%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 43 times before; Sensex was up after it 71% of the time, average +0.29%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR down · call writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 10 times before; Sensex was up after it 40% of the time, average -0.13%. Too few outcomes (10/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.50%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 84300, weakest put writers at 85000. Covers 94% of near-money call OI and 91% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 39900 | 6808 | 1046.5 | 84134 | 1342.2 | 84346 | -177 | -295.6 | weak |
| Call | 83400 | 60740 | 7569 | 931.7 | 83967 | 1229.0 | 84332 | -191 | -297.3 | weak |
| Call | 83500 | 90740 | 24503 | 914.8 | 84116 | 1138.5 | 84415 | -108 | -223.7 | weak |
| Call | 83600 | 56720 | 18091 | 779.4 | 83995 | 1057.8 | 84379 | -144 | -278.4 | weak |
| Call | 83700 | 50040 | 23592 | 735.4 | 84091 | 958.8 | 84435 | -88 | -223.4 | weak |
| Call | 83800 | 55100 | 37272 | 698.5 | 84166 | 876.8 | 84498 | -25 | -178.3 | weak |
| Call | 83900 | 77040 | 62724 | 628.0 | 84097 | 795.6 | 84528 | +5 | -167.6 | weak |
| Call | 84000 | 462260 | 388474 | 593.3 | 84254 | 712.9 | 84593 | +70 | -119.6 | weak |
| Call | 84100 | 126180 | 106159 | 542.5 | 84287 | 635.8 | 84642 | +119 | -93.3 | weak |
| Call | 84200 | 204680 | 194462 | 456.9 | 84323 | 564.4 | 84657 | +134 | -107.5 | weak |
| Call | 84300 | 535660 | 524353 | 381.4 | 84329 | 493.4 | 84681 | +158 | -112.1 | weak |
| Call | 84400 | 907220 | 903120 | 334.2 | 84337 | 429.3 | 84734 | +211 | -95.1 | medium |
| Call | 84500 | 2058840 | 2018186 | 356.7 | 84426 | 370.2 | 84857 | +334 | -13.5 | medium |
| Call | 84600 | 1425080 | 1413732 | 359.8 | 84514 | 317.4 | 84960 | +437 | +42.4 | strong |
| Call | 84700 | 1566160 | 1552128 | 375.9 | 84636 | 271.9 | 85076 | +553 | +104.0 | strong |
| Call | 84800 | 1308860 | 1277494 | 353.7 | 84676 | 228.7 | 85154 | +631 | +125.0 | strong |
| Call | 84900 | 1295900 | 1274864 | 287.0 | 84635 | 191.4 | 85187 | +664 | +95.6 | strong |
| Call | 85000 | 2978220 | 2860792 | 231.9 | 84563 | 160.7 | 85232 | +709 | +71.2 | strong |
| Call | 85100 | 1011620 | 997719 | 227.7 | 84650 | 132.9 | 85328 | +805 | +94.8 | strong |
| Call | 85200 | 1314940 | 1291373 | 203.3 | 84648 | 109.8 | 85403 | +880 | +93.5 | strong |
| Call | 85300 | 1483460 | 1452267 | 134.5 | 84515 | 90.0 | 85434 | +911 | +44.5 | strong |
| Call | 85400 | 902700 | 879212 | 149.9 | 84683 | 74.5 | 85550 | +1027 | +75.5 | strong |
| Call | 85500 | 2185960 | 2077617 | 111.7 | 84596 | 60.0 | 85612 | +1089 | +51.8 | strong |
| Call | 85600 | 1071240 | 1030945 | 104.3 | 84648 | 48.5 | 85704 | +1181 | +55.8 | strong |
| Call | 85700 | 809780 | 765174 | 86.7 | 84643 | 40.0 | 85787 | +1264 | +46.8 | strong |
| Put | 83300 | 850940 | 774679 | 56.4 | 84574 | 30.2 | 83244 | +1279 | +26.1 | strong |
| Put | 83400 | 724220 | 646286 | 79.1 | 84536 | 36.8 | 83321 | +1202 | +42.3 | strong |
| Put | 83500 | 1694680 | 1434351 | 92.8 | 84588 | 45.0 | 83407 | +1116 | +47.8 | strong |
| Put | 83600 | 841620 | 690995 | 116.8 | 84514 | 54.0 | 83483 | +1040 | +62.7 | strong |
| Put | 83700 | 885800 | 788293 | 115.6 | 84558 | 66.0 | 83584 | +939 | +49.7 | strong |
| Put | 83800 | 905380 | 836411 | 141.2 | 84549 | 80.0 | 83659 | +864 | +61.2 | strong |
| Put | 83900 | 817620 | 755097 | 176.7 | 84524 | 96.8 | 83723 | +800 | +79.8 | strong |
| Put | 84000 | 2618320 | 2481473 | 182.5 | 84608 | 117.0 | 83817 | +706 | +65.5 | strong |
| Put | 84100 | 807300 | 782964 | 205.0 | 84575 | 139.7 | 83895 | +628 | +65.3 | strong |
| Put | 84200 | 1063620 | 1035422 | 235.3 | 84544 | 166.8 | 83965 | +558 | +68.5 | strong |
| Put | 84300 | 1288160 | 1276265 | 253.8 | 84578 | 197.0 | 84046 | +477 | +56.9 | strong |
| Put | 84400 | 1542500 | 1529036 | 288.2 | 84589 | 234.3 | 84112 | +411 | +53.8 | strong |
| Put | 84500 | 2218220 | 2202512 | 289.6 | 84644 | 275.7 | 84210 | +313 | +13.9 | medium |
| Put | 84600 | 912340 | 910882 | 330.1 | 84634 | 323.6 | 84270 | +253 | +6.5 | medium |
| Put | 84700 | 588180 | 587443 | 367.6 | 84675 | 375.1 | 84332 | +191 | -7.5 | medium |
| Put | 84800 | 380500 | 379512 | 415.9 | 84697 | 434.2 | 84384 | +139 | -18.4 | weak |
| Put | 84900 | 199800 | 199242 | 459.3 | 84714 | 497.5 | 84441 | +82 | -38.2 | weak |
| Put | 85000 | 467860 | 460758 | 497.8 | 84775 | 562.9 | 84502 | +21 | -65.1 | weak |
| Put | 85100 | 89780 | 89375 | 484.1 | 84941 | 636.9 | 84616 | -93 | -152.8 | weak |
| Put | 85200 | 115820 | 115256 | 517.2 | 84977 | 715.6 | 84683 | -160 | -198.4 | weak |
| Put | 85300 | 54120 | 52387 | 591.3 | 84943 | 789.0 | 84709 | -186 | -197.7 | weak |
| Put | 85400 | 23040 | 22310 | 660.3 | 84930 | 880.0 | 84740 | -217 | -219.7 | weak |
| Put | 85500 | 65740 | 59676 | 781.5 | 84854 | 962.1 | 84718 | -195 | -180.6 | weak |
| Put | 85600 | 16060 | 15879 | 844.7 | 84857 | 1058.5 | 84755 | -232 | -213.8 | weak |
| Put | 85700 | 8960 | 8779 | 881.1 | 84915 | 1129.3 | 84819 | -296 | -248.2 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82900, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +528 | -182.9 | strong |
| Call | 83400 | 1120 | 1115 | 1726.2 | 83535 | 2284.6 | 85126 | +603 | -558.3 | strong |
| Call | 83500 | 14900 | 14856 | 1919.0 | 83837 | 1911.0 | 85419 | +896 | +8.0 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +810 | -642.7 | strong |
| Call | 83700 | 1140 | 1140 | 1612.4 | 83689 | 1798.9 | 85312 | +789 | -186.5 | strong |
| Call | 83800 | 520 | 520 | 1472.3 | 83474 | 1830.0 | 85272 | +749 | -357.7 | strong |
| Call | 83900 | 1500 | 1493 | 1537.6 | 83852 | 1670.0 | 85438 | +915 | -132.4 | strong |
| Call | 84000 | 51160 | 51160 | 1563.8 | 83938 | 1772.0 | 85564 | +1041 | -208.2 | strong |
| Call | 84100 | 940 | 940 | 1552.1 | 84095 | 1610.0 | 85652 | +1129 | -57.9 | strong |
| Call | 84200 | 2520 | 2517 | 1591.0 | 84192 | 1521.5 | 85791 | +1268 | +69.5 | strong |
| Call | 84300 | 820 | 820 | 1405.3 | 84023 | 1520.0 | 85705 | +1182 | -114.7 | strong |
| Call | 84400 | 1040 | 1040 | 1372.6 | 83999 | 1551.3 | 85773 | +1250 | -178.7 | strong |
| Call | 84500 | 48840 | 48840 | 1367.2 | 83975 | 1455.9 | 85867 | +1344 | -88.8 | strong |
| Call | 84600 | 6420 | 6420 | 1465.0 | 84378 | 1373.2 | 86065 | +1542 | +91.7 | strong |
| Call | 84700 | 1160 | 1160 | 1296.4 | 84368 | 1237.2 | 85996 | +1473 | +59.2 | strong |
| Call | 84800 | 1060 | 1060 | 1302.7 | 84500 | 1269.5 | 86103 | +1580 | +33.1 | strong |
| Call | 84900 | 1160 | 1160 | 1210.9 | 84353 | 1213.9 | 86111 | +1588 | -3.0 | strong |
| Call | 85000 | 38080 | 38080 | 1143.5 | 84026 | 1175.5 | 86143 | +1620 | -32.0 | strong |
| Call | 85100 | 1440 | 1440 | 1170.3 | 84539 | 1131.5 | 86270 | +1747 | +38.8 | strong |
| Call | 85200 | 1120 | 1120 | 1090.8 | 84462 | 979.0 | 86291 | +1768 | +111.7 | strong |
| Call | 85300 | 800 | 800 | 924.2 | 83985 | 941.2 | 86224 | +1701 | -17.0 | strong |
| Call | 85400 | 920 | 920 | 952.6 | 84003 | 980.5 | 86353 | +1830 | -27.9 | strong |
| Call | 85500 | 7540 | 7540 | 938.7 | 84355 | 949.1 | 86439 | +1916 | -10.4 | strong |
| Call | 85600 | 380 | 380 | 987.7 | 84542 | 842.4 | 86588 | +2065 | +145.3 | strong |
| Call | 85700 | 740 | 740 | 825.0 | 84076 | 1007.1 | 86525 | +2002 | -182.1 | strong |
| Put | 83300 | 620 | 620 | 835.2 | 84107 | 515.5 | 82465 | +2058 | +319.7 | strong |
| Put | 83400 | 860 | 860 | 984.6 | 83800 | 584.8 | 82415 | +2108 | +399.8 | strong |
| Put | 83500 | 17460 | 17296 | 1013.0 | 83968 | 557.5 | 82487 | +2036 | +455.4 | strong |
| Put | 83600 | 820 | 820 | 1114.5 | 83736 | 651.6 | 82486 | +2038 | +462.8 | strong |
| Put | 83700 | 720 | 720 | 1275.2 | 83575 | 587.2 | 82425 | +2098 | +687.9 | strong |
| Put | 83800 | 680 | 680 | 1127.3 | 83945 | 684.0 | 82673 | +1850 | +443.2 | strong |
| Put | 83900 | 1120 | 1117 | 1046.2 | 83962 | 773.5 | 82854 | +1669 | +272.6 | strong |
| Put | 84000 | 56360 | 56360 | 1123.8 | 84069 | 703.8 | 82876 | +1647 | +420.0 | strong |
| Put | 84100 | 1380 | 1380 | 1111.7 | 84200 | 727.8 | 82988 | +1535 | +383.9 | strong |
| Put | 84200 | 1200 | 1200 | 1177.6 | 84123 | 770.6 | 83022 | +1501 | +406.9 | strong |
| Put | 84300 | 1140 | 1140 | 1332.5 | 84069 | 781.6 | 82968 | +1556 | +550.9 | strong |
| Put | 84400 | 1340 | 1340 | 1297.4 | 84097 | 845.8 | 83103 | +1420 | +451.6 | strong |
| Put | 84500 | 46960 | 46960 | 1430.4 | 84002 | 871.1 | 83070 | +1453 | +559.3 | strong |
| Put | 84600 | 6020 | 6020 | 1243.4 | 84400 | 930.9 | 83357 | +1166 | +312.5 | strong |
| Put | 84700 | 980 | 980 | 1199.8 | 84406 | 894.0 | 83500 | +1023 | +305.8 | strong |
| Put | 84800 | 1100 | 1100 | 1230.6 | 84456 | 1004.5 | 83569 | +954 | +226.1 | strong |
| Put | 84900 | 880 | 880 | 1392.6 | 84238 | 1115.6 | 83507 | +1016 | +277.0 | strong |
| Put | 85000 | 35560 | 35560 | 1469.0 | 84306 | 1091.8 | 83531 | +992 | +377.3 | strong |
| Put | 85100 | 1340 | 1340 | 1380.6 | 84543 | 1144.3 | 83719 | +804 | +236.3 | strong |
| Put | 85200 | 1220 | 1220 | 1262.1 | 84738 | 1209.0 | 83938 | +585 | +53.1 | strong |
| Put | 85300 | 1440 | 1440 | 1717.6 | 84201 | 1139.7 | 83582 | +941 | +578.0 | strong |
| Put | 85400 | 580 | 580 | 1750.6 | 84110 | 1395.0 | 83649 | +874 | +355.6 | strong |
| Put | 85500 | 4620 | 4620 | 1497.3 | 84358 | 1342.0 | 84003 | +520 | +155.4 | strong |
| Put | 85600 | 840 | 840 | 1865.5 | 84344 | 1409.0 | 83734 | +789 | +456.6 | strong |
| Put | 85700 | 960 | 960 | 1885.4 | 84368 | 1466.4 | 83815 | +708 | +419.0 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 13 | 62% | +0.29% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 10 | 40% | -0.13% | -0.70 to +0.77% | 50% of 2 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | -0.01% | -0.86 to +0.47% | 0% of 2 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (9/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 8 | 50% | -0.18% | -0.61 to +0.20% |  | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 1 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 5 | 25% | -0.04% | -0.10 to +0.06% | 100% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 5 | 40% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.20% | -0.31 to +1.08% | 50% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 4 | 100% | +0.25% | +0.20 to +0.30% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 3 | 67% | +0.27% | -0.33 to +0.80% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.07% | +0.05 to +0.09% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 2 | 50% | +0.08% | -0.01 to +0.16% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 0% | -0.57% | -0.57 to -0.57% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.09% | +0.09 to +0.09% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.14% | +0.14 to +0.14% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 129 | 58% | +0.06% | no clear direction |
| intraday | weekly | writers even · few weak writers | 105 | 63% | +0.15% | up |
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
| day | monthly | writers even · few weak writers | 11 | 40% | -0.13% | no clear direction |
| day | weekly | writers even · few weak writers | 8 | 50% | -0.11% | too few (6/10) |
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
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 45 | 86% | +0.45% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 44 | 71% | +0.29% | up |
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
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 50% | +0.41% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.50% | too few (2/10) |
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
