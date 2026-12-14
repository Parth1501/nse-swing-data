# Sensex option chain pattern log
Updated 2026-12-14 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 211 snapshots over 17 trading days
- 416 patterns logged; 146 different patterns so far

## Latest read (2026-12-14 09:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 3.2 | 84555 | 0.954 | 84500 | 84000 | 85000 | ±1.33% (83431-85679) | 17.66 |
| 2026-12-31 (monthly) | 17.2 | 84555 | 1.0 | 84500 | 84000 | 85000 | ±2.57% (82378-86732) | 14.72 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 117 times before; Sensex was up after it 62% of the time, average +0.17%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 55 times before; Sensex was up after it 76% of the time, average +0.36%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.31%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 43% of the time, average -0.21%. Too few outcomes (7/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 4 times before; Sensex was up after it 33% of the time, average +0.01%. Too few outcomes (3/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls same · mid walls`. Seen 4 times before; Sensex was up after it 0% of the time, average -0.39%. Too few outcomes (4/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 157 times before; Sensex was up after it 55% of the time, average +0.03%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 68 times before; Sensex was up after it 56% of the time, average +0.11%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 13 times before; Sensex was up after it 38% of the time, average -0.10%. Too few outcomes (13/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 5 times before; Sensex was up after it 40% of the time, average +0.21%. Too few outcomes (5/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 83900, weakest put writers at 86000. Covers 77% of near-money call OI and 82% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 11580 | 9887 | 1035.0 | 83812 | 1460.0 | 84335 | -220 | -425.0 | weak |
| Call | 83400 | 44180 | 41745 | 1000.8 | 83861 | 1360.0 | 84401 | -154 | -359.2 | weak |
| Call | 83500 | 80800 | 71582 | 938.2 | 83862 | 1300.0 | 84438 | -116 | -361.8 | weak |
| Call | 83600 | 45180 | 43777 | 833.8 | 83781 | 1207.5 | 84434 | -121 | -373.7 | weak |
| Call | 83700 | 65240 | 62926 | 750.3 | 83737 | 1146.7 | 84450 | -104 | -396.4 | weak |
| Call | 83800 | 100600 | 91370 | 718.5 | 83778 | 1063.4 | 84519 | -36 | -344.9 | weak |
| Call | 83900 | 127500 | 100072 | 661.3 | 83766 | 974.2 | 84561 | +7 | -312.9 | weak |
| Call | 84000 | 244620 | 88525 | 611.0 | 83759 | 913.8 | 84611 | +56 | -302.8 | weak |
| Call | 84100 | 87640 | 46773 | 587.1 | 83812 | 842.3 | 84687 | +133 | -255.2 | weak |
| Call | 84200 | 63480 | 44280 | 644.8 | 84059 | 777.6 | 84845 | +290 | -132.8 | medium |
| Call | 84300 | 85420 | 49179 | 591.8 | 84069 | 719.9 | 84892 | +337 | -128.1 | medium |
| Call | 84400 | 153020 | 103530 | 632.7 | 84318 | 660.6 | 85033 | +478 | -27.9 | strong |
| Call | 84500 | 550320 | 387318 | 572.9 | 84393 | 609.1 | 85073 | +518 | -36.3 | strong |
| Call | 84600 | 390620 | 347948 | 554.0 | 84425 | 556.8 | 85154 | +599 | -2.8 | strong |
| Call | 84700 | 442700 | 404229 | 516.8 | 84445 | 508.8 | 85217 | +662 | +8.1 | strong |
| Call | 84800 | 327960 | 297715 | 436.1 | 84351 | 460.6 | 85236 | +682 | -24.5 | strong |
| Call | 84900 | 211020 | 186158 | 396.2 | 84380 | 417.1 | 85296 | +742 | -20.9 | strong |
| Call | 85000 | 815580 | 627349 | 363.8 | 84413 | 378.2 | 85364 | +809 | -14.5 | strong |
| Call | 85100 | 125940 | 106154 | 329.1 | 84353 | 340.0 | 85429 | +874 | -10.9 | strong |
| Call | 85200 | 142880 | 122856 | 288.1 | 84359 | 305.1 | 85488 | +933 | -17.0 | strong |
| Call | 85300 | 114460 | 99644 | 243.0 | 84249 | 272.9 | 85543 | +988 | -29.9 | strong |
| Call | 85400 | 131000 | 101545 | 241.4 | 84256 | 246.1 | 85641 | +1087 | -4.6 | strong |
| Call | 85500 | 450760 | 357567 | 201.7 | 84234 | 218.2 | 85702 | +1147 | -16.6 | strong |
| Call | 85600 | 119020 | 107111 | 176.8 | 84176 | 193.8 | 85777 | +1222 | -17.1 | strong |
| Call | 85700 | 109540 | 95805 | 162.7 | 84298 | 171.7 | 85863 | +1308 | -9.0 | strong |
| Call | 85800 | 117560 | 102100 | 124.7 | 84041 | 152.3 | 85925 | +1370 | -27.6 | strong |
| Put | 83300 | 182480 | 172669 | 352.5 | 84058 | 153.2 | 82948 | +1607 | +199.3 | strong |
| Put | 83400 | 193700 | 179637 | 416.0 | 83986 | 170.4 | 82984 | +1571 | +245.6 | strong |
| Put | 83500 | 424700 | 358377 | 443.3 | 84010 | 191.6 | 83057 | +1498 | +251.8 | strong |
| Put | 83600 | 204080 | 183474 | 520.1 | 83907 | 212.6 | 83080 | +1475 | +307.5 | strong |
| Put | 83700 | 233240 | 213502 | 585.6 | 83846 | 236.8 | 83114 | +1440 | +348.7 | strong |
| Put | 83800 | 272980 | 245586 | 600.2 | 83903 | 261.8 | 83200 | +1355 | +338.4 | strong |
| Put | 83900 | 205900 | 174537 | 633.9 | 83921 | 291.7 | 83266 | +1289 | +342.2 | strong |
| Put | 84000 | 769120 | 546242 | 444.0 | 84348 | 321.2 | 83556 | +999 | +122.8 | strong |
| Put | 84100 | 174160 | 132840 | 493.0 | 84329 | 355.1 | 83607 | +948 | +137.9 | strong |
| Put | 84200 | 155200 | 136402 | 526.0 | 84352 | 393.1 | 83674 | +881 | +132.9 | strong |
| Put | 84300 | 188100 | 158319 | 520.1 | 84431 | 432.4 | 83780 | +775 | +87.8 | strong |
| Put | 84400 | 236660 | 221745 | 551.0 | 84449 | 473.0 | 83849 | +706 | +78.0 | strong |
| Put | 84500 | 548180 | 454456 | 555.5 | 84520 | 517.2 | 83945 | +610 | +38.2 | strong |
| Put | 84600 | 310640 | 266135 | 603.3 | 84525 | 567.1 | 83997 | +558 | +36.2 | strong |
| Put | 84700 | 288680 | 263417 | 564.3 | 84653 | 617.6 | 84136 | +419 | -53.3 | strong |
| Put | 84800 | 160060 | 141378 | 700.7 | 84534 | 672.9 | 84099 | +455 | +27.8 | strong |
| Put | 84900 | 71060 | 60309 | 762.2 | 84529 | 728.4 | 84138 | +417 | +33.8 | strong |
| Put | 85000 | 211700 | 143291 | 795.7 | 84557 | 787.5 | 84204 | +350 | +8.2 | medium |
| Put | 85100 | 35780 | 28390 | 867.1 | 84537 | 848.6 | 84233 | +322 | +18.5 | medium |
| Put | 85200 | 37720 | 33001 | 943.1 | 84534 | 921.9 | 84257 | +298 | +21.2 | medium |
| Put | 85300 | 33200 | 17212 | 999.7 | 84546 | 988.8 | 84300 | +254 | +10.9 | medium |
| Put | 85400 | 8780 | 5249 | 1047.2 | 84569 | 1032.7 | 84353 | +202 | +14.5 | medium |
| Put | 85500 | 27580 | 14279 | 1167.6 | 84509 | 1132.5 | 84332 | +222 | +35.1 | medium |
| Put | 85600 | 5560 | 3360 | 1312.4 | 84437 | 1203.0 | 84288 | +267 | +109.3 | medium |
| Put | 85700 | 4700 | 3409 | 1285.0 | 84568 | 1291.3 | 84415 | +140 | -6.3 | weak |
| Put | 85800 | 2280 | 1400 | 1349.7 | 84506 | 1337.8 | 84450 | +104 | +11.9 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82900, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +477 | +14.4 | strong |
| Call | 83400 | 980 | 976 | 1710.6 | 83545 | 1718.7 | 85111 | +556 | -8.1 | strong |
| Call | 83500 | 14640 | 14600 | 1896.8 | 83837 | 1913.3 | 85397 | +842 | -16.6 | strong |
| Call | 83600 | 720 | 720 | 1703.8 | 83750 | 1922.7 | 85304 | +749 | -218.8 | strong |
| Call | 83700 | 1120 | 1120 | 1545.8 | 83738 | 1797.2 | 85246 | +691 | -251.4 | strong |
| Call | 83800 | 740 | 740 | 1452.4 | 83764 | 1711.3 | 85252 | +698 | -258.9 | strong |
| Call | 83900 | 1020 | 1017 | 1467.3 | 83859 | 1655.0 | 85367 | +813 | -187.7 | strong |
| Call | 84000 | 52960 | 52960 | 1530.5 | 83956 | 1549.0 | 85530 | +976 | -18.5 | strong |
| Call | 84100 | 1260 | 1260 | 1437.1 | 84074 | 1593.7 | 85537 | +982 | -156.6 | strong |
| Call | 84200 | 2460 | 2457 | 1539.3 | 84169 | 1477.5 | 85739 | +1185 | +61.7 | strong |
| Call | 84300 | 780 | 780 | 1373.8 | 84139 | 1477.0 | 85674 | +1119 | -103.2 | strong |
| Call | 84400 | 1340 | 1340 | 1289.6 | 84088 | 1318.2 | 85690 | +1135 | -28.7 | strong |
| Call | 84500 | 48160 | 48160 | 1327.3 | 83999 | 1258.7 | 85827 | +1273 | +68.7 | strong |
| Call | 84600 | 7320 | 7320 | 1408.2 | 84360 | 1212.7 | 86008 | +1454 | +195.5 | strong |
| Call | 84700 | 1660 | 1660 | 1202.3 | 84381 | 1166.1 | 85902 | +1348 | +36.2 | strong |
| Call | 84800 | 1460 | 1460 | 1197.6 | 84442 | 1114.0 | 85998 | +1443 | +83.6 | strong |
| Call | 84900 | 1300 | 1300 | 1127.7 | 84361 | 1151.2 | 86028 | +1473 | -23.5 | strong |
| Call | 85000 | 48920 | 48920 | 1092.0 | 84093 | 997.1 | 86092 | +1537 | +94.9 | strong |
| Call | 85100 | 1360 | 1360 | 1146.2 | 84530 | 1047.7 | 86246 | +1692 | +98.5 | strong |
| Call | 85200 | 980 | 980 | 1009.5 | 84401 | 989.5 | 86210 | +1655 | +20.1 | strong |
| Call | 85300 | 880 | 880 | 899.0 | 83978 | 620.0 | 86199 | +1644 | +279.0 | strong |
| Call | 85400 | 1140 | 1140 | 872.1 | 84078 | 799.8 | 86272 | +1717 | +72.3 | strong |
| Call | 85500 | 8720 | 8720 | 835.1 | 84318 | 785.1 | 86335 | +1780 | +50.0 | strong |
| Call | 85600 | 880 | 880 | 695.8 | 84048 | 730.5 | 86296 | +1741 | -34.7 | strong |
| Call | 85700 | 1080 | 1080 | 701.9 | 83944 | 578.5 | 86402 | +1847 | +123.4 | strong |
| Call | 85800 | 1520 | 1520 | 589.7 | 83620 | 750.0 | 86390 | +1835 | -160.3 | strong |
| Put | 83300 | 600 | 600 | 835.2 | 84107 | 511.1 | 82465 | +2090 | +324.1 | strong |
| Put | 83400 | 1320 | 1320 | 865.7 | 83866 | 527.5 | 82534 | +2020 | +338.2 | strong |
| Put | 83500 | 21120 | 20985 | 916.5 | 84023 | 544.1 | 82583 | +1971 | +372.4 | strong |
| Put | 83600 | 1420 | 1420 | 924.4 | 83878 | 600.0 | 82676 | +1879 | +324.4 | strong |
| Put | 83700 | 920 | 920 | 1118.1 | 83696 | 621.9 | 82582 | +1973 | +496.2 | strong |
| Put | 83800 | 1160 | 1160 | 993.3 | 84003 | 610.0 | 82807 | +1748 | +383.3 | strong |
| Put | 83900 | 900 | 898 | 1032.9 | 83950 | 672.8 | 82867 | +1688 | +360.2 | strong |
| Put | 84000 | 64460 | 64460 | 1093.5 | 84053 | 711.4 | 82906 | +1648 | +382.2 | strong |
| Put | 84100 | 1860 | 1860 | 1054.3 | 84118 | 757.0 | 83046 | +1509 | +297.3 | strong |
| Put | 84200 | 1400 | 1400 | 1076.0 | 84028 | 810.0 | 83124 | +1431 | +266.0 | strong |
| Put | 84300 | 1300 | 1300 | 1170.6 | 84058 | 863.0 | 83129 | +1425 | +307.6 | strong |
| Put | 84400 | 1560 | 1560 | 1147.0 | 84184 | 865.0 | 83253 | +1302 | +282.0 | strong |
| Put | 84500 | 49560 | 49560 | 1336.1 | 84065 | 904.9 | 83164 | +1391 | +431.2 | strong |
| Put | 84600 | 6200 | 6200 | 1227.8 | 84369 | 964.5 | 83372 | +1182 | +263.4 | strong |
| Put | 84700 | 940 | 940 | 1138.5 | 84474 | 1014.0 | 83561 | +993 | +124.5 | strong |
| Put | 84800 | 1600 | 1600 | 1234.3 | 84357 | 1097.2 | 83566 | +989 | +137.2 | strong |
| Put | 84900 | 1120 | 1120 | 1222.4 | 84381 | 1121.0 | 83678 | +877 | +101.3 | strong |
| Put | 85000 | 39720 | 39720 | 1416.0 | 84335 | 1144.0 | 83584 | +971 | +272.1 | strong |
| Put | 85100 | 1460 | 1460 | 1364.2 | 84543 | 1207.2 | 83736 | +819 | +157.0 | strong |
| Put | 85200 | 1140 | 1140 | 1258.8 | 84731 | 1266.2 | 83941 | +613 | -7.4 | strong |
| Put | 85300 | 1440 | 1440 | 1707.6 | 84207 | 1235.0 | 83592 | +962 | +472.6 | strong |
| Put | 85400 | 660 | 660 | 1717.9 | 84123 | 1531.6 | 83682 | +872 | +186.3 | strong |
| Put | 85500 | 4020 | 4020 | 1485.1 | 84391 | 1427.5 | 84015 | +540 | +57.6 | strong |
| Put | 85600 | 900 | 900 | 1844.9 | 84340 | 1555.8 | 83755 | +800 | +289.1 | strong |
| Put | 85700 | 840 | 840 | 1885.4 | 84368 | 1468.2 | 83815 | +740 | +417.1 | strong |
| Put | 85800 | 880 | 880 | 1998.8 | 84322 | 2266.0 | 83801 | +753 | -267.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 26 | 85% | +0.21% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 17 | 56% | +0.17% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 14 | 50% | -0.07% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 11 | 36% | -0.18% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · call writing · walls same · near put wall | 6 | 67% | -0.01% | -0.56 to +0.29% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 5 | 60% | +0.21% | -0.33 to +0.80% | 0% of 2 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 1 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 60% | -0.03% | -0.29 to +0.25% | 33% of 3 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 0% | -0.39% | -0.53 to -0.26% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 75% | +0.70% | -0.15 to +1.20% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 4 | 25% | -0.31% | -0.63 to +0.07% | 100% of 2 | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 3 | 67% | +0.52% | -0.10 to +1.01% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 100% | +0.59% | +0.19 to +1.00% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 2 | too few (2/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 100% | +0.12% | +0.12 to +0.12% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.06% | -0.06 to -0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 158 | 55% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 118 | 62% | +0.17% | up |
| intraday | weekly | call writers stronger · few weak writers | 32 | 48% | -0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | writers even · weak puts | 13 | 62% | +0.27% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 10 | 100% | +0.35% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.52% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 14 | 38% | -0.10% | no clear direction |
| day | weekly | writers even · few weak writers | 9 | 43% | -0.21% | too few (7/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.07% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 69 | 56% | +0.11% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 56 | 76% | +0.36% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 19 | 56% | +0.02% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 9 | 89% | +0.41% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 3 | 100% | +0.75% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.28% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 3 | 100% | +1.00% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.33% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 40% | +0.21% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 33% | +0.01% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.06% | too few (1/10) |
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
