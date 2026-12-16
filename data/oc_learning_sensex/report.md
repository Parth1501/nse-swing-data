# Sensex option chain pattern log
Updated 2026-12-16 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 243 snapshots over 19 trading days
- 480 patterns logged; 157 different patterns so far

## Latest read (2026-12-16 11:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 1.2 | 83974 | 0.891 | 84000 | 83000 | 85000 | ±0.75% (83342-84606) | 16.75 |
| 2026-12-31 (monthly) | 15.2 | 83974 | 1.02 | 84500 | 80000 | 85000 | ±2.25% (82084-85864) | 13.66 |

- **Weekly, last 30 min**: `PCR flat · put and call writing · walls same · mid walls`. Seen 4 times before; Sensex was up after it 75% of the time, average -0.10%. Too few outcomes (4/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 142 times before; Sensex was up after it 62% of the time, average +0.14%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 68 times before; Sensex was up after it 78% of the time, average +0.31%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls down · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -1.01%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 10 times before; Sensex was up after it 33% of the time, average -0.25%. Too few outcomes (9/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 5 times before; Sensex was up after it 25% of the time, average -0.04%. Too few outcomes (4/20) to trade on.
- **Monthly, last 30 min**: `PCR down · call writing · walls same · near call wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.15%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 188 times before; Sensex was up after it 57% of the time, average +0.04%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 86 times before; Sensex was up after it 62% of the time, average +0.13%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls down · near call wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.91%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 15 times before; Sensex was up after it 33% of the time, average -0.13%. Too few outcomes (15/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 6 times before; Sensex was up after it 33% of the time, average +0.16%. Too few outcomes (6/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 85000, strongest put writers at 83000; weakest call writers at 83000, weakest put writers at 84500. Covers 98% of near-money call OI and 97% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82800 | 3900 | 3900 | 1418.5 | 84003 | 1159.0 | 84219 | +244 | +259.5 | medium |
| Call | 82900 | 6000 | 6000 | 1157.3 | 83854 | 1135.7 | 84057 | +83 | +21.7 | weak |
| Call | 83000 | 58120 | 44875 | 1044.8 | 83852 | 1037.8 | 84045 | +71 | +6.9 | weak |
| Call | 83100 | 19420 | 19006 | 1048.0 | 83983 | 945.2 | 84148 | +174 | +102.8 | weak |
| Call | 83200 | 17880 | 17494 | 889.1 | 83865 | 867.0 | 84089 | +115 | +22.1 | weak |
| Call | 83300 | 25280 | 24301 | 767.1 | 83780 | 782.8 | 84067 | +93 | -15.7 | weak |
| Call | 83400 | 59580 | 57858 | 845.1 | 83875 | 700.5 | 84245 | +271 | +144.6 | medium |
| Call | 83500 | 196540 | 191439 | 670.6 | 83835 | 623.5 | 84171 | +197 | +47.1 | medium |
| Call | 83600 | 127000 | 126263 | 630.0 | 83887 | 554.7 | 84230 | +256 | +75.3 | medium |
| Call | 83700 | 274220 | 273270 | 484.2 | 83832 | 486.6 | 84184 | +210 | -2.3 | medium |
| Call | 83800 | 573280 | 570966 | 390.1 | 83812 | 422.4 | 84190 | +216 | -32.4 | medium |
| Call | 83900 | 1145900 | 1140573 | 331.1 | 83811 | 364.6 | 84231 | +257 | -33.5 | medium |
| Call | 84000 | 2864460 | 2800430 | 297.5 | 83831 | 312.8 | 84298 | +323 | -15.2 | medium |
| Call | 84100 | 1585420 | 1573111 | 247.0 | 83783 | 265.6 | 84347 | +373 | -18.6 | medium |
| Call | 84200 | 1742960 | 1739500 | 210.9 | 83751 | 224.9 | 84411 | +437 | -14.0 | strong |
| Call | 84300 | 1832600 | 1828246 | 197.2 | 83812 | 188.6 | 84497 | +523 | +8.7 | strong |
| Call | 84400 | 1160780 | 1154892 | 207.1 | 83875 | 157.3 | 84607 | +633 | +49.7 | strong |
| Call | 84500 | 3057840 | 2987463 | 258.9 | 84004 | 130.2 | 84759 | +785 | +128.8 | strong |
| Call | 84600 | 1400320 | 1384462 | 242.2 | 84031 | 107.5 | 84842 | +868 | +134.7 | strong |
| Call | 84700 | 1287840 | 1273260 | 214.0 | 84037 | 87.8 | 84914 | +940 | +126.1 | strong |
| Call | 84800 | 1342500 | 1331998 | 164.1 | 83988 | 71.5 | 84964 | +990 | +92.7 | strong |
| Call | 84900 | 1022500 | 1010910 | 152.1 | 84013 | 58.7 | 85052 | +1078 | +93.4 | strong |
| Call | 85000 | 3998440 | 3895846 | 119.0 | 83956 | 47.9 | 85119 | +1145 | +71.2 | strong |
| Call | 85100 | 1085960 | 1078312 | 89.2 | 83961 | 38.6 | 85189 | +1215 | +50.6 | strong |
| Call | 85200 | 1050620 | 1037924 | 102.0 | 84011 | 31.1 | 85302 | +1328 | +70.8 | strong |
| Put | 82800 | 815840 | 808125 | 72.3 | 84027 | 30.1 | 82728 | +1246 | +42.2 | strong |
| Put | 82900 | 720780 | 714584 | 84.6 | 83960 | 37.6 | 82815 | +1159 | +47.0 | strong |
| Put | 83000 | 2549940 | 2440840 | 91.4 | 84075 | 46.8 | 82909 | +1065 | +44.6 | strong |
| Put | 83100 | 863560 | 858326 | 101.3 | 83999 | 58.0 | 82999 | +975 | +43.3 | strong |
| Put | 83200 | 1096380 | 1091849 | 116.9 | 83982 | 71.8 | 83083 | +891 | +45.1 | strong |
| Put | 83300 | 1033580 | 1027596 | 144.3 | 83998 | 88.3 | 83156 | +818 | +55.9 | strong |
| Put | 83400 | 956760 | 948513 | 189.1 | 83941 | 108.0 | 83211 | +763 | +81.1 | strong |
| Put | 83500 | 2213160 | 2175860 | 208.2 | 83967 | 131.6 | 83292 | +682 | +76.6 | strong |
| Put | 83600 | 1192520 | 1180221 | 247.0 | 83914 | 159.4 | 83353 | +621 | +87.6 | strong |
| Put | 83700 | 1363240 | 1353897 | 287.8 | 83919 | 192.4 | 83412 | +562 | +95.4 | strong |
| Put | 83800 | 1638280 | 1620845 | 345.8 | 83873 | 229.3 | 83454 | +520 | +116.5 | strong |
| Put | 83900 | 1906020 | 1887611 | 362.2 | 83894 | 270.8 | 83538 | +436 | +91.4 | strong |
| Put | 84000 | 2427960 | 2314789 | 357.4 | 84075 | 319.4 | 83643 | +332 | +38.0 | medium |
| Put | 84100 | 749140 | 736893 | 426.8 | 83995 | 371.0 | 83673 | +301 | +55.8 | medium |
| Put | 84200 | 503040 | 496780 | 501.9 | 84031 | 429.9 | 83698 | +276 | +72.0 | medium |
| Put | 84300 | 319000 | 309653 | 463.7 | 84345 | 495.0 | 83836 | +138 | -31.3 | weak |
| Put | 84400 | 198700 | 195856 | 494.8 | 84375 | 565.0 | 83905 | +69 | -70.2 | weak |
| Put | 84500 | 546560 | 525059 | 432.4 | 84546 | 636.8 | 84068 | -94 | -204.4 | weak |
| Put | 84600 | 260700 | 252375 | 492.6 | 84532 | 713.7 | 84107 | -133 | -221.1 | weak |
| Put | 84700 | 221300 | 215482 | 514.9 | 84591 | 799.6 | 84185 | -211 | -284.7 | weak |
| Put | 84800 | 133440 | 129670 | 606.7 | 84532 | 877.1 | 84193 | -219 | -270.4 | weak |
| Put | 84900 | 81580 | 78512 | 719.5 | 84485 | 963.4 | 84180 | -206 | -243.8 | weak |
| Put | 85000 | 164100 | 151647 | 747.4 | 84495 | 1052.5 | 84253 | -278 | -305.1 | weak |
| Put | 85100 | 27920 | 25752 | 861.7 | 84468 | 1143.3 | 84238 | -264 | -281.6 | weak |
| Put | 85200 | 21440 | 20340 | 902.9 | 84522 | 1223.4 | 84297 | -323 | -320.5 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84500; weakest call writers at -, weakest put writers at 85500. Covers 99% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82800 | 1800 | 1742 | 2176.6 | 83626 | 1886.2 | 84977 | +1003 | +290.3 | strong |
| Call | 82900 | 320 | 294 | 1777.1 | 82912 | 1803.5 | 84677 | +703 | -26.4 | strong |
| Call | 83000 | 7320 | 7288 | 2006.0 | 83839 | 1740.8 | 85006 | +1032 | +265.2 | strong |
| Call | 83100 | 620 | 592 | 1651.4 | 82867 | 1691.8 | 84751 | +777 | -40.5 | strong |
| Call | 83200 | 500 | 432 | 1628.8 | 82967 | 2300.0 | 84829 | +855 | -671.2 | strong |
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +1058 | +14.4 | strong |
| Call | 83400 | 980 | 976 | 1695.8 | 83566 | 1469.0 | 85096 | +1122 | +226.8 | strong |
| Call | 83500 | 14920 | 14881 | 1877.6 | 83853 | 1400.0 | 85378 | +1404 | +477.6 | strong |
| Call | 83600 | 780 | 780 | 1671.0 | 83794 | 1273.8 | 85271 | +1297 | +397.2 | strong |
| Call | 83700 | 1600 | 1600 | 1454.7 | 83788 | 1260.0 | 85155 | +1181 | +194.7 | strong |
| Call | 83800 | 960 | 960 | 1303.6 | 83803 | 1175.0 | 85104 | +1130 | +128.6 | strong |
| Call | 83900 | 1480 | 1477 | 1390.2 | 83921 | 1120.0 | 85290 | +1316 | +270.2 | strong |
| Call | 84000 | 45560 | 45560 | 1484.2 | 83957 | 1085.0 | 85484 | +1510 | +399.2 | strong |
| Call | 84100 | 2820 | 2820 | 1191.6 | 83996 | 1019.9 | 85292 | +1318 | +171.7 | strong |
| Call | 84200 | 3000 | 2998 | 1365.5 | 84077 | 972.2 | 85565 | +1591 | +393.2 | strong |
| Call | 84300 | 1680 | 1680 | 1147.6 | 84082 | 901.0 | 85448 | +1474 | +246.6 | strong |
| Call | 84400 | 1760 | 1760 | 1175.4 | 84148 | 869.2 | 85575 | +1601 | +306.1 | strong |
| Call | 84500 | 51400 | 51400 | 1264.7 | 84022 | 830.0 | 85765 | +1791 | +434.7 | strong |
| Call | 84600 | 7060 | 7060 | 1364.0 | 84356 | 769.9 | 85964 | +1990 | +594.2 | strong |
| Call | 84700 | 2340 | 2340 | 1104.0 | 84378 | 771.6 | 85804 | +1830 | +332.4 | strong |
| Call | 84800 | 2160 | 2160 | 1070.4 | 84333 | 690.0 | 85870 | +1896 | +380.4 | strong |
| Call | 84900 | 1920 | 1920 | 1020.3 | 84319 | 661.0 | 85920 | +1946 | +359.3 | strong |
| Call | 85000 | 72740 | 72740 | 941.8 | 84085 | 622.5 | 85942 | +1968 | +319.2 | strong |
| Call | 85100 | 1460 | 1460 | 1115.1 | 84516 | 880.0 | 86215 | +2241 | +235.1 | strong |
| Call | 85200 | 980 | 980 | 1009.5 | 84401 | 989.5 | 86210 | +2235 | +20.1 | strong |
| Put | 82800 | 1500 | 1500 | 625.8 | 83929 | 390.1 | 82174 | +1800 | +235.7 | strong |
| Put | 82900 | 1100 | 1100 | 635.4 | 84001 | 269.1 | 82265 | +1709 | +366.3 | strong |
| Put | 83000 | 19480 | 19363 | 678.1 | 84071 | 457.9 | 82322 | +1652 | +220.2 | strong |
| Put | 83100 | 1120 | 1120 | 669.5 | 84068 | 476.2 | 82430 | +1544 | +193.3 | strong |
| Put | 83200 | 1080 | 1080 | 631.9 | 84200 | 346.8 | 82568 | +1406 | +285.1 | strong |
| Put | 83300 | 920 | 920 | 659.4 | 84287 | 365.0 | 82641 | +1333 | +294.4 | strong |
| Put | 83400 | 1220 | 1220 | 812.8 | 83946 | 587.1 | 82587 | +1387 | +225.7 | strong |
| Put | 83500 | 20460 | 20353 | 868.1 | 84049 | 595.4 | 82632 | +1342 | +272.7 | strong |
| Put | 83600 | 1400 | 1400 | 845.8 | 83869 | 676.0 | 82754 | +1220 | +169.8 | strong |
| Put | 83700 | 860 | 860 | 980.6 | 83754 | 698.7 | 82719 | +1255 | +281.9 | strong |
| Put | 83800 | 1040 | 1040 | 909.5 | 83977 | 750.4 | 82891 | +1084 | +159.1 | strong |
| Put | 83900 | 820 | 819 | 990.7 | 83912 | 758.9 | 82909 | +1065 | +231.9 | strong |
| Put | 84000 | 55020 | 55020 | 1055.6 | 84058 | 805.0 | 82944 | +1030 | +250.6 | strong |
| Put | 84100 | 1540 | 1540 | 1024.7 | 84098 | 873.9 | 83075 | +899 | +150.8 | strong |
| Put | 84200 | 1140 | 1140 | 964.3 | 84074 | 921.2 | 83236 | +738 | +43.0 | strong |
| Put | 84300 | 1100 | 1100 | 1071.2 | 84170 | 953.7 | 83229 | +745 | +117.5 | strong |
| Put | 84400 | 960 | 960 | 1084.6 | 84249 | 1020.2 | 83315 | +659 | +64.4 | strong |
| Put | 84500 | 56840 | 56840 | 1259.7 | 84029 | 1025.0 | 83240 | +734 | +234.7 | strong |
| Put | 84600 | 5480 | 5480 | 1141.2 | 84399 | 1074.8 | 83459 | +515 | +66.3 | strong |
| Put | 84700 | 740 | 740 | 1104.9 | 84447 | 1190.0 | 83595 | +379 | -85.2 | strong |
| Put | 84800 | 2020 | 2020 | 1087.0 | 84363 | 1247.8 | 83713 | +261 | -160.7 | medium |
| Put | 84900 | 900 | 900 | 1191.8 | 84410 | 1275.2 | 83708 | +266 | -83.4 | medium |
| Put | 85000 | 47720 | 47720 | 1377.7 | 84267 | 1349.8 | 83622 | +352 | +27.9 | medium |
| Put | 85100 | 1420 | 1420 | 1364.2 | 84543 | 1035.2 | 83736 | +238 | +329.1 | medium |
| Put | 85200 | 1100 | 1100 | 1258.8 | 84731 | 1500.0 | 83941 | +33 | -241.2 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 27 | 86% | +0.23% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 26 | 71% | +0.18% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 16 | 50% | -0.06% | -0.69 to +1.20% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 12 | 42% | -0.15% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 33% of 3 | too few (7/10) |
| weekly | PCR down · call writing · walls same · near put wall | 7 | 71% | +0.07% | -0.56 to +0.56% | 0% of 2 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 50% | -0.16% | -0.63 to +0.24% | 100% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 0% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 1 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.60% | -0.15 to +1.20% | 0% of 1 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 5 | 80% | +0.49% | -0.05 to +1.05% | 33% of 3 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 1 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 5 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 60% | -0.03% | -0.29 to +0.25% | 33% of 3 | too few (5/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 50% | -0.07% | -0.43 to +0.16% | 50% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 100% | +0.05% | +0.01 to +0.07% |  | too few (3/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.42% | -0.10 to +1.01% | 0% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 0% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · near call wall | 3 | 100% | +0.15% | +0.15 to +0.15% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 67% | +0.38% | -0.04 to +1.00% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 3 | 100% | +0.26% | +0.07 to +0.54% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 50% | +0.08% | -0.15 to +0.31% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.19% | +0.06 to +0.31% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 2 | 100% | +0.15% | +0.15 to +0.15% |  | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | +0.09% | -0.10 to +0.28% | 100% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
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
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 2 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.58% | -0.58 to -0.58% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.58% | -0.58 to -0.58% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 189 | 57% | +0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers | 143 | 62% | +0.14% | up |
| intraday | weekly | call writers stronger · few weak writers | 39 | 58% | -0.04% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | writers even · weak puts | 14 | 64% | +0.27% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 10 | 100% | +0.35% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 16 | 33% | -0.13% | no clear direction |
| day | weekly | writers even · few weak writers | 11 | 33% | -0.25% | too few (9/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 52% | -0.05% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 87 | 62% | +0.13% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 49% | -0.01% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 69 | 78% | +0.31% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 24 | 65% | +0.08% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 50% | -0.30% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 9 | 89% | +0.41% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 3 | 100% | +0.75% | too few (3/10) |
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
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +0.31% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.32% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 7 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.44% | too few (4/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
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
