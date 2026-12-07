# Sensex option chain pattern log
Updated 2026-12-07 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 153 snapshots over 12 trading days
- 301 patterns logged; 111 different patterns so far

## Latest read (2026-12-07 14:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 3.0 | 83955 | 1.169 | 84000 | 83500 | 84000 | ±1.25% (82908-85001) | 17.05 |
| 2026-12-31 (monthly) | 24.0 | 83955 | 1.062 | 84500 | 83500 | 84500 | ±2.94% (81485-86425) | 14.16 |

- **Weekly, last 30 min**: `PCR flat · unwinding · walls same · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 87 times before; Sensex was up after it 69% of the time, average +0.14%. History points to a bull call debit spread, ATM to about the call wall 84000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 38 times before; Sensex was up after it 82% of the time, average +0.25%. History points to a bull call debit spread, ATM to about the call wall 84000.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 40% of the time, average -0.16%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 50% of the time, average +0.41%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · mid walls`. Seen 10 times before; Sensex was up after it 60% of the time, average -0.01%. Too few outcomes (10/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 102 times before; Sensex was up after it 62% of the time, average +0.06%. History points to a bull call debit spread, ATM to about the call wall 84500.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 35 times before; Sensex was up after it 61% of the time, average +0.11%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR down · unwinding · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 38% of the time, average -0.17%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.50%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82000, weakest put writers at 85000. Covers 53% of near-money call OI and 44% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82700 | 4140 | 259 | 1462.6 | 83867 | 1454.5 | 84163 | +208 | +8.1 | medium |
| Call | 82800 | 6180 | 2468 | 1416.0 | 83972 | 1404.5 | 84216 | +261 | +11.5 | medium |
| Call | 82900 | 7620 | 2294 | 1304.4 | 83949 | 1345.0 | 84204 | +250 | -40.6 | medium |
| Call | 83000 | 48500 | 5057 | 1172.7 | 83869 | 1261.0 | 84173 | +218 | -88.3 | medium |
| Call | 83100 | 26920 | 8384 | 1087.8 | 83842 | 1174.5 | 84188 | +233 | -86.7 | medium |
| Call | 83200 | 38060 | 3724 | 976.2 | 83786 | 1093.0 | 84176 | +222 | -116.8 | medium |
| Call | 83300 | 55800 | 4774 | 969.7 | 83914 | 1023.2 | 84270 | +315 | -53.5 | medium |
| Call | 83400 | 94960 | 10232 | 887.8 | 83875 | 955.0 | 84288 | +333 | -67.2 | medium |
| Call | 83500 | 192080 | 29033 | 798.9 | 83828 | 882.6 | 84299 | +344 | -83.8 | medium |
| Call | 83600 | 114100 | 26728 | 734.4 | 83817 | 813.1 | 84334 | +380 | -78.7 | strong |
| Call | 83700 | 146400 | 43028 | 675.5 | 83822 | 750.0 | 84375 | +421 | -74.5 | strong |
| Call | 83800 | 250900 | 108292 | 617.7 | 83816 | 687.6 | 84418 | +463 | -69.9 | strong |
| Call | 83900 | 320160 | 225616 | 581.1 | 83857 | 627.0 | 84481 | +527 | -45.9 | strong |
| Call | 84000 | 1009260 | 598086 | 572.9 | 83931 | 572.8 | 84573 | +618 | +0.1 | strong |
| Call | 84100 | 358140 | 192240 | 558.9 | 83994 | 518.6 | 84659 | +704 | +40.3 | strong |
| Call | 84200 | 274580 | 174873 | 486.9 | 83955 | 467.6 | 84687 | +732 | +19.2 | strong |
| Call | 84300 | 211680 | 118576 | 431.4 | 83928 | 423.0 | 84731 | +777 | +8.4 | strong |
| Call | 84400 | 199380 | 136372 | 392.6 | 83933 | 377.6 | 84793 | +838 | +15.0 | strong |
| Call | 84500 | 582080 | 348484 | 349.6 | 83931 | 337.8 | 84850 | +895 | +11.9 | strong |
| Call | 84600 | 177540 | 124233 | 321.8 | 83948 | 299.1 | 84922 | +967 | +22.7 | strong |
| Call | 84700 | 202080 | 137799 | 292.2 | 83972 | 265.4 | 84992 | +1038 | +26.9 | strong |
| Call | 84800 | 189260 | 95629 | 245.3 | 83940 | 233.8 | 85045 | +1091 | +11.6 | strong |
| Call | 84900 | 157640 | 57732 | 199.0 | 83875 | 206.3 | 85099 | +1144 | -7.4 | strong |
| Call | 85000 | 612900 | 330546 | 203.2 | 83966 | 179.9 | 85203 | +1249 | +23.3 | strong |
| Call | 85100 | 126100 | 72567 | 178.3 | 83963 | 156.9 | 85278 | +1324 | +21.3 | strong |
| Call | 85200 | 161880 | 100752 | 147.8 | 83946 | 136.9 | 85348 | +1393 | +10.8 | strong |
| Put | 82700 | 160620 | 86423 | 134.4 | 83940 | 112.5 | 82566 | +1389 | +21.9 | strong |
| Put | 82800 | 211340 | 84102 | 154.4 | 84004 | 127.0 | 82646 | +1309 | +27.3 | strong |
| Put | 82900 | 157600 | 77686 | 170.4 | 84007 | 144.0 | 82730 | +1225 | +26.4 | strong |
| Put | 83000 | 679620 | 290901 | 186.2 | 83989 | 162.8 | 82814 | +1141 | +23.3 | strong |
| Put | 83100 | 162680 | 57326 | 214.0 | 83986 | 181.7 | 82886 | +1069 | +32.4 | strong |
| Put | 83200 | 675380 | 95311 | 226.7 | 84001 | 205.4 | 82973 | +981 | +21.2 | strong |
| Put | 83300 | 228800 | 80615 | 262.2 | 83989 | 228.2 | 83038 | +917 | +34.0 | strong |
| Put | 83400 | 370880 | 164220 | 290.1 | 83978 | 254.9 | 83110 | +845 | +35.2 | strong |
| Put | 83500 | 831820 | 323685 | 310.0 | 84030 | 285.2 | 83190 | +765 | +24.8 | strong |
| Put | 83600 | 323340 | 106792 | 352.7 | 84009 | 316.8 | 83247 | +707 | +35.9 | strong |
| Put | 83700 | 337140 | 132076 | 407.0 | 83959 | 352.2 | 83293 | +662 | +54.8 | strong |
| Put | 83800 | 409440 | 242672 | 435.4 | 83963 | 388.6 | 83365 | +590 | +46.8 | strong |
| Put | 83900 | 435900 | 279661 | 460.7 | 84010 | 430.6 | 83439 | +515 | +30.1 | strong |
| Put | 84000 | 878140 | 587888 | 497.6 | 84011 | 474.0 | 83502 | +452 | +23.6 | strong |
| Put | 84100 | 212860 | 150677 | 541.5 | 84029 | 520.2 | 83559 | +396 | +21.3 | strong |
| Put | 84200 | 133880 | 73296 | 591.8 | 84038 | 570.1 | 83608 | +346 | +21.7 | medium |
| Put | 84300 | 62800 | 36375 | 649.3 | 84016 | 621.0 | 83651 | +304 | +28.3 | medium |
| Put | 84400 | 49920 | 23813 | 727.2 | 84001 | 679.0 | 83673 | +282 | +48.2 | medium |
| Put | 84500 | 102080 | 50609 | 753.1 | 84048 | 739.4 | 83747 | +208 | +13.8 | medium |
| Put | 84600 | 25460 | 13485 | 828.5 | 84015 | 803.6 | 83771 | +183 | +24.9 | weak |
| Put | 84700 | 20560 | 11085 | 886.6 | 84006 | 868.4 | 83813 | +141 | +18.2 | weak |
| Put | 84800 | 15640 | 7483 | 958.9 | 83981 | 935.1 | 83841 | +113 | +23.8 | weak |
| Put | 84900 | 7760 | 2694 | 1046.6 | 83971 | 1033.0 | 83853 | +101 | +13.6 | weak |
| Put | 85000 | 53020 | 23505 | 1131.3 | 83985 | 1080.0 | 83869 | +86 | +51.3 | weak |
| Put | 85100 | 4960 | 2362 | 1180.4 | 83971 | 1180.8 | 83920 | +35 | -0.4 | weak |
| Put | 85200 | 4080 | 2164 | 1253.5 | 83989 | 1278.0 | 83947 | +8 | -24.5 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 86000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2148.9 | 84546 | +591 | -303.4 | strong |
| Call | 82800 | 1520 | 1455 | 2270.6 | 83505 | 2198.3 | 85071 | +1116 | +72.3 | strong |
| Call | 82900 | 360 | 331 | 1777.1 | 82912 | 1735.8 | 84677 | +723 | +41.3 | strong |
| Call | 83000 | 5060 | 5015 | 2025.2 | 83547 | 2104.6 | 85025 | +1071 | -79.4 | strong |
| Call | 83100 | 640 | 611 | 1650.1 | 82825 | 1550.0 | 84750 | +796 | +100.1 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +880 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +1097 | -182.9 | strong |
| Call | 83400 | 1140 | 1134 | 1694.2 | 83465 | 1736.8 | 85094 | +1140 | -42.6 | strong |
| Call | 83500 | 15280 | 15234 | 1911.8 | 83821 | 1723.2 | 85412 | +1457 | +188.6 | strong |
| Call | 83600 | 900 | 900 | 1704.2 | 83611 | 1687.0 | 85304 | +1350 | +17.1 | strong |
| Call | 83700 | 1080 | 1080 | 1557.0 | 83533 | 1530.2 | 85257 | +1302 | +26.7 | strong |
| Call | 83800 | 720 | 720 | 1472.3 | 83474 | 1540.0 | 85272 | +1318 | -67.7 | strong |
| Call | 83900 | 2060 | 2048 | 1502.0 | 83742 | 1469.8 | 85402 | +1447 | +32.2 | strong |
| Call | 84000 | 49040 | 49040 | 1512.0 | 83771 | 1470.0 | 85512 | +1557 | +42.0 | strong |
| Call | 84100 | 1160 | 1160 | 1474.4 | 83834 | 1365.5 | 85574 | +1620 | +108.9 | strong |
| Call | 84200 | 2280 | 2276 | 1594.9 | 84154 | 1331.8 | 85795 | +1840 | +263.1 | strong |
| Call | 84300 | 740 | 740 | 1373.9 | 83912 | 1252.5 | 85674 | +1719 | +121.4 | strong |
| Call | 84400 | 920 | 920 | 1346.3 | 83821 | 1207.9 | 85746 | +1792 | +138.4 | strong |
| Call | 84500 | 50760 | 50760 | 1340.1 | 83859 | 1174.0 | 85840 | +1886 | +166.1 | strong |
| Call | 84600 | 6360 | 6360 | 1481.5 | 84369 | 1130.0 | 86082 | +2127 | +351.6 | strong |
| Call | 84700 | 700 | 700 | 1180.9 | 83881 | 1053.1 | 85881 | +1926 | +127.8 | strong |
| Call | 84800 | 460 | 460 | 1274.2 | 84020 | 1001.0 | 86074 | +2120 | +273.2 | strong |
| Call | 84900 | 860 | 860 | 1128.3 | 83941 | 988.4 | 86028 | +2074 | +139.9 | strong |
| Call | 85000 | 36500 | 36500 | 1139.4 | 83920 | 915.2 | 86139 | +2185 | +224.2 | strong |
| Call | 85100 | 620 | 620 | 961.8 | 83722 | 959.7 | 86062 | +2107 | +2.0 | strong |
| Call | 85200 | 600 | 600 | 1013.7 | 83792 | 861.1 | 86214 | +2259 | +152.6 | strong |
| Put | 82700 | 940 | 940 | 875.7 | 83636 | 762.5 | 81824 | +2130 | +113.2 | strong |
| Put | 82800 | 980 | 980 | 771.6 | 83954 | 609.6 | 82028 | +1926 | +162.1 | strong |
| Put | 82900 | 600 | 600 | 860.4 | 83761 | 700.0 | 82040 | +1915 | +160.4 | strong |
| Put | 83000 | 13960 | 13746 | 949.1 | 83753 | 648.9 | 82051 | +1904 | +300.2 | strong |
| Put | 83100 | 760 | 760 | 980.3 | 83476 | 961.0 | 82120 | +1835 | +19.3 | strong |
| Put | 83200 | 840 | 840 | 1042.9 | 83611 | 731.2 | 82157 | +1798 | +311.7 | strong |
| Put | 83300 | 640 | 640 | 1106.4 | 83603 | 814.9 | 82194 | +1761 | +291.5 | strong |
| Put | 83400 | 1080 | 1080 | 1170.8 | 83505 | 795.5 | 82229 | +1725 | +375.3 | strong |
| Put | 83500 | 18600 | 18415 | 1043.4 | 83918 | 828.6 | 82457 | +1498 | +214.8 | strong |
| Put | 83600 | 1360 | 1360 | 1130.7 | 83703 | 866.6 | 82469 | +1485 | +264.0 | strong |
| Put | 83700 | 800 | 800 | 1295.1 | 83540 | 1030.0 | 82405 | +1550 | +265.1 | strong |
| Put | 83800 | 740 | 740 | 1187.5 | 83850 | 927.6 | 82612 | +1342 | +259.9 | strong |
| Put | 83900 | 1100 | 1097 | 1108.2 | 83850 | 983.0 | 82792 | +1163 | +125.2 | strong |
| Put | 84000 | 48240 | 48240 | 1247.0 | 83873 | 1000.0 | 82753 | +1202 | +247.0 | strong |
| Put | 84100 | 1280 | 1280 | 1325.5 | 83900 | 1068.0 | 82774 | +1180 | +257.5 | strong |
| Put | 84200 | 1080 | 1080 | 1315.3 | 83990 | 1100.0 | 82885 | +1070 | +215.3 | strong |
| Put | 84300 | 1020 | 1020 | 1496.7 | 83885 | 1169.8 | 82803 | +1151 | +326.9 | strong |
| Put | 84400 | 1320 | 1320 | 1525.4 | 83861 | 1216.2 | 82875 | +1080 | +309.3 | strong |
| Put | 84500 | 50560 | 50560 | 1484.7 | 83942 | 1254.2 | 83015 | +939 | +230.4 | strong |
| Put | 84600 | 5780 | 5780 | 1292.2 | 84371 | 1272.3 | 83308 | +647 | +19.8 | strong |
| Put | 84700 | 720 | 720 | 1570.4 | 84059 | 1300.8 | 83130 | +825 | +269.7 | strong |
| Put | 84800 | 940 | 940 | 1613.2 | 84064 | 1409.2 | 83187 | +768 | +204.0 | strong |
| Put | 84900 | 700 | 700 | 2031.2 | 83501 | 1612.2 | 82869 | +1086 | +419.0 | strong |
| Put | 85000 | 27080 | 27080 | 1701.3 | 84007 | 1470.0 | 83299 | +656 | +231.3 | strong |
| Put | 85100 | 800 | 800 | 1706.3 | 84148 | 1539.0 | 83394 | +561 | +167.2 | strong |
| Put | 85200 | 760 | 760 | 1866.1 | 83994 | 1624.1 | 83334 | +621 | +242.0 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 83% | +0.21% | -0.14 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 14 | 69% | -0.07% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 11 | 60% | -0.01% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| weekly | PCR up · put writing · walls same · near put wall | 7 | 100% | +0.20% | +0.03 to +0.47% | 0% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR down · call writing · walls same · mid walls | 6 | 50% | -0.09% | -0.70 to +0.23% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 5 | 25% | -0.46% | -1.30 to +0.23% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 67% | -0.00% | -0.03 to +0.02% | 0% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 75% | +0.47% | -0.13 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | -0.11% | -0.40 to +0.05% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | -0.04% | -0.10 to +0.02% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.32% | -0.69 to +0.04% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 50% | +0.20% | -0.08 to +0.48% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 50% | +0.10% | -0.03 to +0.24% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | -0.01% | -0.15 to +0.13% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.23% | +0.23 to +0.23% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.80% | +0.80 to +0.80% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.36% | +0.70 to +2.02% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | -0.23% | -1.17 to +0.70% |  | too few (2/10) |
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
| intraday | monthly | writers even · few weak writers | 103 | 62% | +0.06% | up |
| intraday | weekly | writers even · few weak writers | 88 | 69% | +0.14% | up |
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
| day | weekly | writers even · weak puts | 2 | 100% | +0.89% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +0.70% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 63 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 39 | 82% | +0.25% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 36 | 61% | +0.11% | no clear direction |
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
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.70% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m down | 1 | 100% | +0.70% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +1.08% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
