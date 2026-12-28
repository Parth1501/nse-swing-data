# Sensex option chain pattern log
Updated 2026-12-28 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 361 snapshots over 27 trading days
- 714 patterns logged; 190 different patterns so far

## Latest read (2026-12-28 14:46:00)

Sensex trend: weekly **bullish**, 125-min **down**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-31 (weekly) | 3.0 | 82426 | 1.251 | 82500 | 82000 | 82500 | ±1.02% (81586-83267) | 13.72 |
| 2027-01-28 (monthly) | 31.0 | 82428 | 0.783 | 83000 | 82000 | 84000 | ±3.02% (79941-84914) | 12.59 |

- **Weekly, last 30 min**: `PCR up · unwinding · walls same · near call wall`. Seen 4 times before; Sensex was up after it 67% of the time, average +0.08%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 179 times before; Sensex was up after it 61% of the time, average +0.11%. History points to a bull call debit spread, ATM to about the call wall 82500.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 20 times before; Sensex was up after it 83% of the time, average +0.13%. Too few outcomes (18/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls up · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 13 times before; Sensex was up after it 33% of the time, average -0.34%. Too few outcomes (12/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.19%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls up · near put wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.22%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 204 times before; Sensex was up after it 54% of the time, average +0.02%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 4 times before; Sensex was up after it 100% of the time, average +0.11%. Too few outcomes (4/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls up · near put wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.54%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 16 times before; Sensex was up after it 31% of the time, average -0.18%. Too few outcomes (16/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-31

Strongest call writers at 82500, strongest put writers at 82000; weakest call writers at 81900, weakest put writers at 83000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81200 | 3400 | 3400 | 1232.4 | 82132 | 1467.7 | 82432 | +6 | -235.3 | weak |
| Call | 81300 | 8660 | 8660 | 1153.8 | 82156 | 1349.2 | 82454 | +27 | -195.4 | weak |
| Call | 81400 | 5820 | 5820 | 1049.2 | 82144 | 1274.1 | 82449 | +23 | -224.9 | weak |
| Call | 81500 | 21200 | 21032 | 1006.4 | 82158 | 1180.0 | 82506 | +80 | -173.6 | weak |
| Call | 81600 | 15900 | 15900 | 902.9 | 82151 | 1100.0 | 82503 | +76 | -197.1 | weak |
| Call | 81700 | 21100 | 21100 | 831.4 | 82146 | 1011.3 | 82531 | +105 | -179.9 | weak |
| Call | 81800 | 34280 | 34280 | 752.3 | 82138 | 933.2 | 82552 | +126 | -180.9 | weak |
| Call | 81900 | 72900 | 72900 | 686.1 | 82127 | 854.4 | 82586 | +160 | -168.3 | weak |
| Call | 82000 | 239980 | 239956 | 644.6 | 82136 | 780.5 | 82645 | +218 | -135.9 | medium |
| Call | 82100 | 199180 | 199140 | 573.1 | 82132 | 709.0 | 82673 | +247 | -135.9 | medium |
| Call | 82200 | 287320 | 287314 | 533.2 | 82164 | 639.0 | 82733 | +307 | -105.8 | medium |
| Call | 82300 | 259480 | 259480 | 508.6 | 82221 | 571.5 | 82809 | +382 | -63.0 | strong |
| Call | 82400 | 315980 | 315980 | 455.6 | 82212 | 511.9 | 82856 | +429 | -56.3 | strong |
| Call | 82500 | 841880 | 841875 | 492.1 | 82256 | 454.5 | 82992 | +566 | +37.6 | strong |
| Call | 82600 | 279080 | 279080 | 418.0 | 82306 | 401.1 | 83018 | +592 | +16.9 | strong |
| Call | 82700 | 229180 | 229159 | 369.2 | 82287 | 350.6 | 83069 | +643 | +18.6 | strong |
| Call | 82800 | 216480 | 216461 | 363.2 | 82327 | 304.9 | 83163 | +737 | +58.3 | strong |
| Call | 82900 | 190180 | 190176 | 314.9 | 82345 | 264.1 | 83215 | +788 | +50.8 | strong |
| Call | 83000 | 661500 | 661492 | 334.9 | 82383 | 227.1 | 83335 | +908 | +107.8 | strong |
| Call | 83100 | 174420 | 174418 | 240.5 | 82267 | 194.7 | 83340 | +914 | +45.8 | strong |
| Call | 83200 | 170440 | 170438 | 180.1 | 82236 | 165.2 | 83380 | +954 | +15.0 | strong |
| Call | 83300 | 144380 | 144380 | 203.4 | 82304 | 139.3 | 83503 | +1077 | +64.0 | strong |
| Call | 83400 | 159120 | 159119 | 161.7 | 82277 | 117.0 | 83562 | +1135 | +44.7 | strong |
| Call | 83500 | 396400 | 396390 | 231.7 | 82406 | 98.0 | 83732 | +1305 | +133.7 | strong |
| Call | 83600 | 142260 | 142260 | 142.0 | 82321 | 81.6 | 83742 | +1316 | +60.4 | strong |
| Put | 81200 | 140800 | 140800 | 104.2 | 82263 | 63.4 | 81096 | +1331 | +40.8 | strong |
| Put | 81300 | 131140 | 131140 | 120.3 | 82243 | 73.7 | 81180 | +1247 | +46.6 | strong |
| Put | 81400 | 155880 | 155880 | 141.2 | 82219 | 84.0 | 81259 | +1168 | +57.3 | strong |
| Put | 81500 | 417240 | 417176 | 164.3 | 82322 | 98.1 | 81336 | +1091 | +66.2 | strong |
| Put | 81600 | 177800 | 177800 | 188.6 | 82209 | 113.0 | 81411 | +1015 | +75.5 | strong |
| Put | 81700 | 360200 | 360200 | 234.2 | 82186 | 130.1 | 81466 | +961 | +104.2 | strong |
| Put | 81800 | 300020 | 300020 | 230.0 | 82224 | 148.8 | 81570 | +856 | +81.3 | strong |
| Put | 81900 | 414240 | 414240 | 278.5 | 82134 | 172.1 | 81621 | +805 | +106.5 | strong |
| Put | 82000 | 941400 | 941336 | 290.5 | 82270 | 197.3 | 81709 | +717 | +93.2 | strong |
| Put | 82100 | 540680 | 540680 | 314.7 | 82247 | 224.0 | 81785 | +641 | +90.7 | strong |
| Put | 82200 | 539860 | 539860 | 363.8 | 82248 | 255.9 | 81836 | +590 | +107.8 | strong |
| Put | 82300 | 431520 | 431520 | 370.2 | 82338 | 289.3 | 81930 | +497 | +80.9 | strong |
| Put | 82400 | 415720 | 415720 | 391.4 | 82369 | 328.6 | 82009 | +418 | +62.7 | strong |
| Put | 82500 | 778160 | 778155 | 495.1 | 82372 | 372.2 | 82005 | +422 | +122.9 | strong |
| Put | 82600 | 145900 | 145900 | 449.7 | 82456 | 417.3 | 82150 | +276 | +32.4 | medium |
| Put | 82700 | 156640 | 156640 | 521.0 | 82442 | 466.6 | 82179 | +247 | +54.4 | medium |
| Put | 82800 | 85460 | 85460 | 552.9 | 82515 | 523.0 | 82247 | +179 | +29.8 | weak |
| Put | 82900 | 81040 | 81040 | 629.8 | 82457 | 582.8 | 82270 | +156 | +47.1 | weak |
| Put | 83000 | 261780 | 261746 | 656.3 | 82614 | 645.0 | 82344 | +83 | +11.2 | weak |
| Put | 83100 | 39440 | 39440 | 750.0 | 82512 | 709.2 | 82350 | +76 | +40.8 | weak |
| Put | 83200 | 27160 | 27160 | 835.4 | 82445 | 780.8 | 82365 | +62 | +54.7 | weak |
| Put | 83300 | 12300 | 12300 | 866.1 | 82594 | 854.1 | 82434 | -7 | +12.0 | weak |
| Put | 83400 | 8900 | 8900 | 911.0 | 82631 | 936.5 | 82489 | -62 | -25.4 | weak |
| Put | 83500 | 71020 | 70993 | 874.6 | 83000 | 1013.9 | 82625 | -199 | -139.3 | weak |
| Put | 83600 | 5920 | 5920 | 1131.2 | 82667 | 1097.8 | 82469 | -42 | +33.4 | weak |

## Strong vs weak writers, monthly 2027-01-28

Strongest call writers at 84000, strongest put writers at 83000; weakest call writers at -, weakest put writers at -. Covers 55% of near-money call OI and 59% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81500 | 100 | 100 | 2120.0 | 82428 | 2120.0 | 83620 | +1192 | +0.0 | strong |
| Call | 82000 | 5125 | 5125 | 1660.4 | 82200 | 1809.7 | 83660 | +1233 | -149.3 | strong |
| Call | 82100 | 300 | 300 | 1534.0 | 82088 | 1534.0 | 83634 | +1206 | +0.0 | strong |
| Call | 82200 | 700 | 700 | 1540.9 | 82205 | 1662.2 | 83741 | +1313 | -121.3 | strong |
| Call | 82300 | 325 | 275 | 1416.2 | 82088 | 1416.2 | 83716 | +1289 | +0.0 | strong |
| Call | 82400 | 475 | 449 | 1390.1 | 82088 | 1518.9 | 83790 | +1363 | -128.8 | strong |
| Call | 82500 | 3300 | 1266 | 1427.6 | 82266 | 1500.0 | 83928 | +1500 | -72.4 | strong |
| Call | 82600 | 1000 | 976 | 1252.7 | 82093 | 1398.4 | 83853 | +1425 | -145.8 | strong |
| Call | 82700 | 1750 | 1250 | 1213.0 | 82090 | 1269.4 | 83913 | +1485 | -56.4 | strong |
| Call | 82800 | 1150 | 450 | 1160.2 | 82081 | 1139.8 | 83960 | +1533 | +20.3 | strong |
| Call | 82900 | 1075 | 245 | 1143.8 | 82126 | 1206.0 | 84044 | +1616 | -62.2 | strong |
| Call | 83000 | 9950 | 2658 | 1121.4 | 82143 | 1206.8 | 84121 | +1694 | -85.4 | strong |
| Call | 83100 | 1125 | 275 | 1028.3 | 82100 | 1102.4 | 84128 | +1701 | -74.1 | strong |
| Call | 83200 | 1650 | 814 | 964.6 | 82088 | 1164.2 | 84165 | +1737 | -199.6 | strong |
| Call | 83300 | 1250 | 225 | 927.1 | 82088 | 927.1 | 84227 | +1800 | +0.0 | strong |
| Call | 83400 | 750 | 125 | 883.9 | 82088 | 883.9 | 84284 | +1856 | +0.0 | strong |
| Call | 83500 | 2675 | 372 | 892.4 | 82155 | 922.8 | 84392 | +1965 | -30.4 | strong |
| Call | 83600 | 1125 | 225 | 856.2 | 82256 | 873.4 | 84456 | +2029 | -17.1 | strong |
| Put | 81400 | 25 | 25 | 620.4 | 82323 | 620.4 | 80780 | +1648 | +0.0 | strong |
| Put | 81500 | 100 | 100 | 619.8 | 82401 | 610.0 | 80880 | +1547 | +9.8 | strong |
| Put | 81600 | 25 | 25 | 678.9 | 82323 | 678.9 | 80921 | +1506 | +0.0 | strong |
| Put | 81700 | 50 | 50 | 710.6 | 82323 | 710.6 | 80989 | +1438 | +0.0 | strong |
| Put | 81800 | 2125 | 2125 | 827.3 | 82206 | 715.5 | 80973 | +1455 | +111.9 | strong |
| Put | 81900 | 1950 | 1950 | 833.3 | 82261 | 787.9 | 81067 | +1361 | +45.4 | strong |
| Put | 82000 | 5425 | 4454 | 876.8 | 82163 | 770.0 | 81123 | +1304 | +106.8 | strong |
| Put | 82100 | 950 | 950 | 849.6 | 82350 | 864.4 | 81250 | +1177 | -14.8 | strong |
| Put | 82200 | 300 | 275 | 1032.5 | 82088 | 1032.5 | 81167 | +1260 | +0.0 | strong |
| Put | 82300 | 300 | 300 | 999.5 | 82258 | 903.2 | 81300 | +1127 | +96.2 | strong |
| Put | 82400 | 2125 | 1685 | 1093.4 | 82084 | 967.9 | 81307 | +1121 | +125.5 | strong |
| Put | 82500 | 3675 | 1951 | 1032.6 | 82259 | 955.0 | 81467 | +960 | +77.6 | strong |
| Put | 82600 | 125 | 25 | 1231.2 | 82066 | 1231.2 | 81369 | +1059 | +0.0 | strong |
| Put | 82700 | 275 | 225 | 1191.3 | 82212 | 1122.7 | 81509 | +919 | +68.6 | strong |
| Put | 82800 | 500 | 425 | 1174.2 | 82307 | 1151.6 | 81626 | +802 | +22.6 | strong |
| Put | 82900 | 1000 | 950 | 1242.5 | 82265 | 1183.8 | 81657 | +770 | +58.7 | strong |
| Put | 83000 | 14125 | 7875 | 1273.6 | 82335 | 1170.0 | 81726 | +701 | +103.6 | strong |
| Put | 83100 | 975 | 925 | 1259.1 | 82337 | 1267.2 | 81841 | +587 | -8.1 | strong |
| Put | 83200 | 300 | 275 | 1198.5 | 82427 | 1198.5 | 82002 | +426 | +0.0 | strong |
| Put | 83300 | 125 | 42 | 1552.5 | 82088 | 1375.0 | 81747 | +680 | +177.6 | strong |
| Put | 83400 | 450 | 400 | 1434.7 | 82346 | 1329.2 | 81965 | +462 | +105.4 | strong |
| Put | 83500 | 1350 | 479 | 1446.6 | 82417 | 1487.8 | 82053 | +374 | -41.3 | strong |
| Put | 83600 | 125 | 75 | 1695.7 | 82088 | 1695.7 | 81904 | +523 | +0.0 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 43 | 68% | +0.17% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 22 | 52% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 20 | 61% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 19 | 42% | -0.10% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 18 | 44% | -0.07% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · near call wall | 16 | 67% | -0.01% | -0.32 to +0.24% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 15 | 0% | -0.16% | -0.22 to -0.10% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put writing · walls same · mid walls | 14 | 57% | +0.07% | -0.64 to +0.97% | 60% of 5 | no clear direction |
| weekly | PCR down · put and call writing · walls same · mid walls | 12 | 50% | -0.09% | -0.63 to +0.24% | 50% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 12 | 75% | +0.01% | -0.86 to +0.47% | 0% of 4 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 11 | 40% | -0.15% | -1.15 to +0.66% | 67% of 3 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 11 | 44% | +0.07% | -0.21 to +0.69% |  | too few (9/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 11 | 82% | +0.07% | -0.40 to +0.65% | 60% of 5 | up |
| weekly | PCR down · unwinding · walls same · near call wall | 9 | 100% | +0.37% | +0.02 to +0.63% | 50% of 4 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 9 | 50% | -0.13% | -0.53 to +0.26% |  | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 9 | 44% | -0.26% | -0.94 to +0.61% | 0% of 2 | too few (9/10) |
| weekly | PCR up · put writing · walls same · near call wall | 9 | 89% | +0.30% | -0.10 to +1.01% | 25% of 4 | too few (9/10) |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near call wall | 8 | 50% | -0.03% | -0.52 to +1.23% | 33% of 3 | too few (8/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 8 | 88% | +0.44% | -0.05 to +1.05% | 20% of 5 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 8 | 38% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (8/10) |
| weekly | PCR up · put writing · walls up · near put wall | 7 | 57% | +0.13% | -0.33 to +0.80% | 0% of 4 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 7 | 25% | -0.04% | -0.11 to +0.06% | 67% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near call wall | 7 | 60% | +0.04% | -0.52 to +0.72% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 7 | 83% | +0.22% | -0.51 to +0.56% | 100% of 1 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 7 | 43% | +0.16% | -0.22 to +0.89% |  | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 7 | 86% | +0.51% | -0.15 to +1.20% | 33% of 3 | too few (7/10) |
| weekly | PCR down · call writing · walls down · near call wall | 7 | 57% | +0.14% | -1.14 to +1.17% | 67% of 3 | too few (7/10) |
| weekly | PCR up · put writing · walls up · mid walls | 7 | 43% | +0.04% | -0.80 to +1.05% | 100% of 3 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.27% | -0.28 to +1.00% | 0% of 3 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 67% | +0.08% | -0.25 to +0.32% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 5 | 50% | -0.16% | -0.51 to +0.07% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 5 | 40% | +0.14% | -0.31 to +1.08% | 33% of 3 | too few (5/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 5 | 75% | +0.06% | -1.14 to +0.86% |  | too few (4/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 5 | 60% | +0.13% | -0.12 to +0.54% |  | too few (5/10) |
| monthly | PCR up · put writing · walls same · mid walls | 4 | 75% | +0.15% | -0.22 to +0.54% |  | too few (4/10) |
| monthly | PCR up · put writing · walls same · near call wall | 4 | 100% | +0.09% | +0.05 to +0.14% |  | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 4 | 33% | -0.27% | -0.50 to +0.12% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 4 | 25% | -0.03% | -0.21 to +0.26% |  | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 4 | 50% | -0.03% | -0.51 to +0.54% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 4 | 50% | -0.00% | -0.02 to +0.01% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 3 | 33% | +0.17% | -0.12 to +0.62% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls down · near call wall | 3 | 33% | -0.04% | -0.06 to +0.01% | 100% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 3 | 0% | -0.08% | -0.15 to -0.01% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 3 | 50% | -0.05% | -0.37 to +0.27% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 3 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 3 | 67% | +0.13% | -0.20 to +0.44% |  | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 2 | 50% | -0.06% | -0.21 to +0.08% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 2 | 50% | +0.00% | -0.17 to +0.17% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 0% | -0.35% | -0.35 to -0.35% | 100% of 2 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.15% | -0.11 to +0.42% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.74% | +0.40 to +1.09% | 0% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 2 | 100% | +0.39% | +0.24 to +0.53% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 2 | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 2 | 100% | +0.38% | +0.10 to +0.67% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 2 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.57% | +0.54 to +0.61% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · near call wall | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls up · near put wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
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
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 1 | 100% | +0.44% | +0.44 to +0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.11% | +0.11 to +0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · near put wall | 1 | 100% | +0.16% | +0.16 to +0.16% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 33% | -0.26% | -1.17 to +1.33% | 100% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 0% | -0.35% | -0.54 to -0.17% | 100% of 2 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 2 | 0% | -0.54% | -0.54 to -0.54% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 2 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 0% | -0.98% | -1.01 to -0.95% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.45% | -0.45 to -0.45% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.30% | +0.30 to +0.30% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 205 | 54% | +0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 180 | 61% | +0.11% | up |
| intraday | monthly | call writers stronger · weak puts | 78 | 71% | +0.17% | up |
| intraday | weekly | call writers stronger · few weak writers | 55 | 51% | -0.06% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 50 | 54% | +0.14% | no clear direction |
| intraday | monthly | writers even · weak puts | 26 | 52% | +0.08% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 17 | 50% | -0.02% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | weekly | writers even · weak puts | 12 | 80% | +0.13% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers | 8 | 75% | +0.13% | too few (8/10) |
| intraday | weekly | call writers stronger · weak on both sides | 7 | 0% | -0.16% | too few (6/10) |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 17 | 31% | -0.18% | no clear direction |
| day | weekly | writers even · few weak writers | 14 | 33% | -0.34% | no clear direction |
| day | monthly | call writers stronger · weak puts | 6 | 80% | +0.22% | too few (5/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.18% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 2 | 100% | +0.61% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | writers even · weak puts | 1 | 0% | -0.95% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides | 1 |  |  | too few (0/10) |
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
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 40 | 73% | +0.17% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 30 | 75% | +0.26% | up |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.24% | up |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 21 | 83% | +0.13% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 10 | 44% | -0.08% | too few (9/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 9 | 22% | -0.11% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 9 | 38% | -0.12% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 7 | 100% | +0.16% | too few (7/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m down | 6 | 83% | +0.18% | too few (6/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 80% | +0.54% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m down | 5 | 100% | +0.11% | too few (4/10) |
| intraday | monthly | writers even · weak puts · weekly bullish · 125m sideways | 5 | 75% | -0.11% | too few (4/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly bullish · 125m down | 5 | 0% | -0.11% | too few (4/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m down | 4 | 100% | +0.25% | too few (4/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m sideways | 3 | 0% | -0.23% | too few (3/10) |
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
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.51% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 100% | +0.16% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 3 | 50% | -0.19% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.49% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m down | 3 | 50% | -0.19% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 0% | -0.95% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 1 | 100% | +0.30% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.95% | too few (1/10) |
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
