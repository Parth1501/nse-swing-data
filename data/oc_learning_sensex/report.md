# Sensex option chain pattern log
Updated 2026-12-07 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 149 snapshots over 12 trading days
- 293 patterns logged; 110 different patterns so far

## Latest read (2026-12-07 12:47:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 3.1 | 83980 | 1.116 | 84000 | 83500 | 84000 | ±1.27% (82916-85044) | 17.2 |
| 2026-12-31 (monthly) | 24.1 | 83980 | 1.065 | 84500 | 83500 | 84500 | ±2.95% (81503-86457) | 14.17 |

- **Weekly, last 30 min**: `PCR down · unwinding · walls same · near call wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.02%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 83 times before; Sensex was up after it 69% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 84000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 34 times before; Sensex was up after it 83% of the time, average +0.31%. Too few outcomes (18/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 40% of the time, average -0.16%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 50% of the time, average +0.41%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · put writing · walls same · mid walls`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.24%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 98 times before; Sensex was up after it 61% of the time, average +0.06%. History points to a bull call debit spread, ATM to about the call wall 84500.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 31 times before; Sensex was up after it 59% of the time, average +0.14%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR down · put writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 38% of the time, average -0.17%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.50%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 83000, weakest put writers at 85000. Covers 50% of near-money call OI and 40% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82800 | 8880 | 3534 | 1416.1 | 83972 | 1421.2 | 84216 | +236 | -5.1 | medium |
| Call | 82900 | 7820 | 2207 | 1305.8 | 83950 | 1323.0 | 84206 | +226 | -17.2 | medium |
| Call | 83000 | 47980 | 3230 | 1152.1 | 83831 | 1241.5 | 84152 | +172 | -89.4 | weak |
| Call | 83100 | 26840 | 8179 | 1085.5 | 83839 | 1153.5 | 84186 | +206 | -68.0 | medium |
| Call | 83200 | 38940 | 3810 | 976.2 | 83786 | 1075.6 | 84176 | +196 | -99.3 | medium |
| Call | 83300 | 57260 | 4672 | 966.9 | 83912 | 1001.2 | 84267 | +287 | -34.3 | medium |
| Call | 83400 | 91600 | 6779 | 869.7 | 83839 | 935.9 | 84270 | +290 | -66.2 | medium |
| Call | 83500 | 207040 | 27658 | 794.1 | 83812 | 870.6 | 84294 | +314 | -76.5 | medium |
| Call | 83600 | 119960 | 25642 | 730.7 | 83802 | 806.9 | 84331 | +351 | -76.1 | medium |
| Call | 83700 | 169980 | 49958 | 675.5 | 83822 | 742.2 | 84375 | +395 | -66.7 | strong |
| Call | 83800 | 292820 | 123912 | 616.9 | 83811 | 679.4 | 84417 | +437 | -62.4 | strong |
| Call | 83900 | 344280 | 236205 | 580.6 | 83850 | 621.4 | 84481 | +501 | -40.8 | strong |
| Call | 84000 | 983340 | 553869 | 576.5 | 83930 | 564.5 | 84577 | +597 | +12.0 | strong |
| Call | 84100 | 372340 | 194076 | 564.1 | 83998 | 512.8 | 84664 | +684 | +51.3 | strong |
| Call | 84200 | 264700 | 155490 | 495.5 | 83958 | 463.4 | 84695 | +715 | +32.0 | strong |
| Call | 84300 | 218100 | 119565 | 433.5 | 83927 | 418.2 | 84734 | +754 | +15.3 | strong |
| Call | 84400 | 213960 | 146140 | 392.7 | 83933 | 375.6 | 84793 | +813 | +17.1 | strong |
| Call | 84500 | 618440 | 356844 | 353.5 | 83930 | 335.8 | 84854 | +874 | +17.7 | strong |
| Call | 84600 | 192300 | 132404 | 324.6 | 83949 | 297.1 | 84925 | +945 | +27.5 | strong |
| Call | 84700 | 235760 | 157652 | 295.4 | 83974 | 263.8 | 84995 | +1015 | +31.6 | strong |
| Call | 84800 | 241480 | 116750 | 247.5 | 83941 | 233.1 | 85048 | +1068 | +14.5 | strong |
| Call | 84900 | 164240 | 57341 | 200.3 | 83870 | 204.1 | 85100 | +1120 | -3.8 | strong |
| Call | 85000 | 595140 | 306180 | 207.7 | 83968 | 180.4 | 85208 | +1228 | +27.3 | strong |
| Call | 85100 | 131380 | 72680 | 182.1 | 83966 | 155.8 | 85282 | +1302 | +26.2 | strong |
| Call | 85200 | 176680 | 103892 | 152.2 | 83947 | 135.6 | 85352 | +1372 | +16.6 | strong |
| Put | 82800 | 213440 | 79652 | 155.6 | 84011 | 142.3 | 82644 | +1336 | +13.3 | strong |
| Put | 82900 | 167900 | 79000 | 171.3 | 84013 | 157.8 | 82729 | +1251 | +13.5 | strong |
| Put | 83000 | 696200 | 262867 | 189.5 | 84001 | 177.8 | 82810 | +1170 | +11.7 | strong |
| Put | 83100 | 163680 | 53546 | 215.7 | 83993 | 198.9 | 82884 | +1096 | +16.8 | strong |
| Put | 83200 | 680780 | 90626 | 227.8 | 84005 | 222.3 | 82972 | +1008 | +5.5 | strong |
| Put | 83300 | 241520 | 78685 | 264.1 | 83996 | 246.6 | 83036 | +944 | +17.5 | strong |
| Put | 83400 | 341500 | 134840 | 296.1 | 83985 | 275.4 | 83104 | +876 | +20.7 | strong |
| Put | 83500 | 797680 | 273442 | 310.5 | 84052 | 305.6 | 83190 | +790 | +4.8 | strong |
| Put | 83600 | 345400 | 111880 | 353.2 | 84011 | 339.1 | 83247 | +733 | +14.1 | strong |
| Put | 83700 | 346920 | 132087 | 408.4 | 83960 | 375.4 | 83292 | +688 | +32.9 | strong |
| Put | 83800 | 445140 | 242366 | 439.2 | 83969 | 413.0 | 83361 | +619 | +26.2 | strong |
| Put | 83900 | 420140 | 251793 | 460.7 | 84025 | 456.4 | 83439 | +541 | +4.3 | strong |
| Put | 84000 | 785920 | 475475 | 497.8 | 84035 | 499.6 | 83502 | +478 | -1.8 | strong |
| Put | 84100 | 235100 | 162155 | 540.3 | 84038 | 549.0 | 83560 | +420 | -8.7 | strong |
| Put | 84200 | 134480 | 67688 | 589.2 | 84059 | 599.2 | 83611 | +369 | -10.0 | medium |
| Put | 84300 | 61200 | 32461 | 646.8 | 84035 | 655.2 | 83653 | +327 | -8.4 | medium |
| Put | 84400 | 52320 | 24842 | 727.3 | 84001 | 709.9 | 83673 | +307 | +17.4 | medium |
| Put | 84500 | 102900 | 47973 | 752.3 | 84061 | 777.3 | 83748 | +232 | -25.0 | medium |
| Put | 84600 | 28520 | 15106 | 828.5 | 84015 | 841.7 | 83771 | +209 | -13.2 | medium |
| Put | 84700 | 19240 | 9470 | 884.4 | 84020 | 906.9 | 83816 | +164 | -22.5 | weak |
| Put | 84800 | 13620 | 4877 | 953.7 | 84011 | 977.4 | 83846 | +134 | -23.7 | weak |
| Put | 84900 | 8180 | 2657 | 1047.3 | 83975 | 1043.0 | 83853 | +127 | +4.3 | weak |
| Put | 85000 | 58120 | 24555 | 1133.3 | 83989 | 1123.7 | 83867 | +113 | +9.7 | weak |
| Put | 85100 | 3760 | 1162 | 1175.7 | 83996 | 1205.0 | 83924 | +56 | -29.2 | weak |
| Put | 85200 | 6240 | 3043 | 1248.9 | 83996 | 1260.2 | 83951 | +29 | -11.4 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 86000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82800 | 1520 | 1455 | 2270.6 | 83505 | 2198.3 | 85071 | +1091 | +72.3 | strong |
| Call | 82900 | 360 | 331 | 1777.1 | 82912 | 1735.8 | 84677 | +697 | +41.3 | strong |
| Call | 83000 | 5080 | 5034 | 2024.9 | 83546 | 2015.5 | 85025 | +1045 | +9.5 | strong |
| Call | 83100 | 640 | 611 | 1650.1 | 82825 | 1550.0 | 84750 | +770 | +100.1 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +854 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +1071 | -182.9 | strong |
| Call | 83400 | 1140 | 1134 | 1694.2 | 83465 | 1736.8 | 85094 | +1114 | -42.6 | strong |
| Call | 83500 | 15360 | 15314 | 1912.1 | 83821 | 1770.0 | 85412 | +1432 | +142.1 | strong |
| Call | 83600 | 960 | 960 | 1704.2 | 83611 | 1645.0 | 85304 | +1324 | +59.2 | strong |
| Call | 83700 | 1080 | 1080 | 1557.0 | 83533 | 1530.2 | 85257 | +1277 | +26.7 | strong |
| Call | 83800 | 740 | 740 | 1470.3 | 83460 | 1540.0 | 85270 | +1290 | -69.7 | strong |
| Call | 83900 | 2060 | 2048 | 1502.1 | 83738 | 1475.8 | 85402 | +1422 | +26.3 | strong |
| Call | 84000 | 49720 | 49720 | 1512.0 | 83771 | 1462.0 | 85512 | +1532 | +50.1 | strong |
| Call | 84100 | 1180 | 1180 | 1474.4 | 83834 | 1377.2 | 85574 | +1594 | +97.2 | strong |
| Call | 84200 | 2280 | 2276 | 1594.9 | 84154 | 1310.0 | 85795 | +1815 | +284.9 | strong |
| Call | 84300 | 720 | 720 | 1377.1 | 83912 | 1302.9 | 85677 | +1697 | +74.2 | strong |
| Call | 84400 | 880 | 880 | 1352.6 | 83816 | 1199.8 | 85753 | +1773 | +152.8 | strong |
| Call | 84500 | 50820 | 50820 | 1340.5 | 83859 | 1191.5 | 85840 | +1860 | +149.1 | strong |
| Call | 84600 | 6300 | 6300 | 1485.1 | 84373 | 1125.5 | 86085 | +2105 | +359.6 | strong |
| Call | 84700 | 660 | 660 | 1188.6 | 83878 | 1086.2 | 85889 | +1909 | +102.4 | strong |
| Call | 84800 | 460 | 460 | 1274.2 | 84020 | 1001.0 | 86074 | +2094 | +273.2 | strong |
| Call | 84900 | 860 | 860 | 1128.3 | 83941 | 988.4 | 86028 | +2048 | +139.9 | strong |
| Call | 85000 | 36440 | 36440 | 1139.9 | 83920 | 940.5 | 86140 | +2160 | +199.4 | strong |
| Call | 85100 | 620 | 620 | 961.8 | 83722 | 959.7 | 86062 | +2082 | +2.0 | strong |
| Call | 85200 | 600 | 600 | 1013.7 | 83792 | 861.1 | 86214 | +2234 | +152.6 | strong |
| Put | 82800 | 980 | 980 | 775.1 | 83955 | 608.0 | 82025 | +1955 | +167.0 | strong |
| Put | 82900 | 600 | 600 | 860.4 | 83761 | 700.0 | 82040 | +1940 | +160.4 | strong |
| Put | 83000 | 14060 | 13844 | 949.6 | 83752 | 669.1 | 82050 | +1930 | +280.5 | strong |
| Put | 83100 | 760 | 760 | 980.3 | 83476 | 961.0 | 82120 | +1860 | +19.3 | strong |
| Put | 83200 | 840 | 840 | 1042.9 | 83611 | 732.6 | 82157 | +1823 | +310.3 | strong |
| Put | 83300 | 640 | 640 | 1106.4 | 83603 | 814.9 | 82194 | +1786 | +291.5 | strong |
| Put | 83400 | 1060 | 1060 | 1177.8 | 83497 | 747.5 | 82222 | +1758 | +430.4 | strong |
| Put | 83500 | 18800 | 18613 | 1043.6 | 83918 | 825.8 | 82456 | +1524 | +217.9 | strong |
| Put | 83600 | 1360 | 1360 | 1130.7 | 83703 | 923.4 | 82469 | +1511 | +207.3 | strong |
| Put | 83700 | 800 | 800 | 1295.1 | 83540 | 1030.0 | 82405 | +1575 | +265.1 | strong |
| Put | 83800 | 760 | 760 | 1187.5 | 83850 | 1012.9 | 82612 | +1368 | +174.6 | strong |
| Put | 83900 | 1220 | 1215 | 1174.3 | 83811 | 984.0 | 82726 | +1254 | +190.3 | strong |
| Put | 84000 | 49900 | 49900 | 1247.4 | 83873 | 1015.2 | 82753 | +1227 | +232.2 | strong |
| Put | 84100 | 1280 | 1280 | 1329.6 | 83899 | 1107.5 | 82770 | +1210 | +222.2 | strong |
| Put | 84200 | 1040 | 1040 | 1323.6 | 83991 | 1187.7 | 82876 | +1104 | +135.9 | strong |
| Put | 84300 | 1000 | 1000 | 1503.5 | 83884 | 1158.1 | 82797 | +1183 | +345.4 | strong |
| Put | 84400 | 1320 | 1320 | 1525.4 | 83861 | 1204.5 | 82875 | +1105 | +321.0 | strong |
| Put | 84500 | 50400 | 50400 | 1485.4 | 83942 | 1229.1 | 83015 | +965 | +256.3 | strong |
| Put | 84600 | 5820 | 5820 | 1292.2 | 84371 | 1287.7 | 83308 | +672 | +4.5 | strong |
| Put | 84700 | 720 | 720 | 1570.4 | 84059 | 1300.8 | 83130 | +850 | +269.7 | strong |
| Put | 84800 | 940 | 940 | 1613.2 | 84064 | 1409.2 | 83187 | +793 | +204.0 | strong |
| Put | 84900 | 700 | 700 | 2031.2 | 83501 | 1612.2 | 82869 | +1111 | +419.0 | strong |
| Put | 85000 | 27200 | 27200 | 1701.3 | 84007 | 1466.2 | 83299 | +681 | +235.1 | strong |
| Put | 85100 | 800 | 800 | 1706.3 | 84148 | 1539.0 | 83394 | +586 | +167.2 | strong |
| Put | 85200 | 760 | 760 | 1866.1 | 83994 | 1624.1 | 83334 | +646 | +242.0 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 83% | +0.21% | -0.11 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 14 | 69% | -0.07% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 7 | 43% | -0.02% | -0.44 to +0.97% |  | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put writing · walls same · near put wall | 7 | 100% | +0.20% | +0.03 to +0.47% | 0% of 2 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls same · mid walls | 6 | 50% | -0.09% | -0.70 to +0.23% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 5 | 25% | -0.45% | -1.30 to +0.26% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 75% | +0.47% | -0.10 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 3 | 100% | +0.02% | +0.02 to +0.02% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 50% | +0.22% | -0.05 to +0.48% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.31% | -0.69 to +0.07% | 0% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.01% | -0.15 to +0.16% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.07% | +0.07 to +0.07% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.26% | +0.26 to +0.26% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.80% | +0.80 to +0.80% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.38% | +0.73 to +2.02% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | -0.22% | -1.17 to +0.73% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 99 | 61% | +0.06% | up |
| intraday | weekly | writers even · few weak writers | 84 | 69% | +0.15% | up |
| intraday | weekly | call writers stronger · few weak writers | 27 | 42% | -0.14% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 5 | 67% | +0.11% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 9 | 38% | -0.17% | too few (8/10) |
| day | weekly | writers even · few weak writers | 7 | 40% | -0.16% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +0.91% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +0.73% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 63 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 35 | 83% | +0.31% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 32 | 59% | +0.14% | no clear direction |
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
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 50% | +0.41% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.50% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.73% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m down | 1 | 100% | +0.73% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +1.08% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
