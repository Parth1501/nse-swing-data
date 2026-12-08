# Sensex option chain pattern log
Updated 2026-12-08 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 157 snapshots over 13 trading days
- 309 patterns logged; 116 different patterns so far

## Latest read (2026-12-08 09:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 2.2 | 84671 | 1.017 | 84400 | 84000 | 88000 | ±1.06% (83777-85566) | 16.89 |
| 2026-12-31 (monthly) | 23.2 | 84674 | 0.934 | 84300 | 84000 | 85000 | ±2.74% (82356-86992) | 13.46 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls up · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.61%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 90 times before; Sensex was up after it 75% of the time, average +0.24%. History points to a bull call debit spread, ATM to about the call wall 88000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 49 times before; Sensex was up after it 64% of the time, average +0.09%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 40% of the time, average -0.16%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 50% of the time, average -0.65%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR down · put and call writing · walls up · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 106 times before; Sensex was up after it 67% of the time, average +0.14%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 65 times before; Sensex was up after it 66% of the time, average +0.05%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls up · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 9 times before; Sensex was up after it 44% of the time, average -0.12%. Too few outcomes (9/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 6 times before; Sensex was up after it 50% of the time, average -0.30%. Too few outcomes (6/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 84000, weakest put writers at 85600. Covers 64% of near-money call OI and 66% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83500 | 146400 | 22128 | 798.9 | 83828 | 1288.1 | 84299 | -372 | -489.2 | weak |
| Call | 83600 | 76620 | 17948 | 734.4 | 83817 | 1200.7 | 84334 | -337 | -466.3 | weak |
| Call | 83700 | 66140 | 19812 | 684.9 | 83839 | 1122.3 | 84385 | -286 | -437.4 | weak |
| Call | 83800 | 77300 | 33364 | 617.7 | 83816 | 1042.0 | 84418 | -254 | -424.3 | weak |
| Call | 83900 | 100140 | 70569 | 581.1 | 83857 | 962.9 | 84481 | -190 | -381.7 | weak |
| Call | 84000 | 486480 | 288287 | 572.9 | 83931 | 888.1 | 84573 | -98 | -315.3 | weak |
| Call | 84100 | 141760 | 76093 | 558.9 | 83994 | 814.9 | 84659 | -12 | -256.0 | weak |
| Call | 84200 | 157140 | 100078 | 486.9 | 83955 | 744.5 | 84687 | +16 | -257.6 | weak |
| Call | 84300 | 190020 | 120764 | 497.9 | 84127 | 680.0 | 84798 | +127 | -182.1 | weak |
| Call | 84400 | 318520 | 273607 | 536.2 | 84409 | 615.5 | 84936 | +265 | -79.3 | medium |
| Call | 84500 | 880620 | 734646 | 492.4 | 84451 | 553.1 | 84992 | +321 | -60.7 | medium |
| Call | 84600 | 484260 | 453520 | 470.1 | 84557 | 497.9 | 85070 | +399 | -27.8 | strong |
| Call | 84700 | 373680 | 334033 | 406.1 | 84493 | 444.9 | 85106 | +435 | -38.9 | strong |
| Call | 84800 | 308180 | 227619 | 340.7 | 84407 | 394.7 | 85141 | +469 | -54.0 | strong |
| Call | 84900 | 221740 | 165550 | 320.7 | 84515 | 350.4 | 85221 | +549 | -29.7 | strong |
| Call | 85000 | 765680 | 531191 | 254.5 | 84307 | 309.4 | 85254 | +583 | -54.9 | strong |
| Call | 85100 | 195200 | 160482 | 242.9 | 84464 | 269.8 | 85343 | +672 | -26.9 | strong |
| Call | 85200 | 251000 | 208481 | 204.8 | 84427 | 233.7 | 85405 | +733 | -28.9 | strong |
| Call | 85300 | 187580 | 139911 | 170.4 | 84363 | 202.6 | 85470 | +799 | -32.2 | strong |
| Call | 85400 | 127560 | 84422 | 130.5 | 84170 | 174.3 | 85530 | +859 | -43.9 | strong |
| Call | 85500 | 420000 | 252011 | 106.8 | 84079 | 149.2 | 85607 | +936 | -42.3 | strong |
| Call | 85600 | 156380 | 107688 | 104.4 | 84265 | 127.0 | 85704 | +1033 | -22.6 | strong |
| Call | 85700 | 190200 | 129889 | 95.3 | 84370 | 107.5 | 85795 | +1124 | -12.2 | strong |
| Call | 85800 | 205400 | 139230 | 79.0 | 84314 | 89.7 | 85879 | +1208 | -10.6 | strong |
| Call | 85900 | 170620 | 99902 | 61.9 | 84147 | 75.9 | 85962 | +1291 | -14.0 | strong |
| Put | 83500 | 782620 | 381937 | 240.4 | 84243 | 100.2 | 83260 | +1412 | +140.2 | strong |
| Put | 83600 | 355040 | 159099 | 304.8 | 84081 | 114.4 | 83295 | +1376 | +190.4 | strong |
| Put | 83700 | 348640 | 169453 | 323.4 | 84170 | 130.8 | 83377 | +1295 | +192.6 | strong |
| Put | 83800 | 429180 | 291054 | 346.9 | 84182 | 149.4 | 83453 | +1218 | +197.5 | strong |
| Put | 83900 | 375340 | 257540 | 408.4 | 84129 | 170.3 | 83492 | +1180 | +238.0 | strong |
| Put | 84000 | 1125560 | 885432 | 384.3 | 84240 | 195.0 | 83616 | +1056 | +189.3 | strong |
| Put | 84100 | 345780 | 293424 | 391.7 | 84303 | 220.9 | 83708 | +963 | +170.8 | strong |
| Put | 84200 | 309720 | 255500 | 405.3 | 84332 | 251.4 | 83795 | +877 | +153.9 | strong |
| Put | 84300 | 310060 | 286240 | 364.6 | 84499 | 283.8 | 83935 | +736 | +80.8 | strong |
| Put | 84400 | 383460 | 357353 | 376.8 | 84558 | 320.9 | 84023 | +648 | +56.0 | strong |
| Put | 84500 | 736360 | 690337 | 393.9 | 84611 | 359.8 | 84106 | +565 | +34.2 | strong |
| Put | 84600 | 351640 | 340737 | 421.8 | 84641 | 403.4 | 84178 | +493 | +18.4 | strong |
| Put | 84700 | 166080 | 157086 | 479.6 | 84626 | 449.9 | 84220 | +451 | +29.7 | strong |
| Put | 84800 | 88220 | 81460 | 534.8 | 84619 | 499.9 | 84265 | +406 | +34.9 | strong |
| Put | 84900 | 38240 | 33283 | 600.0 | 84609 | 557.0 | 84300 | +371 | +43.0 | medium |
| Put | 85000 | 146500 | 117407 | 729.0 | 84513 | 615.0 | 84271 | +400 | +114.0 | strong |
| Put | 85100 | 35820 | 33584 | 710.2 | 84621 | 675.2 | 84390 | +282 | +34.9 | medium |
| Put | 85200 | 16840 | 14938 | 835.3 | 84554 | 741.2 | 84365 | +307 | +94.1 | medium |
| Put | 85300 | 11000 | 5226 | 874.6 | 84588 | 813.2 | 84425 | +246 | +61.4 | medium |
| Put | 85400 | 7140 | 4904 | 952.2 | 84572 | 880.3 | 84448 | +224 | +72.0 | medium |
| Put | 85500 | 28300 | 13995 | 1161.1 | 84414 | 958.0 | 84339 | +332 | +203.0 | medium |
| Put | 85600 | 3000 | 2372 | 1094.7 | 84601 | 1039.3 | 84505 | +166 | +55.4 | weak |
| Put | 85700 | 1100 | 519 | 1188.6 | 84601 | 1137.8 | 84511 | +160 | +50.9 | weak |
| Put | 85800 | 1440 | 620 | 1220.0 | 84671 | 1220.0 | 84580 | +91 | +0.0 | weak |
| Put | 85900 | 820 | 335 | 1588.2 | 84298 | 1323.3 | 84312 | +360 | +264.9 | medium |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 83100, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83500 | 15100 | 15055 | 1911.8 | 83821 | 2062.0 | 85412 | +738 | -150.2 | strong |
| Call | 83600 | 840 | 840 | 1704.2 | 83611 | 1800.0 | 85304 | +630 | -95.8 | strong |
| Call | 83700 | 1100 | 1100 | 1561.7 | 83545 | 1816.0 | 85262 | +588 | -254.3 | strong |
| Call | 83800 | 680 | 680 | 1472.3 | 83474 | 1590.0 | 85272 | +599 | -117.7 | strong |
| Call | 83900 | 1540 | 1531 | 1507.8 | 83755 | 1794.3 | 85408 | +734 | -286.4 | strong |
| Call | 84000 | 54640 | 54640 | 1540.6 | 83877 | 1800.0 | 85541 | +867 | -259.4 | strong |
| Call | 84100 | 1360 | 1360 | 1525.9 | 84032 | 1693.0 | 85626 | +952 | -167.1 | strong |
| Call | 84200 | 2180 | 2177 | 1594.9 | 84154 | 1525.3 | 85795 | +1121 | +69.6 | strong |
| Call | 84300 | 780 | 780 | 1381.2 | 83947 | 1567.5 | 85681 | +1008 | -186.2 | strong |
| Call | 84400 | 920 | 920 | 1346.3 | 83821 | 1207.9 | 85746 | +1073 | +138.4 | strong |
| Call | 84500 | 47660 | 47660 | 1340.3 | 83872 | 1467.2 | 85840 | +1167 | -126.9 | strong |
| Call | 84600 | 6160 | 6160 | 1480.8 | 84369 | 1285.0 | 86081 | +1407 | +195.8 | strong |
| Call | 84700 | 980 | 980 | 1224.6 | 84108 | 1333.8 | 85925 | +1251 | -109.3 | strong |
| Call | 84800 | 1080 | 1080 | 1281.8 | 84378 | 1298.1 | 86082 | +1408 | -16.3 | strong |
| Call | 84900 | 1420 | 1420 | 1167.4 | 84240 | 1224.0 | 86067 | +1394 | -56.6 | strong |
| Call | 85000 | 37480 | 37480 | 1139.5 | 83938 | 1189.3 | 86140 | +1466 | -49.9 | strong |
| Call | 85100 | 680 | 680 | 976.0 | 83806 | 1123.0 | 86076 | +1402 | -147.1 | strong |
| Call | 85200 | 580 | 580 | 1013.7 | 83792 | 1065.3 | 86214 | +1540 | -51.6 | strong |
| Call | 85300 | 680 | 680 | 867.7 | 83756 | 915.1 | 86168 | +1494 | -47.4 | strong |
| Call | 85400 | 720 | 720 | 870.9 | 83618 | 891.5 | 86271 | +1597 | -20.7 | strong |
| Call | 85500 | 4100 | 4100 | 889.4 | 84011 | 939.6 | 86389 | +1716 | -50.3 | strong |
| Call | 85600 | 220 | 220 | 757.6 | 83637 | 812.5 | 86358 | +1684 | -55.0 | strong |
| Call | 85700 | 600 | 600 | 747.8 | 83765 | 842.7 | 86448 | +1774 | -94.9 | strong |
| Call | 85800 | 1280 | 1280 | 667.3 | 83457 | 699.0 | 86467 | +1794 | -31.7 | strong |
| Call | 85900 | 1540 | 1540 | 767.1 | 83498 | 599.6 | 86667 | +1993 | +167.5 | strong |
| Put | 83500 | 17680 | 17504 | 1042.8 | 83919 | 580.0 | 82457 | +2217 | +462.9 | strong |
| Put | 83600 | 920 | 920 | 1114.5 | 83736 | 749.8 | 82486 | +2188 | +364.7 | strong |
| Put | 83700 | 800 | 800 | 1295.1 | 83540 | 763.7 | 82405 | +2269 | +531.4 | strong |
| Put | 83800 | 760 | 760 | 1177.5 | 83866 | 808.1 | 82622 | +2051 | +369.4 | strong |
| Put | 83900 | 1080 | 1077 | 1099.5 | 83867 | 718.0 | 82801 | +1873 | +381.5 | strong |
| Put | 84000 | 51660 | 51660 | 1215.8 | 83915 | 720.8 | 82784 | +1890 | +495.0 | strong |
| Put | 84100 | 1560 | 1560 | 1236.4 | 84015 | 759.5 | 82864 | +1810 | +476.9 | strong |
| Put | 84200 | 1180 | 1180 | 1283.9 | 84011 | 943.8 | 82916 | +1758 | +340.1 | strong |
| Put | 84300 | 1180 | 1180 | 1413.8 | 83980 | 850.5 | 82886 | +1788 | +563.2 | strong |
| Put | 84400 | 1420 | 1420 | 1490.8 | 83891 | 904.4 | 82909 | +1764 | +586.4 | strong |
| Put | 84500 | 49420 | 49420 | 1481.1 | 83947 | 910.8 | 83019 | +1655 | +570.4 | strong |
| Put | 84600 | 5820 | 5820 | 1290.9 | 84372 | 1112.4 | 83309 | +1365 | +178.5 | strong |
| Put | 84700 | 960 | 960 | 1423.8 | 84213 | 984.0 | 83276 | +1398 | +439.8 | strong |
| Put | 84800 | 1340 | 1340 | 1444.6 | 84240 | 1028.9 | 83355 | +1318 | +415.7 | strong |
| Put | 84900 | 1240 | 1240 | 1613.8 | 84012 | 1072.7 | 83286 | +1388 | +541.1 | strong |
| Put | 85000 | 28040 | 28040 | 1685.5 | 84021 | 1119.2 | 83314 | +1359 | +566.3 | strong |
| Put | 85100 | 820 | 820 | 1693.4 | 84160 | 1177.8 | 83407 | +1267 | +515.6 | strong |
| Put | 85200 | 740 | 740 | 1866.1 | 83994 | 1221.5 | 83334 | +1340 | +644.6 | strong |
| Put | 85300 | 1320 | 1320 | 1961.8 | 83915 | 1781.5 | 83338 | +1336 | +180.3 | strong |
| Put | 85400 | 520 | 520 | 1969.3 | 83848 | 1564.9 | 83431 | +1243 | +404.4 | strong |
| Put | 85500 | 1820 | 1820 | 2132.1 | 83767 | 1385.9 | 83368 | +1306 | +746.2 | strong |
| Put | 85600 | 840 | 840 | 2077.2 | 84179 | 1594.1 | 83523 | +1151 | +483.1 | strong |
| Put | 85700 | 940 | 940 | 2098.6 | 84213 | 2386.0 | 83601 | +1072 | -287.4 | strong |
| Put | 85800 | 1040 | 1040 | 2094.7 | 84242 | 1765.5 | 83705 | +968 | +329.2 | strong |
| Put | 85900 | 1140 | 1140 | 2178.6 | 84342 | 1727.3 | 83721 | +952 | +451.3 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 14 | 69% | -0.07% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 11 | 64% | +0.33% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put writing · walls same · near put wall | 7 | 100% | +0.20% | +0.03 to +0.47% | 0% of 2 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls same · mid walls | 6 | 50% | +0.01% | -0.70 to +0.77% | 50% of 2 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 5 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 3 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 2 | 100% | +0.57% | +0.34 to +0.80% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +0.23% | +0.23 to +0.23% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 107 | 67% | +0.14% | up |
| intraday | weekly | writers even · few weak writers | 91 | 75% | +0.24% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 42% | -0.14% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 5 | 67% | +0.11% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 3 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 10 | 44% | -0.12% | too few (9/10) |
| day | weekly | writers even · few weak writers | 7 | 40% | -0.16% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 100% | +0.23% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 66 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 50 | 64% | +0.09% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 40 | 96% | +0.53% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 37 | 74% | +0.33% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 16 | 53% | +0.03% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.09% | too few (5/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.47% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 3 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 50% | -0.30% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 50% | -0.65% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.23% | too few (1/10) |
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
