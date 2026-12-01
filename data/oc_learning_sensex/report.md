# Sensex option chain pattern log
Updated 2026-12-01 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 107 snapshots over 9 trading days
- 210 patterns logged; 95 different patterns so far

## Latest read (2026-12-01 12:47:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 2.1 | 84478 | 0.816 | 84500 | 84000 | 85000 | ±1.17% (83490-85466) | 19.24 |
| 2026-12-31 (monthly) | 30.1 | 84478 | 1.055 | 84500 | 84000 | 84500 | ±3.27% (81714-87242) | 14.13 |

- **Weekly, last 30 min**: `PCR up · put writing · walls same · mid walls`. Seen 5 times before; Sensex was up after it 40% of the time, average +0.17%. Too few outcomes (5/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 64 times before; Sensex was up after it 66% of the time, average +0.17%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 42 times before; Sensex was up after it 62% of the time, average +0.10%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.17%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR up · call writing · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 75 times before; Sensex was up after it 62% of the time, average +0.09%. History points to a bull call debit spread, ATM to about the call wall 84500.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 57 times before; Sensex was up after it 65% of the time, average +0.06%. History points to a bull call debit spread, ATM to about the call wall 84500.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 50% of the time, average -0.00%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 5 times before; Sensex was up after it 40% of the time, average -0.41%. Too few outcomes (5/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 83500, weakest put writers at 85000. Covers 93% of near-money call OI and 94% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 45000 | 43744 | 806.7 | 83517 | 1258.0 | 84107 | -371 | -451.3 | weak |
| Call | 83400 | 50060 | 48933 | 794.3 | 83584 | 1185.5 | 84194 | -284 | -391.2 | weak |
| Call | 83500 | 136500 | 118478 | 815.1 | 83740 | 1127.2 | 84315 | -163 | -312.2 | weak |
| Call | 83600 | 82560 | 80376 | 745.0 | 83705 | 1048.2 | 84345 | -133 | -303.2 | weak |
| Call | 83700 | 86900 | 82903 | 740.3 | 83793 | 962.8 | 84440 | -38 | -222.4 | weak |
| Call | 83800 | 62520 | 57741 | 736.0 | 83890 | 902.5 | 84536 | +58 | -166.4 | weak |
| Call | 83900 | 88020 | 80711 | 740.6 | 84089 | 833.1 | 84641 | +163 | -92.5 | weak |
| Call | 84000 | 348820 | 274958 | 689.9 | 84012 | 768.6 | 84690 | +212 | -78.7 | medium |
| Call | 84100 | 168680 | 154582 | 685.2 | 84184 | 702.8 | 84785 | +307 | -17.5 | medium |
| Call | 84200 | 203860 | 194475 | 621.8 | 84226 | 645.0 | 84822 | +344 | -23.2 | medium |
| Call | 84300 | 279540 | 244241 | 583.6 | 84296 | 587.6 | 84884 | +406 | -4.0 | strong |
| Call | 84400 | 461400 | 444121 | 553.5 | 84409 | 531.9 | 84954 | +476 | +21.7 | strong |
| Call | 84500 | 918780 | 859997 | 538.9 | 84463 | 481.6 | 85039 | +561 | +57.2 | strong |
| Call | 84600 | 595340 | 583032 | 535.1 | 84570 | 436.0 | 85135 | +657 | +99.1 | strong |
| Call | 84700 | 591220 | 578700 | 486.2 | 84546 | 391.4 | 85186 | +708 | +94.7 | strong |
| Call | 84800 | 617900 | 606038 | 449.0 | 84565 | 352.6 | 85249 | +771 | +96.4 | strong |
| Call | 84900 | 489040 | 480667 | 416.6 | 84612 | 315.3 | 85317 | +839 | +101.2 | strong |
| Call | 85000 | 1380700 | 1282564 | 357.4 | 84488 | 280.6 | 85357 | +880 | +76.8 | strong |
| Call | 85100 | 329700 | 321589 | 335.2 | 84532 | 248.8 | 85435 | +957 | +86.4 | strong |
| Call | 85200 | 386800 | 379871 | 279.2 | 84508 | 221.0 | 85479 | +1001 | +58.2 | strong |
| Call | 85300 | 284700 | 272956 | 261.0 | 84527 | 194.3 | 85561 | +1083 | +66.7 | strong |
| Call | 85400 | 248820 | 239704 | 228.8 | 84480 | 171.9 | 85629 | +1151 | +56.8 | strong |
| Call | 85500 | 614060 | 570867 | 207.2 | 84443 | 150.8 | 85707 | +1229 | +56.4 | strong |
| Call | 85600 | 207880 | 193260 | 183.5 | 84375 | 131.3 | 85784 | +1306 | +52.2 | strong |
| Call | 85700 | 211960 | 196554 | 152.9 | 84324 | 114.2 | 85853 | +1375 | +38.7 | strong |
| Put | 83300 | 185120 | 179658 | 300.2 | 84159 | 115.0 | 83000 | +1478 | +185.3 | strong |
| Put | 83400 | 189880 | 181563 | 293.8 | 84240 | 133.1 | 83106 | +1372 | +160.7 | strong |
| Put | 83500 | 557900 | 510789 | 293.2 | 84282 | 152.8 | 83207 | +1271 | +140.4 | strong |
| Put | 83600 | 189940 | 183084 | 426.0 | 84099 | 175.2 | 83174 | +1304 | +250.8 | strong |
| Put | 83700 | 218640 | 208736 | 399.2 | 84181 | 200.2 | 83301 | +1177 | +199.0 | strong |
| Put | 83800 | 291780 | 281689 | 380.1 | 84253 | 227.0 | 83420 | +1058 | +153.1 | strong |
| Put | 83900 | 257640 | 242151 | 441.0 | 84214 | 258.2 | 83459 | +1019 | +182.8 | strong |
| Put | 84000 | 1000860 | 926555 | 434.9 | 84306 | 290.4 | 83565 | +913 | +144.5 | strong |
| Put | 84100 | 354640 | 343462 | 534.8 | 84175 | 326.6 | 83565 | +913 | +208.1 | strong |
| Put | 84200 | 408060 | 401128 | 508.3 | 84310 | 366.7 | 83692 | +786 | +141.6 | strong |
| Put | 84300 | 484720 | 464589 | 487.2 | 84395 | 410.0 | 83813 | +665 | +77.2 | strong |
| Put | 84400 | 503160 | 483755 | 493.6 | 84463 | 455.2 | 83906 | +572 | +38.4 | strong |
| Put | 84500 | 789700 | 754004 | 504.9 | 84560 | 506.4 | 83995 | +483 | -1.5 | strong |
| Put | 84600 | 599140 | 595835 | 500.6 | 84656 | 557.8 | 84099 | +378 | -57.2 | medium |
| Put | 84700 | 352720 | 350156 | 577.3 | 84588 | 615.1 | 84123 | +355 | -37.8 | medium |
| Put | 84800 | 286300 | 283864 | 607.5 | 84655 | 675.7 | 84193 | +285 | -68.2 | medium |
| Put | 84900 | 133580 | 131739 | 634.8 | 84737 | 738.3 | 84265 | +213 | -103.5 | medium |
| Put | 85000 | 300080 | 289285 | 687.9 | 84818 | 801.2 | 84312 | +166 | -113.3 | weak |
| Put | 85100 | 40980 | 38831 | 755.2 | 84747 | 871.5 | 84345 | +133 | -116.2 | weak |
| Put | 85200 | 25920 | 24401 | 835.5 | 84670 | 943.1 | 84365 | +113 | -107.7 | weak |
| Put | 85300 | 27000 | 21021 | 873.2 | 84704 | 1018.4 | 84427 | +51 | -145.2 | weak |
| Put | 85400 | 17620 | 16523 | 957.1 | 84663 | 1094.8 | 84443 | +35 | -137.7 | weak |
| Put | 85500 | 29040 | 28056 | 1101.4 | 84573 | 1180.0 | 84399 | +79 | -78.6 | weak |
| Put | 85600 | 7300 | 6948 | 1102.9 | 84716 | 1239.4 | 84497 | -19 | -136.5 | weak |
| Put | 85700 | 3920 | 3363 | 1151.2 | 84726 | 1340.0 | 84549 | -71 | -188.8 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 82900, weakest put writers at 86200. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 420 | 420 | 1782.3 | 83333 | 2494.2 | 85082 | +604 | -711.9 | strong |
| Call | 83400 | 780 | 772 | 1798.1 | 83583 | 2212.8 | 85198 | +720 | -414.7 | strong |
| Call | 83500 | 12280 | 12216 | 2153.2 | 84070 | 2103.7 | 85653 | +1175 | +49.5 | strong |
| Call | 83600 | 660 | 660 | 1790.5 | 83671 | 2076.9 | 85390 | +913 | -286.4 | strong |
| Call | 83700 | 840 | 840 | 1637.0 | 83402 | 2246.8 | 85337 | +859 | -609.8 | strong |
| Call | 83800 | 440 | 440 | 1540.0 | 83472 | 2272.6 | 85340 | +862 | -732.6 | strong |
| Call | 83900 | 660 | 643 | 1490.7 | 83446 | 2111.8 | 85391 | +913 | -621.0 | strong |
| Call | 84000 | 27260 | 27260 | 1726.6 | 83993 | 1918.4 | 85727 | +1249 | -191.8 | strong |
| Call | 84100 | 560 | 560 | 1601.3 | 83856 | 1982.0 | 85701 | +1223 | -380.7 | strong |
| Call | 84200 | 520 | 516 | 1520.1 | 83724 | 2057.3 | 85720 | +1242 | -537.2 | strong |
| Call | 84300 | 460 | 460 | 1585.2 | 84007 | 1755.9 | 85885 | +1407 | -170.8 | strong |
| Call | 84400 | 800 | 800 | 1453.1 | 83822 | 1631.7 | 85853 | +1375 | -178.6 | strong |
| Call | 84500 | 36760 | 36760 | 1385.7 | 83834 | 1570.8 | 85886 | +1408 | -185.2 | strong |
| Call | 84600 | 7300 | 7300 | 1563.5 | 84467 | 1500.0 | 86164 | +1686 | +63.5 | strong |
| Call | 84700 | 620 | 620 | 1283.1 | 83727 | 1485.8 | 85983 | +1505 | -202.7 | strong |
| Call | 84800 | 620 | 620 | 1297.0 | 83974 | 1441.7 | 86097 | +1619 | -144.7 | strong |
| Call | 84900 | 840 | 840 | 1221.5 | 83835 | 1412.9 | 86122 | +1644 | -191.4 | strong |
| Call | 85000 | 21520 | 21520 | 1290.1 | 84108 | 1302.7 | 86290 | +1812 | -12.6 | strong |
| Call | 85100 | 620 | 620 | 990.7 | 83548 | 1350.2 | 86091 | +1613 | -359.5 | strong |
| Call | 85200 | 720 | 720 | 1075.6 | 83842 | 1232.5 | 86276 | +1798 | -156.9 | strong |
| Call | 85300 | 220 | 220 | 1039.2 | 83948 | 1235.5 | 86339 | +1861 | -196.3 | strong |
| Call | 85400 | 500 | 500 | 909.3 | 83496 | 1187.4 | 86309 | +1831 | -278.1 | strong |
| Call | 85500 | 4320 | 4320 | 1069.3 | 84078 | 1055.2 | 86569 | +2091 | +14.1 | strong |
| Call | 85600 | 180 | 180 | 854.8 | 83587 | 1227.0 | 86455 | +1977 | -372.2 | strong |
| Call | 85700 | 640 | 640 | 815.0 | 83537 | 972.4 | 86515 | +2037 | -157.4 | strong |
| Put | 83300 | 340 | 340 | 1289.3 | 83471 | 806.3 | 82011 | +2467 | +483.0 | strong |
| Put | 83400 | 660 | 660 | 1367.2 | 83446 | 846.6 | 82033 | +2445 | +520.6 | strong |
| Put | 83500 | 14600 | 14360 | 1019.4 | 84194 | 790.1 | 82481 | +1997 | +229.2 | strong |
| Put | 83600 | 920 | 920 | 1422.9 | 83493 | 908.8 | 82177 | +2301 | +514.1 | strong |
| Put | 83700 | 600 | 600 | 1471.7 | 83454 | 788.5 | 82228 | +2250 | +683.3 | strong |
| Put | 83800 | 760 | 760 | 1269.4 | 83916 | 967.9 | 82531 | +1947 | +301.5 | strong |
| Put | 83900 | 380 | 372 | 1462.9 | 83661 | 932.0 | 82437 | +2041 | +530.9 | strong |
| Put | 84000 | 30520 | 30520 | 1235.4 | 84101 | 990.0 | 82765 | +1713 | +245.4 | strong |
| Put | 84100 | 1400 | 1400 | 1418.2 | 83950 | 1095.0 | 82682 | +1796 | +323.2 | strong |
| Put | 84200 | 960 | 960 | 1335.2 | 84046 | 1057.8 | 82865 | +1613 | +277.4 | strong |
| Put | 84300 | 1020 | 1020 | 1555.6 | 83868 | 1143.8 | 82744 | +1734 | +411.8 | strong |
| Put | 84400 | 1180 | 1180 | 1619.8 | 83811 | 1008.1 | 82780 | +1698 | +611.6 | strong |
| Put | 84500 | 36320 | 36320 | 1559.8 | 83919 | 1193.0 | 82940 | +1538 | +366.8 | strong |
| Put | 84600 | 5760 | 5760 | 1309.8 | 84367 | 1250.0 | 83290 | +1188 | +59.8 | strong |
| Put | 84700 | 800 | 800 | 1587.5 | 84136 | 1247.8 | 83113 | +1365 | +339.7 | strong |
| Put | 84800 | 940 | 940 | 1582.0 | 84261 | 1263.7 | 83218 | +1260 | +318.4 | strong |
| Put | 84900 | 820 | 820 | 2047.2 | 83479 | 1339.0 | 82853 | +1625 | +708.2 | strong |
| Put | 85000 | 21700 | 21700 | 1597.6 | 84258 | 1385.7 | 83402 | +1076 | +211.9 | strong |
| Put | 85100 | 720 | 720 | 1750.5 | 84126 | 1433.8 | 83349 | +1128 | +316.7 | strong |
| Put | 85200 | 820 | 820 | 1951.1 | 83930 | 1423.0 | 83249 | +1229 | +528.1 | strong |
| Put | 85300 | 1080 | 1080 | 2001.9 | 83897 | 1517.7 | 83298 | +1180 | +484.2 | strong |
| Put | 85400 | 520 | 520 | 1862.7 | 84099 | 1412.5 | 83537 | +941 | +450.2 | strong |
| Put | 85500 | 1940 | 1940 | 2306.0 | 83634 | 1635.8 | 83194 | +1284 | +670.3 | strong |
| Put | 85600 | 1460 | 1460 | 2077.2 | 84179 | 1613.7 | 83523 | +955 | +463.6 | strong |
| Put | 85700 | 980 | 980 | 2098.6 | 84213 | 1622.5 | 83601 | +877 | +476.1 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 14 | 100% | +0.52% | +0.52 to +0.52% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 6 | 40% | +0.17% | -0.64 to +0.97% | 100% of 1 | too few (5/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 5 | 100% | +0.63% | +0.11 to +0.97% | 0% of 1 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 4 | 25% | -0.04% | -0.44 to +0.97% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.56% | -0.94 to +0.01% |  | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 67% | -0.15% | -1.15 to +0.66% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · put writing · walls same · near put wall | 3 | 100% | +0.24% | +0.03 to +0.47% | 0% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 3 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls same · mid walls | 3 | 33% | -0.26% | -0.70 to +0.08% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · mid walls | 2 | 0% | -0.59% | -0.95 to -0.22% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls up · near put wall | 1 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · near call wall | 1 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.23% | +0.23 to +0.23% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 100% | +0.23% | +0.23 to +0.23% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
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
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 76 | 62% | +0.09% | up |
| intraday | weekly | writers even · few weak writers | 65 | 66% | +0.17% | up |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers | 16 | 20% | -0.31% | down |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 6 | 17% | +0.06% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · weak puts | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | writers even · weak puts | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 7 | 50% | -0.00% | too few (6/10) |
| day | weekly | writers even · few weak writers | 5 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.64% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 58 | 65% | +0.06% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 43 | 62% | +0.10% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 22 | 86% | +0.62% | too few (7/10) |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 18 | 53% | +0.20% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 10 | 22% | -0.11% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 4 | 0% | -0.21% | too few (4/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 6 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.64% | too few (1/10) |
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
