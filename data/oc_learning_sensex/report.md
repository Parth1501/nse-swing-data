# Sensex option chain pattern log
Updated 2026-12-07 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 155 snapshots over 12 trading days
- 305 patterns logged; 113 different patterns so far

## Latest read (2026-12-07 15:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 3.0 | 84478 | 1.112 | 84000 | 80000 | 88000 | ±1.24% (83434-85522) | 17.09 |
| 2026-12-31 (monthly) | 24.0 | 84478 | 0.982 | 84500 | 84000 | 84500 | ±2.87% (82054-86902) | 13.96 |

- **Weekly, last 30 min**: `PCR down · unwinding · walls down · mid walls`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.02%. Too few outcomes (1/20) to trade on.
  - Writers: `put writers stronger · few weak writers`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.48%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 2 times before; Sensex was up after it 100% of the time, average +0.48%. Too few outcomes (2/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `put writers stronger · few weak writers`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m up`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR down · call writing · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 104 times before; Sensex was up after it 67% of the time, average +0.14%. History points to a bull call debit spread, ATM to about the call wall 84500.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 63 times before; Sensex was up after it 66% of the time, average +0.05%. History points to a bull call debit spread, ATM to about the call wall 84500.
- **Monthly, today vs previous day**: `PCR down · unwinding · walls up · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 38% of the time, average -0.17%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 5 times before; Sensex was up after it 40% of the time, average -0.41%. Too few outcomes (5/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 86000, strongest put writers at 84000; weakest call writers at 84000, weakest put writers at -. Covers 51% of near-money call OI and 50% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 42980 | 3677 | 969.7 | 83914 | 1292.7 | 84270 | -208 | -322.9 | weak |
| Call | 83400 | 76860 | 8282 | 887.8 | 83875 | 1202.0 | 84288 | -190 | -314.1 | weak |
| Call | 83500 | 163100 | 24652 | 798.9 | 83828 | 1130.0 | 84299 | -179 | -331.1 | weak |
| Call | 83600 | 82440 | 19311 | 734.4 | 83817 | 1049.0 | 84334 | -144 | -314.6 | weak |
| Call | 83700 | 72060 | 21179 | 675.5 | 83822 | 975.0 | 84375 | -103 | -299.5 | weak |
| Call | 83800 | 90920 | 39242 | 617.7 | 83816 | 903.6 | 84418 | -60 | -285.9 | weak |
| Call | 83900 | 111820 | 78799 | 581.1 | 83857 | 833.2 | 84481 | +3 | -252.1 | weak |
| Call | 84000 | 584660 | 346468 | 572.9 | 83931 | 766.5 | 84573 | +95 | -193.6 | weak |
| Call | 84100 | 190540 | 102277 | 558.9 | 83994 | 703.3 | 84659 | +181 | -144.4 | weak |
| Call | 84200 | 185280 | 118000 | 486.9 | 83955 | 645.0 | 84687 | +209 | -158.2 | medium |
| Call | 84300 | 157460 | 88204 | 431.4 | 83928 | 591.5 | 84731 | +253 | -160.0 | medium |
| Call | 84400 | 142120 | 97207 | 392.6 | 83933 | 538.0 | 84793 | +314 | -145.3 | medium |
| Call | 84500 | 363740 | 217766 | 349.6 | 83931 | 485.2 | 84850 | +372 | -135.6 | medium |
| Call | 84600 | 102380 | 71640 | 321.8 | 83948 | 438.1 | 84922 | +444 | -116.2 | strong |
| Call | 84700 | 126560 | 86302 | 292.2 | 83972 | 392.0 | 84992 | +514 | -99.8 | strong |
| Call | 84800 | 164280 | 83007 | 245.3 | 83940 | 350.0 | 85045 | +567 | -104.7 | strong |
| Call | 84900 | 90600 | 33180 | 199.0 | 83875 | 316.0 | 85099 | +621 | -117.0 | strong |
| Call | 85000 | 519760 | 280314 | 203.2 | 83966 | 278.4 | 85203 | +725 | -75.2 | strong |
| Call | 85100 | 81780 | 47062 | 178.3 | 83963 | 246.0 | 85278 | +800 | -67.7 | strong |
| Call | 85200 | 112600 | 70081 | 147.8 | 83946 | 219.4 | 85348 | +870 | -71.7 | strong |
| Call | 85300 | 114100 | 62894 | 125.6 | 83935 | 189.2 | 85426 | +947 | -63.7 | strong |
| Call | 85400 | 98840 | 55702 | 107.9 | 83912 | 162.9 | 85508 | +1030 | -55.0 | strong |
| Call | 85500 | 374700 | 203820 | 96.0 | 83926 | 143.1 | 85596 | +1118 | -47.1 | strong |
| Call | 85600 | 108760 | 59716 | 85.9 | 83933 | 123.3 | 85686 | +1208 | -37.4 | strong |
| Call | 85700 | 119620 | 56832 | 78.4 | 83954 | 106.7 | 85778 | +1300 | -28.2 | strong |
| Put | 83300 | 193120 | 68043 | 262.2 | 83989 | 159.8 | 83038 | +1440 | +102.3 | strong |
| Put | 83400 | 259760 | 115018 | 290.1 | 83978 | 175.2 | 83110 | +1368 | +114.9 | strong |
| Put | 83500 | 661640 | 257463 | 310.0 | 84030 | 200.2 | 83190 | +1288 | +109.8 | strong |
| Put | 83600 | 378180 | 169469 | 304.8 | 84081 | 221.7 | 83295 | +1183 | +83.2 | strong |
| Put | 83700 | 304520 | 122948 | 399.8 | 83970 | 247.8 | 83300 | +1178 | +152.0 | strong |
| Put | 83800 | 344780 | 204348 | 435.4 | 83963 | 275.9 | 83365 | +1114 | +159.5 | strong |
| Put | 83900 | 337100 | 216451 | 460.4 | 84010 | 308.6 | 83440 | +1038 | +151.8 | strong |
| Put | 84000 | 860220 | 618315 | 468.1 | 84049 | 341.2 | 83532 | +946 | +126.8 | strong |
| Put | 84100 | 236600 | 183735 | 496.4 | 84078 | 375.4 | 83604 | +874 | +120.9 | strong |
| Put | 84200 | 215620 | 160908 | 498.0 | 84128 | 416.2 | 83702 | +776 | +81.8 | strong |
| Put | 84300 | 114660 | 90840 | 538.2 | 84128 | 461.0 | 83762 | +716 | +77.2 | strong |
| Put | 84400 | 101360 | 75253 | 586.4 | 84136 | 509.0 | 83814 | +665 | +77.4 | strong |
| Put | 84500 | 116920 | 70897 | 687.7 | 84099 | 558.6 | 83812 | +666 | +129.1 | strong |
| Put | 84600 | 27680 | 16777 | 774.1 | 84062 | 611.6 | 83826 | +652 | +162.5 | strong |
| Put | 84700 | 19900 | 10870 | 880.9 | 84011 | 661.3 | 83819 | +659 | +219.6 | strong |
| Put | 84800 | 13180 | 6306 | 958.9 | 83981 | 723.0 | 83841 | +637 | +235.9 | strong |
| Put | 84900 | 8360 | 3294 | 1001.1 | 84030 | 784.7 | 83899 | +579 | +216.4 | strong |
| Put | 85000 | 58120 | 28916 | 1079.8 | 84025 | 847.2 | 83920 | +558 | +232.6 | strong |
| Put | 85100 | 5100 | 2734 | 1129.2 | 84018 | 916.5 | 83971 | +507 | +212.7 | strong |
| Put | 85200 | 5320 | 3404 | 1157.3 | 84150 | 985.8 | 84043 | +435 | +171.6 | strong |
| Put | 85300 | 6500 | 690 | 1280.7 | 84033 | 1064.0 | 84019 | +459 | +216.7 | strong |
| Put | 85400 | 3100 | 864 | 1288.8 | 84110 | 1131.7 | 84111 | +367 | +157.1 | medium |
| Put | 85500 | 19580 | 5245 | 1500.8 | 83984 | 1210.0 | 83999 | +479 | +290.8 | strong |
| Put | 85600 | 880 | 237 | 1606.1 | 83956 | 1292.4 | 83994 | +484 | +313.7 | strong |
| Put | 85700 | 640 | 59 | 1586.9 | 84054 | 1380.0 | 84113 | +365 | +206.9 | medium |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84500; weakest call writers at 82700, weakest put writers at 86200. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +573 | -182.9 | strong |
| Call | 83400 | 1120 | 1114 | 1694.2 | 83465 | 2028.0 | 85094 | +616 | -333.8 | strong |
| Call | 83500 | 15140 | 15095 | 1911.8 | 83821 | 1972.2 | 85412 | +934 | -60.3 | strong |
| Call | 83600 | 840 | 840 | 1704.2 | 83611 | 1800.0 | 85304 | +826 | -95.8 | strong |
| Call | 83700 | 1100 | 1100 | 1561.7 | 83545 | 1816.0 | 85262 | +784 | -254.3 | strong |
| Call | 83800 | 680 | 680 | 1472.3 | 83474 | 1590.0 | 85272 | +794 | -117.7 | strong |
| Call | 83900 | 1580 | 1571 | 1507.8 | 83755 | 1709.9 | 85408 | +930 | -202.1 | strong |
| Call | 84000 | 51120 | 51120 | 1521.9 | 83820 | 1655.5 | 85522 | +1044 | -133.5 | strong |
| Call | 84100 | 1040 | 1040 | 1474.4 | 83834 | 1549.0 | 85574 | +1096 | -74.6 | strong |
| Call | 84200 | 2200 | 2197 | 1594.9 | 84154 | 1525.3 | 85795 | +1317 | +69.6 | strong |
| Call | 84300 | 800 | 800 | 1381.2 | 83947 | 1480.0 | 85681 | +1203 | -98.8 | strong |
| Call | 84400 | 920 | 920 | 1346.3 | 83821 | 1207.9 | 85746 | +1268 | +138.4 | strong |
| Call | 84500 | 48260 | 48260 | 1340.3 | 83872 | 1350.0 | 85840 | +1362 | -9.7 | strong |
| Call | 84600 | 6160 | 6160 | 1480.8 | 84369 | 1285.0 | 86081 | +1603 | +195.8 | strong |
| Call | 84700 | 700 | 700 | 1180.9 | 83881 | 1053.1 | 85881 | +1403 | +127.8 | strong |
| Call | 84800 | 500 | 500 | 1262.8 | 84034 | 1186.0 | 86063 | +1585 | +76.8 | strong |
| Call | 84900 | 840 | 840 | 1128.3 | 83941 | 1028.7 | 86028 | +1550 | +99.6 | strong |
| Call | 85000 | 37000 | 37000 | 1138.6 | 83929 | 1085.1 | 86139 | +1660 | +53.5 | strong |
| Call | 85100 | 620 | 620 | 961.8 | 83722 | 959.7 | 86062 | +1584 | +2.0 | strong |
| Call | 85200 | 600 | 600 | 1013.7 | 83792 | 861.1 | 86214 | +1736 | +152.6 | strong |
| Call | 85300 | 680 | 680 | 867.7 | 83756 | 915.1 | 86168 | +1690 | -47.4 | strong |
| Call | 85400 | 720 | 720 | 870.9 | 83618 | 891.5 | 86271 | +1793 | -20.7 | strong |
| Call | 85500 | 3200 | 3200 | 874.4 | 83813 | 857.5 | 86374 | +1896 | +16.9 | strong |
| Call | 85600 | 220 | 220 | 757.6 | 83637 | 812.5 | 86358 | +1879 | -55.0 | strong |
| Call | 85700 | 540 | 540 | 733.2 | 83626 | 775.7 | 86433 | +1955 | -42.5 | strong |
| Put | 83300 | 520 | 520 | 1106.4 | 83603 | 646.0 | 82194 | +2285 | +460.4 | strong |
| Put | 83400 | 780 | 780 | 1158.1 | 83530 | 676.5 | 82242 | +2236 | +481.6 | strong |
| Put | 83500 | 17680 | 17504 | 1043.4 | 83918 | 701.5 | 82457 | +2022 | +341.9 | strong |
| Put | 83600 | 940 | 940 | 1114.5 | 83736 | 749.8 | 82486 | +1993 | +364.7 | strong |
| Put | 83700 | 800 | 800 | 1295.1 | 83540 | 763.7 | 82405 | +2073 | +531.4 | strong |
| Put | 83800 | 760 | 760 | 1177.5 | 83866 | 808.1 | 82622 | +1856 | +369.4 | strong |
| Put | 83900 | 1140 | 1137 | 1099.5 | 83867 | 871.9 | 82801 | +1678 | +227.6 | strong |
| Put | 84000 | 49560 | 49560 | 1237.2 | 83882 | 873.5 | 82763 | +1715 | +363.7 | strong |
| Put | 84100 | 1380 | 1380 | 1298.6 | 83929 | 915.0 | 82801 | +1677 | +383.6 | strong |
| Put | 84200 | 1160 | 1160 | 1289.7 | 84003 | 943.8 | 82910 | +1568 | +345.9 | strong |
| Put | 84300 | 1060 | 1060 | 1477.6 | 83902 | 995.5 | 82822 | +1656 | +482.1 | strong |
| Put | 84400 | 1400 | 1400 | 1499.1 | 83880 | 1065.4 | 82901 | +1577 | +433.7 | strong |
| Put | 84500 | 50880 | 50880 | 1481.1 | 83947 | 1074.2 | 83019 | +1459 | +406.9 | strong |
| Put | 84600 | 5800 | 5800 | 1291.5 | 84372 | 1112.4 | 83308 | +1170 | +179.2 | strong |
| Put | 84700 | 720 | 720 | 1570.4 | 84059 | 1262.0 | 83130 | +1349 | +308.5 | strong |
| Put | 84800 | 980 | 980 | 1597.3 | 84081 | 1224.8 | 83203 | +1275 | +372.6 | strong |
| Put | 84900 | 700 | 700 | 2031.2 | 83501 | 1612.2 | 82869 | +1609 | +419.0 | strong |
| Put | 85000 | 27800 | 27800 | 1691.2 | 84015 | 1300.0 | 83309 | +1169 | +391.2 | strong |
| Put | 85100 | 800 | 800 | 1706.3 | 84148 | 1539.0 | 83394 | +1084 | +167.2 | strong |
| Put | 85200 | 760 | 760 | 1866.1 | 83994 | 1624.1 | 83334 | +1144 | +242.0 | strong |
| Put | 85300 | 1320 | 1320 | 1961.8 | 83915 | 1781.5 | 83338 | +1140 | +180.3 | strong |
| Put | 85400 | 520 | 520 | 1969.3 | 83848 | 1564.9 | 83431 | +1047 | +404.4 | strong |
| Put | 85500 | 1540 | 1540 | 2267.8 | 83602 | 1585.0 | 83232 | +1246 | +682.8 | strong |
| Put | 85600 | 840 | 840 | 2077.2 | 84179 | 1594.1 | 83523 | +955 | +483.1 | strong |
| Put | 85700 | 940 | 940 | 2098.6 | 84213 | 2386.0 | 83601 | +877 | -287.4 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 14 | 69% | -0.07% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 11 | 64% | +0.33% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| weekly | PCR up · put writing · walls same · near put wall | 7 | 100% | +0.20% | +0.03 to +0.47% | 0% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 6 | 50% | +0.01% | -0.70 to +0.77% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 5 | 25% | -0.31% | -1.30 to +0.86% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 2 | 100% | +0.57% | +0.34 to +0.80% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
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
| monthly | PCR down · unwinding · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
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
| intraday | monthly | writers even · few weak writers | 105 | 67% | +0.14% | up |
| intraday | weekly | writers even · few weak writers | 89 | 74% | +0.24% | up |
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
| day | monthly | writers even · few weak writers | 9 | 38% | -0.17% | too few (8/10) |
| day | weekly | writers even · few weak writers | 6 | 40% | -0.16% | too few (5/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 |  |  | too few (0/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 64 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 6 | 40% | -0.41% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 3 | 50% | +0.41% | too few (2/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 50% | +0.50% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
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
