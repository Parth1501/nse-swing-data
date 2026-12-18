# Sensex option chain pattern log
Updated 2026-12-18 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 279 snapshots over 21 trading days
- 551 patterns logged; 168 different patterns so far

## Latest read (2026-12-18 15:46:00)

Sensex trend: weekly **bullish**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 (weekly) | 6.0 | 83654 | 1.439 | 83700 | 81000 | 86500 | ±1.29% (82574-84735) | 12.54 |
| 2026-12-31 (monthly) | 13.0 | 83654 | 0.937 | 84000 | 82000 | 85000 | ±1.86% (82101-85208) | 12.16 |

- **Weekly, last 30 min**: `PCR up · unwinding · walls down · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.15%. Too few outcomes (1/20) to trade on.
  - Writers: `put writers stronger · few weak writers`. Seen 16 times before; Sensex was up after it 50% of the time, average -0.02%. Too few outcomes (14/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `put writers stronger · few weak writers`. Seen 2 times before; Sensex was up after it 0% of the time, average -0.04%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls same · mid walls`. Seen 6 times before; Sensex was up after it 33% of the time, average -0.21%. Too few outcomes (6/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 199 times before; Sensex was up after it 53% of the time, average +0.02%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 15 times before; Sensex was up after it 33% of the time, average -0.16%. Too few outcomes (15/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-24

Strongest call writers at 84000, strongest put writers at 83300; weakest call writers at 82800, weakest put writers at 84200. Covers 69% of near-money call OI and 76% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82400 | 1220 | 753 | 1365.0 | 83441 | 1584.5 | 83765 | +111 | -219.5 | weak |
| Call | 82500 | 7740 | 3825 | 1260.0 | 83436 | 1508.3 | 83760 | +106 | -248.3 | weak |
| Call | 82600 | 1740 | 655 | 1123.5 | 83350 | 1420.3 | 83724 | +69 | -296.8 | weak |
| Call | 82700 | 5320 | 3378 | 1048.1 | 83338 | 1333.9 | 83748 | +94 | -285.8 | weak |
| Call | 82800 | 5780 | 4108 | 983.9 | 83350 | 1259.5 | 83784 | +129 | -275.6 | weak |
| Call | 82900 | 10520 | 6849 | 949.1 | 83394 | 1179.9 | 83849 | +195 | -230.8 | medium |
| Call | 83000 | 51440 | 37158 | 894.0 | 83395 | 1103.5 | 83894 | +240 | -209.5 | medium |
| Call | 83100 | 22280 | 18663 | 870.9 | 83462 | 1033.7 | 83971 | +316 | -162.8 | medium |
| Call | 83200 | 40360 | 35933 | 700.9 | 83266 | 961.5 | 83901 | +246 | -260.6 | medium |
| Call | 83300 | 111740 | 105276 | 648.0 | 83266 | 877.3 | 83948 | +294 | -229.3 | medium |
| Call | 83400 | 163740 | 151339 | 619.1 | 83319 | 821.6 | 84019 | +365 | -202.5 | medium |
| Call | 83500 | 329920 | 169099 | 573.6 | 83323 | 756.5 | 84074 | +419 | -182.9 | strong |
| Call | 83600 | 97220 | 76538 | 556.3 | 83396 | 703.6 | 84156 | +502 | -147.3 | strong |
| Call | 83700 | 134000 | 109965 | 546.2 | 83498 | 642.0 | 84246 | +592 | -95.8 | strong |
| Call | 83800 | 162860 | 133270 | 544.9 | 83592 | 586.4 | 84345 | +691 | -41.5 | strong |
| Call | 83900 | 171700 | 156240 | 538.2 | 83697 | 539.3 | 84438 | +784 | -1.1 | strong |
| Call | 84000 | 413040 | 265964 | 387.5 | 83390 | 488.0 | 84388 | +733 | -100.5 | strong |
| Call | 84100 | 123940 | 81519 | 403.3 | 83579 | 439.4 | 84503 | +849 | -36.1 | strong |
| Call | 84200 | 97400 | 63177 | 329.9 | 83445 | 395.2 | 84530 | +876 | -65.3 | strong |
| Call | 84300 | 93400 | 70687 | 318.3 | 83530 | 362.8 | 84618 | +964 | -44.5 | strong |
| Call | 84400 | 61280 | 45167 | 273.9 | 83474 | 320.1 | 84674 | +1020 | -46.2 | strong |
| Call | 84500 | 256100 | 150176 | 237.9 | 83424 | 288.6 | 84738 | +1083 | -50.8 | strong |
| Call | 84600 | 76840 | 47662 | 213.0 | 83393 | 254.8 | 84813 | +1159 | -41.8 | strong |
| Call | 84700 | 139060 | 122454 | 213.2 | 83550 | 227.9 | 84913 | +1259 | -14.8 | strong |
| Call | 84800 | 93820 | 68761 | 186.5 | 83546 | 198.8 | 84987 | +1332 | -12.2 | strong |
| Call | 84900 | 52520 | 39475 | 154.0 | 83455 | 173.4 | 85054 | +1400 | -19.4 | strong |
| Put | 82400 | 118720 | 96018 | 216.9 | 83444 | 100.5 | 82183 | +1471 | +116.4 | strong |
| Put | 82500 | 273740 | 180679 | 196.6 | 83589 | 116.0 | 82303 | +1351 | +80.6 | strong |
| Put | 82600 | 151620 | 132659 | 218.6 | 83549 | 136.4 | 82381 | +1273 | +82.2 | strong |
| Put | 82700 | 105920 | 92015 | 284.3 | 83460 | 150.0 | 82416 | +1239 | +134.3 | strong |
| Put | 82800 | 105240 | 81348 | 317.2 | 83458 | 169.7 | 82483 | +1172 | +147.5 | strong |
| Put | 82900 | 76700 | 65224 | 347.1 | 83467 | 192.6 | 82553 | +1101 | +154.5 | strong |
| Put | 83000 | 458140 | 348461 | 341.4 | 83556 | 212.7 | 82659 | +996 | +128.8 | strong |
| Put | 83100 | 138060 | 99159 | 407.0 | 83475 | 234.0 | 82693 | +961 | +173.0 | strong |
| Put | 83200 | 425580 | 386507 | 418.9 | 83540 | 266.4 | 82781 | +873 | +152.6 | strong |
| Put | 83300 | 483780 | 452518 | 528.7 | 83393 | 292.4 | 82771 | +883 | +236.3 | strong |
| Put | 83400 | 428040 | 382786 | 547.9 | 83450 | 320.6 | 82852 | +802 | +227.3 | strong |
| Put | 83500 | 429480 | 217030 | 476.3 | 83672 | 360.0 | 83024 | +631 | +116.3 | strong |
| Put | 83600 | 146980 | 120732 | 493.0 | 83719 | 394.4 | 83107 | +547 | +98.6 | strong |
| Put | 83700 | 190200 | 171446 | 511.8 | 83762 | 438.8 | 83188 | +466 | +73.1 | strong |
| Put | 83800 | 206380 | 188588 | 521.0 | 83816 | 485.7 | 83279 | +375 | +35.3 | medium |
| Put | 83900 | 164140 | 156971 | 562.6 | 83818 | 534.0 | 83337 | +317 | +28.7 | medium |
| Put | 84000 | 284320 | 166394 | 641.9 | 83795 | 584.5 | 83358 | +296 | +57.3 | medium |
| Put | 84100 | 60780 | 54740 | 665.0 | 83828 | 644.2 | 83435 | +219 | +20.8 | medium |
| Put | 84200 | 49800 | 41827 | 701.5 | 83864 | 696.0 | 83499 | +156 | +5.5 | weak |
| Put | 84300 | 27320 | 20835 | 796.5 | 83810 | 756.9 | 83504 | +151 | +39.6 | weak |
| Put | 84400 | 13280 | 9258 | 829.4 | 83844 | 819.9 | 83571 | +84 | +9.5 | weak |
| Put | 84500 | 41340 | 19741 | 1112.3 | 83582 | 880.5 | 83388 | +267 | +231.8 | medium |
| Put | 84600 | 11620 | 4581 | 934.3 | 83870 | 957.7 | 83666 | -11 | -23.4 | weak |
| Put | 84700 | 9480 | 4852 | 1001.3 | 83857 | 1030.0 | 83699 | -44 | -28.7 | weak |
| Put | 84800 | 14060 | 2224 | 1080.1 | 83853 | 1110.7 | 83720 | -66 | -30.6 | weak |
| Put | 84900 | 3280 | 1118 | 1126.8 | 83854 | 1176.5 | 83773 | -119 | -49.7 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82400 | 180 | 180 | 1979.0 | 83081 | 1974.8 | 84379 | +725 | +4.2 | strong |
| Call | 82500 | 1200 | 1185 | 2096.4 | 83633 | 1769.0 | 84596 | +942 | +327.4 | strong |
| Call | 82600 | 140 | 140 | 1727.8 | 82536 | 1423.8 | 84328 | +673 | +304.0 | strong |
| Call | 82700 | 460 | 241 | 1741.7 | 83063 | 1582.2 | 84442 | +787 | +159.5 | strong |
| Call | 82800 | 1900 | 1846 | 2072.3 | 83593 | 1581.8 | 84872 | +1218 | +490.6 | strong |
| Call | 82900 | 960 | 945 | 1297.5 | 83212 | 1447.5 | 84197 | +543 | -150.1 | strong |
| Call | 83000 | 10140 | 10123 | 1565.1 | 83571 | 1343.8 | 84565 | +911 | +221.4 | strong |
| Call | 83100 | 1720 | 1710 | 1304.7 | 83603 | 1322.2 | 84405 | +750 | -17.5 | strong |
| Call | 83200 | 1940 | 1922 | 1169.1 | 83485 | 1200.0 | 84369 | +715 | -30.9 | strong |
| Call | 83300 | 1960 | 1960 | 1080.3 | 83313 | 1170.0 | 84380 | +726 | -89.7 | strong |
| Call | 83400 | 2020 | 2018 | 1135.8 | 83462 | 1116.0 | 84536 | +881 | +19.8 | strong |
| Call | 83500 | 31900 | 31880 | 1164.8 | 83522 | 1045.2 | 84665 | +1010 | +119.6 | strong |
| Call | 83600 | 3260 | 3260 | 1070.7 | 83555 | 968.4 | 84671 | +1016 | +102.3 | strong |
| Call | 83700 | 4780 | 4780 | 1008.9 | 83596 | 923.5 | 84709 | +1055 | +85.4 | strong |
| Call | 83800 | 4940 | 4940 | 955.5 | 83663 | 863.4 | 84756 | +1101 | +92.2 | strong |
| Call | 83900 | 5180 | 5178 | 969.5 | 83744 | 807.5 | 84869 | +1215 | +162.0 | strong |
| Call | 84000 | 88300 | 88300 | 1053.7 | 83670 | 760.0 | 85054 | +1399 | +293.7 | strong |
| Call | 84100 | 4140 | 4140 | 1034.4 | 83892 | 706.1 | 85134 | +1480 | +328.2 | strong |
| Call | 84200 | 4600 | 4598 | 1097.5 | 83898 | 652.9 | 85298 | +1643 | +444.7 | strong |
| Call | 84300 | 2580 | 2580 | 894.9 | 83824 | 604.3 | 85195 | +1541 | +290.6 | strong |
| Call | 84400 | 2620 | 2620 | 940.1 | 83943 | 563.2 | 85340 | +1686 | +376.8 | strong |
| Call | 84500 | 62380 | 62380 | 1097.3 | 83906 | 523.7 | 85597 | +1943 | +573.6 | strong |
| Call | 84600 | 10900 | 10900 | 953.9 | 84071 | 490.3 | 85554 | +1899 | +463.6 | strong |
| Call | 84700 | 2460 | 2460 | 878.4 | 84064 | 480.0 | 85578 | +1924 | +398.4 | strong |
| Call | 84800 | 3860 | 3860 | 617.4 | 83828 | 417.4 | 85417 | +1763 | +199.9 | strong |
| Call | 84900 | 3060 | 3060 | 728.7 | 83966 | 375.1 | 85629 | +1974 | +353.6 | strong |
| Put | 82400 | 2340 | 2340 | 503.7 | 83752 | 240.7 | 81896 | +1758 | +263.0 | strong |
| Put | 82500 | 14480 | 14471 | 403.3 | 83728 | 261.4 | 82097 | +1558 | +141.9 | strong |
| Put | 82600 | 1800 | 1800 | 469.5 | 83860 | 280.7 | 82130 | +1524 | +188.8 | strong |
| Put | 82700 | 2340 | 2340 | 497.4 | 83730 | 312.2 | 82203 | +1452 | +185.2 | strong |
| Put | 82800 | 1740 | 1740 | 512.4 | 83852 | 339.5 | 82288 | +1367 | +172.9 | strong |
| Put | 82900 | 2080 | 2080 | 496.7 | 83701 | 364.1 | 82403 | +1251 | +132.6 | strong |
| Put | 83000 | 23620 | 23539 | 614.0 | 83830 | 385.3 | 82386 | +1268 | +228.7 | strong |
| Put | 83100 | 2460 | 2460 | 606.1 | 83715 | 414.6 | 82494 | +1161 | +191.5 | strong |
| Put | 83200 | 2020 | 2020 | 590.3 | 83785 | 445.9 | 82610 | +1045 | +144.3 | strong |
| Put | 83300 | 3600 | 3600 | 647.4 | 83665 | 482.2 | 82653 | +1002 | +165.1 | strong |
| Put | 83400 | 4800 | 4800 | 681.2 | 83653 | 510.0 | 82719 | +936 | +171.2 | strong |
| Put | 83500 | 29320 | 29272 | 801.2 | 83627 | 543.1 | 82699 | +956 | +258.0 | strong |
| Put | 83600 | 3440 | 3440 | 706.3 | 83758 | 602.5 | 82894 | +761 | +103.7 | strong |
| Put | 83700 | 5580 | 5580 | 738.3 | 83714 | 630.0 | 82962 | +693 | +108.4 | strong |
| Put | 83800 | 4360 | 4360 | 716.9 | 83806 | 676.3 | 83083 | +571 | +40.6 | strong |
| Put | 83900 | 3440 | 3439 | 804.0 | 83766 | 717.5 | 83096 | +558 | +86.5 | strong |
| Put | 84000 | 83560 | 83560 | 973.3 | 83864 | 758.0 | 83027 | +628 | +215.3 | strong |
| Put | 84100 | 2520 | 2520 | 939.6 | 83828 | 827.6 | 83160 | +494 | +112.0 | strong |
| Put | 84200 | 2120 | 2120 | 916.0 | 83820 | 896.0 | 83284 | +370 | +20.0 | medium |
| Put | 84300 | 2100 | 2100 | 1030.0 | 83922 | 930.0 | 83270 | +384 | +100.0 | strong |
| Put | 84400 | 2980 | 2980 | 1039.7 | 83902 | 996.9 | 83360 | +294 | +42.8 | medium |
| Put | 84500 | 55600 | 55600 | 1263.7 | 83933 | 1040.3 | 83236 | +418 | +223.3 | strong |
| Put | 84600 | 5840 | 5840 | 1143.3 | 84338 | 1039.9 | 83457 | +198 | +103.4 | medium |
| Put | 84700 | 1000 | 1000 | 1134.8 | 84249 | 1161.6 | 83565 | +89 | -26.8 | weak |
| Put | 84800 | 2500 | 2500 | 1122.7 | 84214 | 1168.0 | 83677 | -23 | -45.4 | weak |
| Put | 84900 | 1220 | 1220 | 1222.5 | 84201 | 1220.0 | 83678 | -23 | +2.4 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 29 | 70% | +0.18% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 20 | 47% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 17 | 60% | -0.14% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 17 | 47% | -0.08% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 17 | 41% | -0.12% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 14 | 0% | -0.10% | -0.10 to -0.10% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · mid walls | 13 | 54% | +0.06% | -0.64 to +0.97% | 75% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.35% | -0.94 to +0.61% | 0% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 50% of 4 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 7 | 86% | +0.48% | -0.05 to +1.05% | 25% of 4 | too few (7/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 7 | 33% | -0.21% | -0.53 to +0.26% |  | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 7 | 100% | +0.38% | +0.02 to +0.63% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 7 | 57% | -0.13% | -0.63 to +0.24% | 67% of 3 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 6 | 83% | +0.58% | -0.15 to +1.20% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 5 | 20% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 5 | 60% | +0.13% | -0.12 to +0.54% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 2 | too few (5/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 4 | 50% | +0.04% | -1.14 to +1.17% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 4 | 50% | +0.22% | -0.28 to +1.00% | 0% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.44% | -0.52 to -0.37% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.42% | -0.10 to +1.01% | 0% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 3 | 50% | -0.05% | -0.37 to +0.27% | 100% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| monthly | PCR up · put writing · walls same · mid walls | 3 | 67% | +0.02% | -0.22 to +0.15% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 2 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.56% | +0.56 to +0.56% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 2 | 50% | +0.04% | -0.25 to +0.32% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 0% | -0.18% | -0.21 to -0.15% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 100% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.08% | -0.21 to +0.06% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.21% | -0.21 to -0.21% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 1 | 0% | -0.20% | -0.20 to -0.20% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 200 | 53% | +0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 149 | 60% | +0.12% | up |
| intraday | weekly | call writers stronger · few weak writers | 47 | 44% | -0.08% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 29 | 85% | +0.27% | up |
| intraday | monthly | writers even · weak puts | 19 | 42% | +0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 17 | 44% | +0.09% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 17 | 50% | -0.02% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak puts | 7 | 60% | +0.02% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | monthly | call writers stronger · few weak writers | 1 | 100% | +0.26% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 16 | 33% | -0.16% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 33% | -0.30% | too few (9/10) |
| day | monthly | call writers stronger · weak puts | 3 | 100% | +0.49% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.04% | too few (2/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak calls | 1 | 100% | +0.08% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 95 | 56% | +0.09% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 50% | -0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 72 | 72% | +0.27% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 48% | -0.04% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.24% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 9 | 38% | -0.12% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 80% | +0.54% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 3 | 67% | +0.14% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.18% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.26% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.49% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 100% | +0.08% | too few (1/10) |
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
