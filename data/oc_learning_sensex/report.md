# Sensex option chain pattern log
Updated 2026-12-16 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 249 snapshots over 19 trading days
- 492 patterns logged; 161 different patterns so far

## Latest read (2026-12-16 14:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 1.0 | 83572 | 0.658 | 83800 | 83000 | 85000 | ±0.68% (83003-84141) | 16.05 |
| 2026-12-31 (monthly) | 15.0 | 83572 | 0.952 | 84500 | 83500 | 85000 | ±2.29% (81658-85487) | 13.96 |

- **Weekly, last 30 min**: `PCR up · unwinding · walls same · near put wall`. Seen 4 times before; Sensex was up after it 75% of the time, average +0.10%. Too few outcomes (4/20) to trade on.
  - Writers: `call writers stronger · few weak writers`. Seen 44 times before; Sensex was up after it 49% of the time, average -0.08%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 29 times before; Sensex was up after it 57% of the time, average +0.04%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 100% of the time, average +2.02%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near put wall`. Seen 28 times before; Sensex was up after it 87% of the time, average +0.22%. Too few outcomes (15/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 11 times before; Sensex was up after it 100% of the time, average +0.32%. Too few outcomes (10/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 4 times before; Sensex was up after it 100% of the time, average +0.57%. Too few outcomes (4/20) to trade on.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 1 times before; Sensex was up after it 100% of the time, average +1.33%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 85000, strongest put writers at 83000; weakest call writers at -, weakest put writers at 83700. Covers 99% of near-money call OI and 98% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82400 | 3540 | 3540 | 1470.6 | 83790 | 1253.5 | 83871 | +299 | +217.0 | medium |
| Call | 82500 | 14720 | 11988 | 1338.8 | 83755 | 1147.0 | 83839 | +267 | +191.8 | medium |
| Call | 82600 | 3940 | 3940 | 1342.7 | 83887 | 1047.6 | 83943 | +371 | +295.1 | medium |
| Call | 82700 | 6440 | 6410 | 1130.2 | 83753 | 961.1 | 83830 | +258 | +169.1 | medium |
| Call | 82800 | 8900 | 8900 | 1139.2 | 83819 | 872.8 | 83939 | +367 | +266.4 | medium |
| Call | 82900 | 12920 | 12920 | 960.7 | 83737 | 786.5 | 83861 | +289 | +174.1 | medium |
| Call | 83000 | 119680 | 109437 | 843.7 | 83718 | 706.0 | 83844 | +272 | +137.7 | medium |
| Call | 83100 | 38340 | 38040 | 794.4 | 83758 | 623.9 | 83894 | +322 | +170.6 | medium |
| Call | 83200 | 77080 | 76731 | 639.4 | 83677 | 547.4 | 83839 | +267 | +92.0 | medium |
| Call | 83300 | 130500 | 129670 | 544.5 | 83649 | 476.8 | 83844 | +272 | +67.7 | medium |
| Call | 83400 | 190320 | 189039 | 525.7 | 83678 | 410.1 | 83926 | +354 | +115.6 | medium |
| Call | 83500 | 775380 | 771451 | 439.1 | 83677 | 352.3 | 83939 | +367 | +86.8 | medium |
| Call | 83600 | 1191020 | 1190295 | 362.7 | 83670 | 296.6 | 83963 | +391 | +66.1 | strong |
| Call | 83700 | 1772360 | 1771508 | 332.1 | 83712 | 247.8 | 84032 | +460 | +84.2 | strong |
| Call | 83800 | 1928660 | 1926524 | 307.4 | 83746 | 206.3 | 84107 | +535 | +101.1 | strong |
| Call | 83900 | 1573140 | 1568956 | 289.8 | 83771 | 170.3 | 84190 | +618 | +119.4 | strong |
| Call | 84000 | 3464720 | 3404890 | 273.8 | 83805 | 139.7 | 84274 | +702 | +134.1 | strong |
| Call | 84100 | 1788840 | 1778633 | 225.2 | 83767 | 114.7 | 84325 | +753 | +110.6 | strong |
| Call | 84200 | 1900580 | 1897565 | 196.4 | 83747 | 94.0 | 84396 | +824 | +102.4 | strong |
| Call | 84300 | 1730800 | 1726920 | 191.0 | 83802 | 76.5 | 84491 | +919 | +114.5 | strong |
| Call | 84400 | 1295960 | 1290641 | 185.4 | 83848 | 62.5 | 84585 | +1013 | +122.9 | strong |
| Call | 84500 | 3569840 | 3506112 | 217.2 | 83938 | 51.7 | 84717 | +1145 | +165.5 | strong |
| Call | 84600 | 1555860 | 1540555 | 218.5 | 83990 | 42.4 | 84818 | +1246 | +176.1 | strong |
| Call | 84700 | 1416600 | 1402442 | 194.4 | 84000 | 34.0 | 84894 | +1322 | +160.5 | strong |
| Call | 84800 | 1333500 | 1324144 | 151.3 | 83960 | 27.9 | 84951 | +1379 | +123.5 | strong |
| Put | 82400 | 664640 | 659284 | 34.6 | 84016 | 20.9 | 82365 | +1207 | +13.7 | strong |
| Put | 82500 | 1503740 | 1431851 | 37.8 | 84046 | 26.5 | 82462 | +1110 | +11.3 | strong |
| Put | 82600 | 626440 | 622062 | 41.5 | 83970 | 33.0 | 82558 | +1014 | +8.5 | strong |
| Put | 82700 | 757700 | 750293 | 51.6 | 83951 | 41.5 | 82648 | +924 | +10.0 | strong |
| Put | 82800 | 876640 | 870117 | 66.2 | 83957 | 52.5 | 82734 | +838 | +13.7 | strong |
| Put | 82900 | 753420 | 748376 | 79.2 | 83893 | 66.0 | 82821 | +751 | +13.2 | strong |
| Put | 83000 | 2737060 | 2642776 | 87.1 | 83996 | 83.4 | 82913 | +659 | +3.7 | strong |
| Put | 83100 | 884640 | 880344 | 98.4 | 83946 | 102.7 | 83002 | +570 | -4.2 | strong |
| Put | 83200 | 918460 | 915129 | 113.9 | 83957 | 126.5 | 83086 | +486 | -12.6 | strong |
| Put | 83300 | 1062760 | 1057762 | 147.5 | 83919 | 153.9 | 83152 | +420 | -6.4 | strong |
| Put | 83400 | 950640 | 944308 | 183.2 | 83893 | 188.3 | 83217 | +355 | -5.1 | medium |
| Put | 83500 | 1867420 | 1840746 | 204.4 | 83930 | 227.4 | 83296 | +276 | -23.0 | medium |
| Put | 83600 | 1565020 | 1555074 | 246.6 | 83823 | 272.1 | 83353 | +219 | -25.4 | medium |
| Put | 83700 | 1241220 | 1236124 | 272.9 | 83858 | 325.1 | 83427 | +145 | -52.2 | weak |
| Put | 83800 | 1047600 | 1039112 | 335.2 | 83845 | 383.0 | 83465 | +107 | -47.8 | weak |
| Put | 83900 | 498820 | 494248 | 362.4 | 83885 | 449.1 | 83538 | +34 | -86.8 | weak |
| Put | 84000 | 870500 | 831887 | 365.4 | 84049 | 515.0 | 83635 | -63 | -149.6 | weak |
| Put | 84100 | 295580 | 290926 | 428.3 | 83987 | 593.6 | 83672 | -100 | -165.3 | weak |
| Put | 84200 | 269740 | 266468 | 502.8 | 84025 | 670.4 | 83697 | -125 | -167.6 | weak |
| Put | 84300 | 198220 | 192456 | 464.8 | 84341 | 752.8 | 83835 | -263 | -288.0 | weak |
| Put | 84400 | 147360 | 145348 | 504.5 | 84347 | 841.9 | 83896 | -323 | -337.4 | weak |
| Put | 84500 | 364920 | 350564 | 432.4 | 84546 | 927.8 | 84068 | -496 | -495.4 | weak |
| Put | 84600 | 232660 | 225231 | 492.6 | 84532 | 1016.9 | 84107 | -535 | -524.2 | weak |
| Put | 84700 | 187480 | 182604 | 519.5 | 84582 | 1114.3 | 84180 | -608 | -594.8 | weak |
| Put | 84800 | 122480 | 119048 | 611.0 | 84526 | 1198.3 | 84189 | -617 | -587.4 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85000. Covers 99% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82400 | 180 | 180 | 1979.0 | 83081 | 1974.8 | 84379 | +807 | +4.2 | strong |
| Call | 82500 | 960 | 942 | 2336.3 | 83616 | 1920.0 | 84836 | +1264 | +416.3 | strong |
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +806 | -10.9 | strong |
| Call | 82700 | 400 | 181 | 1870.2 | 82963 | 1927.0 | 84570 | +998 | -56.8 | strong |
| Call | 82800 | 1800 | 1742 | 2176.6 | 83626 | 1886.2 | 84977 | +1405 | +290.3 | strong |
| Call | 82900 | 340 | 314 | 1765.8 | 82963 | 1540.0 | 84666 | +1094 | +225.8 | strong |
| Call | 83000 | 7780 | 7752 | 1930.7 | 83808 | 1500.0 | 84931 | +1359 | +430.7 | strong |
| Call | 83100 | 680 | 652 | 1633.4 | 82936 | 1407.3 | 84733 | +1161 | +226.0 | strong |
| Call | 83200 | 500 | 432 | 1628.8 | 82967 | 2300.0 | 84829 | +1257 | -671.2 | strong |
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +1460 | +14.4 | strong |
| Call | 83400 | 980 | 976 | 1672.2 | 83572 | 1265.0 | 85072 | +1500 | +407.2 | strong |
| Call | 83500 | 16500 | 16461 | 1813.5 | 83833 | 1186.0 | 85313 | +1741 | +627.5 | strong |
| Call | 83600 | 1680 | 1680 | 1393.1 | 83700 | 1129.7 | 84993 | +1421 | +263.4 | strong |
| Call | 83700 | 2200 | 2200 | 1336.5 | 83748 | 1105.2 | 85036 | +1464 | +231.2 | strong |
| Call | 83800 | 2120 | 2120 | 1180.3 | 83752 | 1051.7 | 84980 | +1408 | +128.6 | strong |
| Call | 83900 | 2200 | 2197 | 1265.7 | 83837 | 997.1 | 85166 | +1594 | +268.6 | strong |
| Call | 84000 | 51360 | 51360 | 1424.7 | 83927 | 922.0 | 85425 | +1853 | +502.7 | strong |
| Call | 84100 | 3180 | 3180 | 1157.6 | 83960 | 888.0 | 85258 | +1686 | +269.5 | strong |
| Call | 84200 | 3320 | 3318 | 1317.0 | 84042 | 870.0 | 85517 | +1945 | +446.9 | strong |
| Call | 84300 | 2060 | 2060 | 1089.2 | 83998 | 825.0 | 85389 | +1817 | +264.2 | strong |
| Call | 84400 | 2000 | 2000 | 1123.6 | 84082 | 734.0 | 85524 | +1952 | +389.6 | strong |
| Call | 84500 | 52620 | 52620 | 1251.1 | 84012 | 702.9 | 85751 | +2179 | +548.2 | strong |
| Call | 84600 | 7180 | 7180 | 1341.4 | 84333 | 649.5 | 85941 | +2369 | +692.0 | strong |
| Call | 84700 | 2440 | 2440 | 1077.8 | 84336 | 650.0 | 85778 | +2206 | +427.8 | strong |
| Call | 84800 | 2320 | 2320 | 1012.9 | 84251 | 582.7 | 85813 | +2241 | +430.1 | strong |
| Put | 82400 | 1820 | 1820 | 693.0 | 83813 | 388.1 | 81707 | +1865 | +305.0 | strong |
| Put | 82500 | 6300 | 6288 | 485.1 | 84046 | 395.1 | 82015 | +1557 | +90.0 | strong |
| Put | 82600 | 1440 | 1440 | 658.5 | 84022 | 306.3 | 81942 | +1631 | +352.2 | strong |
| Put | 82700 | 1840 | 1840 | 630.9 | 83811 | 328.6 | 82069 | +1503 | +302.4 | strong |
| Put | 82800 | 1540 | 1540 | 619.3 | 83921 | 446.0 | 82181 | +1391 | +173.3 | strong |
| Put | 82900 | 1360 | 1360 | 605.1 | 83954 | 483.0 | 82295 | +1277 | +122.1 | strong |
| Put | 83000 | 19540 | 19426 | 674.9 | 84058 | 540.0 | 82325 | +1247 | +134.9 | strong |
| Put | 83100 | 1280 | 1280 | 654.4 | 84014 | 583.4 | 82446 | +1126 | +71.0 | strong |
| Put | 83200 | 1080 | 1080 | 631.9 | 84200 | 346.8 | 82568 | +1004 | +285.1 | strong |
| Put | 83300 | 920 | 920 | 659.4 | 84287 | 365.0 | 82641 | +931 | +294.4 | strong |
| Put | 83400 | 1280 | 1280 | 800.8 | 83930 | 654.0 | 82599 | +973 | +146.8 | strong |
| Put | 83500 | 21660 | 21553 | 859.6 | 84027 | 730.8 | 82640 | +932 | +128.8 | strong |
| Put | 83600 | 1340 | 1340 | 837.3 | 83863 | 784.9 | 82763 | +809 | +52.4 | strong |
| Put | 83700 | 860 | 860 | 893.6 | 83750 | 791.2 | 82806 | +766 | +102.4 | strong |
| Put | 83800 | 600 | 600 | 906.9 | 83967 | 832.9 | 82893 | +679 | +74.0 | strong |
| Put | 83900 | 680 | 679 | 990.7 | 83912 | 862.8 | 82909 | +663 | +127.9 | strong |
| Put | 84000 | 52740 | 52740 | 1051.3 | 84047 | 960.0 | 82949 | +623 | +91.3 | strong |
| Put | 84100 | 1320 | 1320 | 1025.0 | 84093 | 1012.5 | 83075 | +497 | +12.4 | strong |
| Put | 84200 | 780 | 780 | 964.3 | 84074 | 999.8 | 83236 | +336 | -35.5 | medium |
| Put | 84300 | 1040 | 1040 | 1071.2 | 84170 | 958.6 | 83229 | +343 | +112.6 | medium |
| Put | 84400 | 900 | 900 | 1084.6 | 84249 | 1070.0 | 83315 | +257 | +14.6 | medium |
| Put | 84500 | 60060 | 60060 | 1255.6 | 84000 | 1224.2 | 83244 | +328 | +31.4 | medium |
| Put | 84600 | 5500 | 5500 | 1141.7 | 84396 | 1288.0 | 83458 | +114 | -146.3 | weak |
| Put | 84700 | 740 | 740 | 1104.9 | 84447 | 1190.0 | 83595 | -23 | -85.2 | weak |
| Put | 84800 | 2020 | 2020 | 1087.0 | 84363 | 1382.6 | 83713 | -141 | -295.6 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 29 | 87% | +0.22% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 26 | 71% | +0.18% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 17 | 47% | -0.08% | -0.69 to +1.20% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 14 | 36% | -0.15% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 10 | 50% | +0.07% | -0.64 to +0.97% | 67% of 3 | no clear direction |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 75% | +0.06% | -0.56 to +0.56% | 0% of 2 | too few (8/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 33% of 3 | too few (7/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 50% | -0.16% | -0.63 to +0.24% | 100% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 0% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 1 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.19% | -0.74 to +0.20% | 0% of 1 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.60% | -0.15 to +1.20% | 0% of 1 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 60% | -0.03% | -0.29 to +0.25% | 33% of 3 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 1 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 5 | 80% | +0.49% | -0.05 to +1.05% | 33% of 3 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.42% | -0.10 to +1.01% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 0% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.11% | -0.46 to +0.07% |  | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.19% | -0.46 to +0.16% | 50% of 2 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · near call wall | 3 | 0% | -0.40% | -0.48 to -0.33% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 67% | +0.38% | -0.04 to +1.00% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 3 | 100% | +0.26% | +0.07 to +0.54% |  | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.18% | -0.19 to +0.54% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 0% | -0.16% | -0.17 to -0.15% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.05% | -0.17 to +0.06% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 2 | 0% | -0.33% | -0.33 to -0.33% |  | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.15% | -0.57 to +0.28% | 100% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.57% | -0.57 to -0.57% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.18% | -0.18 to -0.18% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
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
| weekly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.05% | -1.05 to -1.05% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.05% | -1.05 to -1.05% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 189 | 56% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 143 | 61% | +0.12% | up |
| intraday | weekly | call writers stronger · few weak writers | 45 | 49% | -0.08% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 18 | 44% | +0.14% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 12 | 100% | +0.32% | up |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 15 | 33% | -0.16% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 33% | -0.30% | too few (9/10) |
| day | monthly | call writers stronger · weak puts | 2 | 100% | +1.33% | too few (1/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 50% | -0.07% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 87 | 62% | +0.12% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 48% | -0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 69 | 76% | +0.30% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 30 | 57% | +0.04% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.22% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.39% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 100% | +0.57% | too few (4/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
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
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.17% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.56% | too few (4/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +2.02% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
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
