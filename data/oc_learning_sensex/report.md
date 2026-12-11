# Sensex option chain pattern log
Updated 2026-12-11 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 205 snapshots over 16 trading days
- 404 patterns logged; 142 different patterns so far

## Latest read (2026-12-11 13:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 6.1 | 84456 | 1.309 | 84100 | 84000 | 86500 | ±1.55% (83144-85768) | 15.02 |
| 2026-12-31 (monthly) | 20.1 | 84456 | 1.07 | 84500 | 84000 | 84500 | ±2.67% (82201-86711) | 14.22 |

- **Weekly, last 30 min**: `PCR up · put writing · walls same · near put wall`. Seen 10 times before; Sensex was up after it 80% of the time, average -0.00%. Too few outcomes (10/20) to trade on.
  - Writers: `put writers stronger · few weak writers`. Seen 6 times before; Sensex was up after it 80% of the time, average +0.12%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `put writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.08%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near call wall`. Seen 13 times before; Sensex was up after it 46% of the time, average -0.11%. Too few outcomes (13/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 151 times before; Sensex was up after it 55% of the time, average +0.03%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 62 times before; Sensex was up after it 55% of the time, average +0.12%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR flat · put writing · walls up · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 12 times before; Sensex was up after it 42% of the time, average -0.11%. Too few outcomes (12/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 4 times before; Sensex was up after it 50% of the time, average +0.24%. Too few outcomes (4/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 86500, strongest put writers at 84000; weakest call writers at 84000, weakest put writers at 86000. Covers 61% of near-money call OI and 73% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 8400 | 7370 | 1086.1 | 83794 | 1608.9 | 84286 | -170 | -522.8 | weak |
| Call | 83300 | 13820 | 11800 | 1035.0 | 83812 | 1544.1 | 84335 | -121 | -509.1 | weak |
| Call | 83400 | 52800 | 49874 | 996.8 | 83856 | 1457.2 | 84397 | -59 | -460.3 | weak |
| Call | 83500 | 119140 | 105311 | 931.1 | 83849 | 1379.7 | 84431 | -25 | -448.6 | weak |
| Call | 83600 | 80120 | 77568 | 814.8 | 83755 | 1303.7 | 84415 | -41 | -488.9 | weak |
| Call | 83700 | 113080 | 109069 | 750.3 | 83737 | 1235.0 | 84450 | -6 | -484.7 | weak |
| Call | 83800 | 166260 | 151003 | 718.4 | 83778 | 1154.0 | 84518 | +63 | -435.6 | weak |
| Call | 83900 | 206920 | 162407 | 661.3 | 83766 | 1079.7 | 84561 | +105 | -418.4 | weak |
| Call | 84000 | 451720 | 163471 | 611.0 | 83759 | 1012.3 | 84611 | +155 | -401.3 | weak |
| Call | 84100 | 126380 | 66269 | 577.4 | 83783 | 945.0 | 84677 | +222 | -367.6 | medium |
| Call | 84200 | 98520 | 64910 | 616.0 | 83962 | 885.0 | 84816 | +360 | -269.0 | medium |
| Call | 84300 | 129860 | 66891 | 556.2 | 83934 | 824.4 | 84856 | +400 | -268.1 | strong |
| Call | 84400 | 178780 | 92872 | 598.4 | 84097 | 765.1 | 84998 | +543 | -166.7 | strong |
| Call | 84500 | 426880 | 155984 | 459.5 | 83886 | 709.8 | 84959 | +504 | -250.3 | strong |
| Call | 84600 | 207960 | 143011 | 490.6 | 84058 | 656.0 | 85091 | +635 | -165.4 | strong |
| Call | 84700 | 147140 | 101207 | 416.6 | 83966 | 606.5 | 85117 | +661 | -189.8 | strong |
| Call | 84800 | 136340 | 100968 | 333.9 | 83834 | 556.4 | 85134 | +678 | -222.5 | strong |
| Call | 84900 | 103680 | 68636 | 316.6 | 83879 | 509.9 | 85217 | +761 | -193.2 | strong |
| Call | 85000 | 385580 | 148938 | 258.3 | 83787 | 466.0 | 85258 | +802 | -207.7 | strong |
| Call | 85100 | 63540 | 38095 | 233.8 | 83794 | 427.4 | 85334 | +878 | -193.6 | strong |
| Call | 85200 | 103020 | 68396 | 252.3 | 83947 | 390.0 | 85452 | +996 | -137.7 | strong |
| Call | 85300 | 75040 | 55711 | 203.1 | 83842 | 351.8 | 85503 | +1047 | -148.7 | strong |
| Call | 85400 | 99040 | 58722 | 180.6 | 83834 | 319.2 | 85581 | +1125 | -138.6 | strong |
| Call | 85500 | 339660 | 211858 | 154.6 | 83791 | 287.2 | 85655 | +1199 | -132.6 | strong |
| Call | 85600 | 93920 | 78298 | 152.6 | 83863 | 258.6 | 85753 | +1297 | -106.0 | strong |
| Call | 85700 | 79760 | 59563 | 150.4 | 83947 | 231.8 | 85850 | +1395 | -81.4 | strong |
| Put | 83200 | 227820 | 213303 | 395.6 | 83864 | 198.4 | 82804 | +1651 | +197.2 | strong |
| Put | 83300 | 184180 | 171540 | 411.4 | 83911 | 218.0 | 82889 | +1567 | +193.4 | strong |
| Put | 83400 | 227420 | 207644 | 469.2 | 83863 | 237.2 | 82931 | +1525 | +232.1 | strong |
| Put | 83500 | 529980 | 433496 | 493.9 | 83898 | 262.6 | 83006 | +1450 | +231.4 | strong |
| Put | 83600 | 309260 | 274039 | 564.0 | 83813 | 286.0 | 83036 | +1420 | +278.0 | strong |
| Put | 83700 | 340840 | 310731 | 602.4 | 83812 | 313.0 | 83098 | +1358 | +289.4 | strong |
| Put | 83800 | 339700 | 304909 | 608.0 | 83888 | 341.0 | 83192 | +1264 | +266.9 | strong |
| Put | 83900 | 260060 | 220216 | 635.9 | 83916 | 371.2 | 83264 | +1192 | +264.7 | strong |
| Put | 84000 | 879040 | 527530 | 521.0 | 84214 | 405.7 | 83479 | +977 | +115.3 | strong |
| Put | 84100 | 189140 | 129304 | 559.8 | 84217 | 440.8 | 83540 | +916 | +119.0 | strong |
| Put | 84200 | 155800 | 127878 | 601.4 | 84222 | 474.8 | 83599 | +857 | +126.6 | strong |
| Put | 84300 | 213660 | 164433 | 571.6 | 84356 | 516.4 | 83728 | +727 | +55.3 | strong |
| Put | 84400 | 209760 | 186429 | 614.7 | 84358 | 557.4 | 83785 | +671 | +57.3 | strong |
| Put | 84500 | 322960 | 193516 | 639.1 | 84392 | 602.0 | 83861 | +595 | +37.1 | strong |
| Put | 84600 | 141480 | 92164 | 671.8 | 84420 | 648.9 | 83928 | +528 | +22.9 | strong |
| Put | 84700 | 78280 | 53017 | 733.1 | 84397 | 692.5 | 83967 | +489 | +40.5 | strong |
| Put | 84800 | 40700 | 20322 | 881.6 | 84274 | 749.4 | 83918 | +537 | +132.2 | strong |
| Put | 84900 | 26400 | 11718 | 978.9 | 84212 | 800.0 | 83921 | +535 | +178.9 | strong |
| Put | 85000 | 105340 | 26375 | 945.8 | 84340 | 859.0 | 84054 | +402 | +86.7 | strong |
| Put | 85100 | 11940 | 3362 | 1030.5 | 84315 | 918.0 | 84070 | +386 | +112.5 | strong |
| Put | 85200 | 6600 | 1752 | 1392.3 | 83963 | 963.0 | 83808 | +648 | +429.2 | strong |
| Put | 85300 | 19400 | 1780 | 1085.0 | 84411 | 1043.3 | 84215 | +241 | +41.7 | medium |
| Put | 85400 | 4640 | 600 | 1193.7 | 84350 | 1094.7 | 84206 | +250 | +99.0 | medium |
| Put | 85500 | 17080 | 3339 | 1303.0 | 84322 | 1170.0 | 84197 | +259 | +133.0 | medium |
| Put | 85600 | 3500 | 1069 | 1584.0 | 84094 | 1211.3 | 84016 | +440 | +372.7 | strong |
| Put | 85700 | 1420 | 80 | 1387.0 | 84401 | 1387.0 | 84313 | +143 | +0.0 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82700, weakest put writers at 86200. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83200 | 540 | 467 | 1628.8 | 82967 | 1570.0 | 84829 | +373 | +58.8 | medium |
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +576 | +14.4 | strong |
| Call | 83400 | 980 | 976 | 1710.6 | 83545 | 1718.7 | 85111 | +655 | -8.1 | strong |
| Call | 83500 | 14820 | 14779 | 1896.7 | 83836 | 1928.5 | 85397 | +941 | -31.8 | strong |
| Call | 83600 | 960 | 960 | 1703.8 | 83750 | 1878.8 | 85304 | +848 | -174.9 | strong |
| Call | 83700 | 1260 | 1260 | 1545.8 | 83738 | 1815.1 | 85246 | +790 | -269.3 | strong |
| Call | 83800 | 800 | 800 | 1393.8 | 83629 | 1671.8 | 85194 | +738 | -278.0 | strong |
| Call | 83900 | 1020 | 1017 | 1467.3 | 83859 | 1655.0 | 85367 | +912 | -187.7 | strong |
| Call | 84000 | 56220 | 56220 | 1529.7 | 83952 | 1625.2 | 85530 | +1074 | -95.5 | strong |
| Call | 84100 | 1240 | 1240 | 1432.2 | 84057 | 1550.0 | 85532 | +1076 | -117.8 | strong |
| Call | 84200 | 2540 | 2537 | 1539.3 | 84169 | 1480.2 | 85739 | +1283 | +59.1 | strong |
| Call | 84300 | 700 | 700 | 1350.2 | 84049 | 1443.2 | 85650 | +1194 | -93.1 | strong |
| Call | 84400 | 1400 | 1400 | 1285.4 | 84058 | 1338.4 | 85685 | +1230 | -53.0 | strong |
| Call | 84500 | 53540 | 53540 | 1327.6 | 83986 | 1294.0 | 85828 | +1372 | +33.6 | strong |
| Call | 84600 | 7020 | 7020 | 1419.2 | 84347 | 1259.8 | 86019 | +1563 | +159.4 | strong |
| Call | 84700 | 1260 | 1260 | 1207.4 | 84317 | 1146.3 | 85907 | +1452 | +61.0 | strong |
| Call | 84800 | 1240 | 1240 | 1215.2 | 84413 | 1093.0 | 86015 | +1559 | +122.2 | strong |
| Call | 84900 | 1140 | 1140 | 1129.0 | 84331 | 1095.7 | 86029 | +1573 | +33.4 | strong |
| Call | 85000 | 45280 | 45280 | 1096.7 | 84046 | 1048.0 | 86097 | +1641 | +48.8 | strong |
| Call | 85100 | 1300 | 1300 | 1153.9 | 84527 | 958.0 | 86254 | +1798 | +195.9 | strong |
| Call | 85200 | 1020 | 1020 | 1011.0 | 84396 | 923.6 | 86211 | +1755 | +87.4 | strong |
| Call | 85300 | 880 | 880 | 899.0 | 83978 | 620.0 | 86199 | +1743 | +279.0 | strong |
| Call | 85400 | 1100 | 1100 | 874.7 | 84061 | 800.0 | 86275 | +1819 | +74.7 | strong |
| Call | 85500 | 8240 | 8240 | 836.6 | 84302 | 814.1 | 86337 | +1881 | +22.4 | strong |
| Call | 85600 | 1200 | 1200 | 695.8 | 84048 | 772.6 | 86296 | +1840 | -76.8 | strong |
| Call | 85700 | 1080 | 1080 | 701.9 | 83944 | 578.5 | 86402 | +1946 | +123.4 | strong |
| Put | 83200 | 900 | 900 | 690.1 | 84076 | 550.0 | 82510 | +1946 | +140.1 | strong |
| Put | 83300 | 600 | 600 | 835.2 | 84107 | 511.1 | 82465 | +1991 | +324.1 | strong |
| Put | 83400 | 1280 | 1280 | 880.8 | 83829 | 719.5 | 82519 | +1937 | +161.3 | strong |
| Put | 83500 | 22360 | 22211 | 930.3 | 84001 | 613.0 | 82570 | +1886 | +317.4 | strong |
| Put | 83600 | 1620 | 1620 | 938.5 | 83847 | 640.8 | 82662 | +1794 | +297.6 | strong |
| Put | 83700 | 920 | 920 | 1148.0 | 83640 | 665.0 | 82552 | +1904 | +483.0 | strong |
| Put | 83800 | 1320 | 1320 | 993.3 | 84003 | 734.8 | 82807 | +1649 | +258.5 | strong |
| Put | 83900 | 1080 | 1078 | 1032.9 | 83950 | 736.4 | 82867 | +1589 | +296.6 | strong |
| Put | 84000 | 65420 | 65420 | 1096.2 | 84049 | 769.1 | 82904 | +1552 | +327.1 | strong |
| Put | 84100 | 1840 | 1840 | 1060.9 | 84107 | 915.5 | 83039 | +1417 | +145.4 | strong |
| Put | 84200 | 1560 | 1560 | 1083.2 | 84012 | 846.9 | 83117 | +1339 | +236.3 | strong |
| Put | 84300 | 1360 | 1360 | 1175.4 | 84050 | 1132.8 | 83125 | +1331 | +42.5 | strong |
| Put | 84400 | 1620 | 1620 | 1176.9 | 84131 | 930.0 | 83223 | +1233 | +246.9 | strong |
| Put | 84500 | 49460 | 49460 | 1364.7 | 84028 | 961.0 | 83135 | +1321 | +403.8 | strong |
| Put | 84600 | 5760 | 5760 | 1258.4 | 84340 | 1009.8 | 83342 | +1114 | +248.6 | strong |
| Put | 84700 | 720 | 720 | 1188.1 | 84405 | 1079.7 | 83512 | +944 | +108.4 | strong |
| Put | 84800 | 1480 | 1480 | 1253.5 | 84329 | 1106.7 | 83546 | +909 | +146.8 | strong |
| Put | 84900 | 1020 | 1020 | 1235.9 | 84356 | 1180.0 | 83664 | +792 | +55.9 | strong |
| Put | 85000 | 34180 | 34180 | 1462.7 | 84294 | 1197.5 | 83537 | +918 | +265.1 | strong |
| Put | 85100 | 1380 | 1380 | 1372.2 | 84542 | 1654.5 | 83728 | +728 | -282.2 | strong |
| Put | 85200 | 1140 | 1140 | 1258.8 | 84731 | 1532.2 | 83941 | +515 | -273.3 | strong |
| Put | 85300 | 1460 | 1460 | 1707.6 | 84207 | 1436.3 | 83592 | +863 | +271.2 | strong |
| Put | 85400 | 660 | 660 | 1717.9 | 84123 | 1531.6 | 83682 | +774 | +186.3 | strong |
| Put | 85500 | 4640 | 4640 | 1496.5 | 84339 | 1450.0 | 84004 | +452 | +46.5 | strong |
| Put | 85600 | 900 | 900 | 1844.9 | 84340 | 1555.8 | 83755 | +701 | +289.1 | strong |
| Put | 85700 | 840 | 840 | 1885.4 | 84368 | 1468.2 | 83815 | +641 | +417.1 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 26 | 85% | +0.21% | -0.34 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 15 | 53% | +0.18% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 14 | 46% | -0.11% | -0.69 to +1.03% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 11 | 36% | -0.18% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 80% | -0.00% | -0.86 to +0.47% | 0% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · call writing · walls same · near put wall | 6 | 67% | -0.01% | -0.56 to +0.29% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 5 | 60% | +0.18% | -0.33 to +0.80% | 0% of 2 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.13% | -0.52 to +1.06% | 0% of 1 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 75% | +0.61% | -0.15 to +1.03% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 4 | 0% | -0.39% | -0.53 to -0.26% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 4 | 25% | -0.31% | -0.63 to +0.07% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls same · near call wall | 3 | 67% | +0.46% | -0.10 to +0.83% | 0% of 2 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.31% | -0.15 to +1.05% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 33% of 3 | too few (3/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.29% | +0.25 to +0.34% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.07% | -0.69 to +0.82% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 100% | +0.50% | +0.19 to +0.82% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.07% | +0.07 to +0.07% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.71% | +0.71 to +0.71% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 100% | +0.12% | +0.12 to +0.12% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.71% | +0.71 to +0.71% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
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
| monthly | PCR flat · put writing · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.73% | +0.73 to +0.73% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.73% | +0.73 to +0.73% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 152 | 55% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 117 | 62% | +0.16% | up |
| intraday | weekly | call writers stronger · few weak writers | 32 | 48% | -0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | writers even · weak puts | 13 | 62% | +0.24% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 10 | 100% | +0.33% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 7 | 80% | +0.12% | too few (5/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.69% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 13 | 42% | -0.11% | no clear direction |
| day | weekly | writers even · few weak writers | 8 | 43% | -0.21% | too few (7/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.08% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.73% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 63 | 55% | +0.12% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 55 | 76% | +0.35% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 19 | 56% | +0.02% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 9 | 89% | +0.37% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.07% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 3 | 100% | +0.69% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 3 | 100% | +0.82% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.16% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 50% | +0.24% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.01% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.73% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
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
