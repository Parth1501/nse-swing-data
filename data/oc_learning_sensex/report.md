# Sensex option chain pattern log
Updated 2026-12-08 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 161 snapshots over 13 trading days
- 317 patterns logged; 118 different patterns so far

## Latest read (2026-12-08 11:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 2.2 | 85139 | 1.112 | 84800 | 84000 | 88000 | ±1.08% (84219-86059) | 17.55 |
| 2026-12-31 (monthly) | 23.2 | 85139 | 0.939 | 84500 | 84000 | 90000 | ±2.79% (82766-87512) | 13.64 |

- **Weekly, last 30 min**: `PCR up · put writing · walls same · near put wall`. Seen 8 times before; Sensex was up after it 100% of the time, average +0.21%. Too few outcomes (8/20) to trade on.
  - Writers: `put writers stronger · weak calls`. Seen 4 times before; Sensex was up after it 67% of the time, average -0.06%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 3 times before; Sensex was up after it 100% of the time, average +0.15%. Too few outcomes (2/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `put writers stronger · weak calls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.63%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.63%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls same · near put wall`. Seen 14 times before; Sensex was up after it 69% of the time, average -0.07%. Too few outcomes (13/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 110 times before; Sensex was up after it 68% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 90000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 69 times before; Sensex was up after it 68% of the time, average +0.07%. History points to a bull call debit spread, ATM to about the call wall 90000.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 9 times before; Sensex was up after it 44% of the time, average -0.06%. Too few outcomes (9/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 6 times before; Sensex was up after it 50% of the time, average -0.21%. Too few outcomes (6/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 86000, strongest put writers at 84000; weakest call writers at 85000, weakest put writers at 86100. Covers 72% of near-money call OI and 77% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83900 | 75040 | 52881 | 581.1 | 83857 | 1421.9 | 84481 | -658 | -840.8 | weak |
| Call | 84000 | 301760 | 178822 | 572.9 | 83931 | 1338.1 | 84573 | -566 | -765.2 | weak |
| Call | 84100 | 78620 | 42201 | 558.9 | 83994 | 1257.3 | 84659 | -480 | -698.4 | weak |
| Call | 84200 | 83740 | 53332 | 486.9 | 83955 | 1168.2 | 84687 | -452 | -681.4 | weak |
| Call | 84300 | 116180 | 73836 | 497.9 | 84127 | 1091.0 | 84798 | -341 | -593.1 | weak |
| Call | 84400 | 157140 | 134982 | 536.2 | 84409 | 1008.8 | 84936 | -203 | -472.5 | weak |
| Call | 84500 | 478240 | 398966 | 492.4 | 84451 | 929.6 | 84992 | -147 | -437.2 | weak |
| Call | 84600 | 266000 | 249115 | 470.1 | 84557 | 858.0 | 85070 | -69 | -387.9 | weak |
| Call | 84700 | 245580 | 223114 | 433.1 | 84559 | 783.3 | 85133 | -6 | -350.2 | weak |
| Call | 84800 | 259500 | 205597 | 392.9 | 84544 | 717.8 | 85193 | +54 | -324.9 | weak |
| Call | 84900 | 153700 | 114920 | 322.2 | 84518 | 649.0 | 85222 | +83 | -326.8 | weak |
| Call | 85000 | 678160 | 493877 | 295.1 | 84413 | 587.2 | 85295 | +156 | -292.1 | weak |
| Call | 85100 | 419340 | 388613 | 391.5 | 84815 | 529.0 | 85491 | +353 | -137.6 | medium |
| Call | 85200 | 558020 | 517734 | 346.4 | 84807 | 472.6 | 85546 | +407 | -126.3 | strong |
| Call | 85300 | 351700 | 304031 | 284.3 | 84730 | 421.1 | 85584 | +445 | -136.8 | strong |
| Call | 85400 | 238200 | 195062 | 236.2 | 84651 | 372.0 | 85636 | +497 | -135.8 | strong |
| Call | 85500 | 526660 | 374556 | 175.6 | 84442 | 326.4 | 85676 | +537 | -150.9 | strong |
| Call | 85600 | 242260 | 193568 | 171.4 | 84607 | 284.8 | 85771 | +632 | -113.4 | strong |
| Call | 85700 | 234840 | 181828 | 142.4 | 84618 | 246.7 | 85842 | +703 | -104.3 | strong |
| Call | 85800 | 221620 | 170466 | 122.0 | 84588 | 212.3 | 85922 | +783 | -90.3 | strong |
| Call | 85900 | 183180 | 115275 | 79.8 | 84306 | 181.8 | 85980 | +841 | -102.0 | strong |
| Call | 86000 | 898120 | 629262 | 74.0 | 84419 | 155.1 | 86074 | +935 | -81.2 | strong |
| Call | 86100 | 179020 | 120914 | 46.3 | 84110 | 130.8 | 86146 | +1007 | -84.4 | strong |
| Call | 86200 | 180160 | 133825 | 42.3 | 84308 | 110.0 | 86242 | +1103 | -67.7 | strong |
| Call | 86300 | 171860 | 128585 | 40.0 | 84363 | 91.7 | 86340 | +1201 | -51.7 | strong |
| Call | 86400 | 313260 | 248575 | 37.7 | 84467 | 75.3 | 86438 | +1299 | -37.6 | strong |
| Put | 83900 | 406560 | 296181 | 355.1 | 84287 | 94.2 | 83545 | +1594 | +260.8 | strong |
| Put | 84000 | 1349660 | 1114947 | 328.4 | 84404 | 106.7 | 83672 | +1467 | +221.8 | strong |
| Put | 84100 | 418480 | 366124 | 341.8 | 84448 | 120.3 | 83758 | +1381 | +221.5 | strong |
| Put | 84200 | 396900 | 343519 | 341.9 | 84506 | 134.6 | 83858 | +1281 | +207.4 | strong |
| Put | 84300 | 389540 | 368902 | 306.7 | 84657 | 154.0 | 83993 | +1146 | +152.7 | strong |
| Put | 84400 | 570980 | 544873 | 322.3 | 84707 | 172.8 | 84078 | +1061 | +149.5 | strong |
| Put | 84500 | 1073420 | 1027397 | 344.3 | 84736 | 196.3 | 84156 | +983 | +148.0 | strong |
| Put | 84600 | 543600 | 532918 | 373.4 | 84761 | 221.0 | 84227 | +912 | +152.4 | strong |
| Put | 84700 | 453380 | 444694 | 392.2 | 84822 | 248.2 | 84308 | +831 | +144.1 | strong |
| Put | 84800 | 339060 | 332300 | 397.7 | 84889 | 278.1 | 84402 | +737 | +119.6 | strong |
| Put | 84900 | 271960 | 267003 | 397.6 | 84945 | 311.6 | 84502 | +637 | +86.1 | strong |
| Put | 85000 | 791580 | 762487 | 450.8 | 84942 | 350.1 | 84549 | +590 | +100.8 | strong |
| Put | 85100 | 396100 | 393864 | 454.3 | 85014 | 391.3 | 84646 | +493 | +63.0 | strong |
| Put | 85200 | 328600 | 326698 | 492.0 | 85030 | 435.1 | 84708 | +431 | +57.0 | strong |
| Put | 85300 | 137060 | 131286 | 546.1 | 85023 | 483.1 | 84754 | +385 | +63.0 | strong |
| Put | 85400 | 54740 | 52504 | 618.8 | 85002 | 533.9 | 84781 | +358 | +84.9 | medium |
| Put | 85500 | 106840 | 92535 | 723.6 | 84947 | 588.8 | 84776 | +362 | +134.8 | medium |
| Put | 85600 | 30460 | 29832 | 720.9 | 85034 | 645.7 | 84879 | +260 | +75.2 | medium |
| Put | 85700 | 17140 | 16559 | 792.4 | 85032 | 710.6 | 84908 | +231 | +81.8 | medium |
| Put | 85800 | 12740 | 11920 | 850.5 | 85041 | 774.8 | 84949 | +189 | +75.8 | medium |
| Put | 85900 | 7440 | 6955 | 967.0 | 84995 | 842.0 | 84933 | +206 | +124.9 | medium |
| Put | 86000 | 69660 | 54190 | 1211.9 | 84813 | 915.0 | 84788 | +351 | +296.9 | medium |
| Put | 86100 | 3840 | 3680 | 1072.2 | 85063 | 998.5 | 85028 | +111 | +73.7 | weak |
| Put | 86200 | 1480 | 1480 | 1097.1 | 85095 | 1064.6 | 85103 | +36 | +32.5 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 83000, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83900 | 1460 | 1452 | 1507.8 | 83755 | 2118.9 | 85408 | +269 | -611.0 | medium |
| Call | 84000 | 55680 | 55680 | 1558.2 | 83924 | 2182.1 | 85558 | +419 | -623.9 | strong |
| Call | 84100 | 980 | 980 | 1525.9 | 84032 | 1754.5 | 85626 | +487 | -228.6 | strong |
| Call | 84200 | 2160 | 2157 | 1599.0 | 84163 | 2034.2 | 85799 | +660 | -435.2 | strong |
| Call | 84300 | 720 | 720 | 1381.2 | 83947 | 1900.0 | 85681 | +542 | -518.8 | strong |
| Call | 84400 | 840 | 840 | 1346.3 | 83821 | 1782.0 | 85746 | +607 | -435.7 | strong |
| Call | 84500 | 48860 | 48860 | 1360.6 | 83930 | 1851.2 | 85861 | +722 | -490.7 | strong |
| Call | 84600 | 5940 | 5940 | 1481.5 | 84371 | 1780.0 | 86082 | +943 | -298.5 | strong |
| Call | 84700 | 660 | 660 | 1224.6 | 84108 | 1375.1 | 85925 | +786 | -150.5 | strong |
| Call | 84800 | 700 | 700 | 1281.8 | 84378 | 1410.8 | 86082 | +943 | -129.0 | strong |
| Call | 84900 | 980 | 980 | 1167.4 | 84240 | 1550.0 | 86067 | +928 | -382.6 | strong |
| Call | 85000 | 35940 | 35940 | 1145.4 | 83962 | 1520.0 | 86145 | +1006 | -374.6 | strong |
| Call | 85100 | 1160 | 1160 | 1175.0 | 84531 | 1460.0 | 86275 | +1136 | -285.0 | strong |
| Call | 85200 | 900 | 900 | 1056.2 | 84385 | 1332.5 | 86256 | +1117 | -276.3 | strong |
| Call | 85300 | 600 | 600 | 867.7 | 83756 | 1246.2 | 86168 | +1029 | -378.4 | strong |
| Call | 85400 | 860 | 860 | 910.6 | 83839 | 1255.9 | 86311 | +1172 | -345.3 | strong |
| Call | 85500 | 5560 | 5560 | 933.5 | 84263 | 1206.1 | 86434 | +1295 | -272.6 | strong |
| Call | 85600 | 560 | 560 | 977.5 | 84494 | 1207.3 | 86578 | +1439 | -229.8 | strong |
| Call | 85700 | 800 | 800 | 825.0 | 84076 | 1136.5 | 86525 | +1386 | -311.5 | strong |
| Call | 85800 | 1280 | 1280 | 667.3 | 83457 | 699.0 | 86467 | +1328 | -31.7 | strong |
| Call | 85900 | 1260 | 1260 | 767.1 | 83498 | 996.6 | 86667 | +1528 | -229.5 | strong |
| Call | 86000 | 14320 | 14320 | 760.8 | 84012 | 970.0 | 86761 | +1622 | -209.2 | strong |
| Call | 86100 | 440 | 440 | 661.1 | 83881 | 568.0 | 86761 | +1622 | +93.1 | strong |
| Call | 86200 | 360 | 360 | 674.7 | 83876 | 859.9 | 86875 | +1736 | -185.2 | strong |
| Call | 86300 | 740 | 740 | 709.7 | 83951 | 698.4 | 87010 | +1871 | +11.3 | strong |
| Call | 86400 | 240 | 240 | 725.4 | 84179 | 494.1 | 87125 | +1986 | +231.2 | strong |
| Put | 83900 | 1040 | 1037 | 1099.5 | 83867 | 613.4 | 82801 | +2338 | +486.1 | strong |
| Put | 84000 | 57920 | 57920 | 1150.7 | 84031 | 557.4 | 82849 | +2290 | +593.2 | strong |
| Put | 84100 | 1520 | 1520 | 1142.0 | 84171 | 602.5 | 82958 | +2181 | +539.5 | strong |
| Put | 84200 | 1140 | 1140 | 1283.9 | 84011 | 590.0 | 82916 | +2223 | +693.9 | strong |
| Put | 84300 | 1080 | 1080 | 1413.8 | 83980 | 654.5 | 82886 | +2253 | +759.4 | strong |
| Put | 84400 | 1300 | 1300 | 1490.8 | 83891 | 732.9 | 82909 | +2230 | +757.9 | strong |
| Put | 84500 | 46140 | 46140 | 1481.1 | 83947 | 703.6 | 83019 | +2120 | +777.5 | strong |
| Put | 84600 | 5540 | 5540 | 1290.9 | 84372 | 751.1 | 83309 | +1830 | +539.8 | strong |
| Put | 84700 | 940 | 940 | 1369.0 | 84284 | 752.0 | 83331 | +1808 | +617.0 | strong |
| Put | 84800 | 1540 | 1540 | 1356.9 | 84361 | 820.2 | 83443 | +1696 | +536.7 | strong |
| Put | 84900 | 860 | 860 | 1613.8 | 84012 | 823.4 | 83286 | +1853 | +790.5 | strong |
| Put | 85000 | 36780 | 36780 | 1494.9 | 84283 | 875.0 | 83505 | +1634 | +619.9 | strong |
| Put | 85100 | 1480 | 1480 | 1402.5 | 84550 | 913.2 | 83697 | +1441 | +489.3 | strong |
| Put | 85200 | 2620 | 2620 | 1269.8 | 84744 | 958.1 | 83930 | +1209 | +311.7 | strong |
| Put | 85300 | 1560 | 1560 | 1808.9 | 84095 | 1022.2 | 83491 | +1648 | +786.7 | strong |
| Put | 85400 | 560 | 560 | 1877.0 | 83966 | 1100.4 | 83523 | +1616 | +776.6 | strong |
| Put | 85500 | 1800 | 1800 | 1912.2 | 84049 | 1091.6 | 83588 | +1551 | +820.6 | strong |
| Put | 85600 | 920 | 920 | 1972.9 | 84282 | 1091.0 | 83627 | +1512 | +881.9 | strong |
| Put | 85700 | 980 | 980 | 1981.1 | 84326 | 1138.8 | 83719 | +1420 | +842.3 | strong |
| Put | 85800 | 900 | 900 | 2074.5 | 84262 | 1184.8 | 83725 | +1413 | +889.8 | strong |
| Put | 85900 | 740 | 740 | 2178.6 | 84342 | 1286.0 | 83721 | +1418 | +892.6 | strong |
| Put | 86000 | 2120 | 2120 | 2058.4 | 84331 | 1310.5 | 83942 | +1197 | +747.9 | strong |
| Put | 86100 | 460 | 460 | 2257.3 | 84367 | 1409.0 | 83843 | +1296 | +848.4 | strong |
| Put | 86200 | 2540 | 2540 | 1866.3 | 84954 | 2018.8 | 84334 | +805 | -152.5 | strong |
| Put | 86300 | 1180 | 1180 | 1930.1 | 84953 | 2068.3 | 84370 | +769 | -138.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 69% | -0.07% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 11 | 64% | +0.33% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 100% | +0.21% | +0.03 to +0.47% | 0% of 2 | too few (8/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls same · mid walls | 6 | 50% | +0.01% | -0.70 to +0.77% | 50% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 50% | -0.33% | -0.94 to +0.17% | 0% of 1 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 5 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 3 | 100% | +0.13% | +0.04 to +0.25% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 3 | 100% | +0.59% | +0.15 to +1.08% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 2 | 100% | +0.57% | +0.34 to +0.80% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.55% | +0.55 to +0.55% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +0.78% | +0.78 to +0.78% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 111 | 68% | +0.15% | up |
| intraday | weekly | writers even · few weak writers | 91 | 75% | +0.25% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 42% | -0.14% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 67% | -0.06% | too few (3/10) |
| intraday | weekly | writers even · weak puts | 5 | 67% | +0.11% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 100% | +0.38% | too few (3/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 10 | 44% | -0.06% | too few (9/10) |
| day | weekly | writers even · few weak writers | 6 | 40% | -0.16% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 2 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 100% | +0.78% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 70 | 68% | +0.07% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 50 | 65% | +0.11% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 40 | 96% | +0.53% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 37 | 74% | +0.33% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 16 | 53% | +0.03% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.09% | too few (5/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.47% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 100% | +0.38% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 100% | +0.15% | too few (2/10) |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 50% | -0.21% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 2 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.78% | too few (1/10) |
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
