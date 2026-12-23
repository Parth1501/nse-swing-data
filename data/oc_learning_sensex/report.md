# Sensex option chain pattern log
Updated 2026-12-23 10:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 311 snapshots over 24 trading days
- 615 patterns logged; 184 different patterns so far

## Latest read (2026-12-23 10:46:00)

Sensex trend: weekly **bullish**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 (weekly) | 1.2 | 82465 | 0.897 | 82600 | 80000 | 83000 | ±0.71% (81882-83048) | 15.43 |
| 2026-12-31 (monthly) | 8.2 | 82466 | 1.029 | 83000 | 81500 | 84000 | ±1.49% (81235-83697) | 12.37 |

- **Weekly, last 30 min**: `PCR down · call writing · walls down · near call wall`. Seen 6 times before; Sensex was up after it 50% of the time, average +0.06%. Too few outcomes (6/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 27 times before; Sensex was up after it 62% of the time, average +0.17%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 10 times before; Sensex was up after it 90% of the time, average +0.30%. Too few outcomes (10/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · near call wall`. Seen 2 times before; Sensex was up after it 0% of the time, average -0.35%. Too few outcomes (2/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.91%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR up · put and call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.07%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 59 times before; Sensex was up after it 78% of the time, average +0.18%. History points to a bull call debit spread, ATM to about the call wall 84000.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 26 times before; Sensex was up after it 79% of the time, average +0.13%. History points to a bull call debit spread, ATM to about the call wall 84000.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 5 times before; Sensex was up after it 60% of the time, average +0.10%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 2 times before; Sensex was up after it 0% of the time, average -0.49%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-24

Strongest call writers at 83000, strongest put writers at 80000; weakest call writers at 81500, weakest put writers at 82500. Covers 99% of near-money call OI and 97% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81300 | 400 | 400 | 1313.0 | 82560 | 1225.0 | 82613 | +148 | +88.0 | weak |
| Call | 81400 | 2880 | 2880 | 1094.2 | 82371 | 1110.0 | 82494 | +29 | -15.9 | weak |
| Call | 81500 | 26700 | 26057 | 1069.7 | 82458 | 1019.4 | 82570 | +105 | +50.2 | weak |
| Call | 81600 | 5440 | 5440 | 913.6 | 82328 | 935.2 | 82514 | +49 | -21.6 | weak |
| Call | 81700 | 11340 | 11340 | 902.0 | 82403 | 840.0 | 82602 | +137 | +62.1 | weak |
| Call | 81800 | 15620 | 15620 | 767.9 | 82375 | 754.9 | 82568 | +103 | +13.0 | weak |
| Call | 81900 | 21440 | 21440 | 711.6 | 82417 | 675.0 | 82612 | +147 | +36.6 | weak |
| Call | 82000 | 201700 | 199038 | 672.5 | 82491 | 602.3 | 82673 | +208 | +70.2 | medium |
| Call | 82100 | 90380 | 90380 | 558.5 | 82427 | 530.1 | 82659 | +194 | +28.4 | medium |
| Call | 82200 | 227100 | 227042 | 496.7 | 82447 | 460.9 | 82697 | +232 | +35.8 | medium |
| Call | 82300 | 533680 | 533587 | 435.5 | 82460 | 396.1 | 82736 | +271 | +39.5 | medium |
| Call | 82400 | 953680 | 953547 | 382.1 | 82484 | 338.2 | 82782 | +317 | +43.9 | medium |
| Call | 82500 | 1856400 | 1855362 | 359.5 | 82529 | 285.4 | 82860 | +395 | +74.1 | strong |
| Call | 82600 | 1711560 | 1711252 | 339.9 | 82613 | 238.1 | 82940 | +475 | +101.8 | strong |
| Call | 82700 | 2376880 | 2376162 | 340.1 | 82699 | 196.9 | 83040 | +575 | +143.2 | strong |
| Call | 82800 | 2197200 | 2196574 | 323.0 | 82721 | 162.4 | 83123 | +658 | +160.6 | strong |
| Call | 82900 | 1933980 | 1932735 | 240.8 | 82653 | 132.1 | 83141 | +676 | +108.7 | strong |
| Call | 83000 | 3721700 | 3716442 | 227.8 | 82689 | 108.5 | 83228 | +763 | +119.3 | strong |
| Call | 83100 | 1250780 | 1249967 | 201.4 | 82715 | 86.8 | 83301 | +836 | +114.7 | strong |
| Call | 83200 | 1682120 | 1680835 | 220.3 | 82802 | 69.9 | 83420 | +955 | +150.4 | strong |
| Call | 83300 | 1707120 | 1704948 | 209.6 | 82822 | 55.9 | 83510 | +1045 | +153.7 | strong |
| Call | 83400 | 1205120 | 1201548 | 213.9 | 82908 | 44.6 | 83614 | +1149 | +169.3 | strong |
| Call | 83500 | 3119240 | 3021365 | 180.8 | 82881 | 36.0 | 83681 | +1216 | +144.8 | strong |
| Call | 83600 | 1147760 | 1137187 | 126.4 | 82777 | 28.6 | 83726 | +1261 | +97.7 | strong |
| Call | 83700 | 925160 | 912144 | 128.1 | 82820 | 23.2 | 83828 | +1363 | +104.9 | strong |
| Put | 81300 | 871140 | 852479 | 23.1 | 82818 | 24.6 | 81277 | +1188 | -1.5 | strong |
| Put | 81400 | 773720 | 762115 | 31.2 | 82837 | 31.1 | 81369 | +1096 | +0.2 | strong |
| Put | 81500 | 2123060 | 1973535 | 36.8 | 82797 | 38.6 | 81463 | +1002 | -1.9 | strong |
| Put | 81600 | 666260 | 655396 | 44.0 | 82821 | 48.3 | 81556 | +909 | -4.3 | strong |
| Put | 81700 | 789160 | 782111 | 56.0 | 82745 | 60.3 | 81644 | +821 | -4.3 | strong |
| Put | 81800 | 1046660 | 1041905 | 66.1 | 82763 | 75.5 | 81734 | +731 | -9.4 | strong |
| Put | 81900 | 905960 | 900321 | 82.0 | 82722 | 93.5 | 81818 | +647 | -11.4 | strong |
| Put | 82000 | 2709120 | 2590501 | 91.7 | 82766 | 115.5 | 81908 | +557 | -23.8 | strong |
| Put | 82100 | 1107740 | 1098960 | 119.5 | 82728 | 141.2 | 81980 | +484 | -21.7 | strong |
| Put | 82200 | 1428040 | 1422144 | 153.8 | 82677 | 172.7 | 82046 | +419 | -18.9 | strong |
| Put | 82300 | 1605220 | 1597436 | 163.7 | 82711 | 208.5 | 82136 | +329 | -44.8 | medium |
| Put | 82400 | 1750100 | 1739936 | 169.3 | 82772 | 249.9 | 82231 | +234 | -80.7 | medium |
| Put | 82500 | 2195520 | 2172379 | 180.4 | 82814 | 298.1 | 82320 | +145 | -117.7 | weak |
| Put | 82600 | 1337060 | 1334780 | 209.4 | 82805 | 348.9 | 82391 | +74 | -139.4 | weak |
| Put | 82700 | 941060 | 939746 | 244.3 | 82813 | 407.8 | 82456 | +9 | -163.4 | weak |
| Put | 82800 | 729700 | 726653 | 295.9 | 82817 | 473.5 | 82504 | -39 | -177.6 | weak |
| Put | 82900 | 304000 | 302088 | 356.9 | 82851 | 543.8 | 82543 | -78 | -186.8 | weak |
| Put | 83000 | 522560 | 496895 | 371.8 | 83031 | 620.7 | 82628 | -163 | -248.9 | weak |
| Put | 83100 | 138360 | 130992 | 426.7 | 83052 | 697.0 | 82673 | -208 | -270.3 | weak |
| Put | 83200 | 170960 | 162334 | 423.9 | 83348 | 786.9 | 82776 | -311 | -362.9 | weak |
| Put | 83300 | 112460 | 108135 | 499.7 | 83311 | 866.0 | 82800 | -335 | -366.3 | weak |
| Put | 83400 | 202780 | 187249 | 528.2 | 83404 | 964.4 | 82872 | -407 | -436.2 | weak |
| Put | 83500 | 384040 | 333207 | 723.1 | 82980 | 1045.0 | 82777 | -312 | -321.8 | weak |
| Put | 83600 | 55120 | 48080 | 569.9 | 83492 | 1139.1 | 83030 | -565 | -569.2 | weak |
| Put | 83700 | 34820 | 31711 | 525.9 | 83714 | 1240.0 | 83174 | -709 | -714.1 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 81500; weakest call writers at -, weakest put writers at 83000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81500 | 2380 | 1876 | 1621.5 | 82595 | 1372.5 | 83121 | +655 | +248.9 | strong |
| Call | 81700 | 260 | 260 | 1209.2 | 82455 | 1200.0 | 82909 | +443 | +9.2 | strong |
| Call | 81800 | 380 | 380 | 1161.0 | 82355 | 1160.2 | 82961 | +495 | +0.8 | strong |
| Call | 81900 | 560 | 560 | 1102.7 | 82316 | 1150.0 | 83003 | +536 | -47.3 | strong |
| Call | 82000 | 16140 | 16053 | 1246.7 | 82619 | 1009.5 | 83247 | +780 | +237.2 | strong |
| Call | 82100 | 1200 | 1106 | 1117.9 | 82640 | 915.0 | 83218 | +752 | +202.9 | strong |
| Call | 82200 | 3320 | 3292 | 928.9 | 82411 | 882.3 | 83129 | +663 | +46.6 | strong |
| Call | 82300 | 3200 | 3200 | 863.8 | 82387 | 825.0 | 83164 | +698 | +38.8 | strong |
| Call | 82400 | 8780 | 8780 | 809.6 | 82476 | 754.6 | 83210 | +743 | +55.0 | strong |
| Call | 82500 | 40960 | 40950 | 847.3 | 82586 | 704.2 | 83347 | +881 | +143.1 | strong |
| Call | 82600 | 13580 | 13580 | 759.5 | 82599 | 649.6 | 83360 | +893 | +109.9 | strong |
| Call | 82700 | 14080 | 14022 | 748.6 | 82641 | 590.0 | 83449 | +982 | +158.6 | strong |
| Call | 82800 | 35760 | 35718 | 816.0 | 82766 | 549.4 | 83616 | +1150 | +266.6 | strong |
| Call | 82900 | 13840 | 13832 | 699.7 | 82720 | 505.0 | 83600 | +1133 | +194.7 | strong |
| Call | 83000 | 141300 | 141288 | 678.0 | 82766 | 461.1 | 83678 | +1212 | +216.9 | strong |
| Call | 83100 | 14120 | 14117 | 661.9 | 82805 | 407.6 | 83762 | +1296 | +254.2 | strong |
| Call | 83200 | 9720 | 9712 | 712.4 | 82987 | 376.8 | 83912 | +1446 | +335.6 | strong |
| Call | 83300 | 15240 | 15240 | 614.9 | 82845 | 340.2 | 83915 | +1449 | +274.6 | strong |
| Call | 83400 | 32840 | 32839 | 518.7 | 82794 | 317.0 | 83919 | +1453 | +201.7 | strong |
| Call | 83500 | 104260 | 104244 | 671.0 | 83046 | 287.1 | 84171 | +1705 | +383.9 | strong |
| Call | 83600 | 11540 | 11540 | 586.3 | 82995 | 254.2 | 84186 | +1720 | +332.1 | strong |
| Call | 83700 | 11260 | 11260 | 634.6 | 83163 | 229.9 | 84335 | +1868 | +404.6 | strong |
| Put | 81300 | 4800 | 4800 | 142.4 | 82929 | 165.2 | 81158 | +1309 | -22.8 | strong |
| Put | 81400 | 7880 | 7880 | 220.6 | 82515 | 184.7 | 81179 | +1287 | +36.0 | strong |
| Put | 81500 | 103860 | 103756 | 190.8 | 82768 | 201.7 | 81309 | +1157 | -10.8 | strong |
| Put | 81600 | 8720 | 8720 | 189.9 | 82811 | 234.8 | 81410 | +1056 | -44.9 | strong |
| Put | 81700 | 7480 | 7480 | 223.8 | 82816 | 249.8 | 81476 | +990 | -26.1 | strong |
| Put | 81800 | 9840 | 9840 | 264.6 | 82767 | 277.9 | 81535 | +931 | -13.3 | strong |
| Put | 81900 | 4580 | 4580 | 265.2 | 82916 | 307.4 | 81635 | +831 | -42.1 | strong |
| Put | 82000 | 80580 | 80491 | 284.4 | 83084 | 334.7 | 81716 | +751 | -50.3 | strong |
| Put | 82100 | 6620 | 6620 | 335.4 | 82756 | 367.9 | 81765 | +702 | -32.5 | strong |
| Put | 82200 | 5560 | 5560 | 396.8 | 82872 | 405.1 | 81803 | +663 | -8.3 | strong |
| Put | 82300 | 10680 | 10680 | 394.6 | 82714 | 445.0 | 81905 | +561 | -50.4 | strong |
| Put | 82400 | 10800 | 10800 | 452.9 | 82696 | 483.4 | 81947 | +519 | -30.5 | strong |
| Put | 82500 | 66300 | 66293 | 397.5 | 83065 | 526.9 | 82102 | +364 | -129.4 | medium |
| Put | 82600 | 12620 | 12620 | 450.5 | 82864 | 565.8 | 82149 | +317 | -115.2 | medium |
| Put | 82700 | 10080 | 10080 | 457.5 | 82912 | 618.2 | 82242 | +224 | -160.8 | medium |
| Put | 82800 | 12660 | 12660 | 560.6 | 82799 | 665.0 | 82239 | +227 | -104.4 | medium |
| Put | 82900 | 6260 | 6260 | 594.7 | 82916 | 735.0 | 82305 | +161 | -140.3 | weak |
| Put | 83000 | 107940 | 107878 | 618.6 | 82982 | 789.8 | 82381 | +85 | -171.1 | weak |
| Put | 83100 | 8320 | 8320 | 647.3 | 82966 | 845.0 | 82453 | +13 | -197.7 | weak |
| Put | 83200 | 4760 | 4760 | 658.7 | 83127 | 901.0 | 82541 | -75 | -242.3 | weak |
| Put | 83300 | 4120 | 4120 | 668.6 | 83220 | 960.0 | 82631 | -165 | -291.4 | weak |
| Put | 83400 | 3860 | 3860 | 730.1 | 83229 | 1068.4 | 82670 | -204 | -338.3 | weak |
| Put | 83500 | 41480 | 41450 | 786.4 | 83368 | 1101.8 | 82714 | -247 | -315.4 | weak |
| Put | 83600 | 2920 | 2920 | 759.2 | 83517 | 1202.0 | 82841 | -375 | -442.8 | weak |
| Put | 83700 | 2480 | 2480 | 823.6 | 83402 | 1160.0 | 82876 | -410 | -336.4 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 30 | 68% | +0.17% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 20 | 47% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 18 | 62% | -0.12% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 18 | 44% | -0.07% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 17 | 41% | -0.12% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 14 | 0% | -0.10% | -0.10 to -0.10% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · mid walls | 13 | 54% | +0.06% | -0.64 to +0.97% | 75% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · put and call writing · walls same · mid walls | 10 | 50% | -0.09% | -0.63 to +0.24% | 67% of 3 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near call wall | 10 | 80% | +0.07% | -0.40 to +0.65% | 50% of 4 | no clear direction |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.35% | -0.94 to +0.61% | 0% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near call wall | 8 | 50% | -0.03% | -0.52 to +1.23% | 0% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 8 | 43% | -0.16% | -0.53 to +0.26% |  | too few (7/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 8 | 100% | +0.37% | +0.02 to +0.63% | 33% of 3 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 8 | 75% | +0.37% | -0.42 to +1.05% | 25% of 4 | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 7 | 86% | +0.51% | -0.15 to +1.20% | 0% of 2 | too few (7/10) |
| weekly | PCR up · put writing · walls same · near call wall | 7 | 86% | +0.37% | -0.10 to +1.01% | 0% of 3 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · near call wall | 7 | 50% | +0.06% | -1.14 to +1.17% | 100% of 2 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near call wall | 6 | 50% | -0.02% | -0.52 to +0.72% |  | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.27% | -0.28 to +1.00% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 5 | 20% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 5 | 60% | +0.13% | -0.12 to +0.54% |  | too few (5/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 4 | 100% | +0.39% | +0.05 to +0.69% |  | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 4 | 67% | +0.08% | -0.25 to +0.32% | 100% of 1 | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 3 | 100% | +0.59% | +0.10 to +0.89% |  | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 3 | 50% | +0.07% | -0.42 to +0.56% | 100% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 3 | 33% | -0.07% | -0.21 to +0.06% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 3 | 50% | -0.05% | -0.37 to +0.27% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 3 | 67% | -0.01% | -0.32 to +0.24% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 3 | 33% | -0.03% | -0.21 to +0.26% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 3 | 100% | +0.09% | +0.05 to +0.14% |  | too few (3/10) |
| monthly | PCR up · put writing · walls same · mid walls | 3 | 67% | +0.02% | -0.22 to +0.15% |  | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 3 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 3 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 2 | 50% | +0.00% | -0.17 to +0.17% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 2 | 50% | -0.06% | -0.21 to +0.08% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 2 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 2 | 50% | -0.02% | -0.20 to +0.15% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 1 | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 2 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls up · near put wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 1 | 100% | +0.44% | +0.44 to +0.44% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put writing · walls down · near call wall | 1 | 0% | -0.06% | -0.06 to -0.06% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 0% | -0.35% | -0.54 to -0.17% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.44% | -0.44 to -0.44% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.45% | -0.45 to -0.45% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.44% | -0.44 to -0.44% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 200 | 53% | +0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 160 | 57% | +0.10% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 60 | 78% | +0.18% | up |
| intraday | weekly | call writers stronger · few weak writers | 53 | 51% | -0.06% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 28 | 62% | +0.17% | no clear direction |
| intraday | monthly | writers even · weak puts | 19 | 42% | +0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 17 | 50% | -0.02% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | weekly | writers even · weak puts | 11 | 67% | +0.06% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | monthly | call writers stronger · few weak writers | 2 | 50% | -0.03% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 16 | 31% | -0.18% | no clear direction |
| day | weekly | writers even · few weak writers | 12 | 27% | -0.34% | no clear direction |
| day | monthly | call writers stronger · weak puts | 6 | 60% | +0.10% | too few (5/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.18% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 2 | 100% | +0.91% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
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
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 27 | 79% | +0.13% | up |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.24% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 11 | 90% | +0.30% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 9 | 38% | -0.12% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 6 | 100% | +0.10% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 6 | 25% | -0.24% | too few (4/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 80% | +0.54% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 5 | 20% | -0.07% | too few (5/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 4 | 25% | -0.01% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m down | 4 | 75% | +0.10% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 3 | 67% | +0.14% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.18% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.32% | too few (1/10) |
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
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 3 | 0% | -0.49% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.49% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m down | 2 | 0% | -0.49% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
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
