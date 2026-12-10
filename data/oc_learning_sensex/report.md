# Sensex option chain pattern log
Updated 2026-12-10 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 193 snapshots over 15 trading days
- 381 patterns logged; 135 different patterns so far

## Latest read (2026-12-10 14:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 0.0 | 83983 | 0.757 | 84000 | 83900 | 84200 | ±0.16% (83853-84114) | 21.84 |
| 2026-12-31 (monthly) | 21.0 | 83983 | 1.024 | 84500 | 83500 | 84500 | ±2.71% (81710-86256) | 13.91 |

- **Weekly, last 30 min**: `PCR up · put writing · walls up · near put wall`. Seen 3 times before; Sensex was up after it 67% of the time, average +0.27%. Too few outcomes (3/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 13 times before; Sensex was up after it 46% of the time, average +0.07%. Too few outcomes (13/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 8 times before; Sensex was up after it 25% of the time, average -0.13%. Too few outcomes (8/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 142 times before; Sensex was up after it 54% of the time, average +0.02%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 57 times before; Sensex was up after it 57% of the time, average +0.14%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 11 times before; Sensex was up after it 36% of the time, average -0.17%. Too few outcomes (11/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 33% of the time, average +0.13%. Too few outcomes (3/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 84300, strongest put writers at 83500; weakest call writers at 84000, weakest put writers at 83900. Covers 99% of near-money call OI and 97% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82800 | 11040 | 8441 | 1251.2 | 84014 | 1210.0 | 84051 | +68 | +41.2 | weak |
| Call | 82900 | 11500 | 8283 | 1144.1 | 84015 | 1112.8 | 84044 | +61 | +31.3 | weak |
| Call | 83000 | 32520 | 21175 | 1106.0 | 84095 | 1000.7 | 84106 | +123 | +105.3 | weak |
| Call | 83100 | 20460 | 8878 | 1091.8 | 83982 | 915.1 | 84192 | +209 | +176.8 | medium |
| Call | 83200 | 35100 | 13842 | 1066.6 | 84186 | 802.5 | 84267 | +283 | +264.0 | medium |
| Call | 83300 | 40180 | 19618 | 834.1 | 84084 | 705.0 | 84134 | +151 | +129.1 | weak |
| Call | 83400 | 68380 | 38173 | 595.7 | 83975 | 605.0 | 83996 | +12 | -9.3 | weak |
| Call | 83500 | 334900 | 288848 | 564.2 | 84058 | 502.1 | 84064 | +81 | +62.1 | weak |
| Call | 83600 | 144040 | 119097 | 436.4 | 84011 | 402.9 | 84036 | +53 | +33.5 | weak |
| Call | 83700 | 377380 | 357797 | 359.2 | 84043 | 304.4 | 84059 | +76 | +54.8 | weak |
| Call | 83800 | 971100 | 959895 | 240.1 | 84016 | 210.3 | 84040 | +57 | +29.7 | weak |
| Call | 83900 | 2754560 | 2746329 | 147.0 | 83995 | 128.0 | 84047 | +64 | +19.1 | weak |
| Call | 84000 | 8833540 | 8788746 | 108.0 | 84011 | 65.7 | 84108 | +125 | +42.3 | weak |
| Call | 84100 | 8440600 | 8429265 | 80.9 | 84050 | 29.8 | 84181 | +198 | +51.1 | medium |
| Call | 84200 | 9272140 | 9266389 | 99.3 | 84166 | 12.3 | 84299 | +316 | +87.0 | medium |
| Call | 84300 | 7213320 | 7208067 | 124.3 | 84269 | 5.6 | 84424 | +441 | +118.7 | strong |
| Call | 84400 | 4922520 | 4921159 | 145.8 | 84339 | 3.1 | 84546 | +563 | +142.6 | strong |
| Call | 84500 | 6024620 | 6007298 | 147.3 | 84374 | 2.5 | 84647 | +664 | +144.8 | strong |
| Call | 84600 | 3310400 | 3306938 | 146.3 | 84449 | 2.0 | 84746 | +763 | +144.2 | strong |
| Call | 84700 | 3389380 | 3385172 | 125.5 | 84461 | 1.8 | 84825 | +842 | +123.7 | strong |
| Call | 84800 | 3142660 | 3131250 | 109.9 | 84474 | 1.6 | 84910 | +927 | +108.2 | strong |
| Call | 84900 | 1939680 | 1933534 | 97.5 | 84490 | 1.4 | 84997 | +1014 | +96.0 | strong |
| Call | 85000 | 5354160 | 5314348 | 74.0 | 84468 | 1.4 | 85074 | +1091 | +72.6 | strong |
| Call | 85100 | 1716740 | 1711541 | 73.6 | 84501 | 1.2 | 85174 | +1190 | +72.4 | strong |
| Call | 85200 | 1884740 | 1875453 | 72.5 | 84521 | 1.1 | 85272 | +1289 | +71.3 | strong |
| Put | 82800 | 876560 | 833453 | 15.5 | 84503 | 0.7 | 82784 | +1199 | +14.9 | strong |
| Put | 82900 | 767400 | 736038 | 18.1 | 84498 | 0.7 | 82882 | +1101 | +17.5 | strong |
| Put | 83000 | 3203300 | 3010893 | 23.7 | 84488 | 0.7 | 82976 | +1007 | +23.0 | strong |
| Put | 83100 | 1126600 | 1088765 | 15.1 | 84389 | 0.7 | 83085 | +898 | +14.4 | strong |
| Put | 83200 | 1562260 | 1321964 | 20.9 | 84472 | 0.8 | 83179 | +804 | +20.2 | strong |
| Put | 83300 | 1788740 | 1744027 | 20.2 | 84483 | 0.9 | 83280 | +703 | +19.2 | strong |
| Put | 83400 | 2490660 | 2443870 | 19.1 | 84418 | 1.1 | 83381 | +602 | +18.1 | strong |
| Put | 83500 | 3874000 | 3742693 | 26.7 | 84372 | 1.5 | 83473 | +510 | +25.2 | strong |
| Put | 83600 | 2905660 | 2819855 | 27.5 | 84365 | 2.2 | 83572 | +411 | +25.3 | strong |
| Put | 83700 | 5409740 | 5343750 | 27.1 | 84254 | 4.2 | 83673 | +310 | +23.0 | medium |
| Put | 83800 | 7381520 | 7331919 | 33.5 | 84217 | 10.6 | 83766 | +217 | +23.0 | medium |
| Put | 83900 | 7891460 | 7846583 | 44.5 | 84206 | 27.6 | 83856 | +128 | +16.9 | weak |
| Put | 84000 | 7400560 | 7353724 | 69.5 | 84393 | 64.8 | 83930 | +53 | +4.7 | weak |
| Put | 84100 | 2581660 | 2576298 | 89.2 | 84330 | 127.8 | 84011 | -28 | -38.6 | weak |
| Put | 84200 | 1233040 | 1229482 | 109.6 | 84425 | 211.2 | 84090 | -107 | -101.7 | weak |
| Put | 84300 | 1056760 | 1055666 | 141.7 | 84435 | 303.9 | 84158 | -175 | -162.2 | weak |
| Put | 84400 | 964840 | 963912 | 170.4 | 84463 | 402.2 | 84230 | -246 | -231.8 | weak |
| Put | 84500 | 1010300 | 1008333 | 238.4 | 84520 | 499.3 | 84262 | -278 | -260.9 | weak |
| Put | 84600 | 658920 | 658760 | 294.3 | 84501 | 602.1 | 84306 | -322 | -307.8 | weak |
| Put | 84700 | 435980 | 435890 | 373.2 | 84495 | 700.2 | 84327 | -344 | -327.0 | weak |
| Put | 84800 | 239500 | 239340 | 429.4 | 84530 | 801.5 | 84371 | -387 | -372.1 | weak |
| Put | 84900 | 137960 | 137804 | 491.4 | 84577 | 900.0 | 84409 | -425 | -408.6 | weak |
| Put | 85000 | 192100 | 190346 | 540.4 | 84645 | 992.9 | 84460 | -476 | -452.5 | weak |
| Put | 85100 | 41820 | 41671 | 527.0 | 84845 | 1087.7 | 84573 | -590 | -560.7 | weak |
| Put | 85200 | 47700 | 47482 | 532.7 | 84947 | 1189.0 | 84667 | -684 | -656.3 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85500. Covers 99% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82800 | 1360 | 1302 | 2270.6 | 83505 | 2941.4 | 85071 | +1088 | -670.9 | strong |
| Call | 82900 | 340 | 312 | 1777.1 | 82912 | 2772.2 | 84677 | +694 | -995.1 | strong |
| Call | 83000 | 4960 | 4920 | 2050.8 | 83624 | 2101.0 | 85051 | +1068 | -50.2 | strong |
| Call | 83100 | 620 | 591 | 1650.1 | 82825 | 2150.0 | 84750 | +767 | -499.9 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +851 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +1068 | -182.9 | strong |
| Call | 83400 | 1120 | 1115 | 1726.2 | 83535 | 2147.3 | 85126 | +1143 | -421.1 | strong |
| Call | 83500 | 15160 | 15117 | 1914.3 | 83843 | 1640.0 | 85414 | +1431 | +274.3 | strong |
| Call | 83600 | 760 | 760 | 1733.4 | 83672 | 1567.8 | 85333 | +1350 | +165.6 | strong |
| Call | 83700 | 1100 | 1100 | 1612.4 | 83689 | 1508.7 | 85312 | +1329 | +103.8 | strong |
| Call | 83800 | 520 | 520 | 1472.3 | 83474 | 1830.0 | 85272 | +1289 | -357.7 | strong |
| Call | 83900 | 1500 | 1494 | 1515.3 | 83871 | 1418.1 | 85415 | +1432 | +97.2 | strong |
| Call | 84000 | 51960 | 51960 | 1561.6 | 83953 | 1366.3 | 85562 | +1578 | +195.2 | strong |
| Call | 84100 | 1500 | 1500 | 1446.3 | 84044 | 1273.5 | 85546 | +1563 | +172.8 | strong |
| Call | 84200 | 2660 | 2657 | 1550.7 | 84179 | 1244.7 | 85751 | +1768 | +306.0 | strong |
| Call | 84300 | 1020 | 1020 | 1380.5 | 84071 | 1191.8 | 85680 | +1697 | +188.7 | strong |
| Call | 84400 | 1660 | 1660 | 1328.1 | 84088 | 1131.2 | 85728 | +1745 | +196.8 | strong |
| Call | 84500 | 55480 | 55480 | 1341.3 | 83992 | 1096.6 | 85841 | +1858 | +244.7 | strong |
| Call | 84600 | 7020 | 7020 | 1441.1 | 84374 | 1034.2 | 86041 | +2058 | +406.9 | strong |
| Call | 84700 | 2080 | 2080 | 1212.0 | 84324 | 986.8 | 85912 | +1929 | +225.2 | strong |
| Call | 84800 | 1460 | 1460 | 1260.6 | 84484 | 946.1 | 86061 | +2078 | +314.5 | strong |
| Call | 84900 | 1860 | 1860 | 1144.4 | 84352 | 902.7 | 86044 | +2061 | +241.7 | strong |
| Call | 85000 | 43180 | 43180 | 1118.9 | 84059 | 861.9 | 86119 | +2136 | +257.0 | strong |
| Call | 85100 | 1580 | 1580 | 1153.9 | 84527 | 926.7 | 86254 | +2271 | +227.2 | strong |
| Call | 85200 | 1660 | 1660 | 1030.7 | 84427 | 776.2 | 86231 | +2248 | +254.5 | strong |
| Put | 82800 | 740 | 740 | 753.1 | 83990 | 415.0 | 82047 | +1936 | +338.1 | strong |
| Put | 82900 | 880 | 880 | 688.4 | 84003 | 489.5 | 82212 | +1771 | +198.9 | strong |
| Put | 83000 | 15360 | 15191 | 810.7 | 83972 | 554.4 | 82189 | +1794 | +256.3 | strong |
| Put | 83100 | 900 | 900 | 747.2 | 83957 | 461.4 | 82353 | +1630 | +285.8 | strong |
| Put | 83200 | 820 | 820 | 701.8 | 84078 | 648.9 | 82498 | +1485 | +52.9 | strong |
| Put | 83300 | 600 | 600 | 835.2 | 84107 | 511.1 | 82465 | +1518 | +324.1 | strong |
| Put | 83400 | 840 | 840 | 965.4 | 83823 | 630.0 | 82435 | +1548 | +335.4 | strong |
| Put | 83500 | 19520 | 19360 | 968.5 | 83997 | 719.4 | 82532 | +1452 | +249.1 | strong |
| Put | 83600 | 1140 | 1140 | 970.4 | 83895 | 760.0 | 82630 | +1354 | +210.4 | strong |
| Put | 83700 | 680 | 680 | 1257.9 | 83600 | 633.1 | 82442 | +1541 | +624.8 | strong |
| Put | 83800 | 800 | 800 | 1070.2 | 83975 | 852.1 | 82730 | +1253 | +218.0 | strong |
| Put | 83900 | 960 | 958 | 1034.6 | 83981 | 894.0 | 82865 | +1118 | +140.6 | strong |
| Put | 84000 | 58020 | 58020 | 1109.5 | 84070 | 907.0 | 82891 | +1093 | +202.4 | strong |
| Put | 84100 | 1500 | 1500 | 1070.2 | 84194 | 952.4 | 83030 | +953 | +117.8 | strong |
| Put | 84200 | 1120 | 1120 | 1100.1 | 84121 | 1026.1 | 83100 | +883 | +74.0 | strong |
| Put | 84300 | 920 | 920 | 1197.5 | 84148 | 1072.5 | 83102 | +881 | +125.0 | strong |
| Put | 84400 | 1060 | 1060 | 1242.5 | 84125 | 1118.2 | 83157 | +826 | +124.3 | strong |
| Put | 84500 | 51260 | 51260 | 1368.0 | 84037 | 1140.0 | 83132 | +851 | +227.9 | strong |
| Put | 84600 | 5720 | 5720 | 1236.0 | 84397 | 1210.0 | 83364 | +619 | +26.0 | strong |
| Put | 84700 | 900 | 900 | 1192.0 | 84405 | 1227.2 | 83508 | +475 | -35.2 | strong |
| Put | 84800 | 1280 | 1280 | 1207.8 | 84438 | 1295.0 | 83592 | +391 | -87.2 | strong |
| Put | 84900 | 1000 | 1000 | 1237.0 | 84355 | 1370.7 | 83663 | +320 | -133.7 | medium |
| Put | 85000 | 34940 | 34940 | 1461.7 | 84305 | 1407.1 | 83538 | +445 | +54.6 | strong |
| Put | 85100 | 1380 | 1380 | 1372.2 | 84542 | 1110.0 | 83728 | +255 | +262.2 | medium |
| Put | 85200 | 1180 | 1180 | 1258.8 | 84731 | 1530.8 | 83941 | +42 | -271.9 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 26 | 85% | +0.23% | -0.17 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 15 | 53% | +0.20% | -0.44 to +0.97% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 11 | 36% | -0.16% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 11 | 36% | -0.26% | -0.61 to +0.19% |  | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | -0.01% | -0.86 to +0.47% | 0% of 3 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.25% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 50% | -0.20% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · call writing · walls same · near put wall | 6 | 67% | +0.04% | -0.39 to +0.29% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.12% | -0.17 to +0.41% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 4 | 25% | -0.27% | -0.63 to +0.07% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 4 | 0% | -0.35% | -0.40 to -0.26% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 4 | 67% | +0.27% | -0.33 to +0.80% | 0% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.06% | -0.57 to +0.20% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.04% | -0.26 to +0.16% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 33% of 3 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.59% | -0.61 to -0.57% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +0.03% | +0.03 to +0.03% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 1 | 100% | +0.03% | +0.03 to +0.03% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.57% | -0.57 to -0.57% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 100% | +0.12% | +0.12 to +0.12% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.63% | -0.63 to -0.63% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.08% | -0.63 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 143 | 54% | +0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 111 | 60% | +0.12% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers | 32 | 48% | -0.11% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 14 | 46% | +0.07% | no clear direction |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.30% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.02% | too few (4/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.69% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides | 1 | 0% | -0.17% | too few (1/10) |
| day | monthly | writers even · few weak writers | 12 | 36% | -0.17% | no clear direction |
| day | weekly | writers even · few weak writers | 8 | 43% | -0.19% | too few (7/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts | 1 |  |  | too few (0/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 58 | 57% | +0.14% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 51 | 74% | +0.30% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 19 | 56% | +0.03% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 9 | 25% | -0.13% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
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
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.32% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 1 | 0% | -0.17% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.52% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.13% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.06% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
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
