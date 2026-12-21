# Sensex option chain pattern log
Updated 2026-12-21 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 287 snapshots over 22 trading days
- 567 patterns logged; 172 different patterns so far

## Latest read (2026-12-21 12:46:00)

Sensex trend: weekly **bullish**, 125-min **down**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 (weekly) | 3.1 | 83189 | 0.882 | 83400 | 83000 | 83500 | ±1.11% (82267-84111) | 14.98 |
| 2026-12-31 (monthly) | 10.1 | 83191 | 0.942 | 84000 | 80000 | 84000 | ±1.74% (81742-84641) | 12.96 |

- **Weekly, last 30 min**: `PCR flat · call writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · few weak writers`. Seen 48 times before; Sensex was up after it 43% of the time, average -0.08%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.02%. Too few outcomes (1/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · mid walls`. Seen 2 times before; Sensex was up after it 50% of the time, average -0.17%. Too few outcomes (2/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 2 times before; Sensex was up after it 100% of the time, average +1.04%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR down · call writing · walls same · near call wall`. Seen 4 times before; Sensex was up after it 0% of the time, average -0.44%. Too few outcomes (2/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 35 times before; Sensex was up after it 72% of the time, average +0.20%. History points to a bull call debit spread, ATM to about the call wall 84000.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 2 times before; Sensex was up after it 0% of the time, average -0.04%. Too few outcomes (2/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls down · near call wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.91%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 3 times before; Sensex was up after it 100% of the time, average +0.49%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-24

Strongest call writers at 83500, strongest put writers at 83000; weakest call writers at 81700, weakest put writers at 84000. Covers 90% of near-money call OI and 83% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82000 | 16800 | 4854 | 1559.7 | 83376 | 1356.2 | 83560 | +371 | +203.5 | medium |
| Call | 82100 | 720 | 720 | 1448.1 | 83327 | 1258.5 | 83548 | +359 | +189.6 | medium |
| Call | 82200 | 1960 | 1652 | 1295.9 | 83331 | 1183.9 | 83496 | +307 | +112.0 | medium |
| Call | 82300 | 1460 | 1094 | 1185.6 | 83279 | 1103.3 | 83486 | +296 | +82.3 | medium |
| Call | 82400 | 3160 | 2779 | 1148.8 | 83310 | 1024.5 | 83549 | +360 | +124.3 | medium |
| Call | 82500 | 24140 | 21013 | 1034.0 | 83276 | 951.0 | 83534 | +345 | +83.0 | medium |
| Call | 82600 | 8320 | 7247 | 940.8 | 83258 | 875.4 | 83541 | +352 | +65.5 | medium |
| Call | 82700 | 20720 | 18916 | 904.9 | 83299 | 797.4 | 83605 | +416 | +107.6 | strong |
| Call | 82800 | 36720 | 35382 | 798.6 | 83254 | 738.2 | 83599 | +409 | +60.4 | strong |
| Call | 82900 | 45040 | 41531 | 742.1 | 83253 | 670.9 | 83642 | +453 | +71.2 | strong |
| Call | 83000 | 231100 | 218096 | 689.7 | 83267 | 612.5 | 83690 | +500 | +77.2 | strong |
| Call | 83100 | 156040 | 152946 | 618.1 | 83264 | 552.5 | 83718 | +529 | +65.6 | strong |
| Call | 83200 | 689920 | 686068 | 555.4 | 83266 | 497.4 | 83755 | +566 | +58.0 | strong |
| Call | 83300 | 835480 | 829669 | 517.5 | 83277 | 446.9 | 83817 | +628 | +70.6 | strong |
| Call | 83400 | 819520 | 809141 | 484.7 | 83295 | 398.1 | 83885 | +696 | +86.5 | strong |
| Call | 83500 | 1195200 | 1041829 | 434.6 | 83294 | 355.0 | 83935 | +745 | +79.6 | strong |
| Call | 83600 | 369640 | 350815 | 395.4 | 83294 | 312.9 | 83995 | +806 | +82.5 | strong |
| Call | 83700 | 352160 | 329048 | 396.5 | 83353 | 276.4 | 84096 | +907 | +120.1 | strong |
| Call | 83800 | 367200 | 339399 | 380.3 | 83393 | 242.6 | 84180 | +991 | +137.7 | strong |
| Call | 83900 | 297300 | 282529 | 415.3 | 83517 | 212.0 | 84315 | +1126 | +203.3 | strong |
| Call | 84000 | 869220 | 730189 | 303.6 | 83371 | 184.9 | 84304 | +1114 | +118.6 | strong |
| Call | 84100 | 216040 | 174625 | 289.2 | 83407 | 160.6 | 84389 | +1200 | +128.6 | strong |
| Call | 84200 | 205160 | 172986 | 225.0 | 83336 | 138.9 | 84425 | +1236 | +86.1 | strong |
| Call | 84300 | 196720 | 174580 | 215.7 | 83385 | 120.0 | 84516 | +1327 | +95.7 | strong |
| Call | 84400 | 249960 | 234366 | 149.0 | 83295 | 102.0 | 84549 | +1360 | +47.0 | strong |
| Put | 82000 | 455620 | 273488 | 96.7 | 83466 | 87.9 | 81903 | +1286 | +8.8 | strong |
| Put | 82100 | 141640 | 127306 | 124.0 | 83474 | 101.2 | 81976 | +1213 | +22.8 | strong |
| Put | 82200 | 158140 | 148544 | 136.8 | 83427 | 117.4 | 82063 | +1126 | +19.4 | strong |
| Put | 82300 | 125480 | 110006 | 158.1 | 83464 | 135.4 | 82142 | +1047 | +22.7 | strong |
| Put | 82400 | 159980 | 139027 | 191.3 | 83385 | 156.4 | 82209 | +980 | +34.9 | strong |
| Put | 82500 | 358820 | 268998 | 187.7 | 83474 | 178.0 | 82312 | +877 | +9.7 | strong |
| Put | 82600 | 143180 | 128055 | 214.3 | 83504 | 203.8 | 82386 | +804 | +10.5 | strong |
| Put | 82700 | 184400 | 171580 | 249.7 | 83381 | 232.7 | 82450 | +739 | +17.0 | strong |
| Put | 82800 | 181420 | 159780 | 277.5 | 83377 | 265.0 | 82522 | +667 | +12.5 | strong |
| Put | 82900 | 200080 | 189483 | 297.9 | 83360 | 299.9 | 82602 | +587 | -2.0 | strong |
| Put | 83000 | 835260 | 730590 | 326.0 | 83421 | 338.1 | 82674 | +515 | -12.1 | strong |
| Put | 83100 | 348280 | 311640 | 373.8 | 83346 | 378.9 | 82726 | +463 | -5.2 | strong |
| Put | 83200 | 548740 | 512253 | 421.4 | 83448 | 424.4 | 82779 | +411 | -2.9 | strong |
| Put | 83300 | 499380 | 475069 | 509.6 | 83363 | 472.1 | 82790 | +399 | +37.5 | strong |
| Put | 83400 | 430160 | 394990 | 529.8 | 83420 | 527.0 | 82870 | +319 | +2.8 | medium |
| Put | 83500 | 673880 | 481357 | 535.6 | 83420 | 580.0 | 82964 | +225 | -44.4 | medium |
| Put | 83600 | 153120 | 130279 | 513.7 | 83638 | 640.0 | 83086 | +103 | -126.3 | weak |
| Put | 83700 | 117940 | 107040 | 520.2 | 83733 | 703.5 | 83180 | +9 | -183.3 | weak |
| Put | 83800 | 117380 | 108557 | 539.7 | 83758 | 768.5 | 83260 | -71 | -228.8 | weak |
| Put | 83900 | 87880 | 84085 | 564.7 | 83813 | 840.9 | 83335 | -146 | -276.2 | weak |
| Put | 84000 | 238180 | 146327 | 655.6 | 83754 | 911.1 | 83344 | -155 | -255.5 | weak |
| Put | 84100 | 55220 | 50137 | 681.0 | 83792 | 984.8 | 83419 | -230 | -303.7 | weak |
| Put | 84200 | 40300 | 34362 | 735.2 | 83805 | 1074.5 | 83465 | -276 | -339.4 | weak |
| Put | 84300 | 27540 | 21994 | 859.6 | 83702 | 1150.7 | 83440 | -251 | -291.1 | weak |
| Put | 84400 | 11680 | 8454 | 880.4 | 83768 | 1240.3 | 83520 | -330 | -360.0 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 83500; weakest call writers at -, weakest put writers at 84000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82000 | 4400 | 4249 | 2296.0 | 83709 | 1648.2 | 84296 | +1105 | +647.8 | strong |
| Call | 82100 | 180 | 18 | 2239.0 | 83572 | 1630.0 | 84339 | +1148 | +609.0 | strong |
| Call | 82200 | 240 | 200 | 1953.1 | 83061 | 1723.3 | 84153 | +962 | +229.7 | strong |
| Call | 82300 | 120 | 120 | 2138.9 | 83193 | 1641.4 | 84439 | +1248 | +497.5 | strong |
| Call | 82400 | 180 | 180 | 1979.0 | 83081 | 1974.8 | 84379 | +1188 | +4.2 | strong |
| Call | 82500 | 2400 | 2387 | 1634.4 | 83385 | 1302.9 | 84134 | +943 | +331.5 | strong |
| Call | 82600 | 360 | 360 | 1415.0 | 83067 | 1220.0 | 84015 | +824 | +195.0 | strong |
| Call | 82700 | 440 | 249 | 1651.6 | 83082 | 1140.0 | 84352 | +1160 | +511.6 | strong |
| Call | 82800 | 1800 | 1751 | 2030.0 | 83578 | 1076.5 | 84830 | +1639 | +953.5 | strong |
| Call | 82900 | 1480 | 1466 | 1196.7 | 83226 | 1024.3 | 84097 | +905 | +172.3 | strong |
| Call | 83000 | 20700 | 20686 | 1205.4 | 83360 | 954.2 | 84205 | +1014 | +251.2 | strong |
| Call | 83100 | 2640 | 2633 | 1098.2 | 83416 | 895.2 | 84198 | +1007 | +203.0 | strong |
| Call | 83200 | 6140 | 6123 | 962.3 | 83322 | 836.6 | 84162 | +971 | +125.7 | strong |
| Call | 83300 | 8820 | 8820 | 874.4 | 83274 | 773.4 | 84174 | +983 | +101.0 | strong |
| Call | 83400 | 11460 | 11458 | 822.8 | 83283 | 730.8 | 84223 | +1031 | +92.1 | strong |
| Call | 83500 | 56220 | 56200 | 961.0 | 83386 | 682.7 | 84461 | +1270 | +278.3 | strong |
| Call | 83600 | 4960 | 4960 | 933.3 | 83460 | 623.1 | 84533 | +1342 | +310.2 | strong |
| Call | 83700 | 8040 | 8040 | 859.2 | 83472 | 585.0 | 84559 | +1368 | +274.2 | strong |
| Call | 83800 | 8100 | 8100 | 809.2 | 83516 | 546.8 | 84609 | +1418 | +262.5 | strong |
| Call | 83900 | 7200 | 7198 | 849.0 | 83604 | 501.5 | 84749 | +1558 | +347.4 | strong |
| Call | 84000 | 101760 | 101760 | 966.3 | 83608 | 466.0 | 84966 | +1775 | +500.3 | strong |
| Call | 84100 | 4980 | 4980 | 932.4 | 83780 | 423.1 | 85032 | +1841 | +509.3 | strong |
| Call | 84200 | 5940 | 5938 | 871.4 | 83672 | 389.4 | 85071 | +1880 | +482.0 | strong |
| Call | 84300 | 2940 | 2940 | 773.2 | 83690 | 351.1 | 85073 | +1882 | +422.1 | strong |
| Call | 84400 | 4420 | 4420 | 691.9 | 83652 | 324.9 | 85092 | +1901 | +367.0 | strong |
| Put | 82000 | 37880 | 37769 | 273.0 | 83749 | 239.7 | 81727 | +1464 | +33.3 | strong |
| Put | 82100 | 2280 | 2280 | 332.5 | 83379 | 263.4 | 81767 | +1424 | +69.1 | strong |
| Put | 82200 | 2060 | 2060 | 391.3 | 83568 | 279.4 | 81809 | +1383 | +112.0 | strong |
| Put | 82300 | 2640 | 2640 | 413.9 | 83594 | 314.2 | 81886 | +1305 | +99.7 | strong |
| Put | 82400 | 2720 | 2720 | 464.1 | 83649 | 335.0 | 81936 | +1256 | +129.2 | strong |
| Put | 82500 | 16920 | 16912 | 395.0 | 83608 | 360.1 | 82105 | +1086 | +34.9 | strong |
| Put | 82600 | 2720 | 2720 | 443.5 | 83644 | 393.9 | 82156 | +1035 | +49.7 | strong |
| Put | 82700 | 2940 | 2940 | 479.8 | 83619 | 425.9 | 82220 | +971 | +53.9 | strong |
| Put | 82800 | 2320 | 2320 | 497.2 | 83699 | 455.9 | 82303 | +889 | +41.4 | strong |
| Put | 82900 | 2160 | 2160 | 495.0 | 83648 | 493.6 | 82405 | +786 | +1.3 | strong |
| Put | 83000 | 31280 | 31201 | 593.1 | 83674 | 530.0 | 82407 | +784 | +63.1 | strong |
| Put | 83100 | 3020 | 3020 | 595.6 | 83580 | 580.1 | 82504 | +687 | +15.5 | strong |
| Put | 83200 | 5880 | 5880 | 610.7 | 83438 | 612.7 | 82589 | +602 | -2.0 | strong |
| Put | 83300 | 5660 | 5660 | 642.5 | 83453 | 664.8 | 82657 | +534 | -22.3 | strong |
| Put | 83400 | 4420 | 4420 | 686.0 | 83556 | 712.9 | 82714 | +477 | -26.9 | strong |
| Put | 83500 | 46920 | 46873 | 794.8 | 83475 | 751.1 | 82705 | +486 | +43.6 | strong |
| Put | 83600 | 3240 | 3240 | 725.5 | 83659 | 814.5 | 82875 | +317 | -89.1 | medium |
| Put | 83700 | 2800 | 2800 | 759.9 | 83635 | 833.0 | 82940 | +251 | -73.1 | medium |
| Put | 83800 | 2220 | 2220 | 761.6 | 83673 | 900.0 | 83038 | +153 | -138.4 | weak |
| Put | 83900 | 3040 | 3039 | 830.8 | 83678 | 960.0 | 83069 | +122 | -129.1 | weak |
| Put | 84000 | 83520 | 83520 | 974.9 | 83817 | 1047.7 | 83025 | +166 | -72.8 | weak |
| Put | 84100 | 2260 | 2260 | 945.5 | 83795 | 1109.5 | 83154 | +37 | -163.9 | weak |
| Put | 84200 | 3180 | 3180 | 1087.7 | 83405 | 1190.0 | 83112 | +79 | -102.3 | weak |
| Put | 84300 | 2780 | 2780 | 1100.9 | 83637 | 1220.0 | 83199 | -8 | -119.1 | weak |
| Put | 84400 | 2740 | 2740 | 1039.7 | 83902 | 1290.5 | 83360 | -169 | -250.8 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 30 | 68% | +0.17% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 20 | 47% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 17 | 60% | -0.14% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 17 | 47% | -0.08% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 17 | 41% | -0.12% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 14 | 0% | -0.10% | -0.10 to -0.10% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · mid walls | 13 | 54% | +0.06% | -0.64 to +0.97% | 75% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · put and call writing · walls same · mid walls | 10 | 50% | -0.12% | -0.63 to +0.24% | 67% of 3 | no clear direction |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.35% | -0.94 to +0.61% | 0% of 2 | too few (8/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 8 | 43% | -0.18% | -0.53 to +0.26% |  | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 7 | 86% | +0.48% | -0.05 to +1.05% | 25% of 4 | too few (7/10) |
| weekly | PCR down · call writing · walls same · near call wall | 7 | 14% | -0.08% | -0.52 to +1.23% | 0% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 50% of 4 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 7 | 100% | +0.38% | +0.02 to +0.63% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 6 | 83% | +0.58% | -0.15 to +1.20% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 5 | 20% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near call wall | 5 | 0% | -0.44% | -0.52 to -0.37% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 5 | 60% | +0.13% | -0.12 to +0.54% |  | too few (5/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 4 | 50% | +0.22% | -0.28 to +1.00% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| weekly | PCR down · call writing · walls down · near call wall | 4 | 50% | +0.04% | -1.14 to +1.17% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.42% | -0.10 to +1.01% | 0% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 3 | 50% | -0.05% | -0.37 to +0.27% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put writing · walls same · mid walls | 3 | 67% | +0.02% | -0.22 to +0.15% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 2 | 50% | +0.04% | -0.25 to +0.32% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.56% | +0.56 to +0.56% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 2 | 0% | -0.11% | -0.21 to -0.02% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 0% | -0.18% | -0.21 to -0.15% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 2 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 100% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.08% | -0.21 to +0.06% | 0% of 1 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 1 | 0% | -0.20% | -0.20 to -0.20% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · mid walls | 1 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR up · put writing · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.55% | -0.55 to -0.55% |  | too few (1/10) |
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
| intraday | weekly | writers even · few weak writers | 155 | 58% | +0.11% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers | 49 | 43% | -0.08% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 36 | 72% | +0.20% | up |
| intraday | monthly | writers even · weak puts | 19 | 42% | +0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 17 | 44% | +0.09% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 17 | 50% | -0.02% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak puts | 7 | 60% | +0.02% | too few (5/10) |
| intraday | monthly | call writers stronger · few weak writers | 2 | 50% | -0.08% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 16 | 31% | -0.19% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 33% | -0.30% | too few (9/10) |
| day | monthly | call writers stronger · weak puts | 4 | 100% | +0.49% | too few (3/10) |
| day | weekly | call writers stronger · few weak writers | 3 | 100% | +1.04% | too few (2/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.21% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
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
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 5 | 20% | -0.17% | too few (5/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 4 | 25% | -0.11% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 3 | 0% | -0.04% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 3 | 67% | +0.14% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.18% | too few (2/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 2 | 0% | -0.02% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.42% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.26% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.49% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.55% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.55% | too few (1/10) |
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
