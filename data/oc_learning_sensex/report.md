# Sensex option chain pattern log
Updated 2026-12-09 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 173 snapshots over 14 trading days
- 341 patterns logged; 124 different patterns so far

## Latest read (2026-12-09 11:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 1.2 | 84627 | 0.776 | 84600 | 84000 | 86000 | ±0.84% (83916-85339) | 18.73 |
| 2026-12-31 (monthly) | 22.2 | 84627 | 1.03 | 84500 | 84000 | 85000 | ±2.67% (82369-86886) | 13.31 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls up · near put wall`. Seen 3 times before; Sensex was up after it 67% of the time, average +0.30%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 100 times before; Sensex was up after it 65% of the time, average +0.16%. History points to a bull call debit spread, ATM to about the call wall 86000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 40 times before; Sensex was up after it 96% of the time, average +0.53%. History points to a bull call debit spread, ATM to about the call wall 86000.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 7 times before; Sensex was up after it 50% of the time, average -0.09%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 50% of the time, average +0.41%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR down · quiet OI · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 122 times before; Sensex was up after it 59% of the time, average +0.06%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 37 times before; Sensex was up after it 74% of the time, average +0.33%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls up · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.63%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 10 times before; Sensex was up after it 40% of the time, average -0.12%. Too few outcomes (10/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.50%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 84000, weakest put writers at 85000. Covers 93% of near-money call OI and 91% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83400 | 64740 | 8013 | 930.7 | 83964 | 1306.8 | 84331 | -297 | -376.1 | weak |
| Call | 83500 | 91920 | 16456 | 919.0 | 84003 | 1224.5 | 84419 | -208 | -305.5 | weak |
| Call | 83600 | 56320 | 14913 | 768.3 | 83912 | 1130.0 | 84368 | -259 | -361.7 | weak |
| Call | 83700 | 46840 | 15793 | 730.9 | 83950 | 1049.1 | 84431 | -196 | -318.2 | weak |
| Call | 83800 | 53400 | 28128 | 712.7 | 84047 | 961.5 | 84513 | -115 | -248.8 | weak |
| Call | 83900 | 63100 | 46327 | 629.0 | 83963 | 876.4 | 84529 | -98 | -247.4 | weak |
| Call | 84000 | 319880 | 233476 | 633.1 | 84193 | 793.5 | 84633 | +6 | -160.4 | weak |
| Call | 84100 | 100760 | 71103 | 642.7 | 84297 | 716.5 | 84743 | +115 | -73.8 | weak |
| Call | 84200 | 134460 | 111961 | 579.5 | 84353 | 640.2 | 84780 | +152 | -60.6 | weak |
| Call | 84300 | 227700 | 199178 | 510.4 | 84418 | 570.0 | 84810 | +183 | -59.6 | weak |
| Call | 84400 | 539320 | 527847 | 447.5 | 84477 | 503.0 | 84848 | +220 | -55.5 | medium |
| Call | 84500 | 1682620 | 1627988 | 417.3 | 84504 | 445.2 | 84917 | +290 | -27.9 | medium |
| Call | 84600 | 1529880 | 1514866 | 382.3 | 84543 | 388.1 | 84982 | +355 | -5.8 | medium |
| Call | 84700 | 1986740 | 1968157 | 382.1 | 84646 | 336.0 | 85082 | +455 | +46.1 | strong |
| Call | 84800 | 1830000 | 1783236 | 365.1 | 84696 | 289.6 | 85165 | +538 | +75.5 | strong |
| Call | 84900 | 1561340 | 1531823 | 311.3 | 84686 | 247.5 | 85211 | +584 | +63.8 | strong |
| Call | 85000 | 3146600 | 2992163 | 260.9 | 84621 | 208.3 | 85261 | +634 | +52.6 | strong |
| Call | 85100 | 1329920 | 1306520 | 258.5 | 84711 | 175.9 | 85358 | +731 | +82.6 | strong |
| Call | 85200 | 1335020 | 1305519 | 228.4 | 84701 | 149.1 | 85428 | +801 | +79.3 | strong |
| Call | 85300 | 1188300 | 1149823 | 175.7 | 84640 | 124.2 | 85476 | +848 | +51.5 | strong |
| Call | 85400 | 1022500 | 993402 | 156.2 | 84698 | 103.5 | 85556 | +929 | +52.8 | strong |
| Call | 85500 | 2556520 | 2410566 | 120.2 | 84619 | 84.9 | 85620 | +993 | +35.3 | strong |
| Call | 85600 | 1140180 | 1093196 | 110.7 | 84673 | 69.6 | 85711 | +1083 | +41.1 | strong |
| Call | 85700 | 837400 | 787558 | 91.1 | 84666 | 56.2 | 85791 | +1164 | +34.9 | strong |
| Call | 85800 | 994160 | 946545 | 73.6 | 84638 | 46.2 | 85874 | +1246 | +27.4 | strong |
| Put | 83400 | 663760 | 561796 | 87.6 | 84616 | 45.2 | 83312 | +1315 | +42.4 | strong |
| Put | 83500 | 1921600 | 1579278 | 97.8 | 84616 | 54.8 | 83402 | +1225 | +43.0 | strong |
| Put | 83600 | 801720 | 631529 | 125.9 | 84520 | 65.4 | 83474 | +1153 | +60.5 | strong |
| Put | 83700 | 897980 | 766698 | 118.2 | 84636 | 77.5 | 83582 | +1045 | +40.6 | strong |
| Put | 83800 | 952600 | 856035 | 151.8 | 84591 | 91.7 | 83648 | +979 | +60.1 | strong |
| Put | 83900 | 879020 | 792048 | 192.6 | 84530 | 109.0 | 83707 | +920 | +83.7 | strong |
| Put | 84000 | 2784380 | 2620758 | 187.0 | 84620 | 129.2 | 83813 | +814 | +57.8 | strong |
| Put | 84100 | 815240 | 782619 | 216.3 | 84597 | 152.7 | 83884 | +744 | +63.7 | strong |
| Put | 84200 | 1050480 | 1014200 | 237.9 | 84583 | 180.0 | 83962 | +665 | +58.0 | strong |
| Put | 84300 | 1086720 | 1071711 | 239.8 | 84679 | 209.9 | 84060 | +567 | +29.9 | strong |
| Put | 84400 | 1383960 | 1368249 | 290.0 | 84627 | 245.0 | 84110 | +517 | +45.0 | strong |
| Put | 84500 | 2607840 | 2579197 | 292.4 | 84709 | 281.6 | 84208 | +420 | +10.7 | strong |
| Put | 84600 | 1417360 | 1413603 | 324.4 | 84702 | 323.6 | 84276 | +352 | +0.8 | medium |
| Put | 84700 | 996820 | 995186 | 362.8 | 84718 | 371.8 | 84337 | +290 | -8.9 | medium |
| Put | 84800 | 573580 | 571728 | 407.7 | 84740 | 426.0 | 84392 | +235 | -18.3 | medium |
| Put | 84900 | 238880 | 238058 | 452.3 | 84754 | 485.0 | 84448 | +180 | -32.7 | weak |
| Put | 85000 | 641260 | 629347 | 486.4 | 84825 | 547.9 | 84514 | +114 | -61.5 | weak |
| Put | 85100 | 112460 | 111910 | 471.7 | 84973 | 613.9 | 84628 | -1 | -142.1 | weak |
| Put | 85200 | 145340 | 144606 | 511.7 | 84991 | 676.8 | 84688 | -61 | -165.0 | weak |
| Put | 85300 | 72700 | 70305 | 585.1 | 84954 | 758.4 | 84715 | -88 | -173.3 | weak |
| Put | 85400 | 30640 | 29605 | 649.7 | 84952 | 838.8 | 84750 | -123 | -189.1 | weak |
| Put | 85500 | 81160 | 73357 | 776.0 | 84865 | 922.2 | 84724 | -97 | -146.2 | weak |
| Put | 85600 | 24860 | 24580 | 844.7 | 84857 | 1001.0 | 84755 | -128 | -156.3 | weak |
| Put | 85700 | 12400 | 12150 | 881.1 | 84915 | 1082.8 | 84819 | -192 | -201.7 | weak |
| Put | 85800 | 12400 | 12027 | 996.1 | 84859 | 1174.5 | 84804 | -177 | -178.5 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 83100, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83400 | 1100 | 1095 | 1715.9 | 83508 | 2188.1 | 85116 | +489 | -472.2 | strong |
| Call | 83500 | 15000 | 14956 | 1919.0 | 83837 | 2038.3 | 85419 | +792 | -119.3 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +706 | -642.7 | strong |
| Call | 83700 | 980 | 980 | 1572.7 | 83566 | 1982.8 | 85273 | +645 | -410.1 | strong |
| Call | 83800 | 520 | 520 | 1472.3 | 83474 | 1830.0 | 85272 | +645 | -357.7 | strong |
| Call | 83900 | 1300 | 1293 | 1517.1 | 83775 | 1778.0 | 85417 | +790 | -261.0 | strong |
| Call | 84000 | 51220 | 51220 | 1563.3 | 83937 | 1800.0 | 85563 | +936 | -236.7 | strong |
| Call | 84100 | 940 | 940 | 1552.1 | 84095 | 1610.0 | 85652 | +1025 | -57.9 | strong |
| Call | 84200 | 2320 | 2317 | 1597.0 | 84185 | 1552.7 | 85797 | +1170 | +44.3 | strong |
| Call | 84300 | 760 | 760 | 1401.6 | 84002 | 1485.8 | 85702 | +1074 | -84.2 | strong |
| Call | 84400 | 1020 | 1020 | 1372.9 | 83983 | 1540.0 | 85773 | +1146 | -167.1 | strong |
| Call | 84500 | 47200 | 47200 | 1365.6 | 83956 | 1485.0 | 85866 | +1238 | -119.4 | strong |
| Call | 84600 | 5860 | 5860 | 1479.1 | 84377 | 1324.8 | 86079 | +1452 | +154.4 | strong |
| Call | 84700 | 1100 | 1100 | 1298.0 | 84368 | 1353.1 | 85998 | +1371 | -55.1 | strong |
| Call | 84800 | 840 | 840 | 1320.5 | 84511 | 1293.9 | 86121 | +1493 | +26.6 | strong |
| Call | 84900 | 1080 | 1080 | 1216.5 | 84348 | 1178.3 | 86117 | +1489 | +38.2 | strong |
| Call | 85000 | 37840 | 37840 | 1145.1 | 84020 | 1199.0 | 86145 | +1518 | -53.9 | strong |
| Call | 85100 | 1240 | 1240 | 1191.9 | 84560 | 1133.8 | 86292 | +1665 | +58.1 | strong |
| Call | 85200 | 920 | 920 | 1114.1 | 84497 | 1022.3 | 86314 | +1687 | +91.8 | strong |
| Call | 85300 | 680 | 680 | 921.0 | 83926 | 960.3 | 86221 | +1594 | -39.3 | strong |
| Call | 85400 | 920 | 920 | 952.6 | 84003 | 1084.1 | 86353 | +1725 | -131.5 | strong |
| Call | 85500 | 7760 | 7760 | 941.0 | 84356 | 940.5 | 86441 | +1814 | +0.4 | strong |
| Call | 85600 | 580 | 580 | 987.7 | 84542 | 984.8 | 86588 | +1960 | +2.9 | strong |
| Call | 85700 | 740 | 740 | 825.0 | 84076 | 1007.1 | 86525 | +1898 | -182.1 | strong |
| Call | 85800 | 1280 | 1280 | 667.3 | 83457 | 699.0 | 86467 | +1840 | -31.7 | strong |
| Put | 83400 | 740 | 740 | 1049.4 | 83724 | 600.0 | 82351 | +2277 | +449.4 | strong |
| Put | 83500 | 17760 | 17593 | 1013.8 | 83967 | 560.0 | 82486 | +2141 | +453.8 | strong |
| Put | 83600 | 860 | 860 | 1114.5 | 83736 | 587.8 | 82486 | +2142 | +526.7 | strong |
| Put | 83700 | 740 | 740 | 1275.2 | 83575 | 599.5 | 82425 | +2202 | +675.7 | strong |
| Put | 83800 | 680 | 680 | 1127.3 | 83945 | 596.5 | 82673 | +1955 | +530.7 | strong |
| Put | 83900 | 1060 | 1057 | 1061.6 | 83945 | 745.7 | 82838 | +1789 | +315.9 | strong |
| Put | 84000 | 56440 | 56440 | 1127.5 | 84064 | 720.4 | 82872 | +1755 | +407.1 | strong |
| Put | 84100 | 1380 | 1380 | 1122.0 | 84192 | 681.5 | 82978 | +1649 | +440.6 | strong |
| Put | 84200 | 1160 | 1160 | 1191.6 | 84109 | 820.6 | 83008 | +1619 | +371.0 | strong |
| Put | 84300 | 1120 | 1120 | 1377.6 | 84023 | 816.3 | 82922 | +1705 | +561.3 | strong |
| Put | 84400 | 1300 | 1300 | 1333.8 | 84063 | 880.0 | 83066 | +1561 | +453.8 | strong |
| Put | 84500 | 46760 | 46760 | 1441.8 | 83990 | 888.9 | 83058 | +1569 | +552.9 | strong |
| Put | 84600 | 5660 | 5660 | 1262.8 | 84390 | 933.5 | 83337 | +1290 | +329.3 | strong |
| Put | 84700 | 980 | 980 | 1220.8 | 84389 | 1052.7 | 83479 | +1148 | +168.1 | strong |
| Put | 84800 | 1540 | 1540 | 1267.8 | 84444 | 1018.0 | 83532 | +1095 | +249.8 | strong |
| Put | 84900 | 940 | 940 | 1472.1 | 84159 | 1088.7 | 83428 | +1199 | +383.4 | strong |
| Put | 85000 | 36900 | 36900 | 1472.4 | 84303 | 1109.3 | 83528 | +1100 | +363.1 | strong |
| Put | 85100 | 1380 | 1380 | 1383.3 | 84544 | 1189.3 | 83717 | +911 | +194.0 | strong |
| Put | 85200 | 1260 | 1260 | 1262.1 | 84738 | 1206.9 | 83938 | +689 | +55.2 | strong |
| Put | 85300 | 1440 | 1440 | 1717.6 | 84201 | 1139.7 | 83582 | +1045 | +578.0 | strong |
| Put | 85400 | 580 | 580 | 1750.6 | 84110 | 1395.0 | 83649 | +978 | +355.6 | strong |
| Put | 85500 | 5520 | 5520 | 1505.5 | 84379 | 1339.2 | 83995 | +633 | +166.3 | strong |
| Put | 85600 | 680 | 680 | 1972.9 | 84282 | 1402.7 | 83627 | +1000 | +570.2 | strong |
| Put | 85700 | 780 | 780 | 1981.1 | 84326 | 1337.7 | 83719 | +908 | +643.4 | strong |
| Put | 85800 | 880 | 880 | 1998.8 | 84322 | 1473.0 | 83801 | +826 | +525.9 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 12 | 58% | +0.28% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | -0.01% | -0.86 to +0.47% | 0% of 2 | too few (9/10) |
| weekly | PCR down · call writing · walls same · mid walls | 9 | 33% | -0.16% | -0.70 to +0.77% | 50% of 2 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 7 | 43% | -0.21% | -0.61 to +0.21% |  | too few (7/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 1 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · call writing · walls down · mid walls | 5 | 40% | -0.22% | -0.95 to +0.44% | 50% of 2 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | +0.30% | -0.31 to +1.08% | 50% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.13% | +0.05 to +0.21% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · near put wall | 3 | 67% | +0.27% | -0.33 to +0.80% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 50% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 0% | -0.57% | -0.57 to -0.57% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.21% | +0.21 to +0.21% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.63% | -0.63 to -0.63% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.26% | +0.26 to +0.26% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.26% | +0.26 to +0.26% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 123 | 59% | +0.06% | no clear direction |
| intraday | weekly | writers even · few weak writers | 101 | 65% | +0.16% | up |
| intraday | weekly | call writers stronger · few weak writers | 29 | 46% | -0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.69% | too few (4/10) |
| intraday | weekly | writers even · weak puts | 5 | 67% | +0.11% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 11 | 40% | -0.12% | no clear direction |
| day | weekly | writers even · few weak writers | 8 | 50% | -0.09% | too few (6/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.01% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 41 | 96% | +0.53% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 38 | 74% | +0.33% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 16 | 53% | +0.03% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.39% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 5 | 20% | -0.09% | too few (5/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.47% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +0.42% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.26% | too few (7/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 50% | +0.41% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.50% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.35% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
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
