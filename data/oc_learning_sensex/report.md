# Sensex option chain pattern log
Updated 2026-12-14 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 219 snapshots over 17 trading days
- 432 patterns logged; 150 different patterns so far

## Latest read (2026-12-14 13:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 3.1 | 84398 | 0.823 | 84400 | 80500 | 85000 | ±1.27% (83329-85467) | 17.27 |
| 2026-12-31 (monthly) | 17.1 | 84398 | 1.102 | 84500 | 84000 | 85000 | ±2.47% (82316-86479) | 14.16 |

- **Weekly, last 30 min**: `PCR flat · quiet OI · walls same · near call wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.32%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 124 times before; Sensex was up after it 60% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 62 times before; Sensex was up after it 69% of the time, average +0.30%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 43% of the time, average -0.21%. Too few outcomes (7/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 4 times before; Sensex was up after it 33% of the time, average +0.01%. Too few outcomes (3/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · unwinding · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 165 times before; Sensex was up after it 54% of the time, average +0.03%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 76 times before; Sensex was up after it 54% of the time, average +0.10%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 13 times before; Sensex was up after it 38% of the time, average -0.11%. Too few outcomes (13/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 5 times before; Sensex was up after it 40% of the time, average +0.18%. Too few outcomes (5/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 85000, strongest put writers at 83000; weakest call writers at 83900, weakest put writers at 85100. Covers 86% of near-money call OI and 85% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 7420 | 6861 | 1139.2 | 83965 | 1324.2 | 84339 | -59 | -185.1 | weak |
| Call | 83300 | 11340 | 9797 | 1039.4 | 83837 | 1244.5 | 84339 | -58 | -205.1 | weak |
| Call | 83400 | 47480 | 45080 | 1013.1 | 83900 | 1164.8 | 84413 | +15 | -151.7 | weak |
| Call | 83500 | 83620 | 74852 | 952.7 | 83905 | 1146.9 | 84453 | +55 | -194.2 | weak |
| Call | 83600 | 46320 | 45080 | 865.2 | 83864 | 1065.4 | 84465 | +67 | -200.2 | weak |
| Call | 83700 | 65920 | 63749 | 759.5 | 83773 | 992.0 | 84459 | +62 | -232.5 | weak |
| Call | 83800 | 110940 | 102063 | 735.4 | 83845 | 920.9 | 84535 | +138 | -185.6 | weak |
| Call | 83900 | 145920 | 118668 | 680.9 | 83849 | 857.9 | 84581 | +183 | -177.0 | weak |
| Call | 84000 | 290880 | 156558 | 664.6 | 84018 | 791.5 | 84665 | +267 | -126.8 | medium |
| Call | 84100 | 122520 | 86046 | 595.8 | 84003 | 727.3 | 84696 | +298 | -131.5 | medium |
| Call | 84200 | 172760 | 156183 | 579.7 | 84160 | 669.7 | 84780 | +382 | -90.0 | strong |
| Call | 84300 | 271240 | 240683 | 562.1 | 84236 | 611.4 | 84862 | +464 | -49.2 | strong |
| Call | 84400 | 385400 | 340983 | 574.7 | 84354 | 559.3 | 84975 | +577 | +15.4 | strong |
| Call | 84500 | 868300 | 728954 | 554.7 | 84418 | 508.4 | 85055 | +657 | +46.3 | strong |
| Call | 84600 | 528380 | 490181 | 539.0 | 84445 | 461.3 | 85139 | +741 | +77.7 | strong |
| Call | 84700 | 464660 | 428929 | 503.3 | 84431 | 416.6 | 85203 | +806 | +86.6 | strong |
| Call | 84800 | 372880 | 343857 | 431.7 | 84368 | 376.2 | 85232 | +834 | +55.4 | strong |
| Call | 84900 | 304200 | 279338 | 382.2 | 84391 | 336.9 | 85282 | +884 | +45.3 | strong |
| Call | 85000 | 1015840 | 829025 | 353.6 | 84415 | 303.6 | 85354 | +956 | +50.0 | strong |
| Call | 85100 | 224020 | 205049 | 311.3 | 84400 | 269.8 | 85411 | +1014 | +41.5 | strong |
| Call | 85200 | 230860 | 212212 | 275.9 | 84391 | 240.3 | 85476 | +1078 | +35.6 | strong |
| Call | 85300 | 159080 | 144839 | 242.2 | 84323 | 213.7 | 85542 | +1144 | +28.5 | strong |
| Call | 85400 | 197100 | 168301 | 222.3 | 84305 | 188.7 | 85622 | +1225 | +33.7 | strong |
| Call | 85500 | 589100 | 499522 | 197.7 | 84301 | 167.2 | 85698 | +1300 | +30.5 | strong |
| Call | 85600 | 155180 | 143618 | 171.1 | 84235 | 147.1 | 85771 | +1373 | +24.0 | strong |
| Put | 83200 | 163020 | 155370 | 324.1 | 84040 | 137.4 | 82876 | +1522 | +186.7 | strong |
| Put | 83300 | 182580 | 174072 | 324.6 | 84117 | 155.2 | 82975 | +1422 | +169.4 | strong |
| Put | 83400 | 206800 | 196068 | 344.3 | 84122 | 175.8 | 83056 | +1342 | +168.5 | strong |
| Put | 83500 | 383700 | 328580 | 420.0 | 84050 | 196.8 | 83080 | +1318 | +223.1 | strong |
| Put | 83600 | 187820 | 170685 | 488.6 | 83957 | 220.4 | 83111 | +1286 | +268.2 | strong |
| Put | 83700 | 243000 | 228471 | 481.8 | 84031 | 247.2 | 83218 | +1180 | +234.6 | strong |
| Put | 83800 | 343680 | 317785 | 522.3 | 84027 | 275.4 | 83278 | +1120 | +246.9 | strong |
| Put | 83900 | 287660 | 256706 | 548.4 | 84046 | 308.1 | 83352 | +1046 | +240.3 | strong |
| Put | 84000 | 603200 | 438277 | 436.2 | 84351 | 342.1 | 83564 | +834 | +94.1 | strong |
| Put | 84100 | 228900 | 190517 | 471.1 | 84337 | 381.6 | 83629 | +769 | +89.5 | strong |
| Put | 84200 | 239040 | 222823 | 501.9 | 84348 | 421.3 | 83698 | +700 | +80.6 | strong |
| Put | 84300 | 303700 | 280006 | 497.4 | 84409 | 463.6 | 83803 | +595 | +33.8 | strong |
| Put | 84400 | 357880 | 346554 | 534.3 | 84435 | 509.6 | 83866 | +532 | +24.8 | strong |
| Put | 84500 | 524620 | 457586 | 551.2 | 84512 | 562.5 | 83949 | +449 | -11.2 | strong |
| Put | 84600 | 305920 | 274409 | 597.6 | 84520 | 612.9 | 84002 | +395 | -15.3 | strong |
| Put | 84700 | 276420 | 254870 | 578.4 | 84623 | 670.0 | 84122 | +276 | -91.6 | medium |
| Put | 84800 | 136660 | 121860 | 700.2 | 84529 | 727.4 | 84100 | +298 | -27.1 | medium |
| Put | 84900 | 69860 | 60741 | 768.6 | 84510 | 783.4 | 84131 | +266 | -14.8 | medium |
| Put | 85000 | 180000 | 130533 | 806.2 | 84530 | 852.2 | 84194 | +204 | -46.0 | medium |
| Put | 85100 | 30300 | 24742 | 881.5 | 84511 | 925.8 | 84218 | +179 | -44.2 | weak |
| Put | 85200 | 26500 | 23951 | 955.2 | 84502 | 998.4 | 84245 | +153 | -43.2 | weak |
| Put | 85300 | 22320 | 13065 | 1017.8 | 84511 | 1076.8 | 84282 | +116 | -59.1 | weak |
| Put | 85400 | 9100 | 6211 | 1075.6 | 84521 | 1151.7 | 84324 | +73 | -76.1 | weak |
| Put | 85500 | 20480 | 11219 | 1173.4 | 84500 | 1222.5 | 84327 | +71 | -49.1 | weak |
| Put | 85600 | 4880 | 3229 | 1311.9 | 84430 | 1356.7 | 84288 | +110 | -44.8 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 82700, weakest put writers at 86200. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 500 | 432 | 1628.8 | 82967 | 2300.0 | 84829 | +431 | -671.2 | strong |
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +634 | +14.4 | strong |
| Call | 83400 | 920 | 916 | 1710.6 | 83545 | 1900.0 | 85111 | +713 | -189.4 | strong |
| Call | 83500 | 14760 | 14720 | 1895.6 | 83842 | 1815.7 | 85396 | +998 | +79.9 | strong |
| Call | 83600 | 700 | 700 | 1703.8 | 83750 | 1598.7 | 85304 | +906 | +105.2 | strong |
| Call | 83700 | 1140 | 1140 | 1551.6 | 83772 | 1607.2 | 85252 | +854 | -55.7 | strong |
| Call | 83800 | 780 | 780 | 1456.8 | 83795 | 1581.9 | 85257 | +859 | -125.0 | strong |
| Call | 83900 | 1220 | 1217 | 1456.3 | 83927 | 1384.8 | 85356 | +959 | +71.5 | strong |
| Call | 84000 | 48740 | 48740 | 1530.3 | 83960 | 1421.0 | 85530 | +1133 | +109.3 | strong |
| Call | 84100 | 1340 | 1340 | 1432.3 | 84088 | 1367.1 | 85532 | +1135 | +65.2 | strong |
| Call | 84200 | 2600 | 2597 | 1522.0 | 84187 | 1314.5 | 85722 | +1324 | +207.5 | strong |
| Call | 84300 | 900 | 900 | 1354.7 | 84174 | 1246.2 | 85655 | +1257 | +108.4 | strong |
| Call | 84400 | 1520 | 1520 | 1275.7 | 84116 | 1170.5 | 85676 | +1278 | +105.1 | strong |
| Call | 84500 | 49740 | 49740 | 1320.1 | 84013 | 1124.0 | 85820 | +1422 | +196.1 | strong |
| Call | 84600 | 7600 | 7600 | 1397.3 | 84363 | 1090.0 | 85997 | +1600 | +307.3 | strong |
| Call | 84700 | 2020 | 2020 | 1172.5 | 84374 | 1054.6 | 85872 | +1475 | +117.9 | strong |
| Call | 84800 | 1460 | 1460 | 1194.2 | 84445 | 1005.4 | 85994 | +1596 | +188.8 | strong |
| Call | 84900 | 1420 | 1420 | 1112.2 | 84368 | 965.3 | 86012 | +1614 | +146.9 | strong |
| Call | 85000 | 51660 | 51660 | 1078.2 | 84102 | 900.0 | 86078 | +1680 | +178.2 | strong |
| Call | 85100 | 1380 | 1380 | 1141.3 | 84527 | 806.0 | 86241 | +1844 | +335.3 | strong |
| Call | 85200 | 980 | 980 | 1009.5 | 84401 | 989.5 | 86210 | +1812 | +20.1 | strong |
| Call | 85300 | 880 | 880 | 899.0 | 83978 | 620.0 | 86199 | +1801 | +279.0 | strong |
| Call | 85400 | 1160 | 1160 | 869.8 | 84083 | 722.2 | 86270 | +1872 | +147.6 | strong |
| Call | 85500 | 8760 | 8760 | 831.1 | 84317 | 720.5 | 86331 | +1933 | +110.7 | strong |
| Call | 85600 | 920 | 920 | 692.1 | 84052 | 633.2 | 86292 | +1894 | +58.9 | strong |
| Put | 83200 | 1160 | 1160 | 642.9 | 84183 | 508.9 | 82557 | +1841 | +134.0 | strong |
| Put | 83300 | 660 | 660 | 778.1 | 84149 | 533.2 | 82522 | +1876 | +244.9 | strong |
| Put | 83400 | 1460 | 1460 | 839.3 | 83910 | 572.0 | 82561 | +1837 | +267.4 | strong |
| Put | 83500 | 21740 | 21621 | 879.6 | 84042 | 583.1 | 82620 | +1777 | +296.5 | strong |
| Put | 83600 | 1300 | 1300 | 924.4 | 83878 | 611.2 | 82676 | +1722 | +313.2 | strong |
| Put | 83700 | 940 | 940 | 1107.7 | 83711 | 640.1 | 82592 | +1805 | +467.6 | strong |
| Put | 83800 | 1180 | 1180 | 958.5 | 84044 | 684.7 | 82842 | +1556 | +273.8 | strong |
| Put | 83900 | 880 | 878 | 1032.9 | 83950 | 694.9 | 82867 | +1531 | +338.1 | strong |
| Put | 84000 | 60960 | 60960 | 1093.4 | 84053 | 758.4 | 82907 | +1491 | +335.0 | strong |
| Put | 84100 | 1920 | 1920 | 1043.6 | 84129 | 763.0 | 83056 | +1341 | +280.6 | strong |
| Put | 84200 | 1400 | 1400 | 1051.6 | 84072 | 954.0 | 83148 | +1249 | +97.6 | strong |
| Put | 84300 | 1740 | 1740 | 1099.8 | 84152 | 896.7 | 83200 | +1198 | +203.1 | strong |
| Put | 84400 | 1760 | 1760 | 1110.0 | 84232 | 911.1 | 83290 | +1108 | +198.8 | strong |
| Put | 84500 | 49580 | 49580 | 1324.8 | 84070 | 926.6 | 83175 | +1223 | +398.2 | strong |
| Put | 84600 | 6360 | 6360 | 1204.0 | 84383 | 1029.5 | 83396 | +1002 | +174.4 | strong |
| Put | 84700 | 1300 | 1300 | 1114.3 | 84448 | 1080.3 | 83586 | +812 | +33.9 | strong |
| Put | 84800 | 1580 | 1580 | 1234.3 | 84357 | 1184.5 | 83566 | +832 | +49.9 | strong |
| Put | 84900 | 1120 | 1120 | 1221.1 | 84382 | 1260.2 | 83679 | +719 | -39.0 | strong |
| Put | 85000 | 41880 | 41880 | 1407.8 | 84333 | 1220.0 | 83592 | +806 | +187.8 | strong |
| Put | 85100 | 1460 | 1460 | 1364.2 | 84543 | 1239.2 | 83736 | +662 | +125.1 | strong |
| Put | 85200 | 1140 | 1140 | 1258.8 | 84731 | 1266.2 | 83941 | +457 | -7.4 | strong |
| Put | 85300 | 1520 | 1520 | 1679.9 | 84229 | 1422.2 | 83620 | +778 | +257.7 | strong |
| Put | 85400 | 660 | 660 | 1717.9 | 84123 | 1531.6 | 83682 | +716 | +186.3 | strong |
| Put | 85500 | 4020 | 4020 | 1485.0 | 84391 | 1453.6 | 84015 | +383 | +31.4 | strong |
| Put | 85600 | 920 | 920 | 1832.1 | 84345 | 1759.9 | 83768 | +630 | +72.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 26 | 85% | +0.21% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 20 | 53% | +0.14% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.05% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 15 | 47% | -0.06% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 12 | 33% | -0.17% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · near put wall | 7 | 71% | +0.03% | -0.56 to +0.32% | 0% of 2 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 17% | -0.24% | -0.63 to +0.07% | 100% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 60% | -0.03% | -0.29 to +0.25% | 33% of 3 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 1 | too few (5/10) |
| weekly | PCR up · put writing · walls up · near put wall | 5 | 60% | +0.21% | -0.33 to +0.80% | 0% of 2 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 0% | -0.35% | -0.53 to -0.19% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 75% | +0.70% | -0.15 to +1.20% | 0% of 1 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 3 | 67% | +0.02% | -0.69 to +0.67% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 3 | 67% | +0.52% | -0.10 to +1.01% | 0% of 2 | too few (3/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.07% | +0.02 to +0.12% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 100% | +0.59% | +0.19 to +1.00% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.15% | -0.31 to +0.01% | 100% of 1 | too few (2/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.25% | -0.25 to -0.25% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 166 | 54% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 125 | 60% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 33 | 50% | -0.10% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | writers even · weak puts | 13 | 62% | +0.27% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 10 | 100% | +0.35% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.55% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 14 | 38% | -0.11% | no clear direction |
| day | weekly | writers even · few weak writers | 9 | 43% | -0.21% | too few (7/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.16% | too few (2/10) |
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
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 77 | 54% | +0.10% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 63 | 69% | +0.30% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 20 | 58% | +0.03% | no clear direction |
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
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.34% | too few (3/10) |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 40% | +0.18% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 33% | +0.01% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.25% | too few (1/10) |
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
