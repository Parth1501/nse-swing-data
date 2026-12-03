# Sensex option chain pattern log
Updated 2026-12-03 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 139 snapshots over 11 trading days
- 274 patterns logged; 105 different patterns so far

## Latest read (2026-12-03 14:46:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 0.0 | 83363 | 0.939 | 83400 | 83000 | 84000 | ±0.24% (83161-83565) | 32.3 |
| 2026-12-31 (monthly) | 28.0 | 83363 | 1.146 | 84500 | 83000 | 84500 | ±3.25% (80650-86076) | 14.45 |

- **Weekly, last 30 min**: `PCR up · unwinding · walls same · mid walls`. Seen 1 times before. Too few outcomes (0/20) to trade on.
  - Writers: `writers even · weak puts`. Seen 3 times before; Sensex was up after it 50% of the time, average +0.16%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -1.17%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · weak puts`. Seen 1 times before; Sensex was up after it 100% of the time, average +1.08%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near put wall`. Seen 22 times before; Sensex was up after it 100% of the time, average +0.29%. Too few outcomes (9/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 7 times before; Sensex was up after it 100% of the time, average +0.24%. Too few outcomes (7/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 5 times before; Sensex was up after it 100% of the time, average +0.17%. Too few outcomes (5/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 84000, strongest put writers at 83000; weakest call writers at 83300, weakest put writers at 83400. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 4600 | 4315 | 1131.5 | 83306 | 1137.9 | 83331 | -31 | -6.4 | weak |
| Call | 82300 | 4220 | 4076 | 987.3 | 83263 | 1039.0 | 83287 | -76 | -51.7 | weak |
| Call | 82400 | 8640 | 8612 | 843.5 | 83208 | 935.0 | 83243 | -119 | -91.5 | weak |
| Call | 82500 | 73040 | 72166 | 693.7 | 83173 | 834.2 | 83194 | -169 | -140.5 | weak |
| Call | 82600 | 23060 | 23015 | 570.7 | 83140 | 742.6 | 83171 | -192 | -171.9 | weak |
| Call | 82700 | 28960 | 28899 | 455.1 | 83110 | 639.0 | 83155 | -208 | -183.9 | weak |
| Call | 82800 | 90640 | 90540 | 402.5 | 83139 | 542.0 | 83202 | -160 | -139.5 | weak |
| Call | 82900 | 162060 | 161821 | 309.4 | 83116 | 444.2 | 83209 | -153 | -134.8 | weak |
| Call | 83000 | 669040 | 668186 | 258.6 | 83134 | 351.2 | 83259 | -104 | -92.6 | weak |
| Call | 83100 | 647840 | 647784 | 165.3 | 83094 | 260.0 | 83265 | -98 | -94.7 | weak |
| Call | 83200 | 1074140 | 1074005 | 157.6 | 83148 | 179.8 | 83358 | -5 | -22.2 | weak |
| Call | 83300 | 2197340 | 2197274 | 157.4 | 83211 | 115.0 | 83457 | +95 | +42.5 | weak |
| Call | 83400 | 4976780 | 4976665 | 155.2 | 83318 | 67.2 | 83555 | +192 | +88.0 | medium |
| Call | 83500 | 7787180 | 7781900 | 156.2 | 83324 | 37.9 | 83656 | +293 | +118.3 | medium |
| Call | 83600 | 5414300 | 5413786 | 139.0 | 83391 | 20.6 | 83739 | +376 | +118.4 | strong |
| Call | 83700 | 6097800 | 6096849 | 113.2 | 83429 | 11.3 | 83813 | +450 | +101.8 | strong |
| Call | 83800 | 4657000 | 4655941 | 128.7 | 83479 | 6.7 | 83929 | +566 | +122.1 | strong |
| Call | 83900 | 3262420 | 3261354 | 109.0 | 83502 | 4.5 | 84009 | +646 | +104.6 | strong |
| Call | 84000 | 8602520 | 8582963 | 110.8 | 83523 | 3.4 | 84111 | +748 | +107.5 | strong |
| Call | 84100 | 3095360 | 3091531 | 131.6 | 83684 | 2.5 | 84232 | +869 | +129.1 | strong |
| Call | 84200 | 3105680 | 3103659 | 115.6 | 83696 | 2.1 | 84316 | +953 | +113.5 | strong |
| Call | 84300 | 2047200 | 2041680 | 90.6 | 83659 | 1.7 | 84391 | +1028 | +88.9 | strong |
| Call | 84400 | 1658720 | 1655183 | 106.8 | 83699 | 1.5 | 84507 | +1144 | +105.3 | strong |
| Call | 84500 | 4509040 | 4496400 | 78.7 | 83692 | 1.4 | 84579 | +1216 | +77.3 | strong |
| Call | 84600 | 2041320 | 2038262 | 77.3 | 83680 | 1.2 | 84677 | +1314 | +76.1 | strong |
| Put | 82200 | 1056680 | 1054006 | 19.9 | 83522 | 1.3 | 82180 | +1183 | +18.6 | strong |
| Put | 82300 | 2071840 | 2069819 | 16.0 | 83448 | 1.5 | 82284 | +1079 | +14.5 | strong |
| Put | 82400 | 1579340 | 1575190 | 25.6 | 83539 | 1.9 | 82374 | +989 | +23.8 | strong |
| Put | 82500 | 4232040 | 4209362 | 28.3 | 83509 | 2.5 | 82472 | +891 | +25.9 | strong |
| Put | 82600 | 2056060 | 2053047 | 39.7 | 83441 | 3.1 | 82560 | +803 | +36.6 | strong |
| Put | 82700 | 2645880 | 2643326 | 42.7 | 83391 | 4.0 | 82657 | +706 | +38.6 | strong |
| Put | 82800 | 2864640 | 2861427 | 56.2 | 83398 | 6.5 | 82744 | +619 | +49.8 | strong |
| Put | 82900 | 3572240 | 3570420 | 56.7 | 83485 | 10.0 | 82843 | +520 | +46.7 | strong |
| Put | 83000 | 9740200 | 9714072 | 63.8 | 83500 | 17.1 | 82936 | +427 | +46.7 | strong |
| Put | 83100 | 5663820 | 5661846 | 90.5 | 83421 | 28.8 | 83010 | +353 | +61.8 | medium |
| Put | 83200 | 5837620 | 5834559 | 97.9 | 83436 | 49.0 | 83102 | +261 | +48.9 | medium |
| Put | 83300 | 5670200 | 5669505 | 121.1 | 83394 | 83.8 | 83179 | +184 | +37.2 | medium |
| Put | 83400 | 4825600 | 4824884 | 156.3 | 83412 | 135.2 | 83244 | +119 | +21.1 | weak |
| Put | 83500 | 2643800 | 2639641 | 218.0 | 83515 | 206.6 | 83282 | +81 | +11.4 | weak |
| Put | 83600 | 997960 | 997670 | 244.4 | 83557 | 287.7 | 83356 | +7 | -43.3 | weak |
| Put | 83700 | 536640 | 536348 | 257.7 | 83645 | 379.3 | 83442 | -79 | -121.6 | weak |
| Put | 83800 | 455380 | 454973 | 292.1 | 83697 | 474.1 | 83508 | -145 | -182.1 | weak |
| Put | 83900 | 289780 | 289023 | 323.6 | 83750 | 571.1 | 83576 | -214 | -247.5 | weak |
| Put | 84000 | 495260 | 490484 | 318.2 | 83932 | 667.3 | 83682 | -319 | -349.1 | weak |
| Put | 84100 | 204720 | 203940 | 278.8 | 84076 | 772.2 | 83821 | -458 | -493.5 | weak |
| Put | 84200 | 105940 | 105702 | 369.0 | 84045 | 872.8 | 83831 | -468 | -503.8 | weak |
| Put | 84300 | 120760 | 117974 | 425.7 | 84275 | 965.4 | 83874 | -511 | -539.7 | weak |
| Put | 84400 | 94300 | 92342 | 460.8 | 84391 | 1080.2 | 83939 | -576 | -619.5 | weak |
| Put | 84500 | 167640 | 164726 | 720.8 | 84045 | 1169.0 | 83779 | -416 | -448.2 | weak |
| Put | 84600 | 223680 | 223237 | 750.6 | 84086 | 1288.1 | 83849 | -487 | -537.5 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82200 | 160 | 120 | 2106.2 | 82925 | 2016.4 | 84306 | +943 | +89.8 | strong |
| Call | 82300 | 100 | 100 | 2104.6 | 82925 | 2300.0 | 84405 | +1042 | -195.4 | strong |
| Call | 82400 | 120 | 120 | 1994.6 | 82762 | 2765.2 | 84395 | +1032 | -770.6 | strong |
| Call | 82500 | 800 | 780 | 2475.3 | 83598 | 2170.3 | 84975 | +1612 | +304.9 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +1016 | -10.9 | strong |
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2148.9 | 84546 | +1183 | -303.4 | strong |
| Call | 82800 | 1580 | 1512 | 2270.6 | 83505 | 2066.5 | 85071 | +1708 | +204.1 | strong |
| Call | 82900 | 360 | 331 | 1777.1 | 82912 | 1735.8 | 84677 | +1314 | +41.3 | strong |
| Call | 83000 | 6080 | 6021 | 2024.9 | 83523 | 1813.7 | 85025 | +1662 | +211.2 | strong |
| Call | 83100 | 640 | 611 | 1650.1 | 82825 | 1735.7 | 84750 | +1387 | -85.6 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1752.8 | 84834 | +1471 | -118.5 | strong |
| Call | 83300 | 460 | 460 | 1753.3 | 83325 | 1750.0 | 85053 | +1690 | +3.3 | strong |
| Call | 83400 | 1280 | 1273 | 1692.5 | 83462 | 1639.7 | 85093 | +1730 | +52.8 | strong |
| Call | 83500 | 16300 | 16244 | 1955.2 | 83839 | 1550.0 | 85455 | +2092 | +405.2 | strong |
| Call | 83600 | 920 | 920 | 1704.9 | 83603 | 1502.5 | 85305 | +1942 | +202.4 | strong |
| Call | 83700 | 1520 | 1520 | 1552.0 | 83471 | 1507.8 | 85252 | +1889 | +44.3 | strong |
| Call | 83800 | 800 | 800 | 1460.3 | 83415 | 1282.0 | 85260 | +1897 | +178.4 | strong |
| Call | 83900 | 1020 | 1007 | 1422.7 | 83432 | 1372.3 | 85323 | +1960 | +50.3 | strong |
| Call | 84000 | 41980 | 41980 | 1528.7 | 83741 | 1270.2 | 85529 | +2166 | +258.5 | strong |
| Call | 84100 | 720 | 720 | 1509.3 | 83749 | 1255.5 | 85609 | +2246 | +253.8 | strong |
| Call | 84200 | 2020 | 2016 | 1626.4 | 84170 | 1243.3 | 85826 | +2464 | +383.1 | strong |
| Call | 84300 | 340 | 340 | 1520.2 | 83927 | 1110.5 | 85820 | +2457 | +409.8 | strong |
| Call | 84400 | 680 | 680 | 1387.9 | 83769 | 1125.0 | 85788 | +2425 | +262.9 | strong |
| Call | 84500 | 52860 | 52860 | 1354.5 | 83843 | 1078.0 | 85854 | +2492 | +276.6 | strong |
| Call | 84600 | 5220 | 5220 | 1571.0 | 84486 | 1035.2 | 86171 | +2808 | +535.8 | strong |
| Put | 82200 | 640 | 640 | 763.8 | 83598 | 517.4 | 81436 | +1927 | +246.4 | strong |
| Put | 82300 | 820 | 820 | 887.8 | 83615 | 707.5 | 81412 | +1951 | +180.3 | strong |
| Put | 82400 | 1240 | 1240 | 909.8 | 83650 | 761.1 | 81490 | +1873 | +148.7 | strong |
| Put | 82500 | 3520 | 3484 | 810.2 | 83660 | 696.0 | 81690 | +1673 | +114.2 | strong |
| Put | 82600 | 1160 | 1160 | 875.0 | 83791 | 873.6 | 81725 | +1638 | +1.4 | strong |
| Put | 82700 | 940 | 940 | 875.7 | 83636 | 762.5 | 81824 | +1539 | +113.2 | strong |
| Put | 82800 | 640 | 640 | 835.0 | 83947 | 800.0 | 81965 | +1398 | +34.9 | strong |
| Put | 82900 | 620 | 620 | 867.4 | 83771 | 886.5 | 82033 | +1330 | -19.1 | strong |
| Put | 83000 | 14940 | 14704 | 956.4 | 83750 | 881.0 | 82044 | +1319 | +75.4 | strong |
| Put | 83100 | 760 | 760 | 980.8 | 83461 | 924.8 | 82119 | +1244 | +56.1 | strong |
| Put | 83200 | 840 | 840 | 1048.2 | 83601 | 940.0 | 82152 | +1211 | +108.2 | strong |
| Put | 83300 | 640 | 640 | 1116.8 | 83662 | 979.0 | 82183 | +1180 | +137.8 | strong |
| Put | 83400 | 1080 | 1080 | 1210.7 | 83441 | 1073.3 | 82189 | +1174 | +137.4 | strong |
| Put | 83500 | 18640 | 18435 | 1060.9 | 83917 | 1103.7 | 82439 | +924 | -42.8 | strong |
| Put | 83600 | 1020 | 1020 | 1211.0 | 83573 | 1062.5 | 82389 | +974 | +148.6 | strong |
| Put | 83700 | 780 | 780 | 1316.6 | 83499 | 1151.7 | 82383 | +980 | +165.0 | strong |
| Put | 83800 | 760 | 760 | 1280.1 | 83771 | 1169.3 | 82520 | +843 | +110.8 | strong |
| Put | 83900 | 600 | 595 | 1342.2 | 83574 | 1230.0 | 82558 | +805 | +112.2 | strong |
| Put | 84000 | 44300 | 44300 | 1283.1 | 83852 | 1317.1 | 82717 | +646 | -34.0 | strong |
| Put | 84100 | 1120 | 1120 | 1403.6 | 83857 | 1325.7 | 82696 | +666 | +77.9 | strong |
| Put | 84200 | 980 | 980 | 1336.3 | 83991 | 1344.5 | 82864 | +499 | -8.2 | strong |
| Put | 84300 | 860 | 860 | 1547.5 | 83865 | 1431.9 | 82753 | +610 | +115.6 | strong |
| Put | 84400 | 1120 | 1120 | 1583.7 | 83850 | 1661.8 | 82816 | +547 | -78.1 | strong |
| Put | 84500 | 50060 | 50060 | 1492.5 | 83940 | 1544.1 | 83007 | +355 | -51.6 | medium |
| Put | 84600 | 5800 | 5800 | 1290.0 | 84382 | 1603.0 | 83310 | +53 | -313.0 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 23 | 100% | +0.29% | +0.05 to +0.52% |  | too few (9/10) |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 14 | 69% | -0.08% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| weekly | PCR up · put writing · walls same · near put wall | 7 | 100% | +0.20% | +0.03 to +0.47% | 0% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 5 | 40% | -0.14% | -0.70 to +0.23% | 50% of 2 | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 5 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 4 | 0% | -0.70% | -1.30 to -0.36% | 100% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.27% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 3 | 100% | +0.67% | +0.05 to +1.05% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.28% | +0.17 to +0.40% | 0% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.08% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.80% | +0.80 to +0.80% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 91 | 61% | +0.06% | up |
| intraday | weekly | writers even · few weak writers | 77 | 69% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 42% | -0.14% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | monthly | writers even · weak puts | 10 | 60% | +0.10% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | monthly | call writers stronger · weak puts | 8 | 100% | +0.24% | too few (7/10) |
| intraday | weekly | writers even · weak on both sides | 5 | 50% | -0.01% | too few (4/10) |
| intraday | weekly | writers even · weak puts | 4 | 50% | +0.16% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 8 | 38% | -0.17% | too few (8/10) |
| day | weekly | writers even · few weak writers | 6 | 40% | -0.16% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.08% | too few (1/10) |
| day | monthly | call writers stronger · weak puts | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 63 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 28 | 92% | +0.43% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 24 | 59% | +0.16% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 16 | 53% | +0.03% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 6 | 100% | +0.17% | too few (5/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.11% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.09% | too few (5/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.48% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 3 | 0% | -0.06% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 2 | 0% | -0.06% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.90% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.32% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.32% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +1.08% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
