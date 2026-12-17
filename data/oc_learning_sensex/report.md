# Sensex option chain pattern log
Updated 2026-12-17 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 263 snapshots over 20 trading days
- 520 patterns logged; 162 different patterns so far

## Latest read (2026-12-17 14:46:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 0.0 | 83610 | 1.08 | 83600 | 83500 | 83700 | ±0.12% (83509-83710) | 16.22 |
| 2026-12-31 (monthly) | 14.0 | 83610 | 0.916 | 84400 | 80000 | 85000 | ±2.08% (81871-85348) | 13.14 |

- **Weekly, last 30 min**: `PCR down · call writing · walls same · mid walls`. Seen 16 times before; Sensex was up after it 44% of the time, average -0.12%. Too few outcomes (16/20) to trade on.
  - Writers: `writers even · weak on both sides`. Seen 10 times before; Sensex was up after it 67% of the time, average +0.13%. Too few outcomes (9/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 7 times before; Sensex was up after it 57% of the time, average +0.16%. Too few outcomes (7/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls same · mid walls`. Seen 2 times before; Sensex was up after it 50% of the time, average +0.08%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · weak on both sides`. Seen 1 times before; Sensex was up after it 0% of the time, average -1.17%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · put writing · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 24 times before; Sensex was up after it 86% of the time, average +0.29%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 18 times before; Sensex was up after it 100% of the time, average +0.26%. Too few outcomes (16/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls down · near call wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.91%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.71%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 2 times before; Sensex was up after it 100% of the time, average +0.71%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 84000, strongest put writers at 83000; weakest call writers at 83700, weakest put writers at 83500. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82400 | 17700 | 17700 | 896.8 | 83275 | 1201.9 | 83297 | -313 | -305.1 | weak |
| Call | 82500 | 36140 | 35505 | 707.3 | 83182 | 1107.6 | 83207 | -402 | -400.3 | weak |
| Call | 82600 | 28400 | 28400 | 613.2 | 83186 | 1004.9 | 83213 | -396 | -391.7 | weak |
| Call | 82700 | 60220 | 60210 | 468.1 | 83117 | 908.1 | 83168 | -441 | -440.0 | weak |
| Call | 82800 | 65380 | 65380 | 364.8 | 83095 | 803.6 | 83165 | -445 | -438.8 | weak |
| Call | 82900 | 109500 | 109500 | 334.3 | 83150 | 708.9 | 83234 | -375 | -374.6 | weak |
| Call | 83000 | 404540 | 403357 | 244.1 | 83116 | 607.5 | 83244 | -365 | -363.4 | weak |
| Call | 83100 | 410300 | 410281 | 171.0 | 83097 | 506.8 | 83271 | -338 | -335.8 | weak |
| Call | 83200 | 501540 | 501522 | 164.0 | 83177 | 408.9 | 83364 | -246 | -244.8 | weak |
| Call | 83300 | 785960 | 785884 | 146.1 | 83253 | 309.9 | 83446 | -163 | -163.8 | weak |
| Call | 83400 | 1445960 | 1445796 | 126.4 | 83322 | 211.3 | 83526 | -83 | -85.0 | weak |
| Call | 83500 | 4207980 | 4207289 | 95.1 | 83348 | 122.0 | 83595 | -14 | -26.9 | weak |
| Call | 83600 | 8528120 | 8527777 | 75.5 | 83445 | 53.2 | 83675 | +66 | +22.3 | weak |
| Call | 83700 | 10275460 | 10275059 | 53.7 | 83454 | 17.7 | 83754 | +144 | +36.0 | weak |
| Call | 83800 | 7640240 | 7639151 | 55.2 | 83418 | 5.9 | 83855 | +246 | +49.4 | medium |
| Call | 83900 | 3560100 | 3557920 | 80.7 | 83378 | 2.6 | 83981 | +371 | +78.1 | medium |
| Call | 84000 | 6446060 | 6415171 | 84.2 | 83351 | 1.8 | 84084 | +475 | +82.4 | strong |
| Call | 84100 | 2559180 | 2554228 | 81.1 | 83468 | 1.3 | 84181 | +572 | +79.8 | strong |
| Call | 84200 | 2773720 | 2772013 | 80.1 | 83407 | 0.9 | 84280 | +671 | +79.2 | strong |
| Call | 84300 | 1906660 | 1904779 | 87.2 | 83485 | 0.9 | 84387 | +778 | +86.3 | strong |
| Call | 84400 | 1557340 | 1554815 | 76.4 | 83490 | 0.9 | 84476 | +867 | +75.5 | strong |
| Call | 84500 | 3410020 | 3373867 | 130.0 | 83640 | 0.8 | 84630 | +1020 | +129.2 | strong |
| Call | 84600 | 1245520 | 1237716 | 140.2 | 83685 | 0.7 | 84740 | +1131 | +139.5 | strong |
| Call | 84700 | 1197640 | 1188934 | 142.2 | 83773 | 0.6 | 84842 | +1233 | +141.6 | strong |
| Call | 84800 | 1186360 | 1180717 | 103.5 | 83726 | 0.6 | 84904 | +1294 | +103.0 | strong |
| Put | 82400 | 1096240 | 1094144 | 19.3 | 83315 | 1.1 | 82381 | +1229 | +18.2 | strong |
| Put | 82500 | 2290560 | 2261123 | 25.6 | 83343 | 1.0 | 82474 | +1135 | +24.6 | strong |
| Put | 82600 | 1266320 | 1264451 | 31.9 | 83297 | 1.1 | 82568 | +1041 | +30.8 | strong |
| Put | 82700 | 1797200 | 1794034 | 43.1 | 83279 | 1.1 | 82657 | +953 | +42.0 | strong |
| Put | 82800 | 2428160 | 2425311 | 54.3 | 83293 | 1.1 | 82746 | +864 | +53.1 | strong |
| Put | 82900 | 2730540 | 2728750 | 71.3 | 83252 | 1.3 | 82829 | +781 | +70.0 | strong |
| Put | 83000 | 6488460 | 6456924 | 81.5 | 83351 | 1.6 | 82919 | +691 | +79.8 | strong |
| Put | 83100 | 3779780 | 3777910 | 120.4 | 83293 | 1.8 | 82980 | +630 | +118.6 | strong |
| Put | 83200 | 4156400 | 4155331 | 103.5 | 83385 | 2.1 | 83097 | +513 | +101.3 | strong |
| Put | 83300 | 6039720 | 6037432 | 96.9 | 83456 | 2.9 | 83203 | +406 | +94.0 | strong |
| Put | 83400 | 9799400 | 9796771 | 75.8 | 83525 | 5.5 | 83324 | +285 | +70.2 | medium |
| Put | 83500 | 13404520 | 13397935 | 67.0 | 83581 | 16.1 | 83433 | +177 | +50.9 | weak |
| Put | 83600 | 6907700 | 6906522 | 93.0 | 83591 | 47.5 | 83507 | +103 | +45.4 | weak |
| Put | 83700 | 2037040 | 2036277 | 174.5 | 83596 | 112.9 | 83526 | +84 | +61.6 | weak |
| Put | 83800 | 722860 | 721600 | 291.3 | 83603 | 199.9 | 83509 | +101 | +91.4 | weak |
| Put | 83900 | 279380 | 278357 | 341.4 | 83694 | 297.9 | 83559 | +51 | +43.5 | weak |
| Put | 84000 | 712140 | 702795 | 423.1 | 83692 | 395.0 | 83577 | +33 | +28.1 | weak |
| Put | 84100 | 92080 | 91201 | 474.5 | 83808 | 497.2 | 83626 | -16 | -22.8 | weak |
| Put | 84200 | 142120 | 140842 | 536.9 | 83901 | 597.6 | 83663 | -54 | -60.7 | weak |
| Put | 84300 | 83240 | 81104 | 493.5 | 84251 | 695.6 | 83806 | -197 | -202.1 | weak |
| Put | 84400 | 61860 | 61066 | 528.5 | 84294 | 794.0 | 83871 | -262 | -265.4 | weak |
| Put | 84500 | 186940 | 179733 | 442.0 | 84526 | 893.4 | 84058 | -448 | -451.3 | weak |
| Put | 84600 | 107920 | 104518 | 501.4 | 84518 | 994.9 | 84099 | -489 | -493.6 | weak |
| Put | 84700 | 109980 | 107159 | 527.8 | 84568 | 1097.6 | 84172 | -563 | -569.8 | weak |
| Put | 84800 | 82740 | 80421 | 611.0 | 84526 | 1196.5 | 84189 | -579 | -585.5 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82400 | 180 | 180 | 1979.0 | 83081 | 1974.8 | 84379 | +770 | +4.2 | strong |
| Call | 82500 | 960 | 943 | 2280.1 | 83611 | 1740.4 | 84780 | +1171 | +539.7 | strong |
| Call | 82600 | 140 | 140 | 1727.8 | 82536 | 1423.8 | 84328 | +718 | +304.0 | strong |
| Call | 82700 | 420 | 201 | 1817.2 | 83006 | 1337.7 | 84517 | +908 | +479.5 | strong |
| Call | 82800 | 1880 | 1824 | 2110.7 | 83599 | 1325.0 | 84911 | +1301 | +785.7 | strong |
| Call | 82900 | 480 | 462 | 1468.6 | 83041 | 1306.8 | 84369 | +759 | +161.8 | strong |
| Call | 83000 | 10780 | 10758 | 1638.4 | 83607 | 1408.0 | 84638 | +1029 | +230.3 | strong |
| Call | 83100 | 840 | 819 | 1413.3 | 83004 | 1354.7 | 84513 | +904 | +58.6 | strong |
| Call | 83200 | 820 | 779 | 1227.7 | 83065 | 1257.8 | 84428 | +818 | -30.0 | strong |
| Call | 83300 | 620 | 620 | 1514.1 | 83341 | 1220.0 | 84814 | +1205 | +294.1 | strong |
| Call | 83400 | 1440 | 1437 | 1398.1 | 83434 | 1162.8 | 84798 | +1189 | +235.3 | strong |
| Call | 83500 | 21440 | 21407 | 1518.2 | 83635 | 1090.5 | 85018 | +1409 | +427.7 | strong |
| Call | 83600 | 2480 | 2480 | 1219.7 | 83563 | 1025.0 | 84820 | +1210 | +194.7 | strong |
| Call | 83700 | 2960 | 2960 | 1195.8 | 83626 | 981.5 | 84896 | +1286 | +214.4 | strong |
| Call | 83800 | 2780 | 2780 | 1111.3 | 83694 | 930.4 | 84911 | +1302 | +180.9 | strong |
| Call | 83900 | 2020 | 2017 | 1242.5 | 83822 | 875.5 | 85143 | +1533 | +367.0 | strong |
| Call | 84000 | 67660 | 67660 | 1207.0 | 83705 | 811.5 | 85207 | +1597 | +395.5 | strong |
| Call | 84100 | 3240 | 3240 | 1135.8 | 83930 | 772.9 | 85236 | +1626 | +362.9 | strong |
| Call | 84200 | 3540 | 3538 | 1243.1 | 83949 | 715.0 | 85443 | +1834 | +528.1 | strong |
| Call | 84300 | 1720 | 1720 | 1067.0 | 83966 | 671.5 | 85367 | +1757 | +395.5 | strong |
| Call | 84400 | 2200 | 2200 | 1067.5 | 84016 | 625.0 | 85468 | +1858 | +442.5 | strong |
| Call | 84500 | 54860 | 54860 | 1196.2 | 83952 | 588.9 | 85696 | +2087 | +607.3 | strong |
| Call | 84600 | 7020 | 7020 | 1271.2 | 84259 | 514.1 | 85871 | +2262 | +757.1 | strong |
| Call | 84700 | 2660 | 2660 | 1006.6 | 84233 | 522.0 | 85707 | +2097 | +484.6 | strong |
| Call | 84800 | 2380 | 2380 | 932.7 | 84103 | 466.5 | 85733 | +2123 | +466.2 | strong |
| Put | 82400 | 1580 | 1580 | 676.4 | 83780 | 415.3 | 81724 | +1886 | +261.1 | strong |
| Put | 82500 | 8580 | 8570 | 457.1 | 83822 | 345.0 | 82043 | +1567 | +112.1 | strong |
| Put | 82600 | 1300 | 1300 | 613.7 | 83906 | 405.7 | 81986 | +1623 | +208.0 | strong |
| Put | 82700 | 1300 | 1300 | 627.3 | 83808 | 394.4 | 82073 | +1537 | +232.9 | strong |
| Put | 82800 | 1500 | 1500 | 616.8 | 83905 | 419.8 | 82183 | +1426 | +197.0 | strong |
| Put | 82900 | 1600 | 1600 | 563.3 | 83717 | 451.0 | 82337 | +1273 | +112.3 | strong |
| Put | 83000 | 23060 | 22953 | 652.6 | 83930 | 486.6 | 82347 | +1262 | +166.0 | strong |
| Put | 83100 | 2100 | 2100 | 672.9 | 83676 | 522.0 | 82427 | +1182 | +150.9 | strong |
| Put | 83200 | 2060 | 2060 | 645.3 | 83788 | 555.1 | 82555 | +1055 | +90.2 | strong |
| Put | 83300 | 1620 | 1620 | 729.5 | 83752 | 599.1 | 82571 | +1039 | +130.4 | strong |
| Put | 83400 | 1720 | 1720 | 785.5 | 83727 | 630.0 | 82614 | +995 | +155.6 | strong |
| Put | 83500 | 24440 | 24341 | 861.6 | 83896 | 670.7 | 82638 | +971 | +190.9 | strong |
| Put | 83600 | 1580 | 1580 | 831.4 | 83755 | 713.8 | 82769 | +841 | +117.6 | strong |
| Put | 83700 | 900 | 900 | 893.4 | 83624 | 746.5 | 82807 | +803 | +146.8 | strong |
| Put | 83800 | 640 | 640 | 958.3 | 83795 | 778.3 | 82842 | +768 | +180.0 | strong |
| Put | 83900 | 1080 | 1079 | 944.4 | 83755 | 836.0 | 82956 | +654 | +108.3 | strong |
| Put | 84000 | 66280 | 66280 | 1048.0 | 83921 | 903.1 | 82952 | +658 | +144.9 | strong |
| Put | 84100 | 1460 | 1460 | 1035.5 | 83887 | 1078.0 | 83065 | +545 | -42.5 | strong |
| Put | 84200 | 940 | 940 | 975.4 | 83945 | 1004.6 | 83225 | +385 | -29.2 | strong |
| Put | 84300 | 860 | 860 | 1071.2 | 84170 | 1056.5 | 83229 | +381 | +14.7 | strong |
| Put | 84400 | 880 | 880 | 1084.6 | 84249 | 1492.2 | 83315 | +294 | -407.7 | medium |
| Put | 84500 | 56180 | 56180 | 1257.2 | 83977 | 1176.5 | 83243 | +367 | +80.8 | medium |
| Put | 84600 | 5520 | 5520 | 1144.7 | 84387 | 1745.2 | 83455 | +154 | -600.5 | weak |
| Put | 84700 | 740 | 740 | 1104.9 | 84447 | 1190.0 | 83595 | +14 | -85.2 | weak |
| Put | 84800 | 1980 | 1980 | 1087.0 | 84363 | 1675.0 | 83713 | -103 | -588.0 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 29 | 75% | +0.20% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 29 | 70% | +0.18% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 17 | 47% | -0.08% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 17 | 44% | -0.12% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 16 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 12 | 58% | +0.09% | -0.64 to +0.97% | 75% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.34% | -0.94 to +0.64% | 0% of 2 | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 7 | 57% | -0.13% | -0.63 to +0.24% | 67% of 3 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 50% of 4 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 7 | 86% | +0.49% | -0.05 to +1.05% | 25% of 4 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 33% of 3 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.60% | -0.15 to +1.20% | 0% of 2 | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 5 | 20% | -0.07% | -0.80 to +1.05% | 100% of 2 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 2 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 4 | 100% | +0.02% | +0.02 to +0.02% | 100% of 4 | too few (1/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.42% | -0.10 to +1.01% | 0% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 4 | 75% | +0.20% | -0.01 to +0.54% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 67% | +0.38% | -0.04 to +1.00% | 0% of 2 | too few (3/10) |
| monthly | PCR up · put writing · walls same · mid walls | 3 | 67% | +0.04% | -0.22 to +0.18% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · near call wall | 3 | 0% | -0.44% | -0.52 to -0.37% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.19% | +0.07 to +0.41% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.59% | +0.59 to +0.59% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 0% | -0.18% | -0.21 to -0.15% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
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
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.21% | -0.21 to -0.21% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.65% | +0.65 to +0.65% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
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
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.11% | -0.31 to +0.09% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.09% | +0.09 to +0.09% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 189 | 56% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 143 | 61% | +0.12% | up |
| intraday | weekly | call writers stronger · few weak writers | 47 | 44% | -0.08% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 25 | 86% | +0.29% | up |
| intraday | monthly | writers even · weak puts | 19 | 42% | +0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 17 | 44% | +0.10% | no clear direction |
| intraday | weekly | writers even · weak calls | 14 | 57% | -0.20% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 11 | 67% | +0.13% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak puts | 7 | 60% | +0.02% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 15 | 33% | -0.16% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 33% | -0.30% | too few (9/10) |
| day | monthly | call writers stronger · weak puts | 3 | 100% | +0.71% | too few (2/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.05% | too few (2/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.04% | too few (2/10) |
| day | weekly | writers even · weak on both sides | 2 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 50% | -0.08% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 87 | 62% | +0.12% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 48% | -0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 69 | 76% | +0.30% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 19 | 100% | +0.26% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 8 | 57% | +0.16% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.04% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.41% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 5 | 60% | -0.10% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 3 | 100% | +1.00% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.20% | too few (2/10) |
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
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.71% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.09% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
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
