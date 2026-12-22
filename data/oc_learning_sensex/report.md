# Sensex option chain pattern log
Updated 2026-12-22 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 301 snapshots over 23 trading days
- 595 patterns logged; 179 different patterns so far

## Latest read (2026-12-22 12:46:00)

Sensex trend: weekly **bullish**, 125-min **down**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 (weekly) | 2.1 | 82175 | 0.958 | 82800 | 80000 | 83000 | ±0.96% (81386-82963) | 15.78 |
| 2026-12-31 (monthly) | 9.1 | 82175 | 1.024 | 83500 | 78000 | 84000 | ±1.68% (80796-83555) | 13.11 |

- **Weekly, last 30 min**: `PCR up · put writing · walls same · near call wall`. Seen 5 times before; Sensex was up after it 80% of the time, average +0.35%. Too few outcomes (5/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 23 times before; Sensex was up after it 32% of the time, average -0.10%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 6 times before; Sensex was up after it 0% of the time, average -0.60%. Too few outcomes (6/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.91%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR down · put and call writing · walls same · near call wall`. Seen 2 times before; Sensex was up after it 50% of the time, average +0.10%. Too few outcomes (2/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 49 times before; Sensex was up after it 67% of the time, average +0.06%. History points to a bull call debit spread, ATM to about the call wall 84000.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 16 times before; Sensex was up after it 47% of the time, average -0.29%. Too few outcomes (15/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls down · near call wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.91%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 4 times before; Sensex was up after it 75% of the time, average +0.04%. Too few outcomes (4/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 1 times before; Sensex was up after it 0% of the time, average -1.32%. Too few outcomes (1/20) to trade on.

## Strong vs weak writers, weekly 2026-12-24

Strongest call writers at 83000, strongest put writers at 80000; weakest call writers at -, weakest put writers at 82500. Covers 97% of near-money call OI and 91% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81000 | 10000 | 7421 | 1540.2 | 82389 | 1317.5 | 82540 | +366 | +222.8 | medium |
| Call | 81300 | 20 | 20 | 2495.3 | 83319 | 2495.3 | 83795 | +1621 | +0.0 | strong |
| Call | 81400 | 360 | 360 | 1027.3 | 82201 | 989.4 | 82427 | +253 | +37.9 | medium |
| Call | 81500 | 38900 | 36597 | 982.3 | 82283 | 886.5 | 82482 | +308 | +95.8 | medium |
| Call | 81600 | 4660 | 4660 | 954.2 | 82332 | 804.5 | 82554 | +380 | +149.7 | strong |
| Call | 81700 | 6480 | 6480 | 875.9 | 82332 | 734.0 | 82576 | +401 | +141.9 | strong |
| Call | 81800 | 16100 | 16100 | 774.6 | 82308 | 667.6 | 82575 | +400 | +106.9 | strong |
| Call | 81900 | 18020 | 18020 | 743.3 | 82353 | 599.3 | 82643 | +469 | +144.0 | strong |
| Call | 82000 | 204400 | 194263 | 655.9 | 82328 | 537.1 | 82656 | +481 | +118.8 | strong |
| Call | 82100 | 61480 | 61480 | 575.9 | 82313 | 477.5 | 82676 | +501 | +98.4 | strong |
| Call | 82200 | 173020 | 172810 | 488.5 | 82273 | 423.1 | 82688 | +514 | +65.4 | strong |
| Call | 82300 | 303120 | 302828 | 458.5 | 82306 | 374.1 | 82758 | +584 | +84.4 | strong |
| Call | 82400 | 345220 | 344867 | 432.0 | 82353 | 328.9 | 82832 | +658 | +103.1 | strong |
| Call | 82500 | 678220 | 675944 | 436.0 | 82446 | 288.9 | 82936 | +761 | +147.1 | strong |
| Call | 82600 | 472140 | 471217 | 419.1 | 82515 | 252.6 | 83019 | +845 | +166.6 | strong |
| Call | 82700 | 536980 | 535421 | 450.1 | 82665 | 220.0 | 83150 | +976 | +230.1 | strong |
| Call | 82800 | 722620 | 721748 | 431.1 | 82710 | 191.3 | 83231 | +1057 | +239.8 | strong |
| Call | 82900 | 668840 | 666496 | 373.8 | 82668 | 165.4 | 83274 | +1099 | +208.3 | strong |
| Call | 83000 | 1402120 | 1394309 | 377.9 | 82783 | 143.8 | 83378 | +1203 | +234.1 | strong |
| Call | 83100 | 483440 | 482161 | 343.8 | 82796 | 124.6 | 83444 | +1269 | +219.2 | strong |
| Call | 83200 | 675640 | 673915 | 416.9 | 83027 | 108.0 | 83617 | +1442 | +308.9 | strong |
| Call | 83300 | 693700 | 691328 | 376.2 | 83018 | 93.4 | 83676 | +1502 | +282.8 | strong |
| Call | 83400 | 749840 | 744673 | 358.7 | 83057 | 81.3 | 83759 | +1584 | +277.3 | strong |
| Put | 81000 | 859880 | 726163 | 28.2 | 83223 | 54.9 | 80972 | +1203 | -26.6 | strong |
| Put | 81100 | 394120 | 387301 | 32.0 | 83002 | 64.0 | 81068 | +1107 | -32.0 | strong |
| Put | 81200 | 627280 | 614285 | 27.1 | 82983 | 75.0 | 81173 | +1002 | -48.0 | strong |
| Put | 81300 | 237640 | 217906 | 31.6 | 83117 | 89.2 | 81268 | +906 | -57.6 | strong |
| Put | 81400 | 239420 | 227815 | 42.9 | 83121 | 106.0 | 81357 | +817 | -63.1 | strong |
| Put | 81500 | 591960 | 429250 | 51.2 | 83300 | 125.5 | 81449 | +726 | -74.2 | strong |
| Put | 81600 | 239440 | 226897 | 62.8 | 83054 | 148.2 | 81537 | +637 | -85.4 | strong |
| Put | 81700 | 196260 | 187429 | 79.8 | 83202 | 174.7 | 81620 | +554 | -94.9 | strong |
| Put | 81800 | 260220 | 254488 | 75.9 | 83218 | 203.5 | 81724 | +450 | -127.6 | strong |
| Put | 81900 | 326880 | 318774 | 137.3 | 82769 | 237.9 | 81763 | +412 | -100.6 | strong |
| Put | 82000 | 784700 | 633675 | 161.8 | 82830 | 276.4 | 81838 | +336 | -114.6 | medium |
| Put | 82100 | 281640 | 271812 | 197.3 | 82762 | 319.4 | 81903 | +272 | -122.1 | medium |
| Put | 82200 | 346560 | 340135 | 209.9 | 82776 | 365.4 | 81990 | +184 | -155.4 | medium |
| Put | 82300 | 276380 | 266180 | 226.6 | 82832 | 415.7 | 82073 | +101 | -189.1 | weak |
| Put | 82400 | 288120 | 276008 | 237.4 | 82838 | 471.5 | 82163 | +12 | -234.1 | weak |
| Put | 82500 | 533740 | 485627 | 210.8 | 83011 | 530.1 | 82289 | -115 | -319.2 | weak |
| Put | 82600 | 224840 | 219170 | 263.4 | 82897 | 593.0 | 82337 | -162 | -329.6 | weak |
| Put | 82700 | 272540 | 268453 | 285.9 | 82896 | 660.1 | 82414 | -240 | -374.2 | weak |
| Put | 82800 | 281020 | 274695 | 326.6 | 82880 | 733.4 | 82473 | -299 | -406.8 | weak |
| Put | 82900 | 280300 | 276806 | 362.1 | 82920 | 804.3 | 82538 | -363 | -442.2 | weak |
| Put | 83000 | 473840 | 430788 | 349.4 | 83254 | 882.3 | 82651 | -476 | -532.9 | weak |
| Put | 83100 | 138360 | 127473 | 393.9 | 83219 | 964.6 | 82706 | -532 | -570.6 | weak |
| Put | 83200 | 248420 | 234901 | 418.9 | 83394 | 1044.8 | 82781 | -607 | -625.9 | weak |
| Put | 83300 | 168340 | 161502 | 496.8 | 83342 | 1130.5 | 82803 | -629 | -633.7 | weak |
| Put | 83400 | 258280 | 238482 | 528.1 | 83405 | 1215.0 | 82872 | -697 | -686.9 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 82000; weakest call writers at -, weakest put writers at 84000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81000 | 760 | 760 | 2301.0 | 82751 | 1650.0 | 83301 | +1126 | +651.0 | strong |
| Call | 81500 | 1900 | 1282 | 1761.0 | 82663 | 1279.2 | 83261 | +1086 | +481.8 | strong |
| Call | 81800 | 320 | 320 | 1147.3 | 82309 | 1066.7 | 82947 | +772 | +80.6 | strong |
| Call | 81900 | 640 | 640 | 1118.1 | 82331 | 1000.0 | 83018 | +843 | +118.1 | strong |
| Call | 82000 | 17860 | 17709 | 1396.5 | 82755 | 934.4 | 83397 | +1221 | +462.2 | strong |
| Call | 82100 | 420 | 283 | 1124.5 | 82545 | 870.0 | 83225 | +1049 | +254.5 | strong |
| Call | 82200 | 1260 | 1223 | 1010.9 | 82335 | 825.5 | 83211 | +1036 | +185.3 | strong |
| Call | 82300 | 2900 | 2900 | 873.4 | 82304 | 768.6 | 83173 | +998 | +104.7 | strong |
| Call | 82400 | 3000 | 3000 | 839.4 | 82328 | 713.9 | 83239 | +1064 | +125.6 | strong |
| Call | 82500 | 22140 | 22128 | 882.0 | 82540 | 655.0 | 83382 | +1207 | +227.1 | strong |
| Call | 82600 | 5060 | 5060 | 796.9 | 82505 | 602.8 | 83397 | +1222 | +194.1 | strong |
| Call | 82700 | 12200 | 12079 | 734.9 | 82524 | 576.9 | 83435 | +1260 | +158.0 | strong |
| Call | 82800 | 28680 | 28636 | 864.9 | 82800 | 520.1 | 83665 | +1490 | +344.8 | strong |
| Call | 82900 | 9340 | 9328 | 772.8 | 82764 | 492.4 | 83673 | +1498 | +280.4 | strong |
| Call | 83000 | 65580 | 65567 | 821.0 | 82900 | 445.8 | 83821 | +1646 | +375.2 | strong |
| Call | 83100 | 12600 | 12596 | 734.3 | 82907 | 411.2 | 83834 | +1659 | +323.1 | strong |
| Call | 83200 | 7040 | 7032 | 823.1 | 83142 | 375.4 | 84023 | +1848 | +447.7 | strong |
| Call | 83300 | 11720 | 11720 | 749.2 | 83088 | 344.1 | 84049 | +1874 | +405.1 | strong |
| Call | 83400 | 18600 | 18599 | 691.9 | 83079 | 316.8 | 84092 | +1917 | +375.1 | strong |
| Put | 81000 | 35620 | 35618 | 133.5 | 83450 | 190.9 | 80866 | +1309 | -57.4 | strong |
| Put | 81100 | 980 | 980 | 159.3 | 82572 | 208.0 | 80941 | +1234 | -48.7 | strong |
| Put | 81200 | 13360 | 13360 | 127.3 | 82893 | 231.8 | 81073 | +1102 | -104.5 | strong |
| Put | 81300 | 3700 | 3700 | 129.9 | 83162 | 259.4 | 81170 | +1005 | -129.5 | strong |
| Put | 81400 | 4540 | 4540 | 288.8 | 82299 | 278.6 | 81111 | +1064 | +10.2 | strong |
| Put | 81500 | 48000 | 47893 | 211.8 | 82927 | 304.8 | 81288 | +887 | -93.0 | strong |
| Put | 81600 | 2840 | 2840 | 218.5 | 82988 | 333.8 | 81382 | +794 | -115.2 | strong |
| Put | 81700 | 3280 | 3280 | 223.7 | 83155 | 360.1 | 81476 | +699 | -136.4 | strong |
| Put | 81800 | 6680 | 6680 | 254.2 | 83074 | 404.8 | 81546 | +629 | -150.6 | strong |
| Put | 81900 | 10560 | 10560 | 258.0 | 82984 | 434.4 | 81642 | +533 | -176.3 | strong |
| Put | 82000 | 52860 | 52764 | 283.6 | 83382 | 474.2 | 81716 | +459 | -190.6 | strong |
| Put | 82100 | 3880 | 3880 | 335.3 | 82921 | 511.1 | 81765 | +410 | -175.9 | strong |
| Put | 82200 | 4520 | 4520 | 382.6 | 83055 | 554.0 | 81817 | +358 | -171.4 | medium |
| Put | 82300 | 5660 | 5660 | 503.6 | 82737 | 600.0 | 81796 | +379 | -96.3 | strong |
| Put | 82400 | 3700 | 3700 | 468.0 | 83139 | 648.6 | 81932 | +243 | -180.7 | medium |
| Put | 82500 | 45220 | 45212 | 391.1 | 83242 | 693.8 | 82109 | +66 | -302.7 | weak |
| Put | 82600 | 3600 | 3600 | 466.5 | 83250 | 750.5 | 82134 | +42 | -284.0 | weak |
| Put | 82700 | 4700 | 4700 | 478.6 | 83192 | 809.9 | 82221 | -46 | -331.2 | weak |
| Put | 82800 | 6520 | 6520 | 552.8 | 82969 | 859.8 | 82247 | -72 | -307.0 | weak |
| Put | 82900 | 4200 | 4200 | 548.7 | 83143 | 920.0 | 82351 | -176 | -371.3 | weak |
| Put | 83000 | 57700 | 57637 | 589.0 | 83260 | 980.1 | 82411 | -236 | -391.1 | weak |
| Put | 83100 | 6400 | 6400 | 635.6 | 83096 | 1040.0 | 82464 | -289 | -404.4 | weak |
| Put | 83200 | 4560 | 4560 | 616.4 | 83281 | 1110.0 | 82584 | -408 | -493.6 | weak |
| Put | 83300 | 3980 | 3980 | 653.4 | 83318 | 1170.0 | 82647 | -471 | -516.6 | weak |
| Put | 83400 | 4020 | 4020 | 693.6 | 83408 | 1258.4 | 82706 | -531 | -564.8 | weak |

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
| weekly | PCR flat · put and call writing · walls same · near call wall | 9 | 56% | -0.11% | -0.71 to +0.65% | 50% of 4 | too few (9/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.35% | -0.94 to +0.61% | 0% of 2 | too few (8/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 8 | 43% | -0.16% | -0.53 to +0.26% |  | too few (7/10) |
| weekly | PCR down · call writing · walls same · near call wall | 8 | 50% | -0.03% | -0.52 to +1.23% | 0% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 7 | 86% | +0.48% | -0.05 to +1.05% | 25% of 4 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 7 | 71% | +0.40% | -0.69 to +1.20% | 0% of 2 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 7 | 100% | +0.38% | +0.02 to +0.63% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 3 | too few (6/10) |
| weekly | PCR up · put writing · walls same · near call wall | 6 | 80% | +0.35% | -0.10 to +1.01% | 0% of 3 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · near call wall | 6 | 33% | -0.07% | -1.14 to +1.17% | 100% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 5 | 40% | +0.02% | -0.74 to +1.00% | 0% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near call wall | 5 | 33% | -0.26% | -0.52 to +0.10% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 5 | 60% | +0.13% | -0.12 to +0.54% |  | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 5 | 20% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (5/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 4 | 67% | +0.08% | -0.25 to +0.32% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 3 | 67% | -0.01% | -0.32 to +0.24% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 3 | 50% | -0.05% | -0.37 to +0.27% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 3 | 0% | -0.30% | -0.53 to -0.15% |  | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 3 | 50% | +0.10% | -0.70 to +0.89% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR up · put writing · walls same · mid walls | 3 | 67% | +0.02% | -0.22 to +0.15% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 3 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 2 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.56% | +0.56 to +0.56% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 2 | 50% | -0.06% | -0.21 to +0.08% |  | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 2 | 50% | -0.02% | -0.20 to +0.15% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 2 | 0% | -0.73% | -0.73 to -0.73% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 2 | 0% | -0.39% | -0.62 to -0.17% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.08% | -0.21 to +0.06% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls up · near put wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near call wall | 1 | 0% | -0.29% | -0.29 to -0.29% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near call wall | 1 | 0% | -0.29% | -0.29 to -0.29% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put writing · walls down · near call wall | 1 | 0% | -0.06% | -0.06 to -0.06% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 0% | -0.75% | -1.32 to -0.17% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -1.32% | -1.32 to -1.32% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.45% | -0.45 to -0.45% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 200 | 53% | +0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 158 | 57% | +0.10% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers | 53 | 51% | -0.06% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 50 | 67% | +0.06% | up |
| intraday | weekly | call writers stronger · weak puts | 24 | 32% | -0.10% | no clear direction |
| intraday | monthly | writers even · weak puts | 19 | 42% | +0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 17 | 50% | -0.02% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak puts | 7 | 60% | +0.02% | too few (5/10) |
| intraday | monthly | call writers stronger · few weak writers | 2 | 50% | -0.03% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 16 | 31% | -0.18% | no clear direction |
| day | weekly | writers even · few weak writers | 11 | 30% | -0.41% | no clear direction |
| day | monthly | call writers stronger · weak puts | 5 | 75% | +0.04% | too few (4/10) |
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
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.24% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 17 | 47% | -0.29% | no clear direction |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 9 | 38% | -0.12% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 7 | 0% | -0.60% | too few (6/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 6 | 100% | +0.10% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 80% | +0.54% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 5 | 20% | -0.07% | too few (5/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 4 | 25% | -0.01% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 4 | 33% | -0.44% | too few (3/10) |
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
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.49% | too few (3/10) |
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 2 | 0% | -1.32% | too few (1/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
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
| day | weekly | writers even · few weak writers · weekly bullish · 125m down | 1 | 0% | -1.32% | too few (1/10) |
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
