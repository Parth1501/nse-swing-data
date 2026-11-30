# Sensex option chain pattern log
Updated 2026-11-30 10:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 89 snapshots over 8 trading days
- 174 patterns logged; 79 different patterns so far

## Latest read (2026-11-30 10:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 3.2 | 84135 | 0.755 | 84000 | 80000 | 88000 | ±1.39% (82968-85302) | 18.59 |
| 2026-12-31 (monthly) | 31.2 | 84135 | 1.063 | 84500 | 84000 | 84500 | ±3.37% (81301-86970) | 14.29 |

- **Weekly, last 30 min**: `PCR up · put writing · walls up · mid walls`. Seen 3 times before; Sensex was up after it 0% of the time, average -0.46%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 49 times before; Sensex was up after it 59% of the time, average +0.02%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 20 times before; Sensex was up after it 60% of the time, average +0.04%. Too few outcomes (5/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.17%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 100% of the time, average +1.82%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR up · put writing · walls same · near put wall`. Seen 14 times before; Sensex was up after it 38% of the time, average -0.24%. Too few outcomes (13/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 57 times before; Sensex was up after it 56% of the time, average -0.06%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 16 times before; Sensex was up after it 40% of the time, average -0.12%. Too few outcomes (15/20) to trade on.
- **Monthly, today vs previous day**: `PCR down · put writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 5 times before; Sensex was up after it 60% of the time, average -0.09%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 100% of the time, average +0.96%. Too few outcomes (1/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 83500, weakest put writers at 85500. Covers 81% of near-money call OI and 86% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82900 | 11640 | 9366 | 1196.6 | 83735 | 1417.8 | 84097 | -39 | -221.2 | weak |
| Call | 83000 | 62540 | 32085 | 1121.0 | 83703 | 1355.0 | 84121 | -15 | -234.1 | weak |
| Call | 83100 | 17700 | 15678 | 1002.2 | 83642 | 1281.8 | 84102 | -33 | -279.5 | weak |
| Call | 83200 | 34740 | 28909 | 873.5 | 83530 | 1193.3 | 84073 | -62 | -319.9 | weak |
| Call | 83300 | 70320 | 68212 | 772.5 | 83449 | 1130.0 | 84073 | -63 | -357.5 | weak |
| Call | 83400 | 86200 | 84101 | 761.2 | 83514 | 1055.5 | 84161 | +26 | -294.3 | weak |
| Call | 83500 | 198220 | 169741 | 786.6 | 83671 | 989.1 | 84287 | +151 | -202.5 | weak |
| Call | 83600 | 131100 | 127425 | 729.1 | 83664 | 919.5 | 84329 | +194 | -190.4 | medium |
| Call | 83700 | 141360 | 134204 | 717.0 | 83727 | 855.6 | 84417 | +282 | -138.6 | medium |
| Call | 83800 | 146440 | 133916 | 705.3 | 83804 | 797.7 | 84505 | +370 | -92.4 | medium |
| Call | 83900 | 188900 | 167750 | 702.2 | 83944 | 738.1 | 84602 | +467 | -35.9 | strong |
| Call | 84000 | 829940 | 633147 | 675.7 | 83947 | 682.3 | 84676 | +540 | -6.6 | strong |
| Call | 84100 | 485820 | 432533 | 667.8 | 84074 | 625.2 | 84768 | +632 | +42.6 | strong |
| Call | 84200 | 558320 | 508567 | 626.6 | 84073 | 575.8 | 84827 | +691 | +50.8 | strong |
| Call | 84300 | 360500 | 234728 | 587.8 | 83988 | 528.9 | 84888 | +752 | +58.9 | strong |
| Call | 84400 | 234260 | 166784 | 483.4 | 83897 | 483.8 | 84883 | +748 | -0.3 | strong |
| Call | 84500 | 653560 | 457855 | 459.6 | 83957 | 442.9 | 84960 | +824 | +16.7 | strong |
| Call | 84600 | 224460 | 187372 | 433.2 | 83990 | 403.3 | 85033 | +898 | +29.9 | strong |
| Call | 84700 | 224220 | 199248 | 402.5 | 84048 | 366.8 | 85103 | +967 | +35.8 | strong |
| Call | 84800 | 202100 | 180493 | 367.4 | 84001 | 332.1 | 85167 | +1032 | +35.3 | strong |
| Call | 84900 | 186840 | 169466 | 320.9 | 83996 | 299.4 | 85221 | +1085 | +21.5 | strong |
| Call | 85000 | 641220 | 494835 | 302.7 | 83952 | 270.7 | 85303 | +1167 | +32.0 | strong |
| Call | 85100 | 173100 | 157102 | 265.3 | 83963 | 243.7 | 85365 | +1230 | +21.6 | strong |
| Call | 85200 | 161440 | 147295 | 254.7 | 84014 | 218.8 | 85455 | +1319 | +36.0 | strong |
| Call | 85300 | 143320 | 119857 | 236.2 | 84033 | 196.3 | 85536 | +1401 | +39.9 | strong |
| Put | 82900 | 136300 | 128458 | 225.7 | 84055 | 156.3 | 82674 | +1461 | +69.3 | strong |
| Put | 83000 | 439100 | 350007 | 226.8 | 84121 | 176.0 | 82773 | +1362 | +50.8 | strong |
| Put | 83100 | 112380 | 102448 | 248.1 | 84113 | 197.2 | 82852 | +1284 | +50.9 | strong |
| Put | 83200 | 148620 | 132349 | 313.5 | 84020 | 219.8 | 82887 | +1249 | +93.7 | strong |
| Put | 83300 | 162060 | 153991 | 421.4 | 83896 | 244.9 | 82879 | +1257 | +176.4 | strong |
| Put | 83400 | 169600 | 157765 | 391.3 | 83991 | 274.0 | 83009 | +1127 | +117.3 | strong |
| Put | 83500 | 389800 | 326055 | 413.2 | 84020 | 303.1 | 83087 | +1049 | +110.1 | strong |
| Put | 83600 | 176920 | 166552 | 556.3 | 83869 | 336.4 | 83044 | +1092 | +219.9 | strong |
| Put | 83700 | 172020 | 158921 | 512.3 | 84005 | 372.5 | 83188 | +948 | +139.8 | strong |
| Put | 83800 | 236180 | 220948 | 478.7 | 84079 | 410.2 | 83321 | +814 | +68.5 | strong |
| Put | 83900 | 315760 | 288003 | 511.1 | 84090 | 451.6 | 83389 | +747 | +59.4 | strong |
| Put | 84000 | 861200 | 740455 | 528.6 | 84131 | 497.6 | 83471 | +664 | +31.0 | strong |
| Put | 84100 | 615520 | 591304 | 561.0 | 84129 | 541.8 | 83539 | +597 | +19.3 | strong |
| Put | 84200 | 356220 | 341869 | 613.8 | 84132 | 592.1 | 83586 | +549 | +21.7 | strong |
| Put | 84300 | 143680 | 109081 | 668.5 | 84129 | 645.6 | 83632 | +504 | +22.9 | strong |
| Put | 84400 | 92900 | 57803 | 732.5 | 84131 | 701.7 | 83667 | +468 | +30.8 | strong |
| Put | 84500 | 192820 | 125999 | 766.1 | 84126 | 756.5 | 83734 | +402 | +9.6 | strong |
| Put | 84600 | 29720 | 23325 | 858.0 | 84122 | 819.0 | 83742 | +393 | +39.0 | strong |
| Put | 84700 | 21900 | 16741 | 915.3 | 84121 | 881.5 | 83785 | +351 | +33.8 | medium |
| Put | 84800 | 18480 | 13560 | 1026.8 | 84114 | 942.0 | 83773 | +362 | +84.8 | medium |
| Put | 84900 | 10540 | 7022 | 1107.0 | 84082 | 1015.1 | 83793 | +343 | +91.9 | medium |
| Put | 85000 | 38680 | 20860 | 1130.3 | 84114 | 1085.0 | 83870 | +266 | +45.3 | medium |
| Put | 85100 | 6440 | 2460 | 1166.0 | 84135 | 1155.0 | 83934 | +201 | +11.0 | medium |
| Put | 85200 | 4320 | 1506 | 1325.0 | 84099 | 1244.0 | 83875 | +260 | +81.0 | medium |
| Put | 85300 | 13800 | 317 | 1561.0 | 83966 | 1320.5 | 83739 | +397 | +240.5 | strong |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 82200, weakest put writers at 86500. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82900 | 220 | 186 | 1609.0 | 82444 | 2407.8 | 84509 | +374 | -798.9 | medium |
| Call | 83000 | 4400 | 4300 | 2180.5 | 83617 | 2348.8 | 85181 | +1045 | -168.3 | strong |
| Call | 83100 | 600 | 567 | 1626.2 | 82730 | 2289.2 | 84726 | +591 | -663.0 | strong |
| Call | 83200 | 460 | 374 | 1599.7 | 82751 | 2616.2 | 84800 | +664 | -1016.5 | strong |
| Call | 83300 | 480 | 480 | 1782.3 | 83333 | 2035.2 | 85082 | +947 | -252.9 | strong |
| Call | 83400 | 600 | 592 | 1621.0 | 83275 | 1662.0 | 85021 | +886 | -41.0 | strong |
| Call | 83500 | 8980 | 8912 | 2062.2 | 83834 | 2001.2 | 85562 | +1427 | +61.0 | strong |
| Call | 83600 | 700 | 700 | 1790.5 | 83671 | 1968.2 | 85390 | +1255 | -177.7 | strong |
| Call | 83700 | 860 | 860 | 1622.7 | 83374 | 1940.0 | 85323 | +1187 | -317.3 | strong |
| Call | 83800 | 560 | 560 | 1540.0 | 83472 | 1782.2 | 85340 | +1205 | -242.2 | strong |
| Call | 83900 | 680 | 663 | 1490.7 | 83446 | 1373.4 | 85391 | +1255 | +117.3 | strong |
| Call | 84000 | 24720 | 24720 | 1656.4 | 83810 | 1700.0 | 85656 | +1521 | -43.6 | strong |
| Call | 84100 | 620 | 620 | 1583.9 | 83809 | 1651.0 | 85684 | +1548 | -67.1 | strong |
| Call | 84200 | 540 | 536 | 1488.9 | 83645 | 1241.3 | 85689 | +1553 | +247.6 | strong |
| Call | 84300 | 580 | 580 | 1578.6 | 83955 | 1504.5 | 85879 | +1743 | +74.0 | strong |
| Call | 84400 | 760 | 760 | 1440.3 | 83778 | 1485.8 | 85840 | +1705 | -45.4 | strong |
| Call | 84500 | 36020 | 36020 | 1369.0 | 83786 | 1414.0 | 85869 | +1734 | -45.0 | strong |
| Call | 84600 | 600 | 600 | 1370.0 | 83799 | 1349.3 | 85970 | +1835 | +20.7 | strong |
| Call | 84700 | 540 | 540 | 1261.7 | 83626 | 1315.3 | 85962 | +1826 | -53.6 | strong |
| Call | 84800 | 320 | 320 | 1243.1 | 83586 | 1000.2 | 86043 | +1908 | +242.8 | strong |
| Call | 84900 | 520 | 520 | 1163.7 | 83518 | 1194.5 | 86064 | +1928 | -30.9 | strong |
| Call | 85000 | 16180 | 16180 | 1255.5 | 83929 | 1181.8 | 86255 | +2120 | +73.7 | strong |
| Call | 85100 | 600 | 600 | 981.5 | 83518 | 1086.6 | 86081 | +1946 | -105.1 | strong |
| Call | 85200 | 500 | 500 | 980.2 | 83498 | 1056.9 | 86180 | +2045 | -76.7 | strong |
| Call | 85300 | 200 | 200 | 1003.2 | 83797 | 1019.5 | 86303 | +2168 | -16.3 | strong |
| Put | 82900 | 160 | 160 | 1015.8 | 83805 | 1034.0 | 81884 | +2251 | -18.1 | strong |
| Put | 83000 | 10980 | 10603 | 1074.0 | 83772 | 780.0 | 81926 | +2209 | +294.0 | strong |
| Put | 83100 | 140 | 140 | 1134.3 | 83624 | 1164.0 | 81966 | +2170 | -29.6 | strong |
| Put | 83200 | 460 | 460 | 1379.9 | 83227 | 984.0 | 81820 | +2315 | +395.9 | strong |
| Put | 83300 | 340 | 340 | 1447.4 | 83169 | 1236.8 | 81853 | +2283 | +210.6 | strong |
| Put | 83400 | 740 | 740 | 1367.2 | 83446 | 910.2 | 82033 | +2103 | +457.0 | strong |
| Put | 83500 | 8960 | 8709 | 1195.4 | 83869 | 950.5 | 82305 | +1831 | +245.0 | strong |
| Put | 83600 | 1100 | 1100 | 1468.9 | 83406 | 987.8 | 82131 | +2004 | +481.1 | strong |
| Put | 83700 | 660 | 660 | 1520.5 | 83381 | 1027.4 | 82179 | +1956 | +493.1 | strong |
| Put | 83800 | 880 | 880 | 1465.3 | 83587 | 1082.0 | 82335 | +1801 | +383.3 | strong |
| Put | 83900 | 440 | 431 | 1462.9 | 83661 | 1076.5 | 82437 | +1698 | +386.4 | strong |
| Put | 84000 | 23280 | 23280 | 1314.1 | 83976 | 1128.1 | 82686 | +1450 | +186.0 | strong |
| Put | 84100 | 1360 | 1360 | 1462.4 | 83870 | 1183.0 | 82638 | +1498 | +279.4 | strong |
| Put | 84200 | 1780 | 1780 | 1340.3 | 84041 | 1200.0 | 82860 | +1276 | +140.3 | strong |
| Put | 84300 | 1040 | 1040 | 1572.5 | 83837 | 1264.0 | 82728 | +1408 | +308.5 | strong |
| Put | 84400 | 1540 | 1540 | 1693.5 | 83714 | 1298.5 | 82707 | +1429 | +395.0 | strong |
| Put | 84500 | 34640 | 34640 | 1636.5 | 83793 | 1356.2 | 82863 | +1272 | +280.3 | strong |
| Put | 84600 | 940 | 940 | 1691.8 | 83913 | 1458.4 | 82908 | +1227 | +233.4 | strong |
| Put | 84700 | 780 | 780 | 1645.8 | 84081 | 1584.2 | 83054 | +1081 | +61.6 | strong |
| Put | 84800 | 900 | 900 | 1628.9 | 84205 | 1530.0 | 83171 | +964 | +98.9 | strong |
| Put | 84900 | 880 | 880 | 2233.8 | 83202 | 2076.7 | 82666 | +1469 | +157.2 | strong |
| Put | 85000 | 14340 | 14340 | 1752.1 | 84043 | 1608.3 | 83248 | +888 | +143.8 | strong |
| Put | 85100 | 500 | 500 | 1944.0 | 83826 | 1722.8 | 83156 | +979 | +221.2 | strong |
| Put | 85200 | 880 | 880 | 2045.5 | 83782 | 1776.2 | 83154 | +981 | +269.4 | strong |
| Put | 85300 | 1180 | 1180 | 2062.3 | 83810 | 1813.7 | 83238 | +898 | +248.6 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 15 | 38% | -0.24% | -1.29 to +0.23% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 13 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 12 | 64% | -0.16% | -0.94 to +0.16% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 0% | -0.46% | -0.80 to -0.08% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 50% | -0.24% | -1.15 to +0.66% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 3 | 33% | -0.61% | -0.94 to +0.01% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls same · mid walls | 3 | 0% | -0.36% | -0.64 to -0.21% | 100% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | -0.26% | -1.14 to +0.23% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 3 | 0% | -0.38% | -0.44 to -0.32% |  | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 3 | 100% | +0.65% | +0.11 to +0.97% | 0% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 2 | 0% | -0.33% | -0.40 to -0.26% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 50% | +0.45% | -0.00 to +0.90% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls same · near put wall | 2 | 100% | +0.13% | +0.03 to +0.22% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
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
| weekly | PCR up · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 58 | 56% | -0.06% | no clear direction |
| intraday | weekly | writers even · few weak writers | 50 | 59% | +0.02% | no clear direction |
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
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 21 | 60% | +0.04% | too few (5/10) |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 17 | 40% | -0.12% | no clear direction |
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
