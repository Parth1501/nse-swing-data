# Sensex option chain pattern log
Updated 2026-12-14 10:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 213 snapshots over 17 trading days
- 420 patterns logged; 145 different patterns so far

## Latest read (2026-12-14 10:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 3.2 | 84385 | 0.959 | 84500 | 84000 | 85000 | ±1.32% (83271-85500) | 17.65 |
| 2026-12-31 (monthly) | 17.2 | 84383 | 1.097 | 84500 | 84000 | 84500 | ±2.65% (82146-86620) | 15.19 |

- **Weekly, last 30 min**: `PCR up · call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.31%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 119 times before; Sensex was up after it 61% of the time, average +0.16%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 57 times before; Sensex was up after it 72% of the time, average +0.34%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.31%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 43% of the time, average -0.21%. Too few outcomes (7/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 4 times before; Sensex was up after it 33% of the time, average +0.01%. Too few outcomes (3/20) to trade on.
- **Monthly, last 30 min**: `PCR up · quiet OI · walls down · near call wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.12%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 159 times before; Sensex was up after it 54% of the time, average +0.03%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 70 times before; Sensex was up after it 54% of the time, average +0.10%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near call wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -1.01%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 13 times before; Sensex was up after it 38% of the time, average -0.11%. Too few outcomes (13/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 5 times before; Sensex was up after it 40% of the time, average +0.17%. Too few outcomes (5/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 85000, strongest put writers at 84500; weakest call writers at 83900, weakest put writers at 85000. Covers 82% of near-money call OI and 82% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 7960 | 7122 | 1135.2 | 83890 | 1380.0 | 84335 | -50 | -244.8 | weak |
| Call | 83300 | 11120 | 9494 | 1035.0 | 83812 | 1307.2 | 84335 | -50 | -272.2 | weak |
| Call | 83400 | 43560 | 41159 | 1000.8 | 83861 | 1260.0 | 84401 | +16 | -259.2 | weak |
| Call | 83500 | 78620 | 69705 | 939.7 | 83866 | 1151.2 | 84440 | +54 | -211.5 | weak |
| Call | 83600 | 42460 | 41141 | 833.8 | 83781 | 1074.3 | 84434 | +49 | -240.5 | weak |
| Call | 83700 | 63400 | 61151 | 750.3 | 83737 | 1002.5 | 84450 | +65 | -252.2 | weak |
| Call | 83800 | 99820 | 90692 | 719.3 | 83780 | 933.4 | 84519 | +134 | -214.1 | weak |
| Call | 83900 | 128740 | 101488 | 665.4 | 83778 | 866.3 | 84565 | +180 | -200.9 | weak |
| Call | 84000 | 264260 | 108165 | 653.9 | 83885 | 805.0 | 84654 | +269 | -151.1 | medium |
| Call | 84100 | 88020 | 47403 | 592.1 | 83826 | 740.0 | 84692 | +307 | -147.9 | medium |
| Call | 84200 | 72680 | 53480 | 652.7 | 84117 | 683.7 | 84853 | +467 | -31.0 | strong |
| Call | 84300 | 108360 | 72119 | 620.4 | 84205 | 625.0 | 84920 | +535 | -4.6 | strong |
| Call | 84400 | 220400 | 170910 | 624.8 | 84378 | 572.7 | 85025 | +640 | +52.0 | strong |
| Call | 84500 | 797780 | 634778 | 579.5 | 84447 | 524.5 | 85079 | +694 | +54.9 | strong |
| Call | 84600 | 557920 | 515248 | 544.5 | 84452 | 473.6 | 85145 | +759 | +70.9 | strong |
| Call | 84700 | 480340 | 441869 | 510.3 | 84441 | 431.9 | 85210 | +825 | +78.4 | strong |
| Call | 84800 | 371280 | 341035 | 434.2 | 84366 | 390.0 | 85234 | +849 | +44.2 | strong |
| Call | 84900 | 253140 | 228278 | 395.3 | 84403 | 351.4 | 85295 | +910 | +43.9 | strong |
| Call | 85000 | 903180 | 714949 | 362.6 | 84425 | 316.6 | 85363 | +977 | +46.0 | strong |
| Call | 85100 | 178920 | 159134 | 324.5 | 84402 | 284.1 | 85424 | +1039 | +40.4 | strong |
| Call | 85200 | 205660 | 185636 | 288.8 | 84415 | 254.1 | 85489 | +1104 | +34.7 | strong |
| Call | 85300 | 144600 | 129784 | 245.2 | 84308 | 224.9 | 85545 | +1160 | +20.3 | strong |
| Call | 85400 | 148860 | 119405 | 240.2 | 84298 | 200.6 | 85640 | +1255 | +39.6 | strong |
| Call | 85500 | 561800 | 468607 | 203.0 | 84306 | 177.9 | 85703 | +1318 | +25.1 | strong |
| Call | 85600 | 133840 | 121931 | 176.6 | 84215 | 157.0 | 85777 | +1391 | +19.6 | strong |
| Put | 83200 | 183520 | 174038 | 343.9 | 84002 | 158.2 | 82856 | +1529 | +185.7 | strong |
| Put | 83300 | 196860 | 187049 | 337.0 | 84097 | 176.8 | 82963 | +1422 | +160.3 | strong |
| Put | 83400 | 214580 | 200517 | 390.5 | 84044 | 197.8 | 83009 | +1376 | +192.7 | strong |
| Put | 83500 | 404400 | 342435 | 437.7 | 84022 | 220.7 | 83062 | +1323 | +217.0 | strong |
| Put | 83600 | 203880 | 183452 | 517.4 | 83912 | 246.6 | 83083 | +1303 | +270.9 | strong |
| Put | 83700 | 264040 | 244302 | 541.6 | 83934 | 274.1 | 83158 | +1227 | +267.5 | strong |
| Put | 83800 | 288540 | 261843 | 570.9 | 83959 | 302.6 | 83229 | +1156 | +268.3 | strong |
| Put | 83900 | 223820 | 192457 | 603.6 | 83973 | 336.8 | 83296 | +1089 | +266.8 | strong |
| Put | 84000 | 775960 | 553082 | 442.6 | 84350 | 370.4 | 83557 | +828 | +72.3 | strong |
| Put | 84100 | 180360 | 139511 | 484.7 | 84343 | 410.1 | 83615 | +770 | +74.7 | strong |
| Put | 84200 | 165160 | 146959 | 512.1 | 84373 | 451.8 | 83688 | +697 | +60.4 | strong |
| Put | 84300 | 215680 | 185899 | 512.2 | 84435 | 494.3 | 83788 | +597 | +17.9 | strong |
| Put | 84400 | 317600 | 302685 | 540.5 | 84451 | 541.8 | 83859 | +526 | -1.2 | strong |
| Put | 84500 | 697260 | 603536 | 549.5 | 84520 | 591.5 | 83951 | +435 | -42.0 | strong |
| Put | 84600 | 428940 | 384435 | 597.3 | 84522 | 646.5 | 84003 | +382 | -49.2 | strong |
| Put | 84700 | 303700 | 278437 | 570.2 | 84641 | 700.0 | 84130 | +255 | -129.9 | medium |
| Put | 84800 | 164420 | 146166 | 698.9 | 84535 | 760.5 | 84101 | +284 | -61.6 | medium |
| Put | 84900 | 75300 | 64549 | 765.0 | 84521 | 821.1 | 84135 | +250 | -56.1 | medium |
| Put | 85000 | 188780 | 129075 | 795.2 | 84557 | 883.5 | 84205 | +180 | -88.3 | weak |
| Put | 85100 | 30040 | 23918 | 868.5 | 84534 | 951.0 | 84231 | +154 | -82.4 | weak |
| Put | 85200 | 38060 | 33341 | 943.7 | 84533 | 1019.6 | 84256 | +129 | -75.9 | weak |
| Put | 85300 | 22320 | 11572 | 999.7 | 84546 | 1096.6 | 84300 | +85 | -96.9 | weak |
| Put | 85400 | 9300 | 5769 | 1054.6 | 84558 | 1170.1 | 84345 | +40 | -115.5 | weak |
| Put | 85500 | 23060 | 12082 | 1166.5 | 84510 | 1249.9 | 84333 | +52 | -83.3 | weak |
| Put | 85600 | 4680 | 2828 | 1312.4 | 84437 | 1350.7 | 84288 | +98 | -38.3 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82700, weakest put writers at 86200. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 500 | 432 | 1628.8 | 82967 | 2300.0 | 84829 | +446 | -671.2 | strong |
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +649 | +14.4 | strong |
| Call | 83400 | 980 | 976 | 1710.6 | 83545 | 1718.7 | 85111 | +728 | -8.1 | strong |
| Call | 83500 | 14680 | 14640 | 1896.4 | 83840 | 1800.7 | 85396 | +1013 | +95.7 | strong |
| Call | 83600 | 720 | 720 | 1703.8 | 83750 | 1922.7 | 85304 | +921 | -218.8 | strong |
| Call | 83700 | 1140 | 1140 | 1547.5 | 83749 | 1640.0 | 85247 | +864 | -92.5 | strong |
| Call | 83800 | 740 | 740 | 1452.4 | 83764 | 1711.3 | 85252 | +869 | -258.9 | strong |
| Call | 83900 | 1020 | 1017 | 1467.3 | 83859 | 1655.0 | 85367 | +984 | -187.7 | strong |
| Call | 84000 | 53080 | 53080 | 1530.4 | 83957 | 1500.0 | 85530 | +1147 | +30.4 | strong |
| Call | 84100 | 1280 | 1280 | 1437.7 | 84081 | 1477.0 | 85538 | +1155 | -39.3 | strong |
| Call | 84200 | 2460 | 2457 | 1539.3 | 84169 | 1477.5 | 85739 | +1356 | +61.7 | strong |
| Call | 84300 | 780 | 780 | 1373.8 | 84139 | 1477.0 | 85674 | +1291 | -103.2 | strong |
| Call | 84400 | 1360 | 1360 | 1289.7 | 84095 | 1298.3 | 85690 | +1307 | -8.6 | strong |
| Call | 84500 | 49060 | 49060 | 1324.9 | 84008 | 1167.2 | 85825 | +1442 | +157.7 | strong |
| Call | 84600 | 7420 | 7420 | 1405.0 | 84362 | 1151.8 | 86005 | +1622 | +253.2 | strong |
| Call | 84700 | 1660 | 1660 | 1202.3 | 84381 | 1102.8 | 85902 | +1519 | +99.6 | strong |
| Call | 84800 | 1500 | 1500 | 1194.2 | 84445 | 1039.0 | 85994 | +1611 | +155.3 | strong |
| Call | 84900 | 1440 | 1440 | 1116.5 | 84366 | 1013.1 | 86016 | +1633 | +103.3 | strong |
| Call | 85000 | 49060 | 49060 | 1091.6 | 84094 | 943.5 | 86092 | +1709 | +148.2 | strong |
| Call | 85100 | 1360 | 1360 | 1146.2 | 84530 | 1047.7 | 86246 | +1863 | +98.5 | strong |
| Call | 85200 | 980 | 980 | 1009.5 | 84401 | 989.5 | 86210 | +1826 | +20.1 | strong |
| Call | 85300 | 880 | 880 | 899.0 | 83978 | 620.0 | 86199 | +1816 | +279.0 | strong |
| Call | 85400 | 1160 | 1160 | 869.8 | 84083 | 738.9 | 86270 | +1887 | +130.9 | strong |
| Call | 85500 | 8760 | 8760 | 833.7 | 84319 | 710.0 | 86334 | +1951 | +123.7 | strong |
| Call | 85600 | 880 | 880 | 695.8 | 84048 | 730.5 | 86296 | +1913 | -34.7 | strong |
| Put | 83200 | 1000 | 1000 | 671.0 | 84140 | 498.5 | 82529 | +1854 | +172.5 | strong |
| Put | 83300 | 580 | 580 | 835.2 | 84107 | 508.8 | 82465 | +1918 | +326.5 | strong |
| Put | 83400 | 1320 | 1320 | 865.7 | 83866 | 527.5 | 82534 | +1849 | +338.2 | strong |
| Put | 83500 | 21320 | 21185 | 913.3 | 84026 | 571.7 | 82587 | +1796 | +341.6 | strong |
| Put | 83600 | 1420 | 1420 | 924.4 | 83878 | 584.1 | 82676 | +1707 | +340.3 | strong |
| Put | 83700 | 940 | 940 | 1107.7 | 83711 | 630.1 | 82592 | +1791 | +477.6 | strong |
| Put | 83800 | 1280 | 1280 | 963.2 | 84038 | 672.6 | 82837 | +1546 | +290.6 | strong |
| Put | 83900 | 900 | 898 | 1032.9 | 83950 | 687.3 | 82867 | +1516 | +345.6 | strong |
| Put | 84000 | 64020 | 64020 | 1093.5 | 84053 | 747.0 | 82906 | +1477 | +346.5 | strong |
| Put | 84100 | 1840 | 1840 | 1054.3 | 84118 | 799.0 | 83046 | +1337 | +255.3 | strong |
| Put | 84200 | 1540 | 1540 | 1051.6 | 84072 | 828.4 | 83148 | +1235 | +223.2 | strong |
| Put | 84300 | 1300 | 1300 | 1170.6 | 84058 | 863.0 | 83129 | +1254 | +307.6 | strong |
| Put | 84400 | 1760 | 1760 | 1119.4 | 84224 | 939.0 | 83281 | +1102 | +180.3 | strong |
| Put | 84500 | 49480 | 49480 | 1336.1 | 84065 | 946.0 | 83164 | +1219 | +390.1 | strong |
| Put | 84600 | 6820 | 6820 | 1204.0 | 84383 | 1029.2 | 83396 | +987 | +174.8 | strong |
| Put | 84700 | 1260 | 1260 | 1116.3 | 84453 | 1051.8 | 83584 | +799 | +64.5 | strong |
| Put | 84800 | 1600 | 1600 | 1234.3 | 84357 | 1090.0 | 83566 | +817 | +144.3 | strong |
| Put | 84900 | 1120 | 1120 | 1222.4 | 84381 | 1105.3 | 83678 | +705 | +117.1 | strong |
| Put | 85000 | 39700 | 39700 | 1416.0 | 84335 | 1210.0 | 83584 | +799 | +206.1 | strong |
| Put | 85100 | 1460 | 1460 | 1364.2 | 84543 | 1207.2 | 83736 | +647 | +157.0 | strong |
| Put | 85200 | 1140 | 1140 | 1258.8 | 84731 | 1266.2 | 83941 | +442 | -7.4 | strong |
| Put | 85300 | 1440 | 1440 | 1707.6 | 84207 | 1235.0 | 83592 | +791 | +472.6 | strong |
| Put | 85400 | 660 | 660 | 1717.9 | 84123 | 1531.6 | 83682 | +701 | +186.3 | strong |
| Put | 85500 | 4020 | 4020 | 1485.0 | 84391 | 1455.7 | 84015 | +368 | +29.3 | medium |
| Put | 85600 | 900 | 900 | 1844.9 | 84340 | 1555.8 | 83755 | +628 | +289.1 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 26 | 85% | +0.21% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 18 | 53% | +0.15% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 14 | 50% | -0.07% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 11 | 36% | -0.18% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · call writing · walls same · near put wall | 6 | 67% | -0.01% | -0.56 to +0.29% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 5 | 60% | +0.21% | -0.33 to +0.80% | 0% of 2 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 5 | 20% | -0.29% | -0.63 to +0.07% | 100% of 2 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 60% | -0.03% | -0.29 to +0.25% | 33% of 3 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 1 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 0% | -0.36% | -0.53 to -0.20% |  | too few (5/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 75% | +0.70% | -0.15 to +1.20% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 3 | 67% | +0.52% | -0.10 to +1.01% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.12% | +0.12 to +0.12% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 100% | +0.59% | +0.19 to +1.00% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.20% | -0.20 to -0.20% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 160 | 54% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 120 | 61% | +0.16% | up |
| intraday | weekly | call writers stronger · few weak writers | 32 | 48% | -0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | writers even · weak puts | 13 | 62% | +0.27% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 10 | 100% | +0.35% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.55% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 14 | 38% | -0.11% | no clear direction |
| day | weekly | writers even · few weak writers | 9 | 43% | -0.21% | too few (7/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.17% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 71 | 54% | +0.10% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 58 | 72% | +0.34% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 19 | 56% | +0.02% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 9 | 89% | +0.41% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 3 | 100% | +0.75% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.34% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 3 | 100% | +1.00% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.33% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 40% | +0.17% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 33% | +0.01% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.26% | too few (1/10) |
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
