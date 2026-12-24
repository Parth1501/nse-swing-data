# Sensex option chain pattern log
Updated 2026-12-24 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 323 snapshots over 25 trading days
- 639 patterns logged; 188 different patterns so far

## Latest read (2026-12-24 09:46:00)

Sensex trend: weekly **bullish**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 (weekly) | 0.2 | 82603 | 0.757 | 82800 | 82000 | 83000 | ±0.44% (82241-82966) | 21.44 |
| 2026-12-31 (monthly) | 7.2 | 82603 | 0.925 | 83000 | 80000 | 84000 | ±1.33% (81504-83702) | 11.65 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls down · mid walls`. Seen 3 times before; Sensex was up after it 67% of the time, average +0.13%. Too few outcomes (3/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 54 times before; Sensex was up after it 52% of the time, average -0.05%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · mid walls`. Seen 2 times before; Sensex was up after it 50% of the time, average -0.13%. Too few outcomes (2/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 2 times before; Sensex was up after it 100% of the time, average +1.04%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR down · put and call writing · walls same · mid walls`. Seen 6 times before; Sensex was up after it 100% of the time, average +0.37%. Too few outcomes (5/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 64 times before; Sensex was up after it 85% of the time, average +0.24%. History points to a bull call debit spread, ATM to about the call wall 84000.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 5 times before; Sensex was up after it 40% of the time, average +0.04%. Too few outcomes (5/20) to trade on.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 5 times before; Sensex was up after it 80% of the time, average +0.22%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-24

Strongest call writers at 83000, strongest put writers at 82000; weakest call writers at 82400, weakest put writers at 82700. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81400 | 3840 | 3840 | 1302.5 | 82607 | 1204.5 | 82702 | +99 | +97.9 | weak |
| Call | 81500 | 13780 | 13506 | 1069.9 | 82473 | 1105.1 | 82570 | -33 | -35.2 | weak |
| Call | 81600 | 3040 | 3040 | 1021.5 | 82466 | 996.9 | 82622 | +18 | +24.6 | weak |
| Call | 81700 | 7660 | 7660 | 963.3 | 82486 | 903.2 | 82663 | +60 | +60.1 | weak |
| Call | 81800 | 10120 | 10120 | 866.7 | 82521 | 818.6 | 82667 | +64 | +48.1 | weak |
| Call | 81900 | 14120 | 14120 | 740.3 | 82522 | 718.8 | 82640 | +37 | +21.5 | weak |
| Call | 82000 | 136800 | 136323 | 661.7 | 82582 | 630.0 | 82662 | +59 | +31.7 | weak |
| Call | 82100 | 46720 | 46720 | 548.7 | 82511 | 538.6 | 82649 | +46 | +10.1 | weak |
| Call | 82200 | 86880 | 86868 | 478.6 | 82512 | 455.9 | 82679 | +76 | +22.8 | weak |
| Call | 82300 | 163060 | 163043 | 420.3 | 82515 | 376.9 | 82720 | +117 | +43.4 | weak |
| Call | 82400 | 283620 | 283599 | 350.1 | 82539 | 304.5 | 82750 | +147 | +45.6 | weak |
| Call | 82500 | 1094420 | 1094154 | 296.8 | 82571 | 239.8 | 82797 | +194 | +57.0 | medium |
| Call | 82600 | 1458120 | 1458082 | 210.2 | 82602 | 183.9 | 82810 | +207 | +26.3 | medium |
| Call | 82700 | 2791440 | 2791375 | 161.1 | 82616 | 138.0 | 82861 | +258 | +23.1 | medium |
| Call | 82800 | 5017940 | 5017824 | 129.3 | 82621 | 103.0 | 82929 | +326 | +26.2 | medium |
| Call | 82900 | 4336820 | 4336563 | 104.7 | 82624 | 76.3 | 83005 | +402 | +28.4 | strong |
| Call | 83000 | 8404280 | 8402375 | 86.4 | 82619 | 56.5 | 83086 | +483 | +29.9 | strong |
| Call | 83100 | 3088660 | 3088268 | 74.9 | 82629 | 40.5 | 83175 | +572 | +34.4 | strong |
| Call | 83200 | 3783480 | 3783011 | 66.3 | 82646 | 29.0 | 83266 | +663 | +37.3 | strong |
| Call | 83300 | 3202540 | 3201493 | 73.7 | 82668 | 20.9 | 83374 | +771 | +52.8 | strong |
| Call | 83400 | 2418600 | 2416474 | 83.0 | 82717 | 15.3 | 83483 | +880 | +67.7 | strong |
| Call | 83500 | 6286720 | 6230598 | 61.8 | 82691 | 11.4 | 83562 | +959 | +50.4 | strong |
| Call | 83600 | 2431220 | 2424882 | 44.4 | 82664 | 8.5 | 83644 | +1041 | +35.9 | strong |
| Call | 83700 | 2566560 | 2559325 | 35.1 | 82675 | 6.5 | 83735 | +1132 | +28.6 | strong |
| Call | 83800 | 1805740 | 1796913 | 45.5 | 82699 | 5.3 | 83846 | +1242 | +40.1 | strong |
| Put | 81400 | 870580 | 864064 | 19.5 | 82779 | 3.1 | 81380 | +1223 | +16.4 | strong |
| Put | 81500 | 2528600 | 2436115 | 23.0 | 82712 | 4.0 | 81477 | +1126 | +19.0 | strong |
| Put | 81600 | 1319660 | 1311428 | 21.1 | 82693 | 5.2 | 81579 | +1024 | +16.0 | strong |
| Put | 81700 | 1351880 | 1347624 | 28.8 | 82664 | 7.3 | 81671 | +932 | +21.5 | strong |
| Put | 81800 | 2082600 | 2080255 | 29.8 | 82669 | 10.4 | 81770 | +833 | +19.4 | strong |
| Put | 81900 | 1821700 | 1818530 | 39.2 | 82640 | 15.3 | 81861 | +742 | +23.8 | strong |
| Put | 82000 | 4955060 | 4887048 | 52.3 | 82656 | 22.6 | 81948 | +655 | +29.7 | strong |
| Put | 82100 | 2097540 | 2092743 | 61.6 | 82649 | 33.4 | 82038 | +565 | +28.2 | strong |
| Put | 82200 | 2170260 | 2166878 | 92.4 | 82641 | 48.4 | 82108 | +496 | +44.0 | strong |
| Put | 82300 | 2574440 | 2570128 | 107.5 | 82655 | 70.8 | 82193 | +411 | +36.7 | strong |
| Put | 82400 | 3028820 | 3022943 | 127.2 | 82668 | 98.8 | 82273 | +330 | +28.4 | medium |
| Put | 82500 | 4783740 | 4771743 | 154.5 | 82671 | 134.8 | 82345 | +258 | +19.7 | medium |
| Put | 82600 | 2641720 | 2640708 | 192.5 | 82666 | 178.5 | 82407 | +196 | +14.0 | medium |
| Put | 82700 | 2952420 | 2951826 | 223.9 | 82681 | 232.3 | 82476 | +127 | -8.5 | weak |
| Put | 82800 | 2274700 | 2273798 | 258.3 | 82723 | 298.3 | 82542 | +61 | -40.0 | weak |
| Put | 82900 | 1462860 | 1462417 | 301.6 | 82740 | 371.1 | 82598 | +5 | -69.5 | weak |
| Put | 83000 | 1372000 | 1364916 | 326.1 | 82820 | 452.4 | 82674 | -71 | -126.3 | weak |
| Put | 83100 | 298660 | 296816 | 363.9 | 82853 | 533.6 | 82736 | -133 | -169.8 | weak |
| Put | 83200 | 234640 | 231413 | 396.9 | 82994 | 623.5 | 82803 | -200 | -226.6 | weak |
| Put | 83300 | 143360 | 141425 | 468.0 | 83026 | 714.0 | 82832 | -229 | -246.0 | weak |
| Put | 83400 | 138940 | 132866 | 523.5 | 83173 | 808.5 | 82876 | -273 | -285.1 | weak |
| Put | 83500 | 322320 | 290447 | 681.3 | 82957 | 906.2 | 82819 | -216 | -224.9 | weak |
| Put | 83600 | 70460 | 66560 | 638.3 | 83128 | 1010.0 | 82962 | -359 | -371.7 | weak |
| Put | 83700 | 30200 | 28428 | 611.1 | 83413 | 1105.5 | 83089 | -486 | -494.5 | weak |
| Put | 83800 | 35440 | 33404 | 618.8 | 83541 | 1206.2 | 83181 | -578 | -587.4 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 81500; weakest call writers at -, weakest put writers at 84000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81500 | 3400 | 2909 | 1567.7 | 82604 | 1440.0 | 83068 | +465 | +127.7 | strong |
| Call | 81700 | 260 | 260 | 1209.2 | 82455 | 1200.0 | 82909 | +306 | +9.2 | medium |
| Call | 81800 | 640 | 640 | 1184.6 | 82456 | 1157.8 | 82985 | +381 | +26.8 | strong |
| Call | 81900 | 600 | 600 | 1117.7 | 82406 | 1090.0 | 83018 | +415 | +27.7 | strong |
| Call | 82000 | 17740 | 17674 | 1189.0 | 82607 | 998.8 | 83189 | +586 | +190.2 | strong |
| Call | 82100 | 1360 | 1275 | 1099.5 | 82631 | 965.3 | 83199 | +596 | +134.2 | strong |
| Call | 82200 | 2800 | 2786 | 926.4 | 82503 | 862.8 | 83126 | +523 | +63.6 | strong |
| Call | 82300 | 4220 | 4220 | 901.0 | 82538 | 797.4 | 83201 | +598 | +103.6 | strong |
| Call | 82400 | 6660 | 6660 | 801.3 | 82550 | 748.6 | 83201 | +598 | +52.7 | strong |
| Call | 82500 | 44840 | 44834 | 801.5 | 82609 | 678.3 | 83302 | +698 | +123.2 | strong |
| Call | 82600 | 12580 | 12580 | 700.0 | 82596 | 622.3 | 83300 | +697 | +77.7 | strong |
| Call | 82700 | 36820 | 36785 | 623.0 | 82625 | 568.1 | 83323 | +720 | +54.9 | strong |
| Call | 82800 | 63020 | 62992 | 656.4 | 82693 | 515.8 | 83456 | +853 | +140.7 | strong |
| Call | 82900 | 45020 | 45015 | 554.8 | 82675 | 467.9 | 83455 | +852 | +86.9 | strong |
| Call | 83000 | 203760 | 203750 | 596.2 | 82723 | 426.9 | 83596 | +993 | +169.2 | strong |
| Call | 83100 | 40240 | 40237 | 525.1 | 82743 | 383.3 | 83625 | +1022 | +141.8 | strong |
| Call | 83200 | 22620 | 22617 | 508.9 | 82819 | 346.3 | 83709 | +1106 | +162.7 | strong |
| Call | 83300 | 25060 | 25060 | 491.9 | 82754 | 309.1 | 83792 | +1189 | +182.8 | strong |
| Call | 83400 | 30840 | 30839 | 462.1 | 82753 | 276.1 | 83862 | +1259 | +185.9 | strong |
| Call | 83500 | 129640 | 129628 | 515.4 | 82892 | 246.8 | 84015 | +1412 | +268.6 | strong |
| Call | 83600 | 32220 | 32220 | 408.0 | 82866 | 219.3 | 84008 | +1405 | +188.7 | strong |
| Call | 83700 | 16140 | 16140 | 458.5 | 82960 | 193.8 | 84158 | +1555 | +264.7 | strong |
| Call | 83800 | 30680 | 30680 | 340.1 | 82822 | 171.0 | 84140 | +1537 | +169.1 | strong |
| Put | 81400 | 21160 | 21160 | 157.3 | 82652 | 124.0 | 81243 | +1360 | +33.2 | strong |
| Put | 81500 | 112840 | 112750 | 180.0 | 82745 | 138.3 | 81320 | +1283 | +41.7 | strong |
| Put | 81600 | 8080 | 8080 | 172.4 | 82824 | 159.2 | 81428 | +1175 | +13.2 | strong |
| Put | 81700 | 13580 | 13580 | 194.5 | 82766 | 179.4 | 81506 | +1098 | +15.1 | strong |
| Put | 81800 | 18680 | 18680 | 218.0 | 82690 | 202.0 | 81582 | +1021 | +16.0 | strong |
| Put | 81900 | 13900 | 13900 | 223.0 | 82766 | 229.8 | 81677 | +926 | -6.8 | strong |
| Put | 82000 | 100980 | 100898 | 269.0 | 82994 | 252.8 | 81731 | +872 | +16.3 | strong |
| Put | 82100 | 11000 | 11000 | 251.6 | 82814 | 284.0 | 81848 | +755 | -32.4 | strong |
| Put | 82200 | 18760 | 18760 | 322.7 | 82743 | 312.1 | 81877 | +726 | +10.6 | strong |
| Put | 82300 | 15920 | 15920 | 362.0 | 82718 | 350.1 | 81938 | +665 | +12.0 | strong |
| Put | 82400 | 16440 | 16440 | 419.8 | 82698 | 390.0 | 81980 | +623 | +29.8 | strong |
| Put | 82500 | 91100 | 91093 | 422.1 | 82890 | 430.1 | 82078 | +525 | -8.0 | strong |
| Put | 82600 | 22340 | 22340 | 456.6 | 82747 | 477.1 | 82143 | +460 | -20.5 | strong |
| Put | 82700 | 37460 | 37460 | 491.3 | 82708 | 523.3 | 82209 | +394 | -32.0 | strong |
| Put | 82800 | 51120 | 51120 | 538.8 | 82715 | 572.4 | 82261 | +342 | -33.6 | medium |
| Put | 82900 | 45740 | 45740 | 596.0 | 82688 | 622.0 | 82304 | +299 | -26.1 | medium |
| Put | 83000 | 186860 | 186806 | 602.6 | 82874 | 677.0 | 82397 | +206 | -74.4 | medium |
| Put | 83100 | 30760 | 30760 | 687.8 | 82743 | 740.0 | 82412 | +191 | -52.2 | medium |
| Put | 83200 | 13040 | 13040 | 682.6 | 82859 | 796.5 | 82517 | +86 | -113.9 | weak |
| Put | 83300 | 6100 | 6100 | 671.9 | 83062 | 825.0 | 82628 | -25 | -153.1 | weak |
| Put | 83400 | 5440 | 5440 | 724.9 | 83089 | 890.1 | 82675 | -72 | -165.2 | weak |
| Put | 83500 | 62540 | 62511 | 802.3 | 83160 | 1000.7 | 82698 | -95 | -198.4 | weak |
| Put | 83600 | 3700 | 3700 | 821.1 | 83236 | 1060.0 | 82779 | -176 | -238.9 | weak |
| Put | 83700 | 3480 | 3480 | 863.1 | 83216 | 1090.0 | 82837 | -234 | -226.9 | weak |
| Put | 83800 | 3560 | 3560 | 946.6 | 83060 | 1210.0 | 82853 | -250 | -263.4 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 30 | 68% | +0.17% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 20 | 47% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 18 | 62% | -0.12% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 18 | 44% | -0.07% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 17 | 41% | -0.12% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 14 | 0% | -0.10% | -0.10 to -0.10% | 50% of 2 | too few (1/10) |
| weekly | PCR up · put writing · walls same · mid walls | 13 | 54% | +0.06% | -0.64 to +0.97% | 60% of 5 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · put and call writing · walls same · mid walls | 10 | 50% | -0.09% | -0.63 to +0.24% | 50% of 4 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near call wall | 10 | 80% | +0.07% | -0.40 to +0.65% | 60% of 5 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 9 | 50% | -0.15% | -1.15 to +0.66% | 67% of 3 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near call wall | 8 | 50% | -0.03% | -0.52 to +1.23% | 33% of 3 | too few (8/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 8 | 43% | -0.16% | -0.53 to +0.26% |  | too few (7/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 8 | 100% | +0.37% | +0.02 to +0.63% | 50% of 4 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.35% | -0.94 to +0.61% | 0% of 2 | too few (8/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 8 | 88% | +0.44% | -0.05 to +1.05% | 40% of 5 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 7 | 100% | +0.37% | +0.13 to +0.56% | 100% of 1 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near call wall | 7 | 60% | +0.04% | -0.52 to +0.72% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 7 | 25% | -0.04% | -0.11 to +0.06% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 7 | 57% | +0.13% | -0.33 to +0.80% | 25% of 4 | too few (7/10) |
| weekly | PCR up · put writing · walls same · near call wall | 7 | 86% | +0.37% | -0.10 to +1.01% | 25% of 4 | too few (7/10) |
| weekly | PCR up · put writing · walls up · mid walls | 7 | 43% | +0.04% | -0.80 to +1.05% | 100% of 3 | too few (7/10) |
| weekly | PCR down · call writing · walls down · near call wall | 7 | 57% | +0.14% | -1.14 to +1.17% | 67% of 3 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 7 | 86% | +0.51% | -0.15 to +1.20% | 33% of 3 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.27% | -0.28 to +1.00% | 0% of 3 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 5 | 100% | +0.32% | +0.05 to +0.69% |  | too few (4/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 5 | 60% | +0.13% | -0.12 to +0.54% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 4 | 67% | +0.08% | -0.25 to +0.32% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 4 | 67% | +0.13% | -0.21 to +0.54% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| monthly | PCR up · put writing · walls same · mid walls | 4 | 75% | +0.15% | -0.22 to +0.54% |  | too few (4/10) |
| monthly | PCR up · put writing · walls same · near call wall | 4 | 100% | +0.09% | +0.05 to +0.14% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 3 | 100% | +0.59% | +0.10 to +0.89% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 3 | 33% | -0.03% | -0.21 to +0.26% |  | too few (3/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 3 | 67% | -0.01% | -0.32 to +0.24% | 67% of 3 | too few (3/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 3 | 50% | -0.05% | -0.37 to +0.27% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 3 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 3 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 2 | 100% | +0.39% | +0.24 to +0.53% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 2 | 50% | -0.06% | -0.21 to +0.08% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 2 | 50% | +0.00% | -0.17 to +0.17% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 2 | 0% | -0.15% | -0.15 to -0.15% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 2 | 50% | -0.02% | -0.20 to +0.15% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.57% | +0.54 to +0.61% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 0% | -0.35% | -0.35 to -0.35% | 100% of 2 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.15% | -0.11 to +0.42% | 50% of 2 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · near call wall | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls up · near put wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 1 | 100% | +0.44% | +0.44 to +0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.11% | +0.11 to +0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · near put wall | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put writing · walls down · near call wall | 1 | 0% | -0.06% | -0.06 to -0.06% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 33% | -0.09% | -1.17 to +1.33% | 100% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 3 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 0% | -0.35% | -0.54 to -0.17% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 0% | -0.72% | -1.01 to -0.44% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.45% | -0.45 to -0.45% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 200 | 53% | +0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 169 | 59% | +0.11% | up |
| intraday | monthly | call writers stronger · weak puts | 65 | 85% | +0.24% | up |
| intraday | weekly | call writers stronger · few weak writers | 55 | 52% | -0.05% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 28 | 67% | +0.21% | no clear direction |
| intraday | monthly | writers even · weak puts | 26 | 52% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 17 | 50% | -0.02% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | weekly | writers even · weak puts | 12 | 80% | +0.13% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | monthly | call writers stronger · few weak writers | 2 | 50% | -0.03% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 16 | 31% | -0.18% | no clear direction |
| day | weekly | writers even · few weak writers | 13 | 33% | -0.30% | no clear direction |
| day | monthly | call writers stronger · weak puts | 6 | 80% | +0.22% | too few (5/10) |
| day | weekly | call writers stronger · few weak writers | 3 | 100% | +1.04% | too few (2/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.18% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | writers even · weak puts | 1 | 0% | -0.44% | too few (1/10) |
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
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 30 | 93% | +0.25% | up |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.24% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 11 | 100% | +0.38% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 10 | 75% | +0.11% | too few (8/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 10 | 44% | -0.02% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 9 | 38% | -0.12% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 7 | 100% | +0.16% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 6 | 40% | +0.04% | too few (5/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 80% | +0.54% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly bullish · 125m sideways | 5 | 75% | +0.02% | too few (4/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m down | 4 | 100% | +0.25% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 3 | 67% | +0.14% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.18% | too few (2/10) |
| intraday | monthly | writers even · weak puts · weekly bullish · 125m down | 2 | 100% | +0.12% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.32% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.26% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 100% | +0.16% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.49% | too few (3/10) |
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 2 | 50% | -0.19% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m down | 2 | 50% | -0.19% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 0% | -0.44% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.44% | too few (1/10) |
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
