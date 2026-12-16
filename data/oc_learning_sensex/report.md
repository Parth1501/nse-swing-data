# Sensex option chain pattern log
Updated 2026-12-16 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 245 snapshots over 19 trading days
- 484 patterns logged; 160 different patterns so far

## Latest read (2026-12-16 12:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 1.1 | 83711 | 0.616 | 83800 | 83000 | 85000 | ±0.73% (83096-84326) | 16.68 |
| 2026-12-31 (monthly) | 15.1 | 83711 | 0.973 | 84500 | 80000 | 85000 | ±2.3% (81783-85639) | 13.96 |

- **Weekly, last 30 min**: `PCR down · call writing · walls same · mid walls`. Seen 13 times before; Sensex was up after it 38% of the time, average -0.14%. Too few outcomes (13/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 40 times before; Sensex was up after it 54% of the time, average -0.06%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 25 times before; Sensex was up after it 62% of the time, average +0.08%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.31%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR down · call writing · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · weak puts`. Seen 15 times before; Sensex was up after it 60% of the time, average +0.23%. Too few outcomes (15/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 10 times before; Sensex was up after it 80% of the time, average +0.36%. Too few outcomes (10/20) to trade on.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 85000, strongest put writers at 83000; weakest call writers at 82200, weakest put writers at 84000. Covers 99% of near-money call OI and 97% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82500 | 10360 | 7115 | 1563.6 | 83948 | 1251.2 | 84064 | +353 | +312.5 | medium |
| Call | 82600 | 3240 | 3240 | 1458.7 | 83997 | 1150.1 | 84059 | +348 | +308.6 | medium |
| Call | 82700 | 5100 | 5065 | 1216.6 | 83833 | 1052.2 | 83917 | +206 | +164.5 | medium |
| Call | 82800 | 5700 | 5700 | 1277.1 | 83912 | 969.2 | 84077 | +366 | +307.9 | medium |
| Call | 82900 | 13020 | 13020 | 1011.4 | 83778 | 884.1 | 83911 | +201 | +127.3 | medium |
| Call | 83000 | 117420 | 104175 | 905.8 | 83774 | 797.2 | 83906 | +195 | +108.6 | medium |
| Call | 83100 | 33260 | 32846 | 908.8 | 83870 | 713.3 | 84009 | +298 | +195.5 | medium |
| Call | 83200 | 45820 | 45434 | 735.3 | 83772 | 636.9 | 83935 | +225 | +98.4 | medium |
| Call | 83300 | 77660 | 76681 | 627.9 | 83733 | 562.5 | 83928 | +217 | +65.4 | medium |
| Call | 83400 | 136220 | 134498 | 647.0 | 83783 | 494.8 | 84047 | +336 | +152.2 | medium |
| Call | 83500 | 618880 | 613779 | 506.9 | 83751 | 430.0 | 84007 | +296 | +76.8 | medium |
| Call | 83600 | 734720 | 733983 | 415.8 | 83742 | 370.2 | 84016 | +305 | +45.6 | medium |
| Call | 83700 | 1553620 | 1552670 | 347.7 | 83733 | 316.9 | 84048 | +337 | +30.8 | medium |
| Call | 83800 | 1858120 | 1855806 | 309.8 | 83745 | 269.9 | 84110 | +399 | +40.0 | strong |
| Call | 83900 | 2002560 | 1997233 | 289.8 | 83771 | 227.6 | 84190 | +479 | +62.2 | strong |
| Call | 84000 | 3495080 | 3431050 | 278.8 | 83810 | 192.1 | 84279 | +568 | +86.7 | strong |
| Call | 84100 | 2105640 | 2093331 | 226.4 | 83766 | 159.8 | 84326 | +616 | +66.6 | strong |
| Call | 84200 | 2089340 | 2085880 | 198.5 | 83745 | 133.1 | 84399 | +688 | +65.4 | strong |
| Call | 84300 | 1788420 | 1784171 | 197.2 | 83812 | 110.5 | 84497 | +786 | +86.8 | strong |
| Call | 84400 | 1349580 | 1343692 | 190.9 | 83852 | 91.1 | 84591 | +880 | +99.8 | strong |
| Call | 84500 | 3942280 | 3871903 | 217.2 | 83938 | 75.1 | 84717 | +1006 | +142.1 | strong |
| Call | 84600 | 1589820 | 1573962 | 220.7 | 83994 | 61.5 | 84821 | +1110 | +159.2 | strong |
| Call | 84700 | 1313480 | 1299075 | 208.8 | 84027 | 50.2 | 84909 | +1198 | +158.6 | strong |
| Call | 84800 | 1443160 | 1432658 | 155.6 | 83969 | 41.2 | 84956 | +1245 | +114.4 | strong |
| Call | 84900 | 1192560 | 1180970 | 135.2 | 83970 | 33.9 | 85035 | +1324 | +101.3 | strong |
| Put | 82500 | 1693080 | 1609746 | 38.4 | 84054 | 24.8 | 82462 | +1249 | +13.7 | strong |
| Put | 82600 | 727160 | 721654 | 42.2 | 83998 | 31.2 | 82558 | +1153 | +11.0 | strong |
| Put | 82700 | 814820 | 806400 | 52.5 | 83967 | 39.4 | 82647 | +1063 | +13.2 | strong |
| Put | 82800 | 834720 | 827058 | 71.7 | 84017 | 49.5 | 82728 | +982 | +22.2 | strong |
| Put | 82900 | 703920 | 698329 | 82.8 | 83941 | 62.0 | 82817 | +894 | +20.8 | strong |
| Put | 83000 | 2254120 | 2157677 | 91.4 | 84075 | 77.5 | 82909 | +802 | +13.9 | strong |
| Put | 83100 | 821800 | 817307 | 100.9 | 83971 | 96.5 | 82999 | +712 | +4.3 | strong |
| Put | 83200 | 845980 | 842484 | 116.9 | 83982 | 117.9 | 83083 | +628 | -1.0 | strong |
| Put | 83300 | 903800 | 898592 | 144.3 | 83997 | 144.1 | 83156 | +555 | +0.2 | strong |
| Put | 83400 | 990100 | 982911 | 187.0 | 83904 | 175.6 | 83213 | +498 | +11.4 | strong |
| Put | 83500 | 1679620 | 1651312 | 208.2 | 83967 | 211.4 | 83292 | +419 | -3.2 | strong |
| Put | 83600 | 1220180 | 1209780 | 248.0 | 83879 | 252.6 | 83352 | +359 | -4.6 | medium |
| Put | 83700 | 1100640 | 1093097 | 287.8 | 83919 | 298.3 | 83412 | +299 | -10.5 | medium |
| Put | 83800 | 1128000 | 1115996 | 345.8 | 83873 | 351.1 | 83454 | +257 | -5.3 | medium |
| Put | 83900 | 702620 | 695834 | 362.2 | 83894 | 409.6 | 83538 | +173 | -47.5 | weak |
| Put | 84000 | 1116200 | 1064172 | 357.4 | 84075 | 472.9 | 83643 | +68 | -115.4 | weak |
| Put | 84100 | 322920 | 317641 | 426.8 | 83995 | 543.9 | 83673 | +38 | -117.1 | weak |
| Put | 84200 | 321600 | 317598 | 501.9 | 84031 | 614.0 | 83698 | +13 | -112.0 | weak |
| Put | 84300 | 230740 | 223979 | 463.7 | 84345 | 692.3 | 83836 | -126 | -228.6 | weak |
| Put | 84400 | 166180 | 163801 | 494.8 | 84375 | 773.8 | 83905 | -194 | -279.0 | weak |
| Put | 84500 | 433860 | 416792 | 432.4 | 84546 | 858.8 | 84068 | -357 | -426.4 | weak |
| Put | 84600 | 247220 | 239326 | 492.6 | 84532 | 940.0 | 84107 | -397 | -447.4 | weak |
| Put | 84700 | 203100 | 197761 | 514.9 | 84591 | 1033.4 | 84185 | -474 | -518.5 | weak |
| Put | 84800 | 131720 | 128029 | 611.0 | 84526 | 1120.5 | 84189 | -478 | -509.5 | weak |
| Put | 84900 | 77900 | 74976 | 720.5 | 84483 | 1202.0 | 84179 | -469 | -481.5 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84500; weakest call writers at -, weakest put writers at 85000. Covers 99% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82500 | 880 | 862 | 2375.4 | 83617 | 1860.8 | 84875 | +1165 | +514.7 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +668 | -10.9 | strong |
| Call | 82700 | 400 | 181 | 1870.2 | 82963 | 1927.0 | 84570 | +859 | -56.8 | strong |
| Call | 82800 | 1800 | 1742 | 2176.6 | 83626 | 1886.2 | 84977 | +1266 | +290.3 | strong |
| Call | 82900 | 340 | 314 | 1765.8 | 82963 | 1600.0 | 84666 | +955 | +165.8 | strong |
| Call | 83000 | 6880 | 6852 | 1985.2 | 83833 | 1560.0 | 84985 | +1274 | +425.2 | strong |
| Call | 83100 | 640 | 612 | 1648.1 | 82895 | 1552.2 | 84748 | +1037 | +95.9 | strong |
| Call | 83200 | 500 | 432 | 1628.8 | 82967 | 2300.0 | 84829 | +1118 | -671.2 | strong |
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +1321 | +14.4 | strong |
| Call | 83400 | 1020 | 1016 | 1681.1 | 83572 | 1245.0 | 85081 | +1370 | +436.1 | strong |
| Call | 83500 | 15480 | 15441 | 1854.5 | 83848 | 1236.0 | 85354 | +1644 | +618.5 | strong |
| Call | 83600 | 1040 | 1040 | 1552.5 | 83773 | 1196.8 | 85152 | +1442 | +355.6 | strong |
| Call | 83700 | 2120 | 2120 | 1372.8 | 83769 | 1120.2 | 85073 | +1362 | +252.6 | strong |
| Call | 83800 | 1660 | 1660 | 1216.2 | 83765 | 1100.0 | 85016 | +1305 | +116.2 | strong |
| Call | 83900 | 1960 | 1957 | 1306.7 | 83872 | 1049.8 | 85207 | +1496 | +256.9 | strong |
| Call | 84000 | 48920 | 48920 | 1448.8 | 83940 | 970.0 | 85449 | +1738 | +478.8 | strong |
| Call | 84100 | 2880 | 2880 | 1184.7 | 83989 | 906.2 | 85285 | +1574 | +278.4 | strong |
| Call | 84200 | 3300 | 3298 | 1319.6 | 84044 | 848.7 | 85520 | +1809 | +470.9 | strong |
| Call | 84300 | 1800 | 1800 | 1127.6 | 84058 | 834.2 | 85428 | +1717 | +293.4 | strong |
| Call | 84400 | 1780 | 1780 | 1171.4 | 84144 | 756.9 | 85571 | +1861 | +414.5 | strong |
| Call | 84500 | 51840 | 51840 | 1260.2 | 84019 | 736.0 | 85760 | +2050 | +524.2 | strong |
| Call | 84600 | 7200 | 7200 | 1351.2 | 84344 | 694.0 | 85951 | +2240 | +657.1 | strong |
| Call | 84700 | 2420 | 2420 | 1089.7 | 84356 | 650.0 | 85790 | +2079 | +439.6 | strong |
| Call | 84800 | 2380 | 2380 | 1028.3 | 84276 | 610.0 | 85828 | +2118 | +418.3 | strong |
| Call | 84900 | 2000 | 2000 | 1003.0 | 84295 | 552.6 | 85903 | +2192 | +450.3 | strong |
| Put | 82500 | 6520 | 6508 | 485.5 | 84047 | 390.0 | 82015 | +1696 | +95.5 | strong |
| Put | 82600 | 1440 | 1440 | 658.5 | 84022 | 306.3 | 81942 | +1769 | +352.2 | strong |
| Put | 82700 | 1840 | 1840 | 630.9 | 83811 | 328.6 | 82069 | +1642 | +302.4 | strong |
| Put | 82800 | 1500 | 1500 | 625.8 | 83929 | 435.6 | 82174 | +1537 | +190.2 | strong |
| Put | 82900 | 1100 | 1100 | 635.4 | 84001 | 385.1 | 82265 | +1446 | +250.3 | strong |
| Put | 83000 | 19400 | 19284 | 677.6 | 84069 | 530.0 | 82322 | +1388 | +147.6 | strong |
| Put | 83100 | 1320 | 1320 | 654.4 | 84014 | 582.0 | 82446 | +1265 | +72.3 | strong |
| Put | 83200 | 1080 | 1080 | 631.9 | 84200 | 346.8 | 82568 | +1143 | +285.1 | strong |
| Put | 83300 | 920 | 920 | 659.4 | 84287 | 365.0 | 82641 | +1070 | +294.4 | strong |
| Put | 83400 | 1220 | 1220 | 812.8 | 83946 | 587.1 | 82587 | +1124 | +225.7 | strong |
| Put | 83500 | 21020 | 20913 | 864.0 | 84040 | 715.0 | 82636 | +1075 | +149.0 | strong |
| Put | 83600 | 1300 | 1300 | 845.8 | 83869 | 800.6 | 82754 | +957 | +45.2 | strong |
| Put | 83700 | 820 | 820 | 980.6 | 83754 | 807.6 | 82719 | +991 | +173.1 | strong |
| Put | 83800 | 820 | 820 | 906.9 | 83967 | 870.0 | 82893 | +818 | +36.9 | strong |
| Put | 83900 | 780 | 779 | 990.7 | 83912 | 883.9 | 82909 | +801 | +106.8 | strong |
| Put | 84000 | 53240 | 53240 | 1055.1 | 84057 | 939.0 | 82945 | +766 | +116.2 | strong |
| Put | 84100 | 1520 | 1520 | 1025.0 | 84093 | 1045.8 | 83075 | +636 | -20.8 | strong |
| Put | 84200 | 780 | 780 | 964.3 | 84074 | 999.8 | 83236 | +475 | -35.5 | strong |
| Put | 84300 | 1080 | 1080 | 1071.2 | 84170 | 924.4 | 83229 | +482 | +146.9 | strong |
| Put | 84400 | 900 | 900 | 1084.6 | 84249 | 1070.0 | 83315 | +395 | +14.6 | strong |
| Put | 84500 | 61000 | 61000 | 1255.7 | 84007 | 1202.3 | 83244 | +466 | +53.3 | strong |
| Put | 84600 | 5500 | 5500 | 1141.7 | 84396 | 1288.0 | 83458 | +252 | -146.3 | medium |
| Put | 84700 | 740 | 740 | 1104.9 | 84447 | 1190.0 | 83595 | +116 | -85.2 | weak |
| Put | 84800 | 2020 | 2020 | 1087.0 | 84363 | 1247.8 | 83713 | -2 | -160.7 | weak |
| Put | 84900 | 900 | 900 | 1191.8 | 84410 | 1275.2 | 83708 | +2 | -83.4 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 27 | 86% | +0.23% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 26 | 71% | +0.18% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 16 | 50% | -0.06% | -0.69 to +1.20% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 14 | 38% | -0.14% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| weekly | PCR down · call writing · walls same · near put wall | 7 | 71% | +0.07% | -0.56 to +0.56% | 0% of 2 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 33% of 3 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 50% | -0.16% | -0.63 to +0.24% | 100% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 0% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 1 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.60% | -0.15 to +1.20% | 0% of 1 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 5 | 60% | -0.14% | -0.74 to +0.20% | 0% of 1 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 5 | 80% | +0.49% | -0.05 to +1.05% | 33% of 3 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 1 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 60% | -0.03% | -0.29 to +0.25% | 33% of 3 | too few (5/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.06% | -0.30 to +0.07% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.15% | -0.43 to +0.16% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 0% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.42% | -0.10 to +1.01% | 0% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · near call wall | 3 | 0% | -0.24% | -0.31 to -0.16% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 67% | +0.38% | -0.04 to +1.00% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 3 | 100% | +0.26% | +0.07 to +0.54% |  | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.07% | -0.41 to +0.28% | 100% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 50% | -0.08% | -0.15 to +0.00% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.00 to +0.06% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 2 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.41% | -0.41 to -0.41% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.89% | -0.89 to -0.89% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.89% | -0.89 to -0.89% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 189 | 56% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 143 | 61% | +0.13% | up |
| intraday | weekly | call writers stronger · few weak writers | 41 | 54% | -0.06% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 16 | 60% | +0.23% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 10 | 100% | +0.35% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 15 | 33% | -0.15% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 33% | -0.28% | too few (9/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · weak puts | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 50% | -0.07% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 87 | 62% | +0.13% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 48% | -0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 69 | 76% | +0.30% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 26 | 62% | +0.08% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 11 | 80% | +0.36% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 40% | -0.36% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 3 | 100% | +0.75% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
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
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +0.00% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.36% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.52% | too few (4/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +2.02% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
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
