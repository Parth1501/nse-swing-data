# Sensex option chain pattern log
Updated 2026-12-17 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 257 snapshots over 20 trading days
- 508 patterns logged; 162 different patterns so far

## Latest read (2026-12-17 11:46:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 0.2 | 83325 | 1.019 | 83400 | 83000 | 84000 | ±0.32% (83061-83589) | 18.98 |
| 2026-12-31 (monthly) | 14.2 | 83325 | 1.03 | 84300 | 81000 | 85000 | ±2.13% (81547-85103) | 13.35 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls same · near put wall`. Seen 7 times before; Sensex was up after it 29% of the time, average -0.49%. Too few outcomes (7/20) to trade on.
  - Writers: `writers even · weak on both sides`. Seen 7 times before; Sensex was up after it 50% of the time, average +0.03%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 4 times before; Sensex was up after it 25% of the time, average +0.03%. Too few outcomes (4/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls same · near put wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.91%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · weak on both sides`. Seen 1 times before; Sensex was up after it 0% of the time, average -1.17%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · mid walls`. Seen 27 times before; Sensex was up after it 72% of the time, average +0.17%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Writers: `call writers stronger · weak puts`. Seen 19 times before; Sensex was up after it 76% of the time, average +0.23%. Too few outcomes (17/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 13 times before; Sensex was up after it 91% of the time, average +0.15%. Too few outcomes (11/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 2 times before; Sensex was up after it 50% of the time, average +0.54%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.54%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 84000, strongest put writers at 83000; weakest call writers at 83400, weakest put writers at 83300. Covers 100% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82100 | 5940 | 5940 | 1027.0 | 83119 | 1244.1 | 83127 | -198 | -217.1 | weak |
| Call | 82200 | 9620 | 9620 | 967.9 | 83163 | 1147.0 | 83168 | -157 | -179.1 | weak |
| Call | 82300 | 15120 | 15120 | 900.9 | 83183 | 1042.1 | 83201 | -124 | -141.2 | weak |
| Call | 82400 | 16620 | 16620 | 848.5 | 83224 | 944.6 | 83248 | -76 | -96.2 | weak |
| Call | 82500 | 59040 | 57925 | 674.9 | 83148 | 829.6 | 83175 | -150 | -154.7 | weak |
| Call | 82600 | 50620 | 50620 | 597.4 | 83169 | 733.0 | 83197 | -128 | -135.7 | weak |
| Call | 82700 | 90340 | 90325 | 467.3 | 83116 | 634.4 | 83167 | -158 | -167.1 | weak |
| Call | 82800 | 116540 | 116540 | 364.8 | 83095 | 539.4 | 83165 | -160 | -174.6 | weak |
| Call | 82900 | 218840 | 218840 | 313.6 | 83126 | 449.2 | 83214 | -111 | -135.6 | weak |
| Call | 83000 | 760460 | 758233 | 243.6 | 83116 | 361.3 | 83244 | -81 | -117.7 | weak |
| Call | 83100 | 779440 | 779404 | 171.0 | 83097 | 278.1 | 83271 | -54 | -107.1 | weak |
| Call | 83200 | 1590600 | 1590534 | 141.4 | 83133 | 206.2 | 83341 | +16 | -64.8 | weak |
| Call | 83300 | 3589660 | 3589224 | 120.3 | 83190 | 145.8 | 83420 | +95 | -25.5 | weak |
| Call | 83400 | 4036540 | 4035714 | 95.2 | 83182 | 100.8 | 83495 | +170 | -5.7 | weak |
| Call | 83500 | 6644780 | 6642571 | 78.6 | 83182 | 68.0 | 83579 | +254 | +10.6 | medium |
| Call | 83600 | 4393120 | 4392669 | 93.6 | 83262 | 44.4 | 83694 | +369 | +49.3 | medium |
| Call | 83700 | 4013440 | 4013039 | 91.7 | 83296 | 29.2 | 83792 | +467 | +62.4 | strong |
| Call | 83800 | 4248620 | 4247526 | 86.3 | 83292 | 19.4 | 83886 | +561 | +67.0 | strong |
| Call | 83900 | 3028460 | 3025977 | 100.1 | 83333 | 13.3 | 84000 | +675 | +86.8 | strong |
| Call | 84000 | 7960120 | 7918034 | 91.3 | 83337 | 9.8 | 84091 | +766 | +81.5 | strong |
| Call | 84100 | 2693240 | 2686418 | 104.5 | 83430 | 7.0 | 84205 | +880 | +97.5 | strong |
| Call | 84200 | 3211820 | 3209725 | 84.7 | 83398 | 5.3 | 84285 | +960 | +79.4 | strong |
| Call | 84300 | 2621140 | 2618418 | 91.7 | 83481 | 4.2 | 84392 | +1067 | +87.4 | strong |
| Call | 84400 | 1702660 | 1699515 | 86.7 | 83484 | 3.6 | 84487 | +1162 | +83.1 | strong |
| Call | 84500 | 3518580 | 3476523 | 146.5 | 83651 | 3.1 | 84646 | +1322 | +143.3 | strong |
| Put | 82100 | 1519480 | 1515473 | 9.8 | 83420 | 1.9 | 82090 | +1235 | +7.8 | strong |
| Put | 82200 | 1509060 | 1506997 | 11.5 | 83342 | 2.2 | 82188 | +1136 | +9.3 | strong |
| Put | 82300 | 1811060 | 1805478 | 16.3 | 83397 | 2.5 | 82284 | +1041 | +13.8 | strong |
| Put | 82400 | 1866880 | 1863265 | 19.5 | 83312 | 3.1 | 82380 | +944 | +16.4 | strong |
| Put | 82500 | 3673880 | 3626287 | 25.8 | 83341 | 4.2 | 82474 | +851 | +21.6 | strong |
| Put | 82600 | 2495260 | 2491556 | 32.0 | 83295 | 5.5 | 82568 | +757 | +26.5 | strong |
| Put | 82700 | 3426160 | 3420124 | 43.1 | 83279 | 8.0 | 82657 | +668 | +35.1 | strong |
| Put | 82800 | 4288280 | 4282839 | 58.5 | 83272 | 12.6 | 82742 | +583 | +45.9 | strong |
| Put | 82900 | 4604100 | 4600929 | 74.7 | 83239 | 20.0 | 82825 | +500 | +54.7 | strong |
| Put | 83000 | 10779700 | 10725852 | 83.5 | 83345 | 33.0 | 82916 | +408 | +50.6 | strong |
| Put | 83100 | 5555680 | 5552843 | 124.1 | 83285 | 51.1 | 82976 | +349 | +73.0 | medium |
| Put | 83200 | 6060740 | 6058730 | 126.9 | 83348 | 78.3 | 83073 | +252 | +48.6 | medium |
| Put | 83300 | 4997860 | 4994844 | 134.3 | 83424 | 118.0 | 83166 | +159 | +16.4 | weak |
| Put | 83400 | 2445440 | 2442742 | 182.7 | 83437 | 172.8 | 83217 | +108 | +10.0 | weak |
| Put | 83500 | 1834280 | 1826162 | 230.3 | 83529 | 239.9 | 83270 | +55 | -9.6 | weak |
| Put | 83600 | 770860 | 769233 | 285.4 | 83518 | 317.3 | 83315 | +10 | -31.9 | weak |
| Put | 83700 | 361900 | 360986 | 330.0 | 83641 | 399.8 | 83370 | -45 | -69.8 | weak |
| Put | 83800 | 296140 | 294613 | 376.4 | 83681 | 491.7 | 83424 | -99 | -115.2 | weak |
| Put | 83900 | 140840 | 139593 | 369.0 | 83867 | 586.0 | 83531 | -206 | -217.0 | weak |
| Put | 84000 | 363660 | 350388 | 413.9 | 83929 | 680.5 | 83586 | -261 | -266.7 | weak |
| Put | 84100 | 84000 | 82727 | 441.1 | 83962 | 777.6 | 83659 | -334 | -336.6 | weak |
| Put | 84200 | 123820 | 122332 | 506.4 | 84018 | 880.0 | 83694 | -369 | -373.6 | weak |
| Put | 84300 | 81640 | 79266 | 464.8 | 84341 | 965.9 | 83835 | -510 | -501.1 | weak |
| Put | 84400 | 67680 | 66766 | 511.1 | 84335 | 1054.2 | 83889 | -564 | -543.0 | weak |
| Put | 84500 | 201260 | 193344 | 432.5 | 84545 | 1165.1 | 84067 | -743 | -732.6 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at -, weakest put writers at 84500. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82100 | 200 | 20 | 2239.0 | 83572 | 2239.0 | 84339 | +1014 | +0.0 | strong |
| Call | 82200 | 160 | 120 | 2106.2 | 82925 | 2016.4 | 84306 | +981 | +89.8 | strong |
| Call | 82300 | 120 | 120 | 2138.9 | 83193 | 1641.4 | 84439 | +1114 | +497.5 | strong |
| Call | 82400 | 180 | 180 | 1979.0 | 83081 | 1974.8 | 84379 | +1054 | +4.2 | strong |
| Call | 82500 | 980 | 962 | 2326.3 | 83615 | 1853.0 | 84826 | +1501 | +473.3 | strong |
| Call | 82600 | 140 | 140 | 1727.8 | 82536 | 1423.8 | 84328 | +1003 | +304.0 | strong |
| Call | 82700 | 420 | 201 | 1817.2 | 83006 | 1337.7 | 84517 | +1192 | +479.5 | strong |
| Call | 82800 | 1880 | 1824 | 2110.7 | 83599 | 1325.0 | 84911 | +1586 | +785.7 | strong |
| Call | 82900 | 560 | 538 | 1468.6 | 83041 | 1366.3 | 84369 | +1044 | +102.3 | strong |
| Call | 83000 | 9940 | 9915 | 1691.8 | 83603 | 1252.3 | 84692 | +1367 | +439.4 | strong |
| Call | 83100 | 880 | 858 | 1413.3 | 83004 | 1217.8 | 84513 | +1188 | +195.5 | strong |
| Call | 83200 | 1000 | 949 | 1226.5 | 83051 | 1135.3 | 84427 | +1102 | +91.2 | strong |
| Call | 83300 | 600 | 600 | 1563.2 | 83311 | 1042.0 | 84863 | +1538 | +521.3 | strong |
| Call | 83400 | 1460 | 1456 | 1416.5 | 83422 | 1045.2 | 84816 | +1492 | +371.3 | strong |
| Call | 83500 | 23080 | 23042 | 1549.6 | 83641 | 965.6 | 85050 | +1725 | +583.9 | strong |
| Call | 83600 | 2380 | 2380 | 1249.5 | 83562 | 921.0 | 84850 | +1525 | +328.6 | strong |
| Call | 83700 | 2640 | 2640 | 1229.5 | 83631 | 843.2 | 84930 | +1605 | +386.3 | strong |
| Call | 83800 | 2300 | 2300 | 1153.4 | 83719 | 815.8 | 84953 | +1628 | +337.6 | strong |
| Call | 83900 | 2180 | 2177 | 1265.7 | 83837 | 966.5 | 85166 | +1841 | +299.1 | strong |
| Call | 84000 | 72100 | 72100 | 1212.7 | 83707 | 724.5 | 85213 | +1888 | +488.2 | strong |
| Call | 84100 | 3220 | 3220 | 1138.1 | 83932 | 697.4 | 85238 | +1913 | +440.7 | strong |
| Call | 84200 | 3600 | 3598 | 1243.1 | 83949 | 640.0 | 85443 | +2118 | +603.1 | strong |
| Call | 84300 | 1860 | 1860 | 1071.9 | 83971 | 610.0 | 85372 | +2047 | +461.9 | strong |
| Call | 84400 | 2080 | 2080 | 1103.0 | 84051 | 604.5 | 85503 | +2178 | +498.5 | strong |
| Call | 84500 | 56060 | 56060 | 1202.3 | 83957 | 530.0 | 85702 | +2377 | +672.3 | strong |
| Put | 82100 | 440 | 440 | 684.6 | 83805 | 256.0 | 81415 | +1910 | +428.6 | strong |
| Put | 82200 | 1340 | 1340 | 513.7 | 83840 | 448.0 | 81686 | +1639 | +65.7 | strong |
| Put | 82300 | 1320 | 1320 | 718.3 | 83754 | 357.9 | 81582 | +1743 | +360.3 | strong |
| Put | 82400 | 1580 | 1580 | 676.4 | 83780 | 415.3 | 81724 | +1601 | +261.1 | strong |
| Put | 82500 | 7100 | 7090 | 475.2 | 83898 | 436.9 | 82025 | +1300 | +38.2 | strong |
| Put | 82600 | 1280 | 1280 | 620.2 | 83920 | 429.9 | 81980 | +1345 | +190.3 | strong |
| Put | 82700 | 1360 | 1360 | 630.9 | 83811 | 516.4 | 82069 | +1256 | +114.5 | strong |
| Put | 82800 | 1560 | 1560 | 616.8 | 83905 | 562.6 | 82183 | +1142 | +54.1 | strong |
| Put | 82900 | 1080 | 1080 | 612.2 | 83782 | 584.6 | 82288 | +1037 | +27.5 | strong |
| Put | 83000 | 20480 | 20373 | 672.6 | 83975 | 613.9 | 82327 | +998 | +58.7 | strong |
| Put | 83100 | 2240 | 2240 | 675.4 | 83680 | 655.0 | 82425 | +900 | +20.4 | strong |
| Put | 83200 | 1500 | 1500 | 666.6 | 83917 | 715.6 | 82533 | +792 | -49.0 | strong |
| Put | 83300 | 1740 | 1740 | 729.5 | 83752 | 735.7 | 82571 | +754 | -6.2 | strong |
| Put | 83400 | 1540 | 1540 | 798.5 | 83762 | 766.0 | 82602 | +723 | +32.5 | strong |
| Put | 83500 | 26220 | 26113 | 861.9 | 83896 | 823.2 | 82638 | +687 | +38.7 | strong |
| Put | 83600 | 1440 | 1440 | 843.0 | 83793 | 892.8 | 82757 | +568 | -49.8 | strong |
| Put | 83700 | 880 | 880 | 904.2 | 83626 | 936.5 | 82796 | +529 | -32.4 | strong |
| Put | 83800 | 680 | 680 | 963.0 | 83800 | 1013.5 | 82837 | +488 | -50.6 | strong |
| Put | 83900 | 680 | 679 | 990.7 | 83912 | 1220.0 | 82909 | +416 | -229.3 | strong |
| Put | 84000 | 61660 | 61660 | 1058.4 | 83945 | 1074.0 | 82942 | +383 | -15.6 | strong |
| Put | 84100 | 1420 | 1420 | 1042.5 | 83948 | 1189.0 | 83058 | +267 | -146.5 | medium |
| Put | 84200 | 700 | 700 | 964.3 | 84074 | 1382.2 | 83236 | +89 | -418.0 | weak |
| Put | 84300 | 900 | 900 | 1071.2 | 84170 | 1130.0 | 83229 | +96 | -58.8 | weak |
| Put | 84400 | 880 | 880 | 1084.6 | 84249 | 1492.2 | 83315 | +9 | -407.7 | weak |
| Put | 84500 | 60100 | 60100 | 1256.7 | 83983 | 1386.4 | 83243 | +82 | -129.7 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 29 | 75% | +0.20% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 28 | 72% | +0.17% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 17 | 47% | -0.08% | -0.69 to +1.20% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 16 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 14 | 36% | -0.16% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 11 | 45% | +0.05% | -0.64 to +0.97% | 75% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 29% | -0.49% | -0.94 to +0.29% | 0% of 2 | too few (7/10) |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 7 | 86% | +0.39% | -0.05 to +1.05% | 25% of 4 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 50% of 4 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 33% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 50% | -0.16% | -0.63 to +0.24% | 67% of 3 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 3 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.60% | -0.15 to +1.20% | 0% of 2 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 2 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.42% | -0.10 to +1.01% | 0% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 4 | 75% | +0.20% | -0.01 to +0.54% |  | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 75% | +0.20% | -0.08 to +0.59% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 4 | 100% | +0.02% | +0.02 to +0.02% | 100% of 4 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · near call wall | 3 | 0% | -0.44% | -0.52 to -0.37% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 67% | +0.38% | -0.04 to +1.00% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 0% | -0.18% | -0.21 to -0.15% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.08% | -0.21 to +0.06% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 2 | 0% | -0.37% | -0.37 to -0.37% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.21% | -0.21 to -0.21% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.30% | +0.30 to +0.30% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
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
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 0% | -0.28% | -0.31 to -0.25% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 0% | -0.25% | -0.25 to -0.25% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 189 | 56% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 143 | 61% | +0.12% | up |
| intraday | weekly | call writers stronger · few weak writers | 47 | 44% | -0.08% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 20 | 76% | +0.23% | up |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 18 | 44% | +0.13% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 17 | 44% | +0.05% | no clear direction |
| intraday | weekly | writers even · weak calls | 11 | 45% | -0.29% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides | 8 | 50% | +0.03% | too few (6/10) |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak puts | 7 | 60% | -0.04% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 15 | 33% | -0.16% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 33% | -0.30% | too few (9/10) |
| day | monthly | call writers stronger · weak puts | 3 | 50% | +0.54% | too few (2/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 50% | +0.88% | too few (2/10) |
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
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 14 | 91% | +0.15% | up |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.27% | too few (5/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 5 | 25% | +0.03% | too few (4/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 3 | 100% | +1.00% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.02% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.33% | too few (2/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 2 | 0% | -0.49% | too few (2/10) |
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
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 50% | +0.54% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.25% | too few (1/10) |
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
