# Sensex option chain pattern log
Updated 2026-12-09 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 181 snapshots over 14 trading days
- 357 patterns logged; 130 different patterns so far

## Latest read (2026-12-09 15:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 1.0 | 84512 | 0.811 | 84500 | 83000 | 87000 | ±0.79% (83848-85177) | 18.8 |
| 2026-12-31 (monthly) | 22.0 | 84512 | 1.018 | 84500 | 84000 | 85000 | ±2.78% (82166-86859) | 13.92 |

- **Weekly, last 30 min**: `PCR down · unwinding · walls same · mid walls`. Seen 5 times before; Sensex was up after it 25% of the time, average -0.04%. Too few outcomes (4/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 106 times before; Sensex was up after it 63% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 87000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 46 times before; Sensex was up after it 83% of the time, average +0.42%. History points to a bull call debit spread, ATM to about the call wall 87000.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.46%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 7 times before; Sensex was up after it 50% of the time, average -0.11%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 50% of the time, average +0.41%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 130 times before; Sensex was up after it 58% of the time, average +0.06%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 45 times before; Sensex was up after it 70% of the time, average +0.28%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls up · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.63%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 10 times before; Sensex was up after it 40% of the time, average -0.13%. Too few outcomes (10/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.50%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 86000, strongest put writers at 83000; weakest call writers at 84300, weakest put writers at 85000. Covers 94% of near-money call OI and 91% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 38720 | 8698 | 1129.0 | 84236 | 1241.1 | 84429 | -83 | -112.0 | weak |
| Call | 83400 | 59540 | 7419 | 931.7 | 83967 | 1133.0 | 84332 | -181 | -201.4 | weak |
| Call | 83500 | 90820 | 26468 | 938.6 | 84153 | 1055.8 | 84439 | -74 | -117.2 | weak |
| Call | 83600 | 54260 | 17306 | 779.4 | 83995 | 970.4 | 84379 | -133 | -190.9 | weak |
| Call | 83700 | 41880 | 19745 | 735.4 | 84091 | 884.5 | 84435 | -77 | -149.1 | weak |
| Call | 83800 | 42260 | 28587 | 698.5 | 84166 | 802.2 | 84498 | -14 | -103.8 | weak |
| Call | 83900 | 62540 | 50918 | 628.0 | 84097 | 721.3 | 84528 | +16 | -93.3 | weak |
| Call | 84000 | 330840 | 278031 | 593.3 | 84254 | 642.1 | 84593 | +81 | -48.9 | weak |
| Call | 84100 | 86280 | 72590 | 542.5 | 84287 | 572.0 | 84642 | +130 | -29.5 | weak |
| Call | 84200 | 123220 | 117069 | 456.9 | 84323 | 505.0 | 84657 | +144 | -48.1 | weak |
| Call | 84300 | 314820 | 308174 | 381.4 | 84329 | 438.5 | 84681 | +169 | -57.1 | weak |
| Call | 84400 | 466200 | 464093 | 334.2 | 84337 | 382.8 | 84734 | +222 | -48.6 | medium |
| Call | 84500 | 1387500 | 1360102 | 356.7 | 84426 | 331.0 | 84857 | +344 | +25.7 | medium |
| Call | 84600 | 806480 | 800058 | 359.8 | 84514 | 284.2 | 84960 | +447 | +75.5 | strong |
| Call | 84700 | 855840 | 848172 | 375.9 | 84636 | 243.4 | 85076 | +563 | +132.4 | strong |
| Call | 84800 | 886020 | 864787 | 353.7 | 84676 | 209.5 | 85154 | +641 | +144.2 | strong |
| Call | 84900 | 746640 | 734520 | 287.0 | 84635 | 176.3 | 85187 | +675 | +110.7 | strong |
| Call | 85000 | 1884860 | 1810542 | 231.9 | 84563 | 148.6 | 85232 | +719 | +83.3 | strong |
| Call | 85100 | 705440 | 695746 | 227.7 | 84650 | 125.0 | 85328 | +815 | +102.7 | strong |
| Call | 85200 | 994780 | 976951 | 203.3 | 84648 | 105.7 | 85403 | +891 | +97.6 | strong |
| Call | 85300 | 983860 | 963172 | 134.5 | 84515 | 86.7 | 85434 | +922 | +47.9 | strong |
| Call | 85400 | 582500 | 567343 | 149.9 | 84683 | 73.2 | 85550 | +1037 | +76.7 | strong |
| Call | 85500 | 1654200 | 1572213 | 111.7 | 84596 | 59.9 | 85612 | +1099 | +51.9 | strong |
| Call | 85600 | 775160 | 746002 | 104.3 | 84648 | 46.9 | 85704 | +1192 | +57.5 | strong |
| Call | 85700 | 730220 | 689996 | 86.7 | 84643 | 39.2 | 85787 | +1274 | +47.5 | strong |
| Put | 83300 | 572520 | 521211 | 56.4 | 84574 | 40.6 | 83244 | +1269 | +15.7 | strong |
| Put | 83400 | 510780 | 455815 | 79.1 | 84536 | 50.0 | 83321 | +1192 | +29.1 | strong |
| Put | 83500 | 1298740 | 1099234 | 92.8 | 84588 | 62.1 | 83407 | +1105 | +30.7 | strong |
| Put | 83600 | 529740 | 434932 | 116.8 | 84514 | 73.0 | 83483 | +1029 | +43.8 | strong |
| Put | 83700 | 662280 | 589377 | 115.6 | 84558 | 87.5 | 83584 | +928 | +28.2 | strong |
| Put | 83800 | 741840 | 685329 | 141.2 | 84549 | 106.2 | 83659 | +854 | +35.0 | strong |
| Put | 83900 | 633720 | 585260 | 176.7 | 84524 | 126.2 | 83723 | +789 | +50.5 | strong |
| Put | 84000 | 1615660 | 1531217 | 182.5 | 84608 | 150.2 | 83817 | +695 | +32.3 | strong |
| Put | 84100 | 504420 | 489214 | 205.0 | 84575 | 176.4 | 83895 | +617 | +28.5 | strong |
| Put | 84200 | 714760 | 695811 | 235.3 | 84544 | 212.9 | 83965 | +548 | +22.4 | strong |
| Put | 84300 | 695880 | 689454 | 253.8 | 84578 | 245.2 | 84046 | +466 | +8.7 | strong |
| Put | 84400 | 653440 | 647736 | 288.2 | 84589 | 287.6 | 84112 | +401 | +0.6 | strong |
| Put | 84500 | 1564680 | 1553600 | 289.6 | 84644 | 333.9 | 84210 | +302 | -44.3 | medium |
| Put | 84600 | 636960 | 636032 | 330.4 | 84621 | 388.8 | 84270 | +243 | -58.4 | medium |
| Put | 84700 | 300320 | 299944 | 367.6 | 84675 | 446.9 | 84332 | +180 | -79.2 | weak |
| Put | 84800 | 234800 | 234190 | 415.9 | 84697 | 510.0 | 84384 | +128 | -94.1 | weak |
| Put | 84900 | 130400 | 130036 | 459.3 | 84714 | 574.0 | 84441 | +72 | -114.6 | weak |
| Put | 85000 | 342080 | 336887 | 497.8 | 84775 | 655.0 | 84502 | +10 | -157.2 | weak |
| Put | 85100 | 75840 | 75498 | 484.1 | 84941 | 737.2 | 84616 | -103 | -253.2 | weak |
| Put | 85200 | 105320 | 104807 | 517.2 | 84977 | 805.1 | 84683 | -170 | -287.9 | weak |
| Put | 85300 | 44820 | 43385 | 591.3 | 84943 | 892.8 | 84709 | -196 | -301.5 | weak |
| Put | 85400 | 17360 | 16810 | 660.3 | 84930 | 980.9 | 84740 | -227 | -320.5 | weak |
| Put | 85500 | 59660 | 54157 | 781.5 | 84854 | 1075.7 | 84718 | -206 | -294.1 | weak |
| Put | 85600 | 13160 | 13012 | 844.7 | 84857 | 1149.0 | 84755 | -243 | -304.2 | weak |
| Put | 85700 | 6620 | 6487 | 881.1 | 84915 | 1237.3 | 84819 | -306 | -356.2 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82900, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +539 | -182.9 | strong |
| Call | 83400 | 1120 | 1115 | 1726.2 | 83535 | 2147.3 | 85126 | +614 | -421.1 | strong |
| Call | 83500 | 14840 | 14796 | 1919.0 | 83837 | 2053.4 | 85419 | +907 | -134.4 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +821 | -642.7 | strong |
| Call | 83700 | 1120 | 1120 | 1612.4 | 83689 | 1963.7 | 85312 | +800 | -351.2 | strong |
| Call | 83800 | 520 | 520 | 1472.3 | 83474 | 1830.0 | 85272 | +760 | -357.7 | strong |
| Call | 83900 | 1260 | 1254 | 1537.6 | 83852 | 1830.5 | 85438 | +925 | -292.9 | strong |
| Call | 84000 | 51380 | 51380 | 1564.6 | 83942 | 1704.8 | 85565 | +1052 | -140.2 | strong |
| Call | 84100 | 940 | 940 | 1552.1 | 84095 | 1610.0 | 85652 | +1140 | -57.9 | strong |
| Call | 84200 | 2320 | 2317 | 1591.0 | 84192 | 1649.3 | 85791 | +1279 | -58.3 | strong |
| Call | 84300 | 820 | 820 | 1405.3 | 84023 | 1520.0 | 85705 | +1193 | -114.7 | strong |
| Call | 84400 | 1040 | 1040 | 1372.6 | 83999 | 1493.2 | 85773 | +1260 | -120.7 | strong |
| Call | 84500 | 48760 | 48760 | 1367.2 | 83975 | 1404.8 | 85867 | +1355 | -37.6 | strong |
| Call | 84600 | 6440 | 6440 | 1463.5 | 84379 | 1343.3 | 86063 | +1551 | +120.2 | strong |
| Call | 84700 | 1160 | 1160 | 1296.4 | 84368 | 1287.8 | 85996 | +1484 | +8.7 | strong |
| Call | 84800 | 1180 | 1180 | 1294.7 | 84501 | 1224.7 | 86095 | +1582 | +70.0 | strong |
| Call | 84900 | 1160 | 1160 | 1210.9 | 84353 | 1216.9 | 86111 | +1598 | -6.0 | strong |
| Call | 85000 | 37900 | 37900 | 1143.8 | 84031 | 1115.0 | 86144 | +1631 | +28.8 | strong |
| Call | 85100 | 1480 | 1480 | 1166.7 | 84538 | 1104.2 | 86267 | +1754 | +62.6 | strong |
| Call | 85200 | 1120 | 1120 | 1090.8 | 84462 | 1070.3 | 86291 | +1778 | +20.5 | strong |
| Call | 85300 | 820 | 820 | 926.9 | 83997 | 1031.7 | 86227 | +1714 | -104.8 | strong |
| Call | 85400 | 820 | 820 | 952.6 | 84003 | 930.0 | 86353 | +1840 | +22.7 | strong |
| Call | 85500 | 14680 | 14680 | 920.5 | 84428 | 890.4 | 86421 | +1908 | +30.2 | strong |
| Call | 85600 | 380 | 380 | 987.7 | 84542 | 842.4 | 86588 | +2075 | +145.3 | strong |
| Call | 85700 | 740 | 740 | 825.0 | 84076 | 1007.1 | 86525 | +2013 | -182.1 | strong |
| Put | 83300 | 600 | 600 | 835.2 | 84107 | 511.1 | 82465 | +2048 | +324.1 | strong |
| Put | 83400 | 860 | 860 | 974.2 | 83816 | 550.0 | 82426 | +2087 | +424.2 | strong |
| Put | 83500 | 17500 | 17337 | 1010.1 | 83971 | 599.8 | 82490 | +2023 | +410.3 | strong |
| Put | 83600 | 840 | 840 | 1090.7 | 83771 | 609.3 | 82509 | +2003 | +481.4 | strong |
| Put | 83700 | 680 | 680 | 1257.9 | 83600 | 641.3 | 82442 | +2070 | +616.6 | strong |
| Put | 83800 | 680 | 680 | 1127.3 | 83945 | 684.0 | 82673 | +1840 | +443.2 | strong |
| Put | 83900 | 1100 | 1097 | 1046.2 | 83962 | 683.0 | 82854 | +1659 | +363.2 | strong |
| Put | 84000 | 56540 | 56540 | 1122.5 | 84070 | 749.1 | 82877 | +1635 | +373.4 | strong |
| Put | 84100 | 1360 | 1360 | 1111.7 | 84200 | 788.2 | 82988 | +1524 | +323.4 | strong |
| Put | 84200 | 1180 | 1180 | 1177.6 | 84123 | 786.5 | 83022 | +1490 | +391.1 | strong |
| Put | 84300 | 1140 | 1140 | 1332.5 | 84069 | 816.5 | 82968 | +1545 | +516.0 | strong |
| Put | 84400 | 1260 | 1260 | 1297.4 | 84097 | 925.0 | 83103 | +1410 | +372.4 | strong |
| Put | 84500 | 49840 | 49840 | 1401.8 | 84031 | 942.0 | 83098 | +1414 | +459.8 | strong |
| Put | 84600 | 5900 | 5900 | 1238.4 | 84401 | 983.7 | 83362 | +1151 | +254.7 | strong |
| Put | 84700 | 980 | 980 | 1199.8 | 84406 | 894.0 | 83500 | +1012 | +305.8 | strong |
| Put | 84800 | 1060 | 1060 | 1230.6 | 84456 | 1057.8 | 83569 | +943 | +172.8 | strong |
| Put | 84900 | 880 | 880 | 1327.2 | 84284 | 1122.0 | 83573 | +940 | +205.2 | strong |
| Put | 85000 | 35320 | 35320 | 1469.0 | 84306 | 1157.4 | 83531 | +981 | +311.6 | strong |
| Put | 85100 | 1400 | 1400 | 1372.2 | 84542 | 1184.3 | 83728 | +785 | +187.9 | strong |
| Put | 85200 | 1220 | 1220 | 1262.1 | 84738 | 1233.6 | 83938 | +575 | +28.5 | strong |
| Put | 85300 | 1460 | 1460 | 1711.4 | 84206 | 1265.5 | 83589 | +924 | +445.9 | strong |
| Put | 85400 | 600 | 600 | 1736.5 | 84122 | 1326.7 | 83663 | +849 | +409.9 | strong |
| Put | 85500 | 5800 | 5800 | 1475.0 | 84386 | 1412.9 | 84025 | +488 | +62.1 | strong |
| Put | 85600 | 840 | 840 | 1865.5 | 84344 | 1409.0 | 83734 | +778 | +456.6 | strong |
| Put | 85700 | 840 | 840 | 1885.4 | 84368 | 1468.2 | 83815 | +698 | +417.1 | strong |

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
| monthly | PCR flat · quiet OI · walls same · near call wall | 8 | 50% | -0.18% | -0.61 to +0.19% |  | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 1 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 100% of 1 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls down · mid walls | 5 | 40% | -0.25% | -0.95 to +0.44% | 50% of 2 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near put wall | 4 | 100% | +0.25% | +0.20 to +0.29% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 50% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · near put wall | 3 | 67% | +0.27% | -0.33 to +0.80% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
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
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 2 | 50% | +0.07% | -0.02 to +0.16% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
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
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 0% | -0.57% | -0.57 to -0.57% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 100% | +0.12% | +0.12 to +0.12% |  | too few (1/10) |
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
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 131 | 58% | +0.06% | no clear direction |
| intraday | weekly | writers even · few weak writers | 107 | 63% | +0.15% | up |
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
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 47 | 83% | +0.42% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 46 | 70% | +0.28% | up |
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
