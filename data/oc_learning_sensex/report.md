# Sensex option chain pattern log
Updated 2026-12-29 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 371 snapshots over 28 trading days
- 734 patterns logged; 194 different patterns so far

## Latest read (2026-12-29 12:46:00)

Sensex trend: weekly **bullish**, 125-min **down**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-31 (weekly) | 2.1 | 82000 | 0.775 | 82300 | 82000 | 82500 | ±0.87% (81283-82717) | 14.21 |
| 2027-01-28 (monthly) | 30.1 | 82009 | 0.852 | 83000 | 81000 | 84000 | ±2.94% (79596-84422) | 12.43 |

- **Weekly, last 30 min**: `PCR down · call writing · walls same · near put wall`. Seen 8 times before; Sensex was up after it 62% of the time, average +0.06%. Too few outcomes (8/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 52 times before; Sensex was up after it 51% of the time, average +0.13%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 32 times before; Sensex was up after it 67% of the time, average +0.22%. Too few outcomes (18/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.66%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 1 times before; Sensex was up after it 100% of the time, average +0.41%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls down · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.14%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 9 times before; Sensex was up after it 78% of the time, average +0.18%. Too few outcomes (9/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 7 times before; Sensex was up after it 86% of the time, average +0.24%. Too few outcomes (7/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · few weak writers`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-31

Strongest call writers at 82500, strongest put writers at 80000; weakest call writers at -, weakest put writers at 82500. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 80800 | 820 | 820 | 1531.1 | 82146 | 1723.7 | 82331 | +331 | -192.6 | medium |
| Call | 80900 | 440 | 440 | 1435.9 | 82188 | 1220.0 | 82336 | +336 | +215.9 | medium |
| Call | 81000 | 28320 | 28320 | 1395.0 | 82223 | 1129.8 | 82395 | +395 | +265.3 | strong |
| Call | 81100 | 1840 | 1840 | 1281.2 | 82142 | 1044.0 | 82381 | +381 | +237.2 | strong |
| Call | 81200 | 10140 | 10140 | 1011.5 | 82031 | 954.6 | 82212 | +211 | +56.9 | medium |
| Call | 81300 | 6520 | 6520 | 1099.2 | 82128 | 874.4 | 82399 | +399 | +224.9 | strong |
| Call | 81400 | 9920 | 9920 | 925.8 | 82085 | 799.0 | 82326 | +326 | +126.8 | medium |
| Call | 81500 | 42440 | 42328 | 887.1 | 82144 | 718.0 | 82387 | +387 | +169.1 | strong |
| Call | 81600 | 17080 | 17080 | 844.8 | 82155 | 645.9 | 82445 | +444 | +198.9 | strong |
| Call | 81700 | 52000 | 52000 | 669.9 | 82079 | 581.5 | 82370 | +370 | +88.3 | strong |
| Call | 81800 | 72580 | 72580 | 610.9 | 82093 | 520.1 | 82411 | +411 | +90.8 | strong |
| Call | 81900 | 113360 | 113360 | 569.5 | 82101 | 459.0 | 82470 | +469 | +110.5 | strong |
| Call | 82000 | 599120 | 599103 | 513.1 | 82115 | 402.3 | 82513 | +513 | +110.8 | strong |
| Call | 82100 | 399800 | 399771 | 464.3 | 82111 | 353.6 | 82564 | +564 | +110.7 | strong |
| Call | 82200 | 627580 | 627575 | 450.0 | 82194 | 307.6 | 82650 | +650 | +142.4 | strong |
| Call | 82300 | 584720 | 584720 | 415.1 | 82260 | 265.8 | 82715 | +715 | +149.4 | strong |
| Call | 82400 | 727600 | 727600 | 388.4 | 82303 | 229.2 | 82788 | +788 | +159.2 | strong |
| Call | 82500 | 1686540 | 1686536 | 378.3 | 82265 | 198.0 | 82878 | +878 | +180.3 | strong |
| Call | 82600 | 882460 | 882460 | 342.7 | 82384 | 166.3 | 82943 | +942 | +176.4 | strong |
| Call | 82700 | 753460 | 753443 | 300.9 | 82403 | 142.1 | 83001 | +1001 | +158.9 | strong |
| Call | 82800 | 578180 | 578166 | 272.6 | 82416 | 120.8 | 83073 | +1072 | +151.8 | strong |
| Call | 82900 | 362040 | 362038 | 224.8 | 82377 | 101.8 | 83125 | +1125 | +123.1 | strong |
| Call | 83000 | 1091900 | 1091893 | 256.3 | 82400 | 86.4 | 83256 | +1256 | +169.9 | strong |
| Call | 83100 | 275380 | 275378 | 188.0 | 82394 | 72.2 | 83288 | +1288 | +115.8 | strong |
| Call | 83200 | 290760 | 290759 | 144.2 | 82384 | 60.7 | 83344 | +1344 | +83.5 | strong |
| Put | 80800 | 310500 | 310500 | 41.9 | 82372 | 32.5 | 80758 | +1242 | +9.4 | strong |
| Put | 80900 | 171660 | 171660 | 40.0 | 82405 | 40.1 | 80860 | +1140 | -0.1 | strong |
| Put | 81000 | 538820 | 538819 | 67.1 | 82397 | 50.4 | 80933 | +1067 | +16.7 | strong |
| Put | 81100 | 148780 | 148780 | 62.0 | 82391 | 61.4 | 81038 | +962 | +0.6 | strong |
| Put | 81200 | 215660 | 215660 | 74.5 | 82374 | 75.7 | 81126 | +875 | -1.2 | strong |
| Put | 81300 | 186700 | 186700 | 95.9 | 82284 | 92.5 | 81204 | +796 | +3.4 | strong |
| Put | 81400 | 181960 | 181960 | 100.5 | 82348 | 113.0 | 81300 | +701 | -12.6 | strong |
| Put | 81500 | 444420 | 444377 | 124.2 | 82422 | 135.8 | 81376 | +624 | -11.6 | strong |
| Put | 81600 | 179760 | 179760 | 141.7 | 82346 | 163.2 | 81458 | +542 | -21.5 | strong |
| Put | 81700 | 390280 | 390280 | 199.9 | 82227 | 195.0 | 81500 | +500 | +4.9 | strong |
| Put | 81800 | 376720 | 376720 | 197.3 | 82270 | 230.2 | 81603 | +398 | -32.9 | strong |
| Put | 81900 | 356180 | 356180 | 251.6 | 82183 | 269.4 | 81648 | +352 | -17.8 | medium |
| Put | 82000 | 764280 | 764245 | 238.6 | 82375 | 314.6 | 81761 | +239 | -76.0 | medium |
| Put | 82100 | 425860 | 425860 | 301.4 | 82264 | 366.1 | 81799 | +202 | -64.7 | medium |
| Put | 82200 | 362560 | 362560 | 295.4 | 82375 | 420.1 | 81905 | +96 | -124.8 | weak |
| Put | 82300 | 281580 | 281580 | 282.1 | 82468 | 476.4 | 82018 | -18 | -194.2 | weak |
| Put | 82400 | 274260 | 274260 | 313.5 | 82484 | 540.9 | 82087 | -86 | -227.4 | weak |
| Put | 82500 | 661560 | 661557 | 423.5 | 82441 | 609.7 | 82076 | -76 | -186.2 | weak |
| Put | 82600 | 310680 | 310680 | 360.3 | 82551 | 680.7 | 82240 | -239 | -320.4 | weak |
| Put | 82700 | 214460 | 214460 | 432.0 | 82520 | 756.5 | 82268 | -268 | -324.6 | weak |
| Put | 82800 | 123040 | 123040 | 475.7 | 82553 | 838.4 | 82324 | -324 | -362.7 | weak |
| Put | 82900 | 77760 | 77760 | 562.1 | 82516 | 919.9 | 82338 | -338 | -357.8 | weak |
| Put | 83000 | 219520 | 219501 | 624.1 | 82596 | 1002.5 | 82376 | -376 | -378.3 | weak |
| Put | 83100 | 40180 | 40180 | 694.4 | 82530 | 1097.3 | 82406 | -405 | -402.9 | weak |
| Put | 83200 | 40940 | 40940 | 772.5 | 82496 | 1164.0 | 82428 | -427 | -391.4 | weak |

## Strong vs weak writers, monthly 2027-01-28

Strongest call writers at 84000, strongest put writers at 82000; weakest call writers at -, weakest put writers at 83100. Covers 63% of near-money call OI and 72% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81500 | 175 | 175 | 2030.8 | 82275 | 1911.9 | 83531 | +1522 | +118.9 | strong |
| Call | 82000 | 6300 | 6300 | 1654.4 | 82202 | 1516.0 | 83654 | +1645 | +138.4 | strong |
| Call | 82100 | 300 | 300 | 1534.0 | 82088 | 1534.0 | 83634 | +1625 | +0.0 | strong |
| Call | 82200 | 950 | 950 | 1519.5 | 82170 | 1459.8 | 83720 | +1711 | +59.7 | strong |
| Call | 82300 | 325 | 275 | 1416.2 | 82088 | 1416.2 | 83716 | +1707 | +0.0 | strong |
| Call | 82400 | 700 | 674 | 1413.4 | 82164 | 1263.5 | 83813 | +1804 | +149.9 | strong |
| Call | 82500 | 4375 | 2427 | 1355.7 | 82187 | 1224.5 | 83856 | +1847 | +131.1 | strong |
| Call | 82600 | 1075 | 1051 | 1259.9 | 82111 | 1194.0 | 83860 | +1851 | +65.9 | strong |
| Call | 82700 | 1850 | 1350 | 1226.7 | 82120 | 1397.6 | 83927 | +1918 | -170.9 | strong |
| Call | 82800 | 1200 | 500 | 1157.1 | 82077 | 1076.3 | 83957 | +1948 | +80.7 | strong |
| Call | 82900 | 1150 | 338 | 1154.7 | 82191 | 1078.0 | 84055 | +2046 | +76.7 | strong |
| Call | 83000 | 11300 | 4718 | 1132.8 | 82250 | 991.9 | 84133 | +2124 | +141.0 | strong |
| Call | 83100 | 1150 | 319 | 1042.2 | 82141 | 1117.0 | 84142 | +2133 | -74.7 | strong |
| Call | 83200 | 1400 | 690 | 964.6 | 82088 | 1137.7 | 84165 | +2156 | -173.0 | strong |
| Put | 80800 | 100 | 100 | 502.3 | 82179 | 513.0 | 80298 | +1711 | -10.8 | strong |
| Put | 80900 | 200 | 200 | 544.2 | 82194 | 549.9 | 80356 | +1653 | -5.7 | strong |
| Put | 81000 | 5975 | 2072 | 526.8 | 82327 | 585.0 | 80473 | +1536 | -58.2 | strong |
| Put | 81100 | 400 | 400 | 509.2 | 82396 | 508.3 | 80591 | +1418 | +0.9 | strong |
| Put | 81200 | 425 | 425 | 535.8 | 82384 | 582.3 | 80664 | +1345 | -46.5 | strong |
| Put | 81300 | 275 | 275 | 545.1 | 82445 | 550.6 | 80755 | +1254 | -5.5 | strong |
| Put | 81400 | 250 | 250 | 576.4 | 82361 | 636.0 | 80824 | +1185 | -59.6 | strong |
| Put | 81500 | 175 | 175 | 626.0 | 82389 | 684.9 | 80874 | +1135 | -58.9 | strong |
| Put | 81600 | 50 | 50 | 656.0 | 82474 | 633.2 | 80944 | +1065 | +22.8 | strong |
| Put | 81700 | 100 | 100 | 708.6 | 82264 | 771.2 | 80991 | +1018 | -62.6 | strong |
| Put | 81800 | 2175 | 2175 | 815.1 | 82235 | 825.0 | 80985 | +1024 | -9.9 | strong |
| Put | 81900 | 2625 | 2625 | 796.4 | 82342 | 800.0 | 81104 | +905 | -3.7 | strong |
| Put | 82000 | 5875 | 4937 | 863.0 | 82193 | 897.4 | 81137 | +872 | -34.4 | strong |
| Put | 82100 | 1400 | 1400 | 823.7 | 82415 | 747.4 | 81276 | +733 | +76.3 | strong |
| Put | 82200 | 1275 | 1250 | 878.6 | 82442 | 766.9 | 81321 | +688 | +111.7 | strong |
| Put | 82300 | 1025 | 1025 | 938.7 | 82306 | 1000.0 | 81361 | +648 | -61.3 | strong |
| Put | 82400 | 2100 | 1704 | 1070.1 | 82143 | 987.4 | 81330 | +679 | +82.7 | strong |
| Put | 82500 | 4925 | 3301 | 1051.5 | 82185 | 1116.2 | 81449 | +560 | -64.7 | strong |
| Put | 82600 | 600 | 500 | 1009.5 | 82443 | 1182.8 | 81591 | +418 | -173.3 | strong |
| Put | 82700 | 750 | 700 | 1100.5 | 82371 | 1213.9 | 81600 | +409 | -113.4 | strong |
| Put | 82800 | 600 | 555 | 1181.2 | 82273 | 1187.1 | 81619 | +390 | -6.0 | strong |
| Put | 82900 | 850 | 824 | 1210.9 | 82282 | 1202.3 | 81689 | +320 | +8.6 | medium |
| Put | 83000 | 12350 | 7791 | 1237.6 | 82382 | 1380.9 | 81762 | +247 | -143.3 | medium |
| Put | 83100 | 1775 | 1725 | 1226.4 | 82451 | 1208.9 | 81874 | +135 | +17.5 | weak |
| Put | 83200 | 575 | 551 | 1200.8 | 82530 | 1247.3 | 81999 | +10 | -46.5 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 43 | 68% | +0.17% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 24 | 48% | +0.02% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 21 | 67% | -0.09% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 20 | 40% | -0.10% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 18 | 44% | -0.07% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · near call wall | 16 | 67% | -0.01% | -0.32 to +0.24% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 15 | 0% | -0.16% | -0.22 to -0.10% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put writing · walls same · mid walls | 14 | 57% | +0.08% | -0.64 to +0.97% | 60% of 5 | no clear direction |
| weekly | PCR down · put and call writing · walls same · mid walls | 12 | 50% | -0.08% | -0.63 to +0.24% | 50% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 12 | 75% | +0.01% | -0.86 to +0.47% | 0% of 4 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 11 | 40% | -0.15% | -1.15 to +0.66% | 67% of 3 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 11 | 44% | +0.07% | -0.21 to +0.69% |  | too few (9/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 11 | 82% | +0.08% | -0.40 to +0.65% | 60% of 5 | up |
| weekly | PCR down · call writing · walls same · near put wall | 9 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 9 | 50% | -0.11% | -0.53 to +0.26% |  | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 9 | 44% | -0.25% | -0.94 to +0.61% | 0% of 2 | too few (9/10) |
| weekly | PCR down · call writing · walls same · near call wall | 9 | 44% | -0.07% | -0.52 to +1.23% | 33% of 3 | too few (9/10) |
| weekly | PCR up · put writing · walls same · near call wall | 9 | 89% | +0.32% | -0.10 to +1.01% | 25% of 4 | too few (9/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 9 | 78% | +0.32% | -0.63 to +1.05% | 20% of 5 | too few (9/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 9 | 100% | +0.37% | +0.02 to +0.63% | 50% of 4 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 8 | 38% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls down · near call wall | 8 | 50% | +0.06% | -1.14 to +1.17% | 67% of 3 | too few (8/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 7 | 25% | -0.04% | -0.11 to +0.06% | 67% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near call wall | 7 | 60% | +0.04% | -0.52 to +0.72% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 7 | 43% | +0.16% | -0.22 to +0.89% |  | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 7 | 83% | +0.22% | -0.51 to +0.56% | 100% of 1 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put writing · walls up · near put wall | 7 | 57% | +0.13% | -0.33 to +0.80% | 0% of 4 | too few (7/10) |
| weekly | PCR up · put writing · walls up · mid walls | 7 | 43% | +0.04% | -0.80 to +1.05% | 100% of 3 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 7 | 86% | +0.51% | -0.15 to +1.20% | 33% of 3 | too few (7/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.27% | -0.28 to +1.00% | 0% of 3 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 6 | 67% | -0.08% | -0.70 to +0.25% |  | too few (6/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 6 | 20% | -0.37% | -0.62 to +0.23% |  | too few (5/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 6 | 50% | +0.06% | -0.28 to +0.54% |  | too few (6/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 5 | 75% | +0.09% | -1.14 to +0.86% |  | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 75% | +0.09% | -0.25 to +0.32% | 50% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 5 | 50% | -0.16% | -0.51 to +0.07% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 5 | 60% | +0.16% | -0.31 to +1.08% | 33% of 3 | too few (5/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 4 | 50% | -0.03% | -0.51 to +0.54% | 50% of 2 | too few (4/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 4 | 50% | +0.05% | -0.02 to +0.13% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 4 | 100% | +0.09% | +0.05 to +0.14% |  | too few (4/10) |
| monthly | PCR up · put writing · walls same · mid walls | 4 | 75% | +0.15% | -0.22 to +0.54% |  | too few (4/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 4 | 25% | -0.03% | -0.21 to +0.26% |  | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 3 | 67% | +0.16% | -0.09 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 3 | 33% | -0.36% | -0.75 to +0.28% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 3 | 50% | -0.05% | -0.37 to +0.27% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 3 | 33% | +0.17% | -0.12 to +0.62% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 3 | 0% | -0.08% | -0.15 to -0.01% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls down · near call wall | 3 | 33% | -0.00% | -0.06 to +0.12% | 100% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 3 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 3 | 67% | +0.17% | -0.20 to +0.55% |  | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.05% | -0.22 to +0.11% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 2 | 100% | +0.44% | +0.21 to +0.67% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 2 | 50% | -0.03% | -0.07 to +0.02% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 2 | 50% | +0.00% | -0.17 to +0.17% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 2 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 2 | 50% | -0.06% | -0.21 to +0.08% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.80% | +0.51 to +1.09% | 0% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.15% | -0.11 to +0.42% | 50% of 2 | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.57% | +0.54 to +0.61% |  | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 0% | -0.35% | -0.35 to -0.35% | 100% of 2 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 2 | 100% | +0.39% | +0.24 to +0.53% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · near call wall | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls up · near put wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near put wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 1 | 100% | +0.44% | +0.44 to +0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.11% | +0.11 to +0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · near put wall | 1 | 100% | +0.16% | +0.16 to +0.16% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 33% | -0.26% | -1.17 to +1.33% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 2 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 0% | -0.98% | -1.01 to -0.95% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 0% | -0.35% | -0.54 to -0.17% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 2 | 50% | -0.08% | -0.62 to +0.46% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.45% | -0.45 to -0.45% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 213 | 53% | +0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers | 187 | 61% | +0.09% | up |
| intraday | monthly | call writers stronger · weak puts | 78 | 71% | +0.17% | up |
| intraday | weekly | call writers stronger · few weak writers | 55 | 51% | -0.06% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 53 | 51% | +0.13% | no clear direction |
| intraday | monthly | writers even · weak puts | 26 | 52% | +0.08% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 17 | 50% | -0.02% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | weekly | writers even · weak puts | 12 | 80% | +0.13% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers | 10 | 78% | +0.18% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak on both sides | 7 | 0% | -0.16% | too few (6/10) |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 17 | 29% | -0.21% | no clear direction |
| day | weekly | writers even · few weak writers | 14 | 31% | -0.36% | no clear direction |
| day | monthly | call writers stronger · weak puts | 6 | 80% | +0.22% | too few (5/10) |
| day | weekly | call writers stronger · weak puts | 3 | 100% | +0.66% | too few (2/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.18% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · few weak writers | 1 |  |  | too few (0/10) |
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
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 40 | 73% | +0.18% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 33 | 67% | +0.22% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.24% | up |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 22 | 90% | +0.18% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 16 | 29% | -0.26% | no clear direction |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 9 | 22% | -0.11% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 9 | 38% | -0.12% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m down | 8 | 86% | +0.24% | too few (7/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m down | 7 | 86% | +0.10% | too few (7/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 7 | 0% | -0.57% | too few (5/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 7 | 100% | +0.16% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 80% | +0.54% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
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
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 2 | 0% | -0.53% | too few (2/10) |
| day | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 2 | 100% | +0.41% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m down | 2 | 50% | -0.19% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 2 | 0% | -0.78% | too few (2/10) |
| day | monthly | call writers stronger · few weak writers · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 0% | -0.95% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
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
