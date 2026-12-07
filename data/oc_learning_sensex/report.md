# Sensex option chain pattern log
Updated 2026-12-07 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 147 snapshots over 12 trading days
- 289 patterns logged; 110 different patterns so far

## Latest read (2026-12-07 11:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 3.2 | 83918 | 1.266 | 84000 | 83500 | 84000 | ±1.3% (82827-85009) | 17.46 |
| 2026-12-31 (monthly) | 24.2 | 83918 | 1.062 | 84500 | 83500 | 84500 | ±2.95% (81446-86391) | 14.1 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls down · near call wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.69%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 81 times before; Sensex was up after it 68% of the time, average +0.14%. History points to a bull call debit spread, ATM to about the call wall 84000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 32 times before; Sensex was up after it 81% of the time, average +0.32%. Too few outcomes (16/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 40% of the time, average -0.16%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 50% of the time, average +0.41%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 96 times before; Sensex was up after it 60% of the time, average +0.05%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 29 times before; Sensex was up after it 56% of the time, average +0.12%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR down · unwinding · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 38% of the time, average -0.17%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.50%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82000, weakest put writers at 84500. Covers 45% of near-money call OI and 39% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82700 | 4440 | 217 | 1465.0 | 83842 | 1491.8 | 84165 | +247 | -26.8 | medium |
| Call | 82800 | 5880 | 206 | 1328.3 | 83842 | 1388.3 | 84128 | +210 | -60.0 | medium |
| Call | 82900 | 5980 | 367 | 1256.0 | 83846 | 1318.8 | 84156 | +238 | -62.8 | medium |
| Call | 83000 | 47820 | 1447 | 1164.5 | 83827 | 1240.7 | 84164 | +246 | -76.2 | medium |
| Call | 83100 | 25560 | 6899 | 1084.4 | 83831 | 1164.0 | 84184 | +266 | -79.6 | medium |
| Call | 83200 | 40140 | 3928 | 976.2 | 83786 | 1087.6 | 84176 | +258 | -111.3 | medium |
| Call | 83300 | 52960 | 372 | 914.7 | 83793 | 1011.5 | 84215 | +297 | -96.8 | medium |
| Call | 83400 | 88640 | 3819 | 869.0 | 83825 | 937.4 | 84269 | +351 | -68.4 | medium |
| Call | 83500 | 274120 | 36619 | 794.1 | 83812 | 869.6 | 84294 | +376 | -75.5 | medium |
| Call | 83600 | 120780 | 23505 | 731.0 | 83798 | 804.0 | 84331 | +413 | -73.0 | strong |
| Call | 83700 | 157780 | 37758 | 662.5 | 83787 | 738.9 | 84362 | +444 | -76.4 | strong |
| Call | 83800 | 273040 | 96403 | 617.9 | 83804 | 678.1 | 84418 | +500 | -60.2 | strong |
| Call | 83900 | 292860 | 172253 | 592.7 | 83859 | 620.6 | 84493 | +575 | -27.9 | strong |
| Call | 84000 | 889260 | 459789 | 586.3 | 83938 | 565.2 | 84586 | +668 | +21.1 | strong |
| Call | 84100 | 376500 | 184017 | 578.5 | 84021 | 513.0 | 84679 | +760 | +65.5 | strong |
| Call | 84200 | 269700 | 150192 | 506.0 | 83974 | 463.7 | 84706 | +788 | +42.3 | strong |
| Call | 84300 | 216900 | 107476 | 448.0 | 83949 | 418.3 | 84748 | +830 | +29.7 | strong |
| Call | 84400 | 199360 | 131540 | 397.2 | 83937 | 375.9 | 84797 | +879 | +21.4 | strong |
| Call | 84500 | 541940 | 280344 | 366.8 | 83950 | 336.7 | 84867 | +949 | +30.1 | strong |
| Call | 84600 | 168580 | 107619 | 339.5 | 83978 | 299.9 | 84939 | +1021 | +39.6 | strong |
| Call | 84700 | 225080 | 145400 | 298.8 | 83973 | 266.1 | 84999 | +1081 | +32.7 | strong |
| Call | 84800 | 209400 | 84670 | 255.7 | 83942 | 235.3 | 85056 | +1138 | +20.4 | strong |
| Call | 84900 | 139120 | 31180 | 215.2 | 83901 | 207.3 | 85115 | +1197 | +7.8 | strong |
| Call | 85000 | 558160 | 269200 | 213.2 | 83980 | 182.6 | 85213 | +1295 | +30.6 | strong |
| Call | 85100 | 119220 | 60520 | 190.4 | 83991 | 158.3 | 85290 | +1372 | +32.1 | strong |
| Put | 82700 | 131480 | 46220 | 144.4 | 83948 | 134.0 | 82556 | +1362 | +10.4 | strong |
| Put | 82800 | 214040 | 74447 | 154.0 | 84032 | 149.9 | 82646 | +1272 | +4.1 | strong |
| Put | 82900 | 156960 | 66768 | 167.6 | 84049 | 167.3 | 82732 | +1186 | +0.2 | strong |
| Put | 83000 | 721840 | 264200 | 190.1 | 84002 | 187.9 | 82810 | +1108 | +2.2 | strong |
| Put | 83100 | 175460 | 57400 | 215.7 | 83993 | 208.8 | 82884 | +1034 | +6.9 | strong |
| Put | 83200 | 702920 | 93574 | 227.8 | 84005 | 233.6 | 82972 | +946 | -5.8 | strong |
| Put | 83300 | 250960 | 81760 | 264.1 | 83996 | 258.4 | 83036 | +882 | +5.6 | strong |
| Put | 83400 | 313240 | 106580 | 294.2 | 84009 | 286.6 | 83106 | +812 | +7.6 | strong |
| Put | 83500 | 924820 | 317026 | 310.5 | 84052 | 317.1 | 83190 | +729 | -6.6 | strong |
| Put | 83600 | 354300 | 114519 | 353.0 | 84012 | 351.6 | 83247 | +671 | +1.4 | strong |
| Put | 83700 | 352520 | 130260 | 410.0 | 83959 | 386.4 | 83290 | +628 | +23.6 | strong |
| Put | 83800 | 471960 | 252960 | 437.8 | 83974 | 427.3 | 83362 | +556 | +10.5 | strong |
| Put | 83900 | 482180 | 282940 | 457.2 | 84035 | 470.0 | 83443 | +475 | -12.8 | strong |
| Put | 84000 | 871780 | 527420 | 497.8 | 84035 | 515.7 | 83502 | +416 | -17.9 | strong |
| Put | 84100 | 285760 | 197097 | 540.3 | 84038 | 562.0 | 83560 | +358 | -21.7 | medium |
| Put | 84200 | 157300 | 79174 | 589.2 | 84059 | 612.0 | 83611 | +307 | -22.8 | medium |
| Put | 84300 | 78520 | 41648 | 646.8 | 84035 | 668.0 | 83653 | +265 | -21.2 | medium |
| Put | 84400 | 57480 | 26725 | 724.5 | 84008 | 726.9 | 83676 | +243 | -2.4 | medium |
| Put | 84500 | 106660 | 49637 | 752.2 | 84061 | 788.0 | 83748 | +170 | -35.8 | weak |
| Put | 84600 | 24680 | 10747 | 822.5 | 84031 | 851.5 | 83778 | +141 | -29.1 | weak |
| Put | 84700 | 18700 | 7694 | 875.7 | 84036 | 915.6 | 83824 | +94 | -39.9 | weak |
| Put | 84800 | 16300 | 5836 | 953.7 | 84011 | 986.4 | 83846 | +72 | -32.7 | weak |
| Put | 84900 | 6480 | 632 | 1062.1 | 83957 | 1047.2 | 83838 | +80 | +14.8 | weak |
| Put | 85000 | 62660 | 26473 | 1133.3 | 83989 | 1128.2 | 83867 | +51 | +5.2 | weak |
| Put | 85100 | 3400 | 755 | 1159.1 | 84005 | 1187.5 | 83941 | -23 | -28.4 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 86000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2148.9 | 84546 | +628 | -303.4 | strong |
| Call | 82800 | 1520 | 1455 | 2270.6 | 83505 | 2198.3 | 85071 | +1153 | +72.3 | strong |
| Call | 82900 | 360 | 331 | 1777.1 | 82912 | 1735.8 | 84677 | +759 | +41.3 | strong |
| Call | 83000 | 5020 | 4974 | 2025.0 | 83541 | 2098.1 | 85025 | +1107 | -73.0 | strong |
| Call | 83100 | 640 | 611 | 1650.1 | 82825 | 1550.0 | 84750 | +832 | +100.1 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +916 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +1133 | -182.9 | strong |
| Call | 83400 | 1160 | 1154 | 1694.2 | 83465 | 1912.3 | 85094 | +1176 | -218.1 | strong |
| Call | 83500 | 15320 | 15274 | 1912.5 | 83821 | 1750.0 | 85413 | +1494 | +162.5 | strong |
| Call | 83600 | 960 | 960 | 1704.2 | 83611 | 1676.1 | 85304 | +1386 | +28.1 | strong |
| Call | 83700 | 1020 | 1020 | 1558.5 | 83507 | 1650.0 | 85259 | +1340 | -91.5 | strong |
| Call | 83800 | 720 | 720 | 1468.4 | 83450 | 1636.3 | 85268 | +1350 | -167.9 | strong |
| Call | 83900 | 2000 | 1988 | 1502.9 | 83732 | 1499.0 | 85403 | +1485 | +3.9 | strong |
| Call | 84000 | 49360 | 49360 | 1512.5 | 83769 | 1461.2 | 85513 | +1594 | +51.4 | strong |
| Call | 84100 | 1180 | 1180 | 1474.4 | 83834 | 1335.2 | 85574 | +1656 | +139.3 | strong |
| Call | 84200 | 2260 | 2256 | 1597.4 | 84157 | 1329.3 | 85797 | +1879 | +268.1 | strong |
| Call | 84300 | 640 | 640 | 1390.9 | 83917 | 1350.0 | 85691 | +1773 | +40.9 | strong |
| Call | 84400 | 880 | 880 | 1352.6 | 83816 | 1268.2 | 85753 | +1834 | +84.4 | strong |
| Call | 84500 | 51100 | 51100 | 1340.7 | 83859 | 1197.3 | 85841 | +1923 | +143.3 | strong |
| Call | 84600 | 6060 | 6060 | 1500.2 | 84391 | 1135.2 | 86100 | +2182 | +365.0 | strong |
| Call | 84700 | 660 | 660 | 1188.6 | 83878 | 1086.2 | 85889 | +1971 | +102.4 | strong |
| Call | 84800 | 460 | 460 | 1274.2 | 84020 | 1001.0 | 86074 | +2156 | +273.2 | strong |
| Call | 84900 | 720 | 720 | 1157.0 | 83942 | 1031.8 | 86057 | +2139 | +125.2 | strong |
| Call | 85000 | 36240 | 36240 | 1141.1 | 83920 | 936.2 | 86141 | +2223 | +204.9 | strong |
| Call | 85100 | 620 | 620 | 961.8 | 83722 | 959.7 | 86062 | +2144 | +2.0 | strong |
| Put | 82700 | 940 | 940 | 875.7 | 83636 | 762.5 | 81824 | +2094 | +113.2 | strong |
| Put | 82800 | 980 | 980 | 775.1 | 83955 | 644.5 | 82025 | +1893 | +130.6 | strong |
| Put | 82900 | 600 | 600 | 860.4 | 83761 | 700.0 | 82040 | +1878 | +160.4 | strong |
| Put | 83000 | 13980 | 13763 | 952.4 | 83750 | 672.8 | 82048 | +1870 | +279.7 | strong |
| Put | 83100 | 760 | 760 | 980.3 | 83476 | 961.0 | 82120 | +1798 | +19.3 | strong |
| Put | 83200 | 840 | 840 | 1042.9 | 83611 | 732.6 | 82157 | +1761 | +310.3 | strong |
| Put | 83300 | 640 | 640 | 1106.4 | 83603 | 814.9 | 82194 | +1725 | +291.5 | strong |
| Put | 83400 | 1060 | 1060 | 1177.8 | 83497 | 862.2 | 82222 | +1696 | +315.6 | strong |
| Put | 83500 | 18500 | 18313 | 1047.1 | 83918 | 840.0 | 82453 | +1465 | +207.1 | strong |
| Put | 83600 | 1360 | 1360 | 1130.7 | 83703 | 923.4 | 82469 | +1449 | +207.3 | strong |
| Put | 83700 | 800 | 800 | 1295.1 | 83540 | 1030.0 | 82405 | +1513 | +265.1 | strong |
| Put | 83800 | 900 | 900 | 1187.5 | 83850 | 911.6 | 82612 | +1306 | +275.9 | strong |
| Put | 83900 | 1140 | 1135 | 1187.7 | 83799 | 973.5 | 82712 | +1206 | +214.2 | strong |
| Put | 84000 | 48340 | 48340 | 1257.1 | 83868 | 1034.8 | 82743 | +1175 | +222.3 | strong |
| Put | 84100 | 1460 | 1460 | 1329.6 | 83899 | 1117.0 | 82770 | +1148 | +212.7 | strong |
| Put | 84200 | 1060 | 1060 | 1323.6 | 83991 | 1158.2 | 82876 | +1042 | +165.3 | strong |
| Put | 84300 | 980 | 980 | 1510.5 | 83882 | 1229.0 | 82789 | +1129 | +281.5 | strong |
| Put | 84400 | 1320 | 1320 | 1530.4 | 83860 | 1170.7 | 82870 | +1048 | +359.7 | strong |
| Put | 84500 | 50200 | 50200 | 1486.4 | 83942 | 1255.7 | 83014 | +904 | +230.7 | strong |
| Put | 84600 | 5840 | 5840 | 1292.2 | 84374 | 1305.4 | 83308 | +610 | -13.2 | strong |
| Put | 84700 | 720 | 720 | 1570.4 | 84059 | 1300.8 | 83130 | +788 | +269.7 | strong |
| Put | 84800 | 960 | 960 | 1613.2 | 84064 | 1471.9 | 83187 | +731 | +141.3 | strong |
| Put | 84900 | 700 | 700 | 2031.2 | 83501 | 1612.2 | 82869 | +1049 | +419.0 | strong |
| Put | 85000 | 27400 | 27400 | 1701.3 | 84007 | 1523.3 | 83299 | +619 | +177.9 | strong |
| Put | 85100 | 800 | 800 | 1706.3 | 84148 | 1539.0 | 83394 | +524 | +167.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 83% | +0.20% | -0.18 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 14 | 69% | -0.07% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| weekly | PCR up · put writing · walls same · near put wall | 7 | 100% | +0.20% | +0.03 to +0.47% | 0% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 6 | 33% | -0.06% | -0.44 to +0.97% |  | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls same · mid walls | 5 | 40% | -0.14% | -0.70 to +0.23% | 50% of 2 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 5 | 25% | -0.47% | -1.30 to +0.19% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 75% | +0.46% | -0.18 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 50% | +0.18% | -0.12 to +0.48% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 0% | -0.69% | -0.69 to -0.69% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | -0.03% | -0.15 to +0.09% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.19% | +0.19 to +0.19% |  | too few (1/10) |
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
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.34% | +0.66 to +2.02% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | -0.26% | -1.17 to +0.66% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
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
| intraday | monthly | writers even · few weak writers | 97 | 60% | +0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers | 82 | 68% | +0.14% | up |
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
| day | weekly | writers even · weak puts | 2 | 100% | +0.87% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +0.66% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 63 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 33 | 81% | +0.32% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 30 | 56% | +0.12% | no clear direction |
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
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.66% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m down | 1 | 100% | +0.66% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +1.08% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
