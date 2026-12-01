# Sensex option chain pattern log
Updated 2026-12-01 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 109 snapshots over 9 trading days
- 214 patterns logged; 97 different patterns so far

## Latest read (2026-12-01 13:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 2.1 | 84404 | 0.799 | 84400 | 84000 | 85000 | ±1.13% (83452-85357) | 18.8 |
| 2026-12-31 (monthly) | 30.1 | 84393 | 1.152 | 84500 | 84000 | 84500 | ±3.28% (81625-87162) | 14.13 |

- **Weekly, last 30 min**: `PCR flat · put and call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.20%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 66 times before; Sensex was up after it 61% of the time, average +0.15%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 44 times before; Sensex was up after it 57% of the time, average +0.08%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.17%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 77 times before; Sensex was up after it 59% of the time, average +0.08%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 59 times before; Sensex was up after it 61% of the time, average +0.04%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 50% of the time, average -0.02%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 5 times before; Sensex was up after it 40% of the time, average -0.43%. Too few outcomes (5/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 83500, weakest put writers at 85000. Covers 94% of near-money call OI and 95% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 25140 | 21070 | 898.5 | 83573 | 1327.2 | 84098 | -306 | -428.8 | weak |
| Call | 83300 | 42260 | 41080 | 806.7 | 83517 | 1250.0 | 84107 | -298 | -443.3 | weak |
| Call | 83400 | 46320 | 45277 | 794.3 | 83584 | 1166.3 | 84194 | -210 | -372.0 | weak |
| Call | 83500 | 129860 | 112715 | 815.1 | 83740 | 1097.0 | 84315 | -89 | -281.9 | weak |
| Call | 83600 | 81500 | 79370 | 747.9 | 83714 | 1003.9 | 84348 | -56 | -255.9 | weak |
| Call | 83700 | 83940 | 80079 | 740.3 | 83793 | 943.2 | 84440 | +36 | -202.9 | weak |
| Call | 83800 | 60040 | 55487 | 736.9 | 83894 | 873.1 | 84537 | +133 | -136.2 | weak |
| Call | 83900 | 83020 | 76427 | 743.4 | 84104 | 799.9 | 84643 | +239 | -56.5 | medium |
| Call | 84000 | 334020 | 263292 | 689.9 | 84012 | 735.5 | 84690 | +286 | -45.5 | medium |
| Call | 84100 | 175420 | 161460 | 683.1 | 84193 | 673.5 | 84783 | +379 | +9.7 | medium |
| Call | 84200 | 245700 | 236774 | 615.0 | 84257 | 613.1 | 84815 | +411 | +1.9 | strong |
| Call | 84300 | 331560 | 298519 | 572.1 | 84313 | 558.5 | 84872 | +468 | +13.7 | strong |
| Call | 84400 | 639940 | 622661 | 534.9 | 84400 | 504.6 | 84935 | +531 | +30.3 | strong |
| Call | 84500 | 1033700 | 974917 | 527.4 | 84453 | 455.5 | 85027 | +623 | +71.9 | strong |
| Call | 84600 | 629200 | 616892 | 527.5 | 84559 | 408.1 | 85128 | +723 | +119.4 | strong |
| Call | 84700 | 591060 | 578931 | 482.4 | 84541 | 368.0 | 85182 | +778 | +114.4 | strong |
| Call | 84800 | 546540 | 536048 | 449.0 | 84565 | 329.2 | 85249 | +845 | +119.7 | strong |
| Call | 84900 | 530680 | 522307 | 406.4 | 84594 | 294.9 | 85306 | +902 | +111.5 | strong |
| Call | 85000 | 1500820 | 1402684 | 348.4 | 84478 | 262.0 | 85348 | +944 | +86.3 | strong |
| Call | 85100 | 373740 | 365629 | 321.8 | 84514 | 230.1 | 85422 | +1017 | +91.7 | strong |
| Call | 85200 | 369020 | 362608 | 276.9 | 84505 | 204.9 | 85477 | +1073 | +72.0 | strong |
| Call | 85300 | 300660 | 288916 | 256.2 | 84519 | 179.7 | 85556 | +1152 | +76.5 | strong |
| Call | 85400 | 272720 | 263604 | 222.0 | 84472 | 158.1 | 85622 | +1218 | +63.9 | strong |
| Call | 85500 | 690160 | 646967 | 199.0 | 84437 | 139.0 | 85699 | +1295 | +60.0 | strong |
| Call | 85600 | 236060 | 221440 | 175.4 | 84377 | 121.4 | 85775 | +1371 | +54.0 | strong |
| Put | 83200 | 192080 | 180674 | 217.8 | 84296 | 90.8 | 82982 | +1422 | +127.0 | strong |
| Put | 83300 | 177460 | 172224 | 300.2 | 84159 | 107.4 | 83000 | +1405 | +192.8 | strong |
| Put | 83400 | 199980 | 191773 | 282.6 | 84251 | 123.6 | 83117 | +1287 | +159.0 | strong |
| Put | 83500 | 570480 | 524676 | 285.1 | 84288 | 142.9 | 83215 | +1189 | +142.2 | strong |
| Put | 83600 | 185360 | 178685 | 425.3 | 84100 | 165.1 | 83175 | +1230 | +260.2 | strong |
| Put | 83700 | 212060 | 203087 | 384.9 | 84197 | 190.1 | 83315 | +1089 | +194.8 | strong |
| Put | 83800 | 281320 | 271951 | 374.0 | 84259 | 219.0 | 83426 | +978 | +155.0 | strong |
| Put | 83900 | 245440 | 230946 | 437.4 | 84217 | 247.6 | 83463 | +942 | +189.8 | strong |
| Put | 84000 | 930640 | 863886 | 429.3 | 84309 | 281.6 | 83571 | +834 | +147.7 | strong |
| Put | 84100 | 361800 | 351334 | 516.4 | 84194 | 317.5 | 83584 | +821 | +198.8 | strong |
| Put | 84200 | 386100 | 379716 | 504.2 | 84313 | 356.6 | 83696 | +709 | +147.6 | strong |
| Put | 84300 | 517900 | 497769 | 482.2 | 84394 | 400.8 | 83818 | +587 | +81.5 | strong |
| Put | 84400 | 670340 | 650935 | 483.1 | 84446 | 447.9 | 83917 | +487 | +35.3 | strong |
| Put | 84500 | 704060 | 675171 | 504.5 | 84545 | 500.8 | 83996 | +409 | +3.7 | strong |
| Put | 84600 | 503020 | 500245 | 500.6 | 84656 | 556.4 | 84099 | +305 | -55.8 | medium |
| Put | 84700 | 299800 | 297640 | 577.7 | 84586 | 613.2 | 84122 | +282 | -35.5 | medium |
| Put | 84800 | 203900 | 202165 | 607.5 | 84655 | 674.0 | 84193 | +212 | -66.5 | medium |
| Put | 84900 | 127140 | 125403 | 635.7 | 84734 | 738.4 | 84264 | +140 | -102.7 | weak |
| Put | 85000 | 271440 | 261675 | 687.9 | 84818 | 805.5 | 84312 | +92 | -117.6 | weak |
| Put | 85100 | 33880 | 32103 | 755.2 | 84747 | 875.7 | 84345 | +60 | -120.5 | weak |
| Put | 85200 | 25000 | 23535 | 835.5 | 84670 | 946.8 | 84365 | +40 | -111.3 | weak |
| Put | 85300 | 26400 | 20554 | 873.2 | 84704 | 1034.0 | 84427 | -22 | -160.8 | weak |
| Put | 85400 | 20280 | 19196 | 980.7 | 84619 | 1101.9 | 84419 | -15 | -121.2 | weak |
| Put | 85500 | 37520 | 36536 | 1125.2 | 84531 | 1190.8 | 84375 | +30 | -65.6 | weak |
| Put | 85600 | 7040 | 6705 | 1105.0 | 84711 | 1246.2 | 84495 | -91 | -141.1 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 82900, weakest put writers at 86200. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 460 | 374 | 1599.7 | 82751 | 2616.2 | 84800 | +406 | -1016.5 | strong |
| Call | 83300 | 420 | 420 | 1782.3 | 83333 | 2494.2 | 85082 | +689 | -711.9 | strong |
| Call | 83400 | 780 | 772 | 1798.1 | 83583 | 2212.8 | 85198 | +805 | -414.7 | strong |
| Call | 83500 | 12340 | 12276 | 2153.5 | 84071 | 2200.1 | 85654 | +1260 | -46.5 | strong |
| Call | 83600 | 680 | 680 | 1811.8 | 83713 | 2153.2 | 85412 | +1018 | -341.4 | strong |
| Call | 83700 | 860 | 860 | 1647.0 | 83425 | 2070.5 | 85347 | +954 | -423.5 | strong |
| Call | 83800 | 440 | 440 | 1540.0 | 83472 | 2272.6 | 85340 | +947 | -732.6 | strong |
| Call | 83900 | 660 | 643 | 1490.7 | 83446 | 2111.8 | 85391 | +997 | -621.0 | strong |
| Call | 84000 | 27220 | 27220 | 1726.8 | 83993 | 1838.4 | 85727 | +1333 | -111.6 | strong |
| Call | 84100 | 560 | 560 | 1601.3 | 83856 | 1982.0 | 85701 | +1308 | -380.7 | strong |
| Call | 84200 | 520 | 516 | 1520.1 | 83724 | 2057.3 | 85720 | +1327 | -537.2 | strong |
| Call | 84300 | 460 | 460 | 1585.2 | 84007 | 1660.5 | 85885 | +1492 | -75.3 | strong |
| Call | 84400 | 780 | 780 | 1453.1 | 83822 | 1602.8 | 85853 | +1460 | -149.7 | strong |
| Call | 84500 | 38260 | 38260 | 1393.0 | 83858 | 1589.0 | 85893 | +1500 | -195.9 | strong |
| Call | 84600 | 7060 | 7060 | 1563.5 | 84467 | 1547.5 | 86164 | +1770 | +16.0 | strong |
| Call | 84700 | 600 | 600 | 1294.4 | 83783 | 1462.1 | 85994 | +1601 | -167.7 | strong |
| Call | 84800 | 680 | 680 | 1305.0 | 84010 | 1393.2 | 86105 | +1712 | -88.2 | strong |
| Call | 84900 | 840 | 840 | 1221.5 | 83835 | 1341.8 | 86122 | +1728 | -120.2 | strong |
| Call | 85000 | 21640 | 21640 | 1290.0 | 84109 | 1285.3 | 86290 | +1897 | +4.7 | strong |
| Call | 85100 | 680 | 680 | 1013.5 | 83622 | 1250.0 | 86114 | +1720 | -236.4 | strong |
| Call | 85200 | 720 | 720 | 1075.6 | 83842 | 1232.5 | 86276 | +1882 | -156.9 | strong |
| Call | 85300 | 260 | 260 | 1053.7 | 84016 | 1133.0 | 86354 | +1960 | -79.3 | strong |
| Call | 85400 | 500 | 500 | 909.3 | 83496 | 1187.4 | 86309 | +1916 | -278.1 | strong |
| Call | 85500 | 4260 | 4260 | 1069.3 | 84078 | 1102.0 | 86569 | +2176 | -32.7 | strong |
| Call | 85600 | 180 | 180 | 854.8 | 83587 | 1034.9 | 86455 | +2061 | -180.1 | strong |
| Put | 83200 | 440 | 440 | 1123.2 | 83731 | 763.8 | 82077 | +2317 | +359.4 | strong |
| Put | 83300 | 340 | 340 | 1289.3 | 83471 | 806.3 | 82011 | +2383 | +483.0 | strong |
| Put | 83400 | 660 | 660 | 1367.2 | 83446 | 846.6 | 82033 | +2361 | +520.6 | strong |
| Put | 83500 | 14640 | 14400 | 1018.8 | 84195 | 797.1 | 82481 | +1912 | +221.6 | strong |
| Put | 83600 | 920 | 920 | 1422.9 | 83493 | 908.8 | 82177 | +2216 | +514.1 | strong |
| Put | 83700 | 600 | 600 | 1471.7 | 83454 | 788.5 | 82228 | +2165 | +683.3 | strong |
| Put | 83800 | 760 | 760 | 1269.4 | 83916 | 967.9 | 82531 | +1863 | +301.5 | strong |
| Put | 83900 | 360 | 352 | 1462.9 | 83661 | 954.4 | 82437 | +1956 | +508.5 | strong |
| Put | 84000 | 30420 | 30420 | 1234.8 | 84102 | 1009.4 | 82765 | +1628 | +225.4 | strong |
| Put | 84100 | 1380 | 1380 | 1418.2 | 83950 | 1023.7 | 82682 | +1712 | +394.5 | strong |
| Put | 84200 | 960 | 960 | 1335.2 | 84046 | 1057.8 | 82865 | +1529 | +277.4 | strong |
| Put | 84300 | 1020 | 1020 | 1555.6 | 83868 | 1143.8 | 82744 | +1649 | +411.8 | strong |
| Put | 84400 | 1180 | 1180 | 1612.1 | 83821 | 1165.3 | 82788 | +1606 | +446.8 | strong |
| Put | 84500 | 38340 | 38340 | 1538.3 | 83945 | 1194.0 | 82962 | +1432 | +344.3 | strong |
| Put | 84600 | 5740 | 5740 | 1309.5 | 84367 | 1250.0 | 83290 | +1103 | +59.5 | strong |
| Put | 84700 | 840 | 840 | 1572.0 | 84148 | 1286.4 | 83128 | +1265 | +285.6 | strong |
| Put | 84800 | 1020 | 1020 | 1564.7 | 84270 | 1329.3 | 83235 | +1158 | +235.3 | strong |
| Put | 84900 | 840 | 840 | 2031.2 | 83501 | 1375.9 | 82869 | +1525 | +655.3 | strong |
| Put | 85000 | 21640 | 21640 | 1597.5 | 84258 | 1430.6 | 83403 | +991 | +166.8 | strong |
| Put | 85100 | 720 | 720 | 1750.5 | 84126 | 1433.8 | 83349 | +1044 | +316.7 | strong |
| Put | 85200 | 820 | 820 | 1951.1 | 83930 | 1490.2 | 83249 | +1144 | +460.9 | strong |
| Put | 85300 | 1080 | 1080 | 2001.9 | 83897 | 1517.7 | 83298 | +1095 | +484.2 | strong |
| Put | 85400 | 440 | 440 | 1862.7 | 84099 | 1617.3 | 83537 | +856 | +245.4 | strong |
| Put | 85500 | 1700 | 1700 | 2306.0 | 83634 | 1673.5 | 83194 | +1199 | +632.5 | strong |
| Put | 85600 | 1460 | 1460 | 2077.2 | 84179 | 1613.7 | 83523 | +871 | +463.6 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 14 | 100% | +0.52% | +0.52 to +0.52% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| weekly | PCR up · put writing · walls same · mid walls | 6 | 33% | +0.12% | -0.64 to +0.97% | 100% of 1 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 5 | 100% | +0.63% | +0.11 to +0.97% | 0% of 1 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.58% | -0.94 to +0.01% |  | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 4 | 25% | -0.04% | -0.44 to +0.97% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 4 | 33% | -0.18% | -1.15 to +0.66% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 3 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| weekly | PCR down · call writing · walls same · mid walls | 3 | 0% | -0.32% | -0.70 to -0.00% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls same · near put wall | 3 | 100% | +0.24% | +0.03 to +0.47% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.38% | -0.49 to -0.26% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.01% | -0.02 to +0.03% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · mid walls | 2 | 0% | -0.63% | -0.95 to -0.31% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · near put wall | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 100% | +0.14% | +0.14 to +0.14% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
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
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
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
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 78 | 59% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers | 67 | 61% | +0.15% | no clear direction |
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
| day | monthly | writers even · few weak writers | 7 | 50% | -0.02% | too few (6/10) |
| day | weekly | writers even · few weak writers | 5 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.74% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 60 | 61% | +0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 45 | 57% | +0.08% | no clear direction |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 6 | 40% | -0.43% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.74% | too few (1/10) |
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
