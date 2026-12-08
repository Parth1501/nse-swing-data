# Sensex option chain pattern log
Updated 2026-12-08 10:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 159 snapshots over 13 trading days
- 313 patterns logged; 117 different patterns so far

## Latest read (2026-12-08 10:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 2.2 | 84991 | 1.137 | 84600 | 84000 | 88000 | ±1.09% (84068-85914) | 17.59 |
| 2026-12-31 (monthly) | 23.2 | 84991 | 0.93 | 84200 | 84000 | 85000 | ±2.75% (82650-87332) | 13.45 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls same · near put wall`. Seen 4 times before; Sensex was up after it 25% of the time, average -0.55%. Too few outcomes (4/20) to trade on.
  - Writers: `put writers stronger · few weak writers`. Seen 3 times before; Sensex was up after it 100% of the time, average +0.48%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 3 times before; Sensex was up after it 100% of the time, average +0.48%. Too few outcomes (2/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `put writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.61%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 1 times before; Sensex was up after it 100% of the time, average +0.61%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · unwinding · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 108 times before; Sensex was up after it 68% of the time, average +0.14%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 67 times before; Sensex was up after it 67% of the time, average +0.06%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls up · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 9 times before; Sensex was up after it 44% of the time, average -0.08%. Too few outcomes (9/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 6 times before; Sensex was up after it 50% of the time, average -0.24%. Too few outcomes (6/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 86000, strongest put writers at 84000; weakest call writers at 84500, weakest put writers at 85700. Covers 68% of near-money call OI and 74% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83800 | 63020 | 27200 | 617.7 | 83816 | 1405.0 | 84418 | -573 | -787.3 | weak |
| Call | 83900 | 76020 | 53571 | 581.1 | 83857 | 1320.0 | 84481 | -510 | -738.9 | weak |
| Call | 84000 | 316680 | 187664 | 572.9 | 83931 | 1230.0 | 84573 | -418 | -657.1 | weak |
| Call | 84100 | 83720 | 44939 | 558.9 | 83994 | 1142.2 | 84659 | -332 | -583.3 | weak |
| Call | 84200 | 93640 | 59637 | 486.9 | 83955 | 1067.0 | 84687 | -304 | -580.1 | weak |
| Call | 84300 | 121960 | 77509 | 497.9 | 84127 | 989.0 | 84798 | -193 | -491.1 | weak |
| Call | 84400 | 184980 | 158897 | 536.2 | 84409 | 912.5 | 84936 | -55 | -376.3 | weak |
| Call | 84500 | 516840 | 431167 | 492.4 | 84451 | 839.3 | 84992 | +1 | -346.9 | weak |
| Call | 84600 | 287900 | 269625 | 470.1 | 84557 | 770.9 | 85070 | +79 | -300.8 | weak |
| Call | 84700 | 292560 | 265797 | 433.1 | 84559 | 699.0 | 85133 | +142 | -265.9 | weak |
| Call | 84800 | 279960 | 220931 | 387.1 | 84534 | 636.4 | 85187 | +196 | -249.2 | medium |
| Call | 84900 | 198040 | 148073 | 322.2 | 84518 | 577.3 | 85222 | +231 | -255.1 | medium |
| Call | 85000 | 765680 | 557615 | 295.1 | 84413 | 516.8 | 85295 | +304 | -221.7 | medium |
| Call | 85100 | 393300 | 359507 | 368.5 | 84762 | 465.0 | 85468 | +477 | -96.5 | strong |
| Call | 85200 | 430060 | 389774 | 307.4 | 84705 | 412.9 | 85507 | +516 | -105.5 | strong |
| Call | 85300 | 288400 | 240731 | 248.5 | 84623 | 366.2 | 85549 | +558 | -117.7 | strong |
| Call | 85400 | 193680 | 150542 | 198.7 | 84516 | 319.8 | 85599 | +608 | -121.1 | strong |
| Call | 85500 | 542400 | 374411 | 160.9 | 84374 | 281.0 | 85661 | +670 | -120.1 | strong |
| Call | 85600 | 206240 | 157548 | 147.2 | 84493 | 244.1 | 85747 | +756 | -97.0 | strong |
| Call | 85700 | 208100 | 155088 | 125.4 | 84534 | 209.3 | 85825 | +834 | -84.0 | strong |
| Call | 85800 | 221180 | 158457 | 95.7 | 84427 | 178.5 | 85896 | +905 | -82.8 | strong |
| Call | 85900 | 175000 | 104282 | 64.4 | 84180 | 152.9 | 85964 | +973 | -88.5 | strong |
| Call | 86000 | 876600 | 607742 | 71.2 | 84395 | 130.2 | 86071 | +1080 | -59.0 | strong |
| Call | 86100 | 182900 | 121412 | 42.0 | 84057 | 108.7 | 86142 | +1151 | -66.7 | strong |
| Call | 86200 | 215440 | 160031 | 42.3 | 84308 | 91.0 | 86242 | +1251 | -48.7 | strong |
| Put | 83800 | 394140 | 267291 | 346.9 | 84182 | 95.5 | 83453 | +1538 | +251.5 | strong |
| Put | 83900 | 390000 | 279621 | 370.4 | 84238 | 108.8 | 83530 | +1461 | +261.6 | strong |
| Put | 84000 | 1335460 | 1095332 | 337.4 | 84375 | 124.0 | 83663 | +1328 | +213.5 | strong |
| Put | 84100 | 378840 | 326484 | 368.3 | 84368 | 140.1 | 83732 | +1259 | +228.2 | strong |
| Put | 84200 | 388220 | 334000 | 350.9 | 84480 | 158.1 | 83849 | +1142 | +192.9 | strong |
| Put | 84300 | 433400 | 409580 | 312.5 | 84640 | 179.6 | 83988 | +1004 | +132.9 | strong |
| Put | 84400 | 519520 | 493413 | 337.7 | 84663 | 202.7 | 84062 | +929 | +135.0 | strong |
| Put | 84500 | 986320 | 940297 | 357.5 | 84701 | 229.0 | 84142 | +849 | +128.5 | strong |
| Put | 84600 | 502980 | 492298 | 385.5 | 84732 | 257.4 | 84214 | +777 | +128.2 | strong |
| Put | 84700 | 461260 | 452410 | 392.4 | 84822 | 289.2 | 84308 | +683 | +103.2 | strong |
| Put | 84800 | 284860 | 278100 | 419.2 | 84846 | 324.9 | 84381 | +610 | +94.4 | strong |
| Put | 84900 | 249640 | 244683 | 404.3 | 84931 | 364.3 | 84496 | +495 | +40.0 | strong |
| Put | 85000 | 574840 | 545747 | 484.2 | 84880 | 406.1 | 84516 | +475 | +78.2 | strong |
| Put | 85100 | 209000 | 206764 | 502.0 | 84924 | 451.6 | 84598 | +393 | +50.4 | strong |
| Put | 85200 | 175560 | 173658 | 536.9 | 84947 | 500.0 | 84663 | +328 | +36.9 | medium |
| Put | 85300 | 81920 | 76146 | 584.2 | 84956 | 551.5 | 84716 | +275 | +32.7 | medium |
| Put | 85400 | 32820 | 30584 | 669.8 | 84921 | 610.0 | 84730 | +261 | +59.8 | medium |
| Put | 85500 | 73080 | 58775 | 794.1 | 84848 | 668.2 | 84706 | +285 | +125.9 | medium |
| Put | 85600 | 11780 | 11152 | 822.1 | 84900 | 730.0 | 84778 | +213 | +92.1 | medium |
| Put | 85700 | 8800 | 8219 | 860.6 | 84947 | 803.9 | 84839 | +152 | +56.7 | weak |
| Put | 85800 | 6220 | 5400 | 927.0 | 84947 | 873.7 | 84873 | +118 | +53.3 | weak |
| Put | 85900 | 4660 | 4175 | 1032.0 | 84927 | 968.4 | 84868 | +123 | +63.7 | weak |
| Put | 86000 | 47120 | 31650 | 1401.7 | 84609 | 1015.0 | 84598 | +393 | +386.6 | strong |
| Put | 86100 | 1280 | 1120 | 1205.8 | 84950 | 1131.0 | 84894 | +97 | +74.7 | weak |
| Put | 86200 | 480 | 480 | 1174.0 | 84991 | 1174.0 | 85026 | -35 | +0.0 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 83000, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83800 | 640 | 640 | 1472.3 | 83474 | 2215.0 | 85272 | +281 | -742.7 | medium |
| Call | 83900 | 1460 | 1452 | 1507.8 | 83755 | 2118.9 | 85408 | +417 | -611.0 | strong |
| Call | 84000 | 55600 | 55600 | 1557.0 | 83922 | 2046.0 | 85557 | +566 | -489.1 | strong |
| Call | 84100 | 980 | 980 | 1525.9 | 84032 | 1754.5 | 85626 | +635 | -228.6 | strong |
| Call | 84200 | 2160 | 2157 | 1594.9 | 84154 | 1777.0 | 85795 | +804 | -182.1 | strong |
| Call | 84300 | 720 | 720 | 1381.2 | 83947 | 1900.0 | 85681 | +690 | -518.8 | strong |
| Call | 84400 | 840 | 840 | 1346.3 | 83821 | 1761.0 | 85746 | +755 | -414.7 | strong |
| Call | 84500 | 47660 | 47660 | 1345.7 | 83893 | 1702.0 | 85846 | +855 | -356.3 | strong |
| Call | 84600 | 6000 | 6000 | 1480.8 | 84369 | 1629.2 | 86081 | +1090 | -148.4 | strong |
| Call | 84700 | 660 | 660 | 1224.6 | 84108 | 1375.1 | 85925 | +934 | -150.5 | strong |
| Call | 84800 | 700 | 700 | 1281.8 | 84378 | 1410.8 | 86082 | +1091 | -129.0 | strong |
| Call | 84900 | 980 | 980 | 1167.4 | 84240 | 1531.7 | 86067 | +1076 | -364.3 | strong |
| Call | 85000 | 36320 | 36320 | 1145.4 | 83962 | 1399.3 | 86145 | +1154 | -253.9 | strong |
| Call | 85100 | 1080 | 1080 | 1114.4 | 84395 | 1328.2 | 86214 | +1223 | -213.7 | strong |
| Call | 85200 | 940 | 940 | 1056.2 | 84385 | 1332.5 | 86256 | +1265 | -276.3 | strong |
| Call | 85300 | 600 | 600 | 867.7 | 83756 | 1246.2 | 86168 | +1177 | -378.4 | strong |
| Call | 85400 | 860 | 860 | 910.6 | 83839 | 1161.3 | 86311 | +1320 | -250.8 | strong |
| Call | 85500 | 5440 | 5440 | 927.6 | 84244 | 1104.9 | 86428 | +1437 | -177.3 | strong |
| Call | 85600 | 600 | 600 | 977.5 | 84494 | 1104.9 | 86578 | +1587 | -127.3 | strong |
| Call | 85700 | 780 | 780 | 817.0 | 84048 | 1047.8 | 86517 | +1526 | -230.7 | strong |
| Call | 85800 | 1280 | 1280 | 667.3 | 83457 | 699.0 | 86467 | +1476 | -31.7 | strong |
| Call | 85900 | 1540 | 1540 | 767.1 | 83498 | 599.6 | 86667 | +1676 | +167.5 | strong |
| Call | 86000 | 13780 | 13780 | 753.2 | 83968 | 886.5 | 86753 | +1762 | -133.4 | strong |
| Call | 86100 | 440 | 440 | 661.1 | 83881 | 568.0 | 86761 | +1770 | +93.1 | strong |
| Call | 86200 | 600 | 600 | 674.7 | 83876 | 795.1 | 86875 | +1884 | -120.4 | strong |
| Put | 83800 | 660 | 660 | 1177.5 | 83866 | 550.6 | 82622 | +2369 | +626.9 | strong |
| Put | 83900 | 1040 | 1037 | 1099.5 | 83867 | 613.4 | 82801 | +2190 | +486.1 | strong |
| Put | 84000 | 56780 | 56780 | 1162.3 | 84010 | 607.0 | 82838 | +2153 | +555.3 | strong |
| Put | 84100 | 1500 | 1500 | 1148.8 | 84158 | 638.9 | 82951 | +2040 | +509.9 | strong |
| Put | 84200 | 1180 | 1180 | 1283.9 | 84011 | 943.8 | 82916 | +2075 | +340.1 | strong |
| Put | 84300 | 1100 | 1100 | 1413.8 | 83980 | 778.5 | 82886 | +2105 | +635.2 | strong |
| Put | 84400 | 1300 | 1300 | 1490.8 | 83891 | 732.9 | 82909 | +2082 | +757.9 | strong |
| Put | 84500 | 46800 | 46800 | 1481.1 | 83947 | 761.3 | 83019 | +1972 | +719.8 | strong |
| Put | 84600 | 5820 | 5820 | 1290.9 | 84372 | 1112.4 | 83309 | +1682 | +178.5 | strong |
| Put | 84700 | 920 | 920 | 1396.4 | 84246 | 793.6 | 83304 | +1687 | +602.8 | strong |
| Put | 84800 | 1560 | 1560 | 1363.8 | 84351 | 871.0 | 83436 | +1555 | +492.8 | strong |
| Put | 84900 | 880 | 880 | 1613.8 | 84012 | 880.4 | 83286 | +1705 | +733.4 | strong |
| Put | 85000 | 28860 | 28860 | 1665.0 | 84048 | 941.2 | 83335 | +1656 | +723.8 | strong |
| Put | 85100 | 1300 | 1300 | 1468.8 | 84470 | 982.9 | 83631 | +1360 | +485.9 | strong |
| Put | 85200 | 1360 | 1360 | 1549.7 | 84420 | 1027.0 | 83650 | +1341 | +522.7 | strong |
| Put | 85300 | 1560 | 1560 | 1808.9 | 84095 | 1044.7 | 83491 | +1500 | +764.2 | strong |
| Put | 85400 | 580 | 580 | 1877.0 | 83966 | 1077.3 | 83523 | +1468 | +799.7 | strong |
| Put | 85500 | 1420 | 1420 | 2132.1 | 83767 | 1167.4 | 83368 | +1623 | +964.7 | strong |
| Put | 85600 | 820 | 820 | 2077.2 | 84179 | 1173.0 | 83523 | +1468 | +904.2 | strong |
| Put | 85700 | 860 | 860 | 2098.6 | 84213 | 1183.7 | 83601 | +1390 | +915.0 | strong |
| Put | 85800 | 1000 | 1000 | 2094.7 | 84242 | 1233.3 | 83705 | +1286 | +861.4 | strong |
| Put | 85900 | 1140 | 1140 | 2178.6 | 84342 | 1727.3 | 83721 | +1270 | +451.3 | strong |
| Put | 86000 | 3200 | 3200 | 2181.6 | 84198 | 1411.8 | 83818 | +1173 | +769.8 | strong |
| Put | 86100 | 460 | 460 | 2257.3 | 84367 | 1409.0 | 83843 | +1148 | +848.4 | strong |
| Put | 86200 | 2540 | 2540 | 1866.3 | 84954 | 2018.8 | 84334 | +657 | -152.5 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 14 | 69% | -0.07% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 11 | 64% | +0.33% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| weekly | PCR up · put writing · walls same · near put wall | 8 | 100% | +0.18% | +0.03 to +0.47% | 0% of 2 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 6 | 50% | +0.01% | -0.70 to +0.77% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 5 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 5 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 3 | 100% | +0.07% | +0.04 to +0.11% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 3 | 100% | +0.53% | +0.15 to +1.08% | 50% of 2 | too few (3/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 2 | 100% | +0.57% | +0.34 to +0.80% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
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
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +0.61% | +0.61 to +0.61% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 109 | 68% | +0.14% | up |
| intraday | weekly | writers even · few weak writers | 91 | 75% | +0.24% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 42% | -0.14% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 5 | 67% | +0.11% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 3 | 50% | -0.21% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 10 | 44% | -0.08% | too few (9/10) |
| day | weekly | writers even · few weak writers | 6 | 40% | -0.16% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 100% | +0.61% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 68 | 67% | +0.06% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 50 | 65% | +0.10% | up |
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
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 2 | 100% | +0.08% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 50% | -0.24% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.61% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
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
