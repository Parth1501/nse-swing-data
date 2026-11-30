# Sensex option chain pattern log
Updated 2026-11-30 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 93 snapshots over 8 trading days
- 182 patterns logged; 82 different patterns so far

## Latest read (2026-11-30 12:47:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 3.1 | 84442 | 0.99 | 84100 | 84000 | 88000 | ±1.34% (83312-85572) | 18.19 |
| 2026-12-31 (monthly) | 31.1 | 84442 | 1.027 | 84300 | 84000 | 84500 | ±3.34% (81623-87260) | 14.2 |

- **Weekly, last 30 min**: `PCR flat · put and call writing · walls same · near put wall`. Seen 3 times before; Sensex was up after it 100% of the time, average +0.65%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 53 times before; Sensex was up after it 67% of the time, average +0.07%. History points to a bull call debit spread, ATM to about the call wall 88000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 31 times before; Sensex was up after it 62% of the time, average +0.03%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.17%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 61 times before; Sensex was up after it 61% of the time, average -0.02%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 43 times before; Sensex was up after it 64% of the time, average -0.03%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls up · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 5 times before; Sensex was up after it 60% of the time, average -0.01%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 4 times before; Sensex was up after it 50% of the time, average -0.35%. Too few outcomes (4/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 86000, strongest put writers at 84000; weakest call writers at 83500, weakest put writers at -. Covers 83% of near-money call OI and 90% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 28700 | 23883 | 873.5 | 83530 | 1429.5 | 84073 | -368 | -556.1 | weak |
| Call | 83300 | 57820 | 56087 | 772.5 | 83449 | 1368.0 | 84073 | -369 | -595.5 | weak |
| Call | 83400 | 67640 | 65993 | 761.2 | 83514 | 1284.6 | 84161 | -281 | -523.4 | weak |
| Call | 83500 | 164840 | 141157 | 786.6 | 83671 | 1208.0 | 84287 | -155 | -421.4 | weak |
| Call | 83600 | 104180 | 101259 | 729.1 | 83664 | 1133.0 | 84329 | -113 | -403.9 | weak |
| Call | 83700 | 107480 | 102039 | 717.0 | 83727 | 1056.8 | 84417 | -25 | -339.8 | weak |
| Call | 83800 | 110540 | 101086 | 705.3 | 83804 | 987.8 | 84505 | +64 | -282.5 | weak |
| Call | 83900 | 139240 | 123650 | 702.2 | 83944 | 919.0 | 84602 | +160 | -216.8 | weak |
| Call | 84000 | 696940 | 531683 | 675.7 | 83947 | 856.0 | 84676 | +234 | -180.2 | medium |
| Call | 84100 | 319720 | 284652 | 667.8 | 84074 | 789.2 | 84768 | +326 | -121.4 | medium |
| Call | 84200 | 447140 | 410856 | 624.5 | 84086 | 731.2 | 84825 | +383 | -106.7 | strong |
| Call | 84300 | 365120 | 251170 | 581.6 | 84024 | 671.0 | 84882 | +440 | -89.4 | strong |
| Call | 84400 | 377600 | 315006 | 536.2 | 84141 | 618.0 | 84936 | +495 | -81.8 | strong |
| Call | 84500 | 614160 | 434266 | 462.9 | 83972 | 564.8 | 84963 | +521 | -101.9 | strong |
| Call | 84600 | 253540 | 216948 | 437.9 | 84039 | 515.4 | 85038 | +596 | -77.5 | strong |
| Call | 84700 | 217760 | 194626 | 402.7 | 84060 | 469.9 | 85103 | +661 | -67.2 | strong |
| Call | 84800 | 205200 | 185297 | 371.8 | 84041 | 425.6 | 85172 | +730 | -53.8 | strong |
| Call | 84900 | 175580 | 160548 | 325.2 | 84032 | 384.9 | 85225 | +784 | -59.7 | strong |
| Call | 85000 | 584420 | 457359 | 301.7 | 83968 | 346.9 | 85302 | +860 | -45.2 | strong |
| Call | 85100 | 187060 | 174074 | 277.3 | 84088 | 312.6 | 85377 | +936 | -35.4 | strong |
| Call | 85200 | 152040 | 139676 | 254.1 | 84035 | 279.9 | 85454 | +1012 | -25.8 | strong |
| Call | 85300 | 127080 | 107162 | 234.8 | 84042 | 249.8 | 85535 | +1093 | -15.0 | strong |
| Call | 85400 | 118220 | 102967 | 202.8 | 84058 | 222.9 | 85603 | +1161 | -20.1 | strong |
| Call | 85500 | 364200 | 295657 | 199.8 | 83991 | 198.1 | 85700 | +1258 | +1.8 | strong |
| Call | 85600 | 132720 | 113431 | 168.2 | 83950 | 174.7 | 85768 | +1326 | -6.5 | strong |
| Call | 85700 | 148660 | 123159 | 144.8 | 83800 | 154.4 | 85845 | +1403 | -9.6 | strong |
| Put | 83200 | 174380 | 158175 | 291.1 | 84068 | 148.7 | 82909 | +1533 | +142.4 | strong |
| Put | 83300 | 179860 | 172000 | 392.7 | 83949 | 166.2 | 82907 | +1534 | +226.5 | strong |
| Put | 83400 | 175900 | 164631 | 374.7 | 84025 | 186.2 | 83025 | +1416 | +188.6 | strong |
| Put | 83500 | 485760 | 422015 | 375.1 | 84087 | 208.0 | 83125 | +1317 | +167.1 | strong |
| Put | 83600 | 224880 | 214512 | 495.4 | 83961 | 232.2 | 83105 | +1337 | +263.2 | strong |
| Put | 83700 | 211540 | 198441 | 470.6 | 84066 | 257.7 | 83229 | +1212 | +212.9 | strong |
| Put | 83800 | 309620 | 294388 | 443.1 | 84138 | 286.8 | 83357 | +1085 | +156.3 | strong |
| Put | 83900 | 366960 | 339203 | 494.1 | 84115 | 317.6 | 83406 | +1036 | +176.4 | strong |
| Put | 84000 | 1294020 | 1173275 | 481.2 | 84204 | 351.1 | 83519 | +923 | +130.1 | strong |
| Put | 84100 | 731240 | 707024 | 546.8 | 84152 | 386.4 | 83553 | +889 | +160.4 | strong |
| Put | 84200 | 568900 | 554549 | 580.4 | 84180 | 427.9 | 83620 | +822 | +152.5 | strong |
| Put | 84300 | 387040 | 352441 | 580.3 | 84256 | 467.6 | 83720 | +722 | +112.7 | strong |
| Put | 84400 | 309120 | 274023 | 588.2 | 84324 | 512.1 | 83812 | +630 | +76.1 | strong |
| Put | 84500 | 352340 | 285519 | 697.0 | 84232 | 560.8 | 83803 | +639 | +136.2 | strong |
| Put | 84600 | 80940 | 74545 | 734.7 | 84272 | 611.9 | 83865 | +576 | +122.9 | strong |
| Put | 84700 | 50820 | 45661 | 802.0 | 84254 | 665.5 | 83898 | +544 | +136.6 | strong |
| Put | 84800 | 37200 | 32280 | 899.4 | 84237 | 722.5 | 83901 | +541 | +176.9 | strong |
| Put | 84900 | 19780 | 16262 | 977.8 | 84214 | 787.4 | 83922 | +520 | +190.4 | strong |
| Put | 85000 | 59260 | 41440 | 1030.8 | 84222 | 843.7 | 83969 | +472 | +187.1 | strong |
| Put | 85100 | 10860 | 6880 | 1047.5 | 84273 | 907.6 | 84053 | +389 | +139.8 | strong |
| Put | 85200 | 6440 | 3626 | 1186.7 | 84219 | 980.0 | 84013 | +428 | +206.7 | strong |
| Put | 85300 | 9760 | 645 | 1260.1 | 84222 | 1066.7 | 84040 | +402 | +193.4 | strong |
| Put | 85400 | 2900 | 1338 | 1227.3 | 84321 | 1135.0 | 84173 | +269 | +92.3 | medium |
| Put | 85500 | 8800 | 7114 | 1342.2 | 84280 | 1214.2 | 84158 | +284 | +128.0 | medium |
| Put | 85600 | 1360 | 798 | 1605.0 | 84120 | 1295.3 | 83995 | +447 | +309.7 | strong |
| Put | 85700 | 1620 | 437 | 1461.6 | 84331 | 1370.0 | 84238 | +203 | +91.6 | medium |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 82900, weakest put writers at -. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 460 | 374 | 1599.7 | 82751 | 2616.2 | 84800 | +358 | -1016.5 | medium |
| Call | 83300 | 460 | 460 | 1782.3 | 83333 | 2201.5 | 85082 | +641 | -419.2 | strong |
| Call | 83400 | 600 | 592 | 1621.0 | 83275 | 1662.0 | 85021 | +579 | -41.0 | strong |
| Call | 83500 | 8840 | 8775 | 2066.1 | 83851 | 2191.7 | 85566 | +1124 | -125.5 | strong |
| Call | 83600 | 660 | 660 | 1790.5 | 83671 | 2076.9 | 85390 | +949 | -286.4 | strong |
| Call | 83700 | 860 | 860 | 1622.7 | 83374 | 1940.0 | 85323 | +881 | -317.3 | strong |
| Call | 83800 | 540 | 540 | 1540.0 | 83472 | 1883.5 | 85340 | +898 | -343.5 | strong |
| Call | 83900 | 680 | 663 | 1490.7 | 83446 | 1373.4 | 85391 | +949 | +117.3 | strong |
| Call | 84000 | 30120 | 30120 | 1684.0 | 83899 | 1900.7 | 85684 | +1242 | -216.7 | strong |
| Call | 84100 | 660 | 660 | 1589.5 | 83834 | 1706.4 | 85690 | +1248 | -116.9 | strong |
| Call | 84200 | 520 | 516 | 1498.4 | 83672 | 1735.0 | 85698 | +1257 | -236.6 | strong |
| Call | 84300 | 580 | 580 | 1582.2 | 83989 | 1661.5 | 85882 | +1440 | -79.3 | strong |
| Call | 84400 | 760 | 760 | 1442.8 | 83790 | 1630.8 | 85843 | +1401 | -188.1 | strong |
| Call | 84500 | 36900 | 36900 | 1374.8 | 83804 | 1587.0 | 85875 | +1433 | -212.2 | strong |
| Call | 84600 | 2400 | 2400 | 1466.2 | 84226 | 1525.0 | 86066 | +1624 | -58.8 | strong |
| Call | 84700 | 640 | 640 | 1283.1 | 83727 | 1473.1 | 85983 | +1541 | -190.0 | strong |
| Call | 84800 | 700 | 700 | 1293.3 | 83935 | 1335.7 | 86093 | +1652 | -42.3 | strong |
| Call | 84900 | 860 | 860 | 1210.3 | 83799 | 1325.5 | 86110 | +1669 | -115.3 | strong |
| Call | 85000 | 16060 | 16060 | 1255.8 | 83932 | 1320.0 | 86256 | +1814 | -64.2 | strong |
| Call | 85100 | 620 | 620 | 990.7 | 83548 | 1266.1 | 86091 | +1649 | -275.4 | strong |
| Call | 85200 | 560 | 560 | 1006.0 | 83599 | 1221.6 | 86206 | +1764 | -215.6 | strong |
| Call | 85300 | 180 | 180 | 1003.2 | 83797 | 1163.2 | 86303 | +1862 | -160.0 | strong |
| Call | 85400 | 520 | 520 | 854.2 | 83301 | 1114.6 | 86254 | +1812 | -260.4 | strong |
| Call | 85500 | 3720 | 3720 | 1056.3 | 83981 | 1071.8 | 86556 | +2115 | -15.5 | strong |
| Call | 85600 | 400 | 400 | 854.8 | 83587 | 902.2 | 86455 | +2013 | -47.4 | strong |
| Call | 85700 | 1260 | 1260 | 805.0 | 83472 | 868.0 | 86505 | +2063 | -63.0 | strong |
| Put | 83200 | 320 | 320 | 1379.9 | 83227 | 750.5 | 81820 | +2622 | +629.3 | strong |
| Put | 83300 | 360 | 360 | 1412.4 | 83234 | 817.5 | 81888 | +2554 | +594.9 | strong |
| Put | 83400 | 740 | 740 | 1367.2 | 83446 | 910.2 | 82033 | +2409 | +457.0 | strong |
| Put | 83500 | 8740 | 8500 | 1190.0 | 83877 | 842.5 | 82310 | +2132 | +347.4 | strong |
| Put | 83600 | 1100 | 1100 | 1468.9 | 83406 | 987.8 | 82131 | +2311 | +481.1 | strong |
| Put | 83700 | 660 | 660 | 1520.5 | 83381 | 1027.4 | 82179 | +2262 | +493.1 | strong |
| Put | 83800 | 860 | 860 | 1465.3 | 83587 | 949.3 | 82335 | +2107 | +516.0 | strong |
| Put | 83900 | 440 | 431 | 1462.9 | 83661 | 1046.3 | 82437 | +2005 | +416.6 | strong |
| Put | 84000 | 27500 | 27500 | 1271.9 | 84032 | 1002.6 | 82728 | +1714 | +269.3 | strong |
| Put | 84100 | 1320 | 1320 | 1462.4 | 83870 | 1090.2 | 82638 | +1804 | +372.2 | strong |
| Put | 84200 | 1500 | 1500 | 1335.2 | 84046 | 1103.0 | 82865 | +1577 | +232.3 | strong |
| Put | 84300 | 1020 | 1020 | 1572.5 | 83837 | 1148.4 | 82728 | +1714 | +424.1 | strong |
| Put | 84400 | 1660 | 1660 | 1651.8 | 83770 | 1187.9 | 82748 | +1693 | +463.9 | strong |
| Put | 84500 | 35020 | 35020 | 1626.1 | 83807 | 1200.9 | 82874 | +1568 | +425.2 | strong |
| Put | 84600 | 1140 | 1140 | 1616.1 | 84006 | 1260.4 | 82984 | +1458 | +355.7 | strong |
| Put | 84700 | 820 | 820 | 1631.6 | 84091 | 1330.4 | 83068 | +1373 | +301.2 | strong |
| Put | 84800 | 920 | 920 | 1622.6 | 84211 | 1335.6 | 83177 | +1264 | +287.0 | strong |
| Put | 84900 | 760 | 760 | 2233.8 | 83202 | 1396.2 | 82666 | +1776 | +837.6 | strong |
| Put | 85000 | 13400 | 13400 | 1752.1 | 84043 | 1428.3 | 83248 | +1194 | +323.8 | strong |
| Put | 85100 | 480 | 480 | 1944.0 | 83826 | 1479.2 | 83156 | +1286 | +464.8 | strong |
| Put | 85200 | 880 | 880 | 2045.5 | 83782 | 1776.2 | 83154 | +1287 | +269.4 | strong |
| Put | 85300 | 1160 | 1160 | 2062.3 | 83810 | 1579.3 | 83238 | +1204 | +483.0 | strong |
| Put | 85400 | 760 | 760 | 1862.7 | 84099 | 1822.5 | 83537 | +904 | +40.3 | strong |
| Put | 85500 | 2280 | 2280 | 2330.8 | 83599 | 1700.0 | 83169 | +1272 | +630.8 | strong |
| Put | 85600 | 2120 | 2120 | 2077.2 | 84179 | 1997.2 | 83523 | +919 | +80.1 | strong |
| Put | 85700 | 1280 | 1280 | 2103.4 | 84209 | 2078.3 | 83597 | +845 | +25.0 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 15 | 50% | -0.15% | -1.29 to +0.48% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 13 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 12 | 64% | -0.16% | -0.94 to +0.16% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put writing · walls same · mid walls | 5 | 40% | -0.11% | -0.64 to +0.28% | 100% of 1 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 4 | 100% | +0.65% | +0.11 to +0.97% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.25% | -0.80 to +0.36% | 100% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 4 | 25% | -0.22% | -0.44 to +0.28% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 3 | 33% | -0.61% | -0.94 to +0.01% |  | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 50% | -0.24% | -1.15 to +0.66% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | -0.14% | -1.14 to +0.48% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | -0.05% | -0.35 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 2 | 0% | -0.33% | -0.40 to -0.26% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.63% | +0.36 to +0.90% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls same · near put wall | 2 | 100% | +0.13% | +0.03 to +0.22% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 0% | -0.95% | -0.95 to -0.95% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 0% | -0.70% | -0.70 to -0.70% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 1 | 100% | +0.25% | +0.25 to +0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +1.32% | +1.32 to +1.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 62 | 61% | -0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 54 | 67% | +0.07% | up |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers | 16 | 20% | -0.35% | down |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 6 | 17% | +0.06% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | writers even · weak puts | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls | 1 | 0% | -0.50% | too few (1/10) |
| day | monthly | writers even · few weak writers | 6 | 60% | -0.01% | too few (5/10) |
| day | weekly | writers even · few weak writers | 5 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +1.32% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 44 | 64% | -0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 32 | 62% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 22 | 86% | +0.22% | too few (7/10) |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 18 | 53% | -0.00% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 10 | 22% | -0.19% | too few (9/10) |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 50% | -0.35% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +1.32% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +1.32% | too few (1/10) |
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
