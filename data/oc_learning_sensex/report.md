# Sensex option chain pattern log
Updated 2026-12-10 10:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 185 snapshots over 15 trading days
- 365 patterns logged; 133 different patterns so far

## Latest read (2026-12-10 10:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 0.2 | 84289 | 0.842 | 84400 | 84000 | 85000 | ±0.4% (83955-84624) | 21.55 |
| 2026-12-31 (monthly) | 21.2 | 84289 | 1.054 | 84500 | 84000 | 84500 | ±2.69% (82024-86555) | 13.79 |

- **Weekly, last 30 min**: `PCR down · call writing · walls same · near put wall`. Seen 4 times before; Sensex was up after it 100% of the time, average +0.25%. Too few outcomes (4/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 31 times before; Sensex was up after it 50% of the time, average -0.10%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 18 times before; Sensex was up after it 59% of the time, average +0.05%. Too few outcomes (17/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls same · mid walls`. Seen 3 times before; Sensex was up after it 0% of the time, average -0.35%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 134 times before; Sensex was up after it 57% of the time, average +0.05%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 49 times before; Sensex was up after it 65% of the time, average +0.24%. History points to a bull call debit spread, ATM to about the call wall 84500.
- **Monthly, today vs previous day**: `PCR flat · quiet OI · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 11 times before; Sensex was up after it 36% of the time, average -0.14%. Too few outcomes (11/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 33% of the time, average +0.25%. Too few outcomes (3/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 85000, strongest put writers at 83500; weakest call writers at 83900, weakest put writers at 84300. Covers 98% of near-money call OI and 97% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83100 | 19840 | 6688 | 1171.9 | 83949 | 1186.5 | 84272 | -17 | -14.6 | weak |
| Call | 83200 | 28780 | 7477 | 1191.4 | 84227 | 1105.8 | 84391 | +102 | +85.5 | weak |
| Call | 83300 | 31200 | 7009 | 1129.0 | 84236 | 1000.0 | 84429 | +140 | +129.1 | weak |
| Call | 83400 | 49520 | 6416 | 930.5 | 83981 | 903.9 | 84330 | +41 | +26.6 | weak |
| Call | 83500 | 106640 | 46114 | 931.3 | 84261 | 810.5 | 84431 | +142 | +120.7 | weak |
| Call | 83600 | 48600 | 18108 | 768.2 | 84062 | 708.8 | 84368 | +79 | +59.4 | weak |
| Call | 83700 | 53080 | 30966 | 722.3 | 84192 | 615.8 | 84422 | +133 | +106.5 | weak |
| Call | 83800 | 74300 | 61617 | 620.9 | 84257 | 523.5 | 84421 | +132 | +97.4 | weak |
| Call | 83900 | 137900 | 126293 | 547.6 | 84247 | 440.0 | 84448 | +158 | +107.7 | weak |
| Call | 84000 | 501760 | 450476 | 513.1 | 84284 | 365.0 | 84513 | +224 | +148.1 | medium |
| Call | 84100 | 318960 | 305403 | 389.0 | 84340 | 288.9 | 84489 | +200 | +100.2 | medium |
| Call | 84200 | 865060 | 859093 | 283.6 | 84335 | 222.3 | 84484 | +194 | +61.3 | medium |
| Call | 84300 | 2189900 | 2183797 | 218.7 | 84331 | 165.4 | 84519 | +230 | +53.3 | medium |
| Call | 84400 | 4220800 | 4218693 | 193.9 | 84377 | 121.2 | 84594 | +305 | +72.7 | medium |
| Call | 84500 | 6076360 | 6048962 | 194.7 | 84414 | 90.1 | 84695 | +406 | +104.6 | strong |
| Call | 84600 | 4724960 | 4718538 | 173.4 | 84480 | 65.5 | 84773 | +484 | +108.0 | strong |
| Call | 84700 | 4655600 | 4647958 | 149.9 | 84491 | 48.1 | 84850 | +561 | +101.8 | strong |
| Call | 84800 | 4750020 | 4729192 | 125.3 | 84497 | 35.2 | 84925 | +636 | +90.1 | strong |
| Call | 84900 | 2902100 | 2890173 | 118.2 | 84522 | 26.0 | 85018 | +729 | +92.2 | strong |
| Call | 85000 | 8132620 | 8058302 | 86.6 | 84490 | 19.4 | 85087 | +797 | +67.2 | strong |
| Call | 85100 | 2707420 | 2697853 | 83.7 | 84527 | 13.8 | 85184 | +895 | +69.9 | strong |
| Call | 85200 | 3211680 | 3194863 | 76.3 | 84527 | 10.2 | 85276 | +987 | +66.1 | strong |
| Call | 85300 | 2927540 | 2907667 | 53.4 | 84456 | 7.5 | 85353 | +1064 | +45.9 | strong |
| Call | 85400 | 2920540 | 2905383 | 38.6 | 84481 | 5.8 | 85439 | +1149 | +32.9 | strong |
| Call | 85500 | 4634380 | 4554372 | 44.8 | 84525 | 5.0 | 85545 | +1256 | +39.8 | strong |
| Put | 83100 | 1032600 | 983733 | 20.8 | 84540 | 3.6 | 83079 | +1210 | +17.2 | strong |
| Put | 83200 | 1480560 | 1216479 | 24.6 | 84517 | 4.4 | 83175 | +1114 | +20.2 | strong |
| Put | 83300 | 1803980 | 1754748 | 21.8 | 84505 | 5.7 | 83278 | +1011 | +16.1 | strong |
| Put | 83400 | 2258680 | 2204998 | 23.3 | 84455 | 7.8 | 83377 | +913 | +15.5 | strong |
| Put | 83500 | 4162560 | 3967048 | 34.7 | 84510 | 10.7 | 83465 | +824 | +24.0 | strong |
| Put | 83600 | 1937180 | 1843725 | 40.0 | 84487 | 15.2 | 83560 | +729 | +24.8 | strong |
| Put | 83700 | 2435420 | 2362859 | 46.3 | 84508 | 22.1 | 83654 | +635 | +24.2 | strong |
| Put | 83800 | 2756660 | 2703882 | 57.3 | 84480 | 32.7 | 83743 | +546 | +24.6 | strong |
| Put | 83900 | 2714400 | 2669523 | 67.6 | 84469 | 46.4 | 83832 | +457 | +21.3 | strong |
| Put | 84000 | 7681660 | 7604635 | 80.8 | 84510 | 66.3 | 83919 | +370 | +14.4 | medium |
| Put | 84100 | 3408780 | 3394780 | 95.0 | 84455 | 93.7 | 84005 | +284 | +1.3 | medium |
| Put | 84200 | 3792380 | 3775016 | 119.5 | 84493 | 125.3 | 84081 | +209 | -5.8 | medium |
| Put | 84300 | 3677440 | 3671539 | 153.6 | 84481 | 169.1 | 84146 | +143 | -15.5 | weak |
| Put | 84400 | 3281180 | 3276728 | 180.0 | 84496 | 223.6 | 84220 | +69 | -43.6 | weak |
| Put | 84500 | 2688680 | 2682585 | 246.6 | 84540 | 295.4 | 84253 | +36 | -48.8 | weak |
| Put | 84600 | 1326500 | 1326130 | 298.2 | 84519 | 368.4 | 84302 | -13 | -70.1 | weak |
| Put | 84700 | 687540 | 687382 | 358.7 | 84528 | 448.9 | 84341 | -52 | -90.2 | weak |
| Put | 84800 | 409940 | 409615 | 428.0 | 84556 | 543.0 | 84372 | -83 | -114.9 | weak |
| Put | 84900 | 198700 | 198464 | 489.0 | 84587 | 628.2 | 84411 | -122 | -139.2 | weak |
| Put | 85000 | 340860 | 337214 | 527.2 | 84691 | 722.7 | 84473 | -184 | -195.5 | weak |
| Put | 85100 | 71840 | 71585 | 527.0 | 84845 | 814.1 | 84573 | -284 | -287.1 | weak |
| Put | 85200 | 91220 | 90803 | 532.7 | 84947 | 917.0 | 84667 | -378 | -384.3 | weak |
| Put | 85300 | 38000 | 36808 | 597.0 | 84933 | 1008.6 | 84703 | -414 | -411.6 | weak |
| Put | 85400 | 20020 | 19512 | 723.2 | 84841 | 1099.5 | 84677 | -388 | -376.4 | weak |
| Put | 85500 | 70980 | 65641 | 835.3 | 84782 | 1208.8 | 84665 | -376 | -373.5 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82600, weakest put writers at 86200. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83100 | 620 | 591 | 1650.1 | 82825 | 2150.0 | 84750 | +461 | -499.9 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +545 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +762 | -182.9 | strong |
| Call | 83400 | 1120 | 1115 | 1726.2 | 83535 | 2147.3 | 85126 | +837 | -421.1 | strong |
| Call | 83500 | 14840 | 14797 | 1919.1 | 83839 | 1830.5 | 85419 | +1130 | +88.6 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +1044 | -642.7 | strong |
| Call | 83700 | 1100 | 1100 | 1612.4 | 83689 | 1741.6 | 85312 | +1023 | -129.2 | strong |
| Call | 83800 | 520 | 520 | 1472.3 | 83474 | 1830.0 | 85272 | +983 | -357.7 | strong |
| Call | 83900 | 1260 | 1254 | 1537.6 | 83852 | 1830.5 | 85438 | +1148 | -292.9 | strong |
| Call | 84000 | 52300 | 52300 | 1564.7 | 83949 | 1521.8 | 85565 | +1275 | +42.8 | strong |
| Call | 84100 | 940 | 940 | 1552.1 | 84095 | 1610.0 | 85652 | +1363 | -57.9 | strong |
| Call | 84200 | 2320 | 2317 | 1591.0 | 84192 | 1585.1 | 85791 | +1502 | +5.9 | strong |
| Call | 84300 | 860 | 860 | 1398.0 | 84054 | 1342.2 | 85698 | +1409 | +55.8 | strong |
| Call | 84400 | 1100 | 1100 | 1367.2 | 84015 | 1273.0 | 85767 | +1478 | +94.2 | strong |
| Call | 84500 | 50300 | 50300 | 1366.5 | 83990 | 1219.4 | 85867 | +1577 | +147.1 | strong |
| Call | 84600 | 6620 | 6620 | 1459.2 | 84384 | 1279.7 | 86059 | +1770 | +179.6 | strong |
| Call | 84700 | 1400 | 1400 | 1277.6 | 84381 | 1107.5 | 85978 | +1688 | +170.1 | strong |
| Call | 84800 | 1340 | 1340 | 1277.9 | 84499 | 1092.6 | 86078 | +1789 | +185.3 | strong |
| Call | 84900 | 1240 | 1240 | 1202.0 | 84364 | 1045.8 | 86102 | +1813 | +156.2 | strong |
| Call | 85000 | 42120 | 42120 | 1126.3 | 84059 | 978.9 | 86126 | +1837 | +147.4 | strong |
| Call | 85100 | 1500 | 1500 | 1166.0 | 84537 | 1114.2 | 86266 | +1977 | +51.8 | strong |
| Call | 85200 | 1120 | 1120 | 1090.8 | 84462 | 1070.3 | 86291 | +2002 | +20.5 | strong |
| Call | 85300 | 820 | 820 | 926.9 | 83997 | 1031.7 | 86227 | +1938 | -104.8 | strong |
| Call | 85400 | 800 | 800 | 952.6 | 84003 | 937.0 | 86353 | +2063 | +15.7 | strong |
| Call | 85500 | 6920 | 6920 | 917.5 | 84425 | 743.0 | 86417 | +2128 | +174.4 | strong |
| Put | 83100 | 900 | 900 | 747.2 | 83957 | 461.4 | 82353 | +1936 | +285.8 | strong |
| Put | 83200 | 720 | 720 | 736.1 | 84120 | 536.6 | 82464 | +1825 | +199.5 | strong |
| Put | 83300 | 600 | 600 | 835.2 | 84107 | 511.1 | 82465 | +1824 | +324.1 | strong |
| Put | 83400 | 860 | 860 | 974.2 | 83816 | 550.0 | 82426 | +1863 | +424.2 | strong |
| Put | 83500 | 17980 | 17817 | 998.8 | 83983 | 637.7 | 82501 | +1788 | +361.1 | strong |
| Put | 83600 | 980 | 980 | 1023.4 | 83870 | 620.0 | 82577 | +1713 | +403.4 | strong |
| Put | 83700 | 680 | 680 | 1257.9 | 83600 | 633.1 | 82442 | +1847 | +624.8 | strong |
| Put | 83800 | 700 | 700 | 1101.1 | 83975 | 668.7 | 82699 | +1590 | +432.4 | strong |
| Put | 83900 | 1140 | 1137 | 1034.6 | 83981 | 739.4 | 82865 | +1424 | +295.2 | strong |
| Put | 84000 | 56140 | 56140 | 1121.7 | 84071 | 811.8 | 82878 | +1411 | +309.9 | strong |
| Put | 84100 | 1360 | 1360 | 1089.6 | 84217 | 873.9 | 83010 | +1279 | +215.7 | strong |
| Put | 84200 | 1220 | 1220 | 1166.2 | 84131 | 857.8 | 83034 | +1255 | +308.5 | strong |
| Put | 84300 | 1280 | 1280 | 1281.4 | 84096 | 923.5 | 83019 | +1271 | +357.8 | strong |
| Put | 84400 | 1320 | 1320 | 1282.9 | 84106 | 978.6 | 83117 | +1172 | +304.3 | strong |
| Put | 84500 | 46160 | 46160 | 1401.8 | 84031 | 1012.0 | 83098 | +1191 | +389.8 | strong |
| Put | 84600 | 5880 | 5880 | 1236.2 | 84400 | 1074.5 | 83364 | +925 | +161.8 | strong |
| Put | 84700 | 1000 | 1000 | 1196.1 | 84407 | 1011.4 | 83504 | +785 | +184.7 | strong |
| Put | 84800 | 1220 | 1220 | 1205.1 | 84463 | 1057.2 | 83595 | +694 | +147.9 | strong |
| Put | 84900 | 1080 | 1080 | 1260.7 | 84342 | 1168.2 | 83639 | +650 | +92.5 | strong |
| Put | 85000 | 36280 | 36280 | 1461.7 | 84305 | 1250.0 | 83538 | +751 | +211.7 | strong |
| Put | 85100 | 1380 | 1380 | 1372.2 | 84542 | 1110.0 | 83728 | +561 | +262.2 | strong |
| Put | 85200 | 1240 | 1240 | 1258.8 | 84731 | 1338.0 | 83941 | +348 | -79.1 | medium |
| Put | 85300 | 1480 | 1480 | 1707.6 | 84207 | 1424.0 | 83592 | +697 | +283.6 | strong |
| Put | 85400 | 600 | 600 | 1736.5 | 84122 | 1326.7 | 83663 | +626 | +409.9 | strong |
| Put | 85500 | 5900 | 5900 | 1491.7 | 84354 | 1525.1 | 84008 | +281 | -33.4 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 13 | 62% | +0.29% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 10 | 40% | -0.13% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | -0.01% | -0.86 to +0.47% | 33% of 3 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 100% of 3 | too few (9/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 8 | 50% | -0.18% | -0.61 to +0.19% |  | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 50% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 100% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 6 | 40% | -0.14% | -1.15 to +0.66% | 50% of 2 | too few (5/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 5 | 40% | -0.25% | -0.95 to +0.44% | 67% of 3 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near put wall | 5 | 100% | +0.25% | +0.20 to +0.29% | 50% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | +0.03% | -0.21 to +0.20% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 67% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 4 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 67% of 3 | too few (3/10) |
| weekly | PCR up · put writing · walls up · near put wall | 3 | 67% | +0.27% | -0.33 to +0.80% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 2 | 50% | +0.07% | -0.02 to +0.16% | 100% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.41% | -0.57 to -0.25% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 1 | 100% | +0.03% | +0.03 to +0.03% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.21% | -0.21 to -0.21% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 100% | +0.12% | +0.12 to +0.12% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 100% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.45% | -0.63 to -0.26% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | +0.10% | -0.26 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 135 | 57% | +0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers | 110 | 61% | +0.13% | up |
| intraday | weekly | call writers stronger · few weak writers | 32 | 50% | -0.10% | no clear direction |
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
| day | monthly | writers even · few weak writers | 12 | 36% | -0.14% | no clear direction |
| day | weekly | writers even · few weak writers | 8 | 43% | -0.13% | too few (7/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +2.02% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 50 | 65% | +0.24% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 50 | 76% | +0.36% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 19 | 59% | +0.05% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.25% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.18% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +2.02% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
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
