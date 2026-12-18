# Sensex option chain pattern log
Updated 2026-12-18 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 275 snapshots over 21 trading days
- 543 patterns logged; 167 different patterns so far

## Latest read (2026-12-18 13:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 (weekly) | 6.1 | 83819 | 1.16 | 83700 | 83500 | 84000 | ±1.33% (82707-84932) | 12.89 |
| 2026-12-31 (monthly) | 13.1 | 83819 | 0.896 | 84000 | 83500 | 85000 | ±1.9% (82230-85408) | 12.5 |

- **Weekly, last 30 min**: `PCR flat · put writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.17%. Too few outcomes (1/20) to trade on.
  - Writers: `put writers stronger · few weak writers`. Seen 12 times before; Sensex was up after it 70% of the time, average +0.11%. Too few outcomes (10/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 5 times before; Sensex was up after it 75% of the time, average +0.04%. Too few outcomes (4/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `put writers stronger · few weak writers`. Seen 2 times before; Sensex was up after it 0% of the time, average -0.04%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.00%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · put writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 195 times before; Sensex was up after it 56% of the time, average +0.03%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 91 times before; Sensex was up after it 62% of the time, average +0.12%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 15 times before; Sensex was up after it 33% of the time, average -0.16%. Too few outcomes (15/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 6 times before; Sensex was up after it 33% of the time, average +0.16%. Too few outcomes (6/20) to trade on.

## Strong vs weak writers, weekly 2026-12-24

Strongest call writers at 84000, strongest put writers at 83200; weakest call writers at 83300, weakest put writers at 85000. Covers 69% of near-money call OI and 74% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82600 | 2220 | 836 | 1123.5 | 83350 | 1421.5 | 83724 | -96 | -297.9 | weak |
| Call | 82700 | 4880 | 2938 | 1005.1 | 83289 | 1360.0 | 83705 | -114 | -354.9 | weak |
| Call | 82800 | 6440 | 4577 | 983.9 | 83350 | 1280.0 | 83784 | -35 | -296.1 | weak |
| Call | 82900 | 10920 | 7088 | 946.7 | 83390 | 1189.0 | 83847 | +27 | -242.3 | weak |
| Call | 83000 | 72700 | 52516 | 894.0 | 83395 | 1144.8 | 83894 | +75 | -250.8 | weak |
| Call | 83100 | 24280 | 18789 | 768.3 | 83287 | 1072.7 | 83868 | +49 | -304.4 | weak |
| Call | 83200 | 66020 | 58779 | 700.9 | 83266 | 997.6 | 83901 | +82 | -296.8 | weak |
| Call | 83300 | 153440 | 144564 | 648.0 | 83266 | 927.1 | 83948 | +129 | -279.1 | weak |
| Call | 83400 | 211920 | 195870 | 619.1 | 83319 | 860.0 | 84019 | +200 | -240.8 | medium |
| Call | 83500 | 442000 | 225512 | 571.4 | 83318 | 794.8 | 84071 | +252 | -223.3 | medium |
| Call | 83600 | 186860 | 147109 | 556.3 | 83396 | 735.2 | 84156 | +337 | -178.9 | medium |
| Call | 83700 | 260240 | 213562 | 546.2 | 83498 | 676.6 | 84246 | +427 | -130.4 | strong |
| Call | 83800 | 295700 | 239697 | 540.6 | 83581 | 620.8 | 84341 | +521 | -80.1 | strong |
| Call | 83900 | 227000 | 199915 | 524.2 | 83652 | 568.9 | 84424 | +605 | -44.7 | strong |
| Call | 84000 | 556800 | 358533 | 387.5 | 83390 | 517.1 | 84388 | +568 | -129.6 | strong |
| Call | 84100 | 169340 | 109141 | 398.8 | 83564 | 469.9 | 84499 | +680 | -71.0 | strong |
| Call | 84200 | 149300 | 96841 | 329.9 | 83445 | 425.2 | 84530 | +711 | -95.3 | strong |
| Call | 84300 | 155100 | 117383 | 318.3 | 83530 | 385.1 | 84618 | +799 | -66.8 | strong |
| Call | 84400 | 99320 | 73205 | 273.9 | 83474 | 346.7 | 84674 | +855 | -72.8 | strong |
| Call | 84500 | 381520 | 223722 | 237.9 | 83424 | 309.9 | 84738 | +919 | -72.0 | strong |
| Call | 84600 | 115360 | 71313 | 212.4 | 83389 | 279.4 | 84812 | +993 | -67.0 | strong |
| Call | 84700 | 109120 | 88205 | 202.1 | 83472 | 247.4 | 84902 | +1083 | -45.3 | strong |
| Call | 84800 | 116980 | 81255 | 178.9 | 83481 | 220.0 | 84979 | +1160 | -41.1 | strong |
| Call | 84900 | 89160 | 67014 | 154.0 | 83455 | 195.1 | 85054 | +1235 | -41.1 | strong |
| Call | 85000 | 495220 | 278530 | 136.2 | 83429 | 171.6 | 85136 | +1317 | -35.4 | strong |
| Put | 82600 | 129180 | 108592 | 245.5 | 83513 | 135.6 | 82355 | +1465 | +109.9 | strong |
| Put | 82700 | 141020 | 120997 | 296.8 | 83427 | 153.0 | 82403 | +1416 | +143.8 | strong |
| Put | 82800 | 136880 | 105805 | 317.2 | 83458 | 172.6 | 82483 | +1336 | +144.6 | strong |
| Put | 82900 | 117920 | 99496 | 355.1 | 83449 | 192.6 | 82545 | +1274 | +162.6 | strong |
| Put | 83000 | 594820 | 449585 | 344.8 | 83549 | 217.5 | 82655 | +1164 | +127.3 | strong |
| Put | 83100 | 190040 | 135540 | 411.1 | 83467 | 241.2 | 82689 | +1130 | +169.9 | strong |
| Put | 83200 | 576780 | 520232 | 430.3 | 83520 | 270.6 | 82770 | +1050 | +159.8 | strong |
| Put | 83300 | 510800 | 475276 | 547.7 | 83359 | 299.3 | 82752 | +1067 | +248.4 | strong |
| Put | 83400 | 502500 | 449114 | 549.1 | 83448 | 333.8 | 82851 | +968 | +215.4 | strong |
| Put | 83500 | 630540 | 307730 | 484.2 | 83662 | 370.6 | 83016 | +803 | +113.6 | strong |
| Put | 83600 | 277160 | 222439 | 504.9 | 83707 | 407.4 | 83095 | +724 | +97.5 | strong |
| Put | 83700 | 320400 | 284780 | 521.9 | 83756 | 449.1 | 83178 | +641 | +72.8 | strong |
| Put | 83800 | 272160 | 241751 | 532.9 | 83816 | 491.9 | 83267 | +552 | +41.1 | strong |
| Put | 83900 | 173580 | 161535 | 584.3 | 83807 | 538.2 | 83316 | +504 | +46.1 | strong |
| Put | 84000 | 290980 | 155576 | 656.4 | 83788 | 587.7 | 83344 | +476 | +68.7 | strong |
| Put | 84100 | 51620 | 44474 | 692.4 | 83815 | 642.6 | 83408 | +412 | +49.8 | strong |
| Put | 84200 | 47100 | 38259 | 711.2 | 83863 | 698.7 | 83489 | +330 | +12.5 | medium |
| Put | 84300 | 31120 | 22608 | 810.4 | 83801 | 757.1 | 83490 | +330 | +53.3 | medium |
| Put | 84400 | 14020 | 8774 | 840.9 | 83842 | 818.8 | 83559 | +260 | +22.1 | medium |
| Put | 84500 | 49220 | 22407 | 1135.7 | 83556 | 882.8 | 83364 | +455 | +252.9 | strong |
| Put | 84600 | 11180 | 3619 | 959.2 | 83859 | 949.8 | 83641 | +178 | +9.4 | weak |
| Put | 84700 | 8340 | 3292 | 1047.0 | 83833 | 1048.8 | 83653 | +166 | -1.9 | weak |
| Put | 84800 | 14200 | 1657 | 1109.3 | 83837 | 1092.4 | 83691 | +129 | +16.9 | weak |
| Put | 84900 | 3520 | 435 | 1310.2 | 83697 | 1166.8 | 83590 | +229 | +143.4 | medium |
| Put | 85000 | 38600 | 4487 | 1270.2 | 83832 | 1239.3 | 83730 | +90 | +30.9 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85500. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82600 | 140 | 140 | 1727.8 | 82536 | 1423.8 | 84328 | +509 | +304.0 | strong |
| Call | 82700 | 460 | 241 | 1741.7 | 83063 | 1582.2 | 84442 | +622 | +159.5 | strong |
| Call | 82800 | 1920 | 1865 | 2072.3 | 83593 | 1555.0 | 84872 | +1053 | +517.4 | strong |
| Call | 82900 | 960 | 945 | 1297.5 | 83212 | 1352.0 | 84197 | +378 | -54.5 | strong |
| Call | 83000 | 10500 | 10482 | 1565.4 | 83570 | 1420.0 | 84565 | +746 | +145.4 | strong |
| Call | 83100 | 3200 | 3181 | 1302.3 | 83593 | 1284.7 | 84402 | +583 | +17.6 | strong |
| Call | 83200 | 2260 | 2239 | 1165.5 | 83476 | 1220.0 | 84366 | +546 | -54.5 | strong |
| Call | 83300 | 2020 | 2020 | 1079.1 | 83308 | 1210.0 | 84379 | +560 | -130.9 | strong |
| Call | 83400 | 2340 | 2338 | 1135.8 | 83462 | 1150.0 | 84536 | +717 | -14.2 | strong |
| Call | 83500 | 39100 | 39073 | 1173.9 | 83492 | 1085.0 | 84674 | +855 | +88.8 | strong |
| Call | 83600 | 3580 | 3580 | 1070.7 | 83555 | 1007.8 | 84671 | +851 | +62.9 | strong |
| Call | 83700 | 6200 | 6200 | 1010.3 | 83583 | 965.0 | 84710 | +891 | +45.3 | strong |
| Call | 83800 | 6360 | 6360 | 955.5 | 83663 | 909.6 | 84756 | +936 | +45.9 | strong |
| Call | 83900 | 5240 | 5237 | 979.1 | 83746 | 839.9 | 84879 | +1060 | +139.3 | strong |
| Call | 84000 | 74880 | 74880 | 1104.9 | 83666 | 805.3 | 85105 | +1286 | +299.6 | strong |
| Call | 84100 | 3960 | 3960 | 1055.0 | 83893 | 733.1 | 85155 | +1336 | +321.9 | strong |
| Call | 84200 | 4720 | 4718 | 1105.4 | 83902 | 683.6 | 85305 | +1486 | +421.7 | strong |
| Call | 84300 | 2460 | 2460 | 910.2 | 83822 | 650.0 | 85210 | +1391 | +260.2 | strong |
| Call | 84400 | 2700 | 2700 | 960.7 | 83945 | 595.0 | 85361 | +1541 | +365.7 | strong |
| Call | 84500 | 63040 | 63040 | 1100.6 | 83906 | 556.0 | 85601 | +1781 | +544.6 | strong |
| Call | 84600 | 10620 | 10620 | 1013.1 | 84094 | 530.0 | 85613 | +1794 | +483.1 | strong |
| Call | 84700 | 2680 | 2680 | 887.1 | 84069 | 425.0 | 85587 | +1768 | +462.1 | strong |
| Call | 84800 | 2860 | 2860 | 683.3 | 83869 | 439.9 | 85483 | +1664 | +243.3 | strong |
| Call | 84900 | 3080 | 3080 | 728.7 | 83966 | 396.2 | 85629 | +1809 | +332.4 | strong |
| Call | 85000 | 90600 | 90600 | 781.4 | 83901 | 390.2 | 85781 | +1962 | +391.2 | strong |
| Put | 82600 | 1400 | 1400 | 527.9 | 83865 | 294.8 | 82072 | +1747 | +233.1 | strong |
| Put | 82700 | 1920 | 1920 | 540.7 | 83727 | 325.6 | 82159 | +1660 | +215.1 | strong |
| Put | 82800 | 1620 | 1620 | 529.5 | 83852 | 335.0 | 82270 | +1549 | +194.5 | strong |
| Put | 82900 | 1640 | 1640 | 532.9 | 83689 | 366.2 | 82367 | +1452 | +166.7 | strong |
| Put | 83000 | 25580 | 25490 | 621.6 | 83829 | 389.1 | 82378 | +1441 | +232.5 | strong |
| Put | 83100 | 2160 | 2160 | 636.4 | 83690 | 453.0 | 82464 | +1356 | +183.4 | strong |
| Put | 83200 | 1800 | 1800 | 614.9 | 83787 | 463.7 | 82585 | +1234 | +151.2 | strong |
| Put | 83300 | 3920 | 3920 | 647.4 | 83665 | 491.6 | 82653 | +1167 | +155.8 | strong |
| Put | 83400 | 5300 | 5300 | 686.1 | 83647 | 535.0 | 82714 | +1105 | +151.1 | strong |
| Put | 83500 | 39140 | 39064 | 848.4 | 83592 | 557.0 | 82652 | +1168 | +291.4 | strong |
| Put | 83600 | 4420 | 4420 | 706.3 | 83758 | 614.3 | 82894 | +926 | +92.0 | strong |
| Put | 83700 | 5440 | 5440 | 743.9 | 83707 | 631.1 | 82956 | +863 | +112.7 | strong |
| Put | 83800 | 3020 | 3020 | 762.2 | 83778 | 679.5 | 83038 | +781 | +82.8 | strong |
| Put | 83900 | 2740 | 2739 | 826.9 | 83747 | 733.2 | 83073 | +746 | +93.7 | strong |
| Put | 84000 | 69640 | 69640 | 1017.9 | 83895 | 790.0 | 82982 | +837 | +227.9 | strong |
| Put | 84100 | 2460 | 2460 | 982.3 | 83818 | 840.0 | 83118 | +702 | +142.3 | strong |
| Put | 84200 | 1900 | 1900 | 946.4 | 83827 | 885.9 | 83254 | +566 | +60.5 | strong |
| Put | 84300 | 2120 | 2120 | 1035.7 | 83925 | 1005.0 | 83264 | +555 | +30.7 | strong |
| Put | 84400 | 2960 | 2960 | 1043.9 | 83902 | 1000.5 | 83356 | +463 | +43.4 | strong |
| Put | 84500 | 56060 | 56060 | 1264.0 | 83933 | 1055.2 | 83236 | +583 | +208.8 | strong |
| Put | 84600 | 5600 | 5600 | 1144.6 | 84364 | 1100.0 | 83455 | +364 | +44.6 | medium |
| Put | 84700 | 960 | 960 | 1132.7 | 84285 | 1200.0 | 83567 | +252 | -67.4 | medium |
| Put | 84800 | 2440 | 2440 | 1120.4 | 84242 | 1249.5 | 83680 | +140 | -129.2 | weak |
| Put | 84900 | 1020 | 1020 | 1225.4 | 84265 | 1300.0 | 83675 | +145 | -74.6 | weak |
| Put | 85000 | 49040 | 49040 | 1395.3 | 84193 | 1359.0 | 83605 | +215 | +36.3 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 31 | 78% | +0.19% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 29 | 70% | +0.18% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 19 | 50% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 17 | 60% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 17 | 41% | -0.12% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 17 | 47% | -0.08% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 14 | 100% | +0.10% | +0.10 to +0.10% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · mid walls | 12 | 58% | +0.08% | -0.64 to +0.97% | 75% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.35% | -0.94 to +0.61% | 0% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 7 | 57% | -0.13% | -0.63 to +0.24% | 67% of 3 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 7 | 86% | +0.48% | -0.05 to +1.05% | 25% of 4 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 7 | 100% | +0.38% | +0.02 to +0.63% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 50% of 4 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 6 | 83% | +0.61% | -0.15 to +1.20% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 6 | 33% | -0.18% | -0.53 to +0.46% |  | too few (6/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 5 | 20% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 2 | too few (5/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 5 | 80% | +0.17% | -0.01 to +0.54% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.44% | -0.52 to -0.37% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 4 | 75% | +0.08% | -1.14 to +1.17% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 4 | 50% | +0.27% | -0.08 to +1.00% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.42% | -0.10 to +1.01% | 0% of 3 | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 3 | 50% | +0.05% | -0.37 to +0.46% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put writing · walls same · mid walls | 3 | 67% | +0.02% | -0.22 to +0.15% |  | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.64% | +0.62 to +0.66% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.56% | +0.56 to +0.56% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 0% | -0.18% | -0.21 to -0.15% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 100% | +0.34% | +0.19 to +0.49% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 100% | +0.08% | +0.06 to +0.09% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.08% | -0.21 to +0.06% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.21% | -0.21 to -0.21% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.19% | +0.19 to +0.19% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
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
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.74% | -1.77 to +0.28% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.28% | +0.28 to +0.28% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 196 | 56% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 149 | 63% | +0.13% | up |
| intraday | weekly | call writers stronger · few weak writers | 47 | 44% | -0.08% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 29 | 85% | +0.28% | up |
| intraday | monthly | writers even · weak puts | 19 | 42% | +0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 17 | 44% | +0.09% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 13 | 70% | +0.11% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak puts | 7 | 60% | +0.02% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | monthly | call writers stronger · few weak writers | 1 | 100% | +0.46% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 16 | 33% | -0.16% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 33% | -0.30% | too few (9/10) |
| day | monthly | call writers stronger · weak puts | 3 | 100% | +0.56% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.04% | too few (2/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak calls | 1 | 100% | +0.28% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 50% | -0.08% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 92 | 62% | +0.12% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 72 | 78% | +0.28% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 48% | -0.04% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.26% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 56% | +0.15% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 6 | 75% | +0.04% | too few (4/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 100% | +0.66% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 3 | 67% | +0.21% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.18% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.46% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 7 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.56% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 0% | -0.00% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 100% | +0.28% | too few (1/10) |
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
