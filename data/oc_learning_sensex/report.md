# Sensex option chain pattern log
Updated 2026-11-30 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 95 snapshots over 8 trading days
- 186 patterns logged; 83 different patterns so far

## Latest read (2026-11-30 13:47:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 3.1 | 84619 | 1.028 | 84300 | 84000 | 88500 | ±1.36% (83467-85771) | 18.54 |
| 2026-12-31 (monthly) | 31.1 | 84619 | 0.981 | 84100 | 84500 | 85000 | ±3.41% (81736-87502) | 14.45 |

- **Weekly, last 30 min**: `PCR up · put writing · walls same · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.13%. Too few outcomes (2/20) to trade on.
  - Writers: `put writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.01%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 1 times before; Sensex was up after it 100% of the time, average +0.01%. Too few outcomes (1/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `put writers stronger · few weak writers`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m up`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls same · near put wall`. Seen 12 times before; Sensex was up after it 64% of the time, average -0.16%. Too few outcomes (11/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 63 times before; Sensex was up after it 62% of the time, average +0.01%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 45 times before; Sensex was up after it 66% of the time, average -0.01%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls up · near put wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.46%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 5 times before; Sensex was up after it 60% of the time, average +0.03%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 4 times before; Sensex was up after it 50% of the time, average -0.35%. Too few outcomes (4/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 86000, strongest put writers at 84000; weakest call writers at 84000, weakest put writers at 85700. Covers 85% of near-money call OI and 92% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83400 | 57320 | 55924 | 761.2 | 83514 | 1486.8 | 84161 | -458 | -725.6 | weak |
| Call | 83500 | 153680 | 131600 | 786.6 | 83671 | 1430.3 | 84287 | -333 | -643.7 | weak |
| Call | 83600 | 93840 | 91209 | 729.1 | 83664 | 1335.0 | 84329 | -290 | -605.9 | weak |
| Call | 83700 | 96140 | 91273 | 717.0 | 83727 | 1271.1 | 84417 | -202 | -554.1 | weak |
| Call | 83800 | 84360 | 77145 | 705.3 | 83804 | 1177.5 | 84505 | -114 | -472.2 | weak |
| Call | 83900 | 111640 | 99140 | 702.2 | 83944 | 1102.0 | 84602 | -17 | -399.9 | weak |
| Call | 84000 | 606900 | 462993 | 675.7 | 83947 | 1028.3 | 84676 | +56 | -352.6 | weak |
| Call | 84100 | 231420 | 206037 | 667.8 | 84074 | 962.4 | 84768 | +149 | -294.5 | weak |
| Call | 84200 | 271060 | 249064 | 624.5 | 84086 | 891.5 | 84825 | +205 | -266.9 | medium |
| Call | 84300 | 284300 | 195573 | 581.6 | 84024 | 828.5 | 84882 | +262 | -246.9 | medium |
| Call | 84400 | 266540 | 222356 | 536.2 | 84141 | 767.5 | 84936 | +317 | -231.2 | medium |
| Call | 84500 | 522940 | 374549 | 472.4 | 84000 | 707.9 | 84972 | +353 | -235.5 | medium |
| Call | 84600 | 377680 | 341088 | 511.8 | 84249 | 648.0 | 85112 | +493 | -136.2 | strong |
| Call | 84700 | 336020 | 312886 | 473.5 | 84271 | 594.5 | 85174 | +554 | -120.9 | strong |
| Call | 84800 | 246660 | 227956 | 412.3 | 84178 | 543.1 | 85212 | +593 | -130.8 | strong |
| Call | 84900 | 211880 | 197065 | 358.7 | 84147 | 494.9 | 85259 | +639 | -136.2 | strong |
| Call | 85000 | 526520 | 412795 | 302.9 | 83973 | 449.9 | 85303 | +684 | -147.0 | strong |
| Call | 85100 | 147300 | 137074 | 277.3 | 84088 | 406.2 | 85377 | +758 | -128.9 | strong |
| Call | 85200 | 133880 | 125043 | 273.0 | 84151 | 365.3 | 85473 | +854 | -92.3 | strong |
| Call | 85300 | 151500 | 131582 | 251.1 | 84149 | 329.1 | 85551 | +932 | -78.0 | strong |
| Call | 85400 | 180720 | 165467 | 236.3 | 84269 | 294.2 | 85636 | +1017 | -57.9 | strong |
| Call | 85500 | 335300 | 272196 | 199.8 | 83991 | 261.2 | 85700 | +1081 | -61.4 | strong |
| Call | 85600 | 138260 | 119227 | 171.3 | 83991 | 232.2 | 85771 | +1152 | -60.9 | strong |
| Call | 85700 | 135320 | 112577 | 146.3 | 83820 | 205.8 | 85846 | +1227 | -59.5 | strong |
| Call | 85800 | 132680 | 123659 | 137.8 | 84006 | 181.2 | 85938 | +1319 | -43.3 | strong |
| Put | 83400 | 208500 | 197231 | 338.5 | 84122 | 154.5 | 83062 | +1558 | +184.0 | strong |
| Put | 83500 | 610680 | 546935 | 329.1 | 84207 | 172.9 | 83171 | +1448 | +156.2 | strong |
| Put | 83600 | 244900 | 234532 | 469.5 | 84017 | 191.0 | 83130 | +1489 | +278.5 | strong |
| Put | 83700 | 210420 | 197406 | 470.3 | 84066 | 211.5 | 83230 | +1389 | +258.8 | strong |
| Put | 83800 | 294620 | 280125 | 443.1 | 84138 | 235.1 | 83357 | +1262 | +208.0 | strong |
| Put | 83900 | 364000 | 336676 | 492.2 | 84119 | 259.2 | 83408 | +1211 | +232.9 | strong |
| Put | 84000 | 1461240 | 1340495 | 457.4 | 84255 | 288.4 | 83543 | +1077 | +169.0 | strong |
| Put | 84100 | 744960 | 720813 | 541.9 | 84162 | 317.4 | 83558 | +1061 | +224.5 | strong |
| Put | 84200 | 633380 | 619029 | 556.8 | 84225 | 349.2 | 83643 | +976 | +207.6 | strong |
| Put | 84300 | 409680 | 375081 | 568.6 | 84278 | 384.9 | 83731 | +888 | +183.7 | strong |
| Put | 84400 | 350160 | 315063 | 567.4 | 84361 | 421.5 | 83833 | +787 | +145.9 | strong |
| Put | 84500 | 574880 | 508059 | 596.5 | 84399 | 461.1 | 83904 | +716 | +135.3 | strong |
| Put | 84600 | 329980 | 323585 | 559.9 | 84536 | 504.2 | 84040 | +579 | +55.6 | strong |
| Put | 84700 | 177560 | 172401 | 619.0 | 84521 | 550.5 | 84081 | +538 | +68.5 | strong |
| Put | 84800 | 94040 | 89120 | 709.5 | 84479 | 599.0 | 84090 | +529 | +110.5 | strong |
| Put | 84900 | 37200 | 33682 | 810.6 | 84422 | 651.4 | 84089 | +530 | +159.3 | strong |
| Put | 85000 | 123180 | 105360 | 837.6 | 84459 | 704.0 | 84162 | +457 | +133.6 | strong |
| Put | 85100 | 15920 | 11940 | 929.1 | 84419 | 761.0 | 84171 | +448 | +168.1 | strong |
| Put | 85200 | 14400 | 11586 | 937.7 | 84491 | 813.6 | 84262 | +357 | +124.1 | medium |
| Put | 85300 | 15320 | 6205 | 924.6 | 84574 | 873.2 | 84375 | +244 | +51.4 | medium |
| Put | 85400 | 9240 | 7678 | 1002.1 | 84565 | 948.0 | 84398 | +221 | +54.2 | medium |
| Put | 85500 | 18020 | 16334 | 1166.1 | 84469 | 1017.6 | 84334 | +285 | +148.4 | medium |
| Put | 85600 | 2640 | 2078 | 1285.0 | 84426 | 1076.2 | 84315 | +304 | +208.9 | medium |
| Put | 85700 | 2580 | 1397 | 1264.1 | 84525 | 1149.8 | 84436 | +183 | +114.3 | weak |
| Put | 85800 | 980 | 234 | 1398.7 | 84473 | 1247.5 | 84401 | +218 | +151.2 | medium |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 83100, weakest put writers at -. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83400 | 600 | 592 | 1621.0 | 83275 | 1662.0 | 85021 | +402 | -41.0 | strong |
| Call | 83500 | 11940 | 11875 | 2149.5 | 84051 | 2387.1 | 85650 | +1030 | -237.5 | strong |
| Call | 83600 | 660 | 660 | 1790.5 | 83671 | 2076.9 | 85390 | +771 | -286.4 | strong |
| Call | 83700 | 860 | 860 | 1622.7 | 83374 | 1940.0 | 85323 | +704 | -317.3 | strong |
| Call | 83800 | 520 | 520 | 1540.0 | 83472 | 2186.4 | 85340 | +721 | -646.4 | strong |
| Call | 83900 | 680 | 663 | 1490.7 | 83446 | 1373.4 | 85391 | +771 | +117.3 | strong |
| Call | 84000 | 31880 | 31880 | 1703.5 | 83938 | 2037.9 | 85703 | +1084 | -334.4 | strong |
| Call | 84100 | 660 | 660 | 1589.5 | 83834 | 1706.4 | 85690 | +1070 | -116.9 | strong |
| Call | 84200 | 500 | 496 | 1498.4 | 83672 | 1835.0 | 85698 | +1079 | -336.6 | strong |
| Call | 84300 | 580 | 580 | 1582.2 | 83989 | 1661.5 | 85882 | +1263 | -79.3 | strong |
| Call | 84400 | 760 | 760 | 1442.8 | 83790 | 1630.8 | 85843 | +1224 | -188.1 | strong |
| Call | 84500 | 36740 | 36740 | 1374.8 | 83804 | 1749.5 | 85875 | +1256 | -374.6 | strong |
| Call | 84600 | 3160 | 3160 | 1511.4 | 84319 | 1696.2 | 86111 | +1492 | -184.8 | strong |
| Call | 84700 | 640 | 640 | 1283.1 | 83727 | 1473.1 | 85983 | +1364 | -190.0 | strong |
| Call | 84800 | 700 | 700 | 1293.3 | 83935 | 1335.7 | 86093 | +1474 | -42.3 | strong |
| Call | 84900 | 860 | 860 | 1210.3 | 83799 | 1492.5 | 86110 | +1491 | -282.2 | strong |
| Call | 85000 | 16920 | 16920 | 1271.5 | 83982 | 1470.2 | 86271 | +1652 | -198.7 | strong |
| Call | 85100 | 620 | 620 | 990.7 | 83548 | 1408.2 | 86091 | +1471 | -417.5 | strong |
| Call | 85200 | 560 | 560 | 1006.0 | 83599 | 1333.5 | 86206 | +1587 | -327.4 | strong |
| Call | 85300 | 160 | 160 | 1003.2 | 83797 | 1235.2 | 86303 | +1684 | -232.0 | strong |
| Call | 85400 | 420 | 420 | 854.2 | 83301 | 1233.1 | 86254 | +1635 | -378.9 | strong |
| Call | 85500 | 3880 | 3880 | 1063.8 | 84017 | 1190.0 | 86564 | +1945 | -126.2 | strong |
| Call | 85600 | 400 | 400 | 854.8 | 83587 | 902.2 | 86455 | +1836 | -47.4 | strong |
| Call | 85700 | 1260 | 1260 | 805.0 | 83472 | 868.0 | 86505 | +1886 | -63.0 | strong |
| Call | 85800 | 960 | 960 | 785.8 | 83406 | 657.3 | 86586 | +1967 | +128.5 | strong |
| Put | 83400 | 740 | 740 | 1367.2 | 83446 | 783.0 | 82033 | +2586 | +584.1 | strong |
| Put | 83500 | 12400 | 12160 | 1065.6 | 84099 | 775.7 | 82434 | +2185 | +289.9 | strong |
| Put | 83600 | 1160 | 1160 | 1435.3 | 83468 | 819.9 | 82165 | +2455 | +615.5 | strong |
| Put | 83700 | 580 | 580 | 1520.5 | 83381 | 870.2 | 82179 | +2440 | +650.3 | strong |
| Put | 83800 | 860 | 860 | 1465.3 | 83587 | 904.0 | 82335 | +2285 | +561.3 | strong |
| Put | 83900 | 440 | 431 | 1462.9 | 83661 | 1046.3 | 82437 | +2182 | +416.6 | strong |
| Put | 84000 | 29060 | 29060 | 1253.7 | 84063 | 935.6 | 82746 | +1873 | +318.1 | strong |
| Put | 84100 | 1320 | 1320 | 1462.4 | 83870 | 1090.2 | 82638 | +1982 | +372.2 | strong |
| Put | 84200 | 1360 | 1360 | 1335.2 | 84046 | 1003.9 | 82865 | +1754 | +331.4 | strong |
| Put | 84300 | 1020 | 1020 | 1572.5 | 83837 | 1148.4 | 82728 | +1892 | +424.1 | strong |
| Put | 84400 | 1680 | 1680 | 1645.3 | 83780 | 1085.7 | 82755 | +1864 | +559.6 | strong |
| Put | 84500 | 36780 | 36780 | 1601.9 | 83846 | 1121.2 | 82898 | +1721 | +480.6 | strong |
| Put | 84600 | 1160 | 1160 | 1564.3 | 84080 | 1186.5 | 83036 | +1583 | +377.7 | strong |
| Put | 84700 | 840 | 840 | 1620.6 | 84104 | 1168.2 | 83079 | +1540 | +452.5 | strong |
| Put | 84800 | 900 | 900 | 1622.6 | 84211 | 1291.6 | 83177 | +1442 | +331.0 | strong |
| Put | 84900 | 760 | 760 | 2233.8 | 83202 | 1334.6 | 82666 | +1953 | +899.2 | strong |
| Put | 85000 | 14300 | 14300 | 1725.3 | 84079 | 1322.6 | 83275 | +1345 | +402.7 | strong |
| Put | 85100 | 480 | 480 | 1944.0 | 83826 | 1417.0 | 83156 | +1463 | +527.0 | strong |
| Put | 85200 | 840 | 840 | 2045.5 | 83782 | 1437.7 | 83154 | +1465 | +607.9 | strong |
| Put | 85300 | 1100 | 1100 | 2062.3 | 83810 | 1463.2 | 83238 | +1382 | +599.1 | strong |
| Put | 85400 | 700 | 700 | 1862.7 | 84099 | 1534.2 | 83537 | +1082 | +328.6 | strong |
| Put | 85500 | 2040 | 2040 | 2330.8 | 83599 | 1549.0 | 83169 | +1450 | +781.7 | strong |
| Put | 85600 | 2120 | 2120 | 2077.2 | 84179 | 1997.2 | 83523 | +1096 | +80.1 | strong |
| Put | 85700 | 1280 | 1280 | 2103.4 | 84209 | 2078.3 | 83597 | +1023 | +25.0 | strong |
| Put | 85800 | 1580 | 1580 | 2094.7 | 84242 | 2142.8 | 83705 | +914 | -48.0 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 15 | 50% | -0.10% | -1.29 to +0.69% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 64% | -0.16% | -0.94 to +0.16% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · near put wall | 13 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| weekly | PCR up · put writing · walls same · mid walls | 5 | 40% | -0.02% | -0.64 to +0.49% | 100% of 1 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 4 | 25% | -0.16% | -0.44 to +0.49% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 4 | 100% | +0.54% | +0.11 to +0.97% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.20% | -0.80 to +0.57% | 100% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls same · near put wall | 3 | 100% | +0.13% | +0.03 to +0.22% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 50% | -0.24% | -1.15 to +0.66% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 3 | 33% | -0.61% | -0.94 to +0.01% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | -0.07% | -1.14 to +0.70% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 2 | 0% | -0.33% | -0.40 to -0.26% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.06% | -0.35 to +0.46% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.73% | +0.57 to +0.90% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.21% | +0.21 to +0.21% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 0% | -0.70% | -0.70 to -0.70% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 0% | -0.95% | -0.95 to -0.95% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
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
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +1.54% | +1.54 to +1.54% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 64 | 62% | +0.01% | no clear direction |
| intraday | weekly | writers even · few weak writers | 54 | 68% | +0.10% | up |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers | 16 | 20% | -0.34% | down |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 6 | 17% | +0.06% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | writers even · weak puts | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls | 1 | 0% | -0.50% | too few (1/10) |
| day | monthly | writers even · few weak writers | 6 | 60% | +0.03% | too few (5/10) |
| day | weekly | writers even · few weak writers | 4 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +1.54% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 |  |  | too few (0/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 46 | 66% | -0.01% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 32 | 63% | +0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 22 | 86% | +0.34% | too few (7/10) |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 18 | 53% | +0.06% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 10 | 22% | -0.17% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 4 | 0% | -0.21% | too few (4/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 50% | -0.35% | too few (4/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +1.54% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +1.54% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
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
