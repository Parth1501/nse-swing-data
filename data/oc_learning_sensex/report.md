# Sensex option chain pattern log
Updated 2026-12-18 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 267 snapshots over 21 trading days
- 527 patterns logged; 164 different patterns so far

## Latest read (2026-12-18 09:46:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 (weekly) | 6.2 | 83266 | 0.919 | 83400 | 81500 | 83500 | ±1.49% (82022-84510) | 14.27 |
| 2026-12-31 (monthly) | 13.2 | 83266 | 1.0 | 84000 | 81000 | 85000 | ±2.06% (81549-84983) | 13.5 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls same · near call wall`. Seen 5 times before; Sensex was up after it 80% of the time, average +0.60%. Too few outcomes (5/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 143 times before; Sensex was up after it 61% of the time, average +0.12%. History points to a bull call debit spread, ATM to about the call wall 83500.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 3 times before; Sensex was up after it 100% of the time, average +1.00%. Too few outcomes (2/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 10 times before; Sensex was up after it 33% of the time, average -0.30%. Too few outcomes (9/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.31%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR down · put and call writing · walls up · mid walls`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.62%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 28 times before; Sensex was up after it 80% of the time, average +0.24%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 22 times before; Sensex was up after it 89% of the time, average +0.20%. Too few outcomes (19/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 3 times before; Sensex was up after it 67% of the time, average +0.34%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 3 times before; Sensex was up after it 67% of the time, average +0.34%. Too few outcomes (3/20) to trade on.

## Strong vs weak writers, weekly 2026-12-24

Strongest call writers at 83300, strongest put writers at 83300; weakest call writers at 81500, weakest put writers at 85500. Covers 61% of near-money call OI and 51% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82100 | 420 | 420 | 1475.9 | 83266 | 1475.9 | 83576 | +310 | +0.0 | medium |
| Call | 82300 | 820 | 180 | 1242.7 | 83266 | 1242.7 | 83543 | +277 | +0.0 | medium |
| Call | 82400 | 1040 | 420 | 1206.0 | 83266 | 1206.0 | 83606 | +340 | +0.0 | medium |
| Call | 82500 | 10780 | 4240 | 1140.6 | 83266 | 1140.6 | 83641 | +375 | +0.0 | strong |
| Call | 82600 | 2800 | 920 | 1067.8 | 83266 | 1067.8 | 83668 | +402 | +0.0 | strong |
| Call | 82700 | 6440 | 3680 | 990.5 | 83266 | 990.5 | 83690 | +425 | +0.0 | strong |
| Call | 82800 | 11720 | 7860 | 928.7 | 83266 | 928.7 | 83729 | +463 | +0.0 | strong |
| Call | 82900 | 16660 | 9680 | 870.1 | 83266 | 870.1 | 83770 | +504 | +0.0 | strong |
| Call | 83000 | 140240 | 93820 | 815.0 | 83266 | 815.0 | 83815 | +549 | +0.0 | strong |
| Call | 83100 | 64660 | 49500 | 757.0 | 83266 | 757.0 | 83857 | +591 | +0.0 | strong |
| Call | 83200 | 190180 | 169320 | 700.9 | 83266 | 700.9 | 83901 | +635 | +0.0 | strong |
| Call | 83300 | 384460 | 362220 | 648.0 | 83266 | 648.0 | 83948 | +682 | +0.0 | strong |
| Call | 83400 | 262180 | 235640 | 599.2 | 83266 | 599.2 | 83999 | +733 | +0.0 | strong |
| Call | 83500 | 574660 | 269580 | 550.9 | 83266 | 550.9 | 84051 | +785 | +0.0 | strong |
| Call | 83600 | 216580 | 153940 | 507.1 | 83266 | 507.1 | 84107 | +841 | +0.0 | strong |
| Call | 83700 | 191480 | 134200 | 461.2 | 83266 | 461.2 | 84161 | +895 | +0.0 | strong |
| Call | 83800 | 144040 | 87260 | 422.8 | 83266 | 422.8 | 84223 | +957 | +0.0 | strong |
| Call | 83900 | 101720 | 70740 | 383.7 | 83266 | 383.7 | 84284 | +1018 | +0.0 | strong |
| Call | 84000 | 511800 | 283440 | 350.9 | 83266 | 350.9 | 84351 | +1085 | +0.0 | strong |
| Call | 84100 | 111420 | 45020 | 319.1 | 83266 | 319.1 | 84419 | +1153 | +0.0 | strong |
| Call | 84200 | 113000 | 57700 | 288.6 | 83266 | 288.6 | 84489 | +1223 | +0.0 | strong |
| Call | 84300 | 87440 | 49220 | 260.2 | 83266 | 260.2 | 84560 | +1295 | +0.0 | strong |
| Call | 84400 | 78520 | 44880 | 233.0 | 83266 | 233.0 | 84633 | +1367 | +0.0 | strong |
| Call | 84500 | 318040 | 148780 | 211.3 | 83266 | 211.3 | 84711 | +1446 | +0.0 | strong |
| Put | 82100 | 71700 | 51840 | 193.0 | 83266 | 193.0 | 81907 | +1359 | +0.0 | strong |
| Put | 82200 | 66280 | 51040 | 216.4 | 83266 | 216.4 | 81984 | +1282 | +0.0 | strong |
| Put | 82300 | 71160 | 47640 | 235.2 | 83266 | 235.2 | 82065 | +1201 | +0.0 | strong |
| Put | 82400 | 107760 | 78760 | 265.0 | 83266 | 265.0 | 82135 | +1131 | +0.0 | strong |
| Put | 82500 | 259160 | 104640 | 289.4 | 83266 | 289.4 | 82211 | +1055 | +0.0 | strong |
| Put | 82600 | 71400 | 49780 | 320.0 | 83266 | 320.0 | 82280 | +986 | +0.0 | strong |
| Put | 82700 | 109700 | 87880 | 350.0 | 83266 | 350.0 | 82350 | +916 | +0.0 | strong |
| Put | 82800 | 93060 | 61400 | 385.4 | 83266 | 385.4 | 82415 | +851 | +0.0 | strong |
| Put | 82900 | 93540 | 73100 | 423.3 | 83266 | 423.3 | 82477 | +789 | +0.0 | strong |
| Put | 83000 | 354280 | 203560 | 461.9 | 83266 | 461.9 | 82538 | +728 | +0.0 | strong |
| Put | 83100 | 139040 | 81700 | 502.0 | 83266 | 502.0 | 82598 | +668 | +0.0 | strong |
| Put | 83200 | 226440 | 159380 | 547.5 | 83266 | 547.5 | 82652 | +613 | +0.0 | strong |
| Put | 83300 | 291220 | 250300 | 596.0 | 83266 | 596.0 | 82704 | +562 | +0.0 | strong |
| Put | 83400 | 182660 | 124820 | 642.9 | 83266 | 642.9 | 82757 | +509 | +0.0 | strong |
| Put | 83500 | 336340 | 8840 | 694.4 | 83266 | 694.4 | 82806 | +460 | +0.0 | strong |
| Put | 83600 | 66180 | 9760 | 751.7 | 83266 | 751.7 | 82848 | +417 | +0.0 | strong |
| Put | 83700 | 48800 | 13180 | 810.0 | 83266 | 810.0 | 82890 | +376 | +0.0 | strong |
| Put | 83800 | 34840 | 2600 | 870.0 | 83266 | 870.0 | 82930 | +336 | +0.0 | medium |
| Put | 83900 | 19920 | 5360 | 940.0 | 83266 | 940.0 | 82960 | +306 | +0.0 | medium |
| Put | 84000 | 142780 | 1500 | 1005.0 | 83266 | 1005.0 | 82995 | +271 | +0.0 | medium |
| Put | 84100 | 10540 | 2620 | 1082.1 | 83266 | 1082.1 | 83018 | +248 | +0.0 | medium |
| Put | 84300 | 10260 | 1020 | 1240.9 | 83266 | 1240.9 | 83059 | +207 | +0.0 | medium |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 83500; weakest call writers at -, weakest put writers at 84500. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82100 | 180 | 18 | 2239.0 | 83572 | 1630.0 | 84339 | +1073 | +609.0 | strong |
| Call | 82200 | 240 | 200 | 1953.1 | 83061 | 1723.3 | 84153 | +887 | +229.7 | strong |
| Call | 82300 | 120 | 120 | 2138.9 | 83193 | 1641.4 | 84439 | +1173 | +497.5 | strong |
| Call | 82400 | 180 | 180 | 1979.0 | 83081 | 1974.8 | 84379 | +1113 | +4.2 | strong |
| Call | 82500 | 1040 | 1023 | 2209.8 | 83596 | 1405.7 | 84710 | +1444 | +804.2 | strong |
| Call | 82600 | 140 | 140 | 1727.8 | 82536 | 1423.8 | 84328 | +1062 | +304.0 | strong |
| Call | 82700 | 440 | 221 | 1775.3 | 83030 | 1355.2 | 84475 | +1210 | +420.2 | strong |
| Call | 82800 | 1920 | 1864 | 2091.4 | 83592 | 1209.0 | 84891 | +1626 | +882.4 | strong |
| Call | 82900 | 1140 | 1122 | 1287.9 | 83173 | 1161.5 | 84188 | +922 | +126.4 | strong |
| Call | 83000 | 12200 | 12178 | 1574.7 | 83569 | 1109.3 | 84575 | +1309 | +465.4 | strong |
| Call | 83100 | 960 | 941 | 1347.1 | 83059 | 1040.0 | 84447 | +1181 | +307.1 | strong |
| Call | 83200 | 1380 | 1351 | 1078.0 | 83184 | 975.0 | 84278 | +1012 | +103.0 | strong |
| Call | 83300 | 2360 | 2360 | 1075.2 | 83289 | 920.0 | 84375 | +1109 | +155.2 | strong |
| Call | 83400 | 2780 | 2777 | 1146.1 | 83360 | 886.7 | 84546 | +1280 | +259.4 | strong |
| Call | 83500 | 38440 | 38407 | 1229.0 | 83484 | 845.0 | 84729 | +1463 | +384.0 | strong |
| Call | 83600 | 3060 | 3060 | 1093.7 | 83478 | 800.0 | 84694 | +1428 | +293.6 | strong |
| Call | 83700 | 4740 | 4740 | 1041.3 | 83516 | 734.8 | 84741 | +1476 | +306.6 | strong |
| Call | 83800 | 3840 | 3840 | 984.5 | 83567 | 690.0 | 84785 | +1519 | +294.5 | strong |
| Call | 83900 | 2580 | 2577 | 1128.4 | 83721 | 650.0 | 85028 | +1763 | +478.4 | strong |
| Call | 84000 | 76580 | 76580 | 1140.8 | 83658 | 617.0 | 85141 | +1875 | +523.8 | strong |
| Call | 84100 | 3360 | 3360 | 1118.3 | 83912 | 565.0 | 85218 | +1953 | +553.3 | strong |
| Call | 84200 | 3720 | 3718 | 1209.4 | 83917 | 530.0 | 85409 | +2144 | +679.4 | strong |
| Call | 84300 | 2200 | 2200 | 951.0 | 83826 | 505.0 | 85251 | +1985 | +446.0 | strong |
| Call | 84400 | 2300 | 2300 | 1042.8 | 83986 | 472.9 | 85443 | +2177 | +569.8 | strong |
| Call | 84500 | 58020 | 58020 | 1150.5 | 83915 | 429.9 | 85651 | +2385 | +720.6 | strong |
| Put | 82100 | 860 | 860 | 510.5 | 83523 | 361.1 | 81589 | +1676 | +149.4 | strong |
| Put | 82200 | 1680 | 1680 | 485.8 | 83727 | 378.9 | 81714 | +1552 | +106.9 | strong |
| Put | 82300 | 1340 | 1340 | 614.1 | 83688 | 419.5 | 81686 | +1580 | +194.6 | strong |
| Put | 82400 | 1460 | 1460 | 673.4 | 83773 | 461.1 | 81727 | +1539 | +212.4 | strong |
| Put | 82500 | 10260 | 10250 | 454.2 | 83714 | 465.9 | 82046 | +1220 | -11.6 | strong |
| Put | 82600 | 1260 | 1260 | 604.8 | 83890 | 510.0 | 81995 | +1271 | +94.8 | strong |
| Put | 82700 | 1540 | 1540 | 612.2 | 83702 | 550.0 | 82088 | +1178 | +62.2 | strong |
| Put | 82800 | 1280 | 1280 | 616.8 | 83905 | 566.2 | 82183 | +1083 | +50.5 | strong |
| Put | 82900 | 1600 | 1600 | 568.2 | 83677 | 620.0 | 82332 | +934 | -51.8 | strong |
| Put | 83000 | 24640 | 24535 | 651.5 | 83871 | 640.2 | 82348 | +917 | +11.3 | strong |
| Put | 83100 | 1940 | 1940 | 671.0 | 83673 | 679.1 | 82429 | +837 | -8.2 | strong |
| Put | 83200 | 1560 | 1560 | 644.4 | 83783 | 750.0 | 82556 | +710 | -105.6 | strong |
| Put | 83300 | 2060 | 2060 | 751.1 | 83596 | 797.1 | 82549 | +717 | -46.0 | strong |
| Put | 83400 | 2360 | 2360 | 784.8 | 83624 | 836.0 | 82615 | +651 | -51.2 | strong |
| Put | 83500 | 44080 | 43983 | 858.9 | 83610 | 863.0 | 82641 | +625 | -4.1 | strong |
| Put | 83600 | 2360 | 2360 | 795.1 | 83680 | 929.4 | 82805 | +461 | -134.3 | strong |
| Put | 83700 | 1260 | 1260 | 930.1 | 83487 | 989.9 | 82770 | +496 | -59.8 | strong |
| Put | 83800 | 940 | 940 | 967.9 | 83616 | 1002.2 | 82832 | +434 | -34.3 | strong |
| Put | 83900 | 1400 | 1399 | 928.4 | 83672 | 1085.0 | 82972 | +294 | -156.6 | medium |
| Put | 84000 | 63320 | 63320 | 1049.3 | 83905 | 1141.5 | 82951 | +315 | -92.2 | medium |
| Put | 84100 | 1540 | 1540 | 1051.3 | 83838 | 1239.0 | 83049 | +217 | -187.7 | medium |
| Put | 84200 | 840 | 840 | 975.4 | 83945 | 1270.0 | 83225 | +41 | -294.6 | weak |
| Put | 84300 | 980 | 980 | 1094.4 | 84072 | 1360.5 | 83206 | +60 | -266.1 | weak |
| Put | 84400 | 920 | 920 | 1102.5 | 84191 | 1420.0 | 83298 | -32 | -317.6 | weak |
| Put | 84500 | 60480 | 60480 | 1265.0 | 83934 | 1450.0 | 83235 | +31 | -185.0 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 29 | 75% | +0.20% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 29 | 70% | +0.18% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 17 | 47% | -0.08% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 17 | 41% | -0.12% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 16 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 12 | 58% | +0.08% | -0.64 to +0.97% | 75% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.35% | -0.94 to +0.61% | 0% of 2 | too few (8/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 50% of 4 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 7 | 57% | -0.13% | -0.63 to +0.24% | 67% of 3 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 7 | 100% | +0.38% | +0.02 to +0.63% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 7 | 86% | +0.48% | -0.05 to +1.05% | 25% of 4 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 6 | 80% | +0.60% | -0.15 to +1.20% | 0% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 3 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 2 | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 5 | 20% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 4 | 75% | +0.20% | -0.01 to +0.54% |  | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.42% | -0.10 to +1.01% | 0% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.44% | -0.52 to -0.37% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · mid walls | 3 | 67% | +0.02% | -0.22 to +0.15% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 67% | +0.38% | -0.04 to +1.00% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.56% | +0.56 to +0.56% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 0% | -0.18% | -0.21 to -0.15% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.08% | -0.21 to +0.06% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 2 | 0% | -0.37% | -0.37 to -0.37% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 50% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.21% | -0.21 to -0.21% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 1 | 100% | +0.32% | +0.32 to +0.32% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 0% | -1.08% | -1.77 to -0.38% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.38% | -0.38 to -0.38% |  | too few (1/10) |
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
| intraday | monthly | writers even · few weak writers | 189 | 56% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 144 | 61% | +0.12% | up |
| intraday | weekly | call writers stronger · few weak writers | 47 | 44% | -0.08% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 29 | 80% | +0.24% | up |
| intraday | monthly | writers even · weak puts | 19 | 42% | +0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 17 | 44% | +0.09% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak puts | 7 | 60% | +0.02% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 15 | 33% | -0.16% | no clear direction |
| day | weekly | writers even · few weak writers | 11 | 33% | -0.30% | too few (9/10) |
| day | monthly | call writers stronger · weak puts | 4 | 67% | +0.34% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak calls | 1 | 0% | -0.38% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 50% | -0.08% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 87 | 62% | +0.12% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 48% | -0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 69 | 76% | +0.30% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 89% | +0.20% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 4 | 100% | +1.00% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.18% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.33% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 4 | 67% | +0.34% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 2 | 0% | -0.31% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.38% | too few (1/10) |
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
