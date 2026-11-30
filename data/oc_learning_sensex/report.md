# Sensex option chain pattern log
Updated 2026-11-30 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 97 snapshots over 8 trading days
- 190 patterns logged; 83 different patterns so far

## Latest read (2026-11-30 14:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 3.0 | 84533 | 1.059 | 84300 | 84000 | 88500 | ±1.38% (83368-85698) | 18.88 |
| 2026-12-31 (monthly) | 31.0 | 84533 | 1.02 | 84200 | 84500 | 85000 | ±3.41% (81648-87419) | 14.49 |

- **Weekly, last 30 min**: `PCR up · unwinding · walls same · near put wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.44%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 55 times before; Sensex was up after it 66% of the time, average +0.08%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 33 times before; Sensex was up after it 61% of the time, average +0.04%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.17%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR up · put writing · walls same · near put wall`. Seen 15 times before; Sensex was up after it 50% of the time, average -0.12%. Too few outcomes (14/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 65 times before; Sensex was up after it 58% of the time, average -0.01%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 47 times before; Sensex was up after it 60% of the time, average -0.02%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls up · near put wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.46%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 5 times before; Sensex was up after it 60% of the time, average +0.01%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 4 times before; Sensex was up after it 50% of the time, average -0.35%. Too few outcomes (4/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 86000, strongest put writers at 84000; weakest call writers at 84000, weakest put writers at 85500. Covers 85% of near-money call OI and 92% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 52320 | 50752 | 772.5 | 83449 | 1495.5 | 84073 | -461 | -723.0 | weak |
| Call | 83400 | 56540 | 55163 | 761.2 | 83514 | 1380.0 | 84161 | -372 | -618.8 | weak |
| Call | 83500 | 153460 | 131435 | 787.3 | 83672 | 1329.2 | 84287 | -246 | -541.9 | weak |
| Call | 83600 | 91380 | 88818 | 729.1 | 83664 | 1244.5 | 84329 | -204 | -515.4 | weak |
| Call | 83700 | 97000 | 92133 | 721.4 | 83735 | 1178.0 | 84421 | -112 | -456.6 | weak |
| Call | 83800 | 81960 | 74951 | 705.3 | 83804 | 1099.4 | 84505 | -28 | -394.1 | weak |
| Call | 83900 | 107940 | 95910 | 703.9 | 83947 | 1026.1 | 84604 | +71 | -322.2 | weak |
| Call | 84000 | 608920 | 466806 | 682.2 | 83960 | 961.9 | 84682 | +149 | -279.7 | weak |
| Call | 84100 | 229760 | 204568 | 667.9 | 84074 | 895.0 | 84768 | +235 | -227.0 | medium |
| Call | 84200 | 247080 | 227030 | 624.5 | 84086 | 830.0 | 84825 | +291 | -205.5 | medium |
| Call | 84300 | 294400 | 207870 | 597.0 | 84066 | 769.1 | 84897 | +364 | -172.1 | medium |
| Call | 84400 | 219440 | 183064 | 536.2 | 84141 | 710.6 | 84936 | +403 | -174.4 | strong |
| Call | 84500 | 585700 | 437309 | 499.9 | 84079 | 655.0 | 85000 | +467 | -155.1 | strong |
| Call | 84600 | 432180 | 396401 | 529.0 | 84301 | 602.0 | 85129 | +596 | -73.0 | strong |
| Call | 84700 | 350820 | 327686 | 477.7 | 84284 | 550.0 | 85178 | +645 | -72.3 | strong |
| Call | 84800 | 305920 | 287216 | 434.4 | 84261 | 500.1 | 85234 | +701 | -65.8 | strong |
| Call | 84900 | 206360 | 191931 | 358.7 | 84147 | 455.4 | 85259 | +726 | -96.7 | strong |
| Call | 85000 | 583800 | 470075 | 318.0 | 84046 | 414.8 | 85318 | +785 | -96.7 | strong |
| Call | 85100 | 167680 | 157454 | 290.5 | 84149 | 372.8 | 85391 | +857 | -82.2 | strong |
| Call | 85200 | 154040 | 145203 | 282.8 | 84207 | 337.6 | 85483 | +950 | -54.9 | strong |
| Call | 85300 | 162820 | 142922 | 256.1 | 84183 | 302.2 | 85556 | +1023 | -46.1 | strong |
| Call | 85400 | 176940 | 162006 | 236.3 | 84269 | 269.9 | 85636 | +1103 | -33.6 | strong |
| Call | 85500 | 399140 | 336036 | 208.2 | 84097 | 240.7 | 85708 | +1175 | -32.5 | strong |
| Call | 85600 | 147700 | 128667 | 174.7 | 84033 | 213.4 | 85775 | +1242 | -38.7 | strong |
| Call | 85700 | 143660 | 120917 | 149.8 | 83873 | 190.0 | 85850 | +1317 | -40.2 | strong |
| Call | 85800 | 139800 | 130978 | 140.4 | 84050 | 166.2 | 85940 | +1407 | -25.8 | strong |
| Put | 83300 | 173760 | 166343 | 386.6 | 83965 | 152.9 | 82913 | +1620 | +233.7 | strong |
| Put | 83400 | 189180 | 178955 | 338.5 | 84122 | 170.6 | 83062 | +1472 | +167.9 | strong |
| Put | 83500 | 614920 | 554159 | 320.0 | 84230 | 191.1 | 83180 | +1353 | +128.9 | strong |
| Put | 83600 | 241980 | 232017 | 461.6 | 84033 | 211.5 | 83138 | +1395 | +250.2 | strong |
| Put | 83700 | 197080 | 185018 | 467.5 | 84072 | 236.2 | 83233 | +1301 | +231.3 | strong |
| Put | 83800 | 293920 | 279882 | 436.9 | 84151 | 261.9 | 83363 | +1170 | +175.0 | strong |
| Put | 83900 | 338000 | 312627 | 492.2 | 84119 | 287.6 | 83408 | +1125 | +204.6 | strong |
| Put | 84000 | 1371420 | 1258850 | 456.3 | 84258 | 320.8 | 83544 | +989 | +135.5 | strong |
| Put | 84100 | 685080 | 662874 | 541.9 | 84162 | 351.4 | 83558 | +975 | +190.5 | strong |
| Put | 84200 | 541560 | 529289 | 556.8 | 84225 | 388.4 | 83643 | +890 | +168.5 | strong |
| Put | 84300 | 369600 | 338386 | 568.6 | 84278 | 424.9 | 83731 | +802 | +143.7 | strong |
| Put | 84400 | 341120 | 307827 | 564.5 | 84366 | 465.8 | 83836 | +698 | +98.7 | strong |
| Put | 84500 | 601780 | 537867 | 585.3 | 84416 | 510.2 | 83915 | +618 | +75.1 | strong |
| Put | 84600 | 338480 | 332477 | 556.7 | 84540 | 556.0 | 84043 | +490 | +0.8 | strong |
| Put | 84700 | 193240 | 188357 | 612.5 | 84528 | 604.5 | 84088 | +446 | +8.1 | strong |
| Put | 84800 | 106580 | 102219 | 689.4 | 84502 | 657.0 | 84111 | +422 | +32.3 | strong |
| Put | 84900 | 48600 | 45082 | 781.0 | 84456 | 712.8 | 84119 | +414 | +68.2 | strong |
| Put | 85000 | 121120 | 103917 | 835.3 | 84462 | 769.0 | 84165 | +368 | +66.4 | medium |
| Put | 85100 | 16540 | 12923 | 906.5 | 84444 | 832.4 | 84194 | +340 | +74.0 | medium |
| Put | 85200 | 18460 | 15646 | 918.3 | 84513 | 893.6 | 84282 | +251 | +24.7 | medium |
| Put | 85300 | 20640 | 12531 | 920.6 | 84577 | 962.0 | 84379 | +154 | -41.4 | weak |
| Put | 85400 | 16440 | 14924 | 993.0 | 84572 | 1031.4 | 84407 | +126 | -38.4 | weak |
| Put | 85500 | 24640 | 22954 | 1138.3 | 84497 | 1102.5 | 84362 | +171 | +35.8 | weak |
| Put | 85600 | 2780 | 2324 | 1259.1 | 84456 | 1191.0 | 84341 | +192 | +68.1 | medium |
| Put | 85700 | 1940 | 1050 | 1264.1 | 84525 | 1248.5 | 84436 | +97 | +15.7 | weak |
| Put | 85800 | 980 | 234 | 1398.7 | 84473 | 1255.2 | 84401 | +132 | +143.4 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 82900, weakest put writers at -. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 460 | 460 | 1782.3 | 83333 | 2541.3 | 85082 | +549 | -759.1 | strong |
| Call | 83400 | 600 | 592 | 1621.0 | 83275 | 1662.0 | 85021 | +488 | -41.0 | strong |
| Call | 83500 | 11820 | 11756 | 2149.5 | 84051 | 2326.6 | 85650 | +1116 | -177.0 | strong |
| Call | 83600 | 660 | 660 | 1790.5 | 83671 | 2076.9 | 85390 | +857 | -286.4 | strong |
| Call | 83700 | 880 | 880 | 1637.0 | 83402 | 2248.8 | 85337 | +804 | -611.9 | strong |
| Call | 83800 | 520 | 520 | 1540.0 | 83472 | 2181.8 | 85340 | +807 | -641.7 | strong |
| Call | 83900 | 680 | 663 | 1490.7 | 83446 | 1373.4 | 85391 | +858 | +117.3 | strong |
| Call | 84000 | 31820 | 31820 | 1703.5 | 83938 | 1993.8 | 85703 | +1170 | -290.3 | strong |
| Call | 84100 | 680 | 680 | 1601.3 | 83856 | 1990.5 | 85701 | +1168 | -389.2 | strong |
| Call | 84200 | 500 | 496 | 1498.4 | 83672 | 1835.0 | 85698 | +1165 | -336.6 | strong |
| Call | 84300 | 560 | 560 | 1582.2 | 83989 | 1797.3 | 85882 | +1349 | -215.2 | strong |
| Call | 84400 | 760 | 760 | 1442.8 | 83790 | 1630.8 | 85843 | +1310 | -188.1 | strong |
| Call | 84500 | 37000 | 37000 | 1377.8 | 83811 | 1722.2 | 85878 | +1345 | -344.5 | strong |
| Call | 84600 | 3240 | 3240 | 1514.1 | 84325 | 1600.0 | 86114 | +1581 | -85.9 | strong |
| Call | 84700 | 640 | 640 | 1283.1 | 83727 | 1473.1 | 85983 | +1450 | -190.0 | strong |
| Call | 84800 | 700 | 700 | 1293.3 | 83935 | 1335.7 | 86093 | +1560 | -42.3 | strong |
| Call | 84900 | 860 | 860 | 1210.3 | 83799 | 1492.5 | 86110 | +1577 | -282.2 | strong |
| Call | 85000 | 16880 | 16880 | 1271.5 | 83982 | 1388.3 | 86271 | +1738 | -116.9 | strong |
| Call | 85100 | 620 | 620 | 990.7 | 83548 | 1414.1 | 86091 | +1558 | -423.4 | strong |
| Call | 85200 | 600 | 600 | 1025.6 | 83665 | 1300.0 | 86226 | +1692 | -274.4 | strong |
| Call | 85300 | 160 | 160 | 1003.2 | 83797 | 1235.2 | 86303 | +1770 | -232.0 | strong |
| Call | 85400 | 420 | 420 | 854.2 | 83301 | 1233.1 | 86254 | +1721 | -378.9 | strong |
| Call | 85500 | 3940 | 3940 | 1065.3 | 84025 | 1151.5 | 86565 | +2032 | -86.2 | strong |
| Call | 85600 | 400 | 400 | 854.8 | 83587 | 902.2 | 86455 | +1922 | -47.4 | strong |
| Call | 85700 | 1260 | 1260 | 805.0 | 83472 | 868.0 | 86505 | +1972 | -63.0 | strong |
| Call | 85800 | 960 | 960 | 785.8 | 83406 | 657.3 | 86586 | +2053 | +128.5 | strong |
| Put | 83300 | 420 | 420 | 1319.5 | 83420 | 762.0 | 81981 | +2553 | +557.5 | strong |
| Put | 83400 | 740 | 740 | 1367.2 | 83446 | 783.0 | 82033 | +2500 | +584.1 | strong |
| Put | 83500 | 12520 | 12280 | 1063.3 | 84104 | 825.0 | 82437 | +2096 | +238.3 | strong |
| Put | 83600 | 980 | 980 | 1435.3 | 83468 | 840.4 | 82165 | +2368 | +595.0 | strong |
| Put | 83700 | 580 | 580 | 1520.5 | 83381 | 870.2 | 82179 | +2354 | +650.3 | strong |
| Put | 83800 | 1320 | 1320 | 1269.4 | 83916 | 903.0 | 82531 | +2002 | +366.4 | strong |
| Put | 83900 | 420 | 411 | 1462.9 | 83661 | 932.6 | 82437 | +2096 | +530.2 | strong |
| Put | 84000 | 29340 | 29340 | 1251.1 | 84067 | 985.0 | 82749 | +1784 | +266.1 | strong |
| Put | 84100 | 1340 | 1340 | 1456.0 | 83881 | 1034.7 | 82644 | +1889 | +421.3 | strong |
| Put | 84200 | 1300 | 1300 | 1335.2 | 84046 | 1040.6 | 82865 | +1668 | +294.6 | strong |
| Put | 84300 | 1020 | 1020 | 1572.5 | 83837 | 1148.4 | 82728 | +1806 | +424.1 | strong |
| Put | 84400 | 1520 | 1520 | 1645.3 | 83780 | 1140.0 | 82755 | +1778 | +505.3 | strong |
| Put | 84500 | 36320 | 36320 | 1601.9 | 83846 | 1163.2 | 82898 | +1635 | +438.6 | strong |
| Put | 84600 | 1840 | 1840 | 1435.2 | 84248 | 1215.5 | 83165 | +1368 | +219.7 | strong |
| Put | 84700 | 840 | 840 | 1611.4 | 84114 | 1235.8 | 83089 | +1445 | +375.6 | strong |
| Put | 84800 | 920 | 920 | 1608.7 | 84225 | 1304.1 | 83191 | +1342 | +304.6 | strong |
| Put | 84900 | 780 | 780 | 2211.1 | 83236 | 1348.9 | 82689 | +1844 | +862.2 | strong |
| Put | 85000 | 14200 | 14200 | 1722.9 | 84082 | 1387.6 | 83277 | +1256 | +335.3 | strong |
| Put | 85100 | 480 | 480 | 1944.0 | 83826 | 1391.4 | 83156 | +1377 | +552.6 | strong |
| Put | 85200 | 840 | 840 | 2045.5 | 83782 | 1474.2 | 83154 | +1379 | +571.4 | strong |
| Put | 85300 | 1120 | 1120 | 2052.1 | 83824 | 1491.8 | 83248 | +1285 | +560.4 | strong |
| Put | 85400 | 700 | 700 | 1862.7 | 84099 | 1534.2 | 83537 | +996 | +328.6 | strong |
| Put | 85500 | 2040 | 2040 | 2330.8 | 83599 | 1549.0 | 83169 | +1364 | +781.7 | strong |
| Put | 85600 | 2120 | 2120 | 2077.2 | 84179 | 1997.2 | 83523 | +1010 | +80.1 | strong |
| Put | 85700 | 1280 | 1280 | 2103.4 | 84209 | 2078.3 | 83597 | +936 | +25.0 | strong |
| Put | 85800 | 1580 | 1580 | 2094.7 | 84242 | 2142.8 | 83705 | +828 | -48.0 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 16 | 50% | -0.12% | -1.29 to +0.59% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 14 | 0% | -0.06% | -0.06 to -0.06% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 58% | -0.15% | -0.94 to +0.16% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 5 | 80% | +0.40% | -0.06 to +0.97% | 0% of 1 | too few (5/10) |
| weekly | PCR up · put writing · walls same · mid walls | 5 | 40% | -0.07% | -0.64 to +0.39% | 100% of 1 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 4 | 25% | -0.19% | -0.44 to +0.39% |  | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.23% | -0.80 to +0.47% | 100% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls same · near put wall | 3 | 67% | +0.05% | -0.10 to +0.22% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 50% | -0.24% | -1.15 to +0.66% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 3 | 33% | -0.61% | -0.94 to +0.01% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | -0.11% | -1.14 to +0.59% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 2 | 0% | -0.33% | -0.40 to -0.26% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.01% | -0.35 to +0.36% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.68% | +0.47 to +0.90% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 0% | -0.44% | -0.44 to -0.44% | 100% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 0% | -0.09% | -0.09 to -0.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 0% | -0.09% | -0.09 to -0.09% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 0% | -0.70% | -0.70 to -0.70% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 0% | -0.95% | -0.95 to -0.95% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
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
| weekly | PCR flat · put and call writing · walls same · mid walls | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +1.43% | +1.43 to +1.43% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 66 | 58% | -0.01% | no clear direction |
| intraday | weekly | writers even · few weak writers | 56 | 66% | +0.08% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers | 16 | 20% | -0.35% | down |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 6 | 17% | +0.06% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 0% | -0.10% | too few (2/10) |
| intraday | weekly | writers even · weak puts | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | writers even · weak puts | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls | 1 | 0% | -0.50% | too few (1/10) |
| day | monthly | writers even · few weak writers | 6 | 60% | +0.01% | too few (5/10) |
| day | weekly | writers even · few weak writers | 5 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +1.43% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 48 | 60% | -0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 34 | 61% | +0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 22 | 86% | +0.28% | too few (7/10) |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 18 | 53% | +0.03% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 10 | 22% | -0.18% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 4 | 0% | -0.21% | too few (4/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 0% | -0.10% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 50% | -0.35% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +1.43% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +1.43% | too few (1/10) |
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
