# Sensex option chain pattern log
Updated 2026-12-07 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 151 snapshots over 12 trading days
- 297 patterns logged; 110 different patterns so far

## Latest read (2026-12-07 13:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 3.1 | 83930 | 1.182 | 84000 | 83500 | 84000 | ±1.24% (82886-84974) | 16.92 |
| 2026-12-31 (monthly) | 24.1 | 83930 | 1.065 | 84500 | 83500 | 84500 | ±2.93% (81470-86391) | 14.07 |

- **Weekly, last 30 min**: `PCR flat · put and call writing · walls same · near call wall`. Seen 2 times before; Sensex was up after it 50% of the time, average -0.18%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 85 times before; Sensex was up after it 67% of the time, average +0.14%. History points to a bull call debit spread, ATM to about the call wall 84000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 36 times before; Sensex was up after it 75% of the time, average +0.26%. History points to a bull call debit spread, ATM to about the call wall 84000.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 40% of the time, average -0.16%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 50% of the time, average +0.41%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · mid walls`. Seen 8 times before; Sensex was up after it 38% of the time, average -0.03%. Too few outcomes (8/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 100 times before; Sensex was up after it 60% of the time, average +0.05%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 33 times before; Sensex was up after it 55% of the time, average +0.11%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR down · unwinding · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 38% of the time, average -0.17%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.50%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82000, weakest put writers at 84500. Covers 52% of near-money call OI and 44% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82700 | 4080 | 199 | 1465.0 | 83842 | 1466.0 | 84165 | +235 | -1.0 | medium |
| Call | 82800 | 8880 | 3546 | 1416.0 | 83972 | 1361.0 | 84216 | +286 | +55.0 | medium |
| Call | 82900 | 7540 | 2214 | 1305.1 | 83949 | 1293.5 | 84205 | +275 | +11.6 | medium |
| Call | 83000 | 49960 | 5210 | 1172.7 | 83869 | 1202.0 | 84173 | +242 | -29.4 | medium |
| Call | 83100 | 26720 | 8184 | 1086.1 | 83839 | 1125.0 | 84186 | +256 | -38.9 | medium |
| Call | 83200 | 38680 | 3785 | 976.2 | 83786 | 1048.0 | 84176 | +246 | -71.7 | medium |
| Call | 83300 | 55920 | 4563 | 966.9 | 83912 | 971.6 | 84267 | +337 | -4.8 | medium |
| Call | 83400 | 92160 | 7432 | 872.3 | 83847 | 898.6 | 84272 | +342 | -26.4 | medium |
| Call | 83500 | 210180 | 31768 | 798.9 | 83828 | 829.3 | 84299 | +369 | -30.4 | medium |
| Call | 83600 | 119680 | 28035 | 734.4 | 83817 | 764.0 | 84334 | +404 | -29.5 | strong |
| Call | 83700 | 161040 | 47331 | 675.5 | 83822 | 700.0 | 84375 | +445 | -24.5 | strong |
| Call | 83800 | 280020 | 120861 | 617.7 | 83816 | 639.6 | 84418 | +487 | -21.9 | strong |
| Call | 83900 | 338080 | 236892 | 581.0 | 83855 | 586.2 | 84481 | +551 | -5.2 | strong |
| Call | 84000 | 994160 | 579600 | 572.9 | 83930 | 529.6 | 84573 | +643 | +43.3 | strong |
| Call | 84100 | 380840 | 204156 | 559.1 | 83994 | 479.1 | 84659 | +729 | +80.0 | strong |
| Call | 84200 | 272880 | 167193 | 488.9 | 83955 | 430.2 | 84689 | +759 | +58.7 | strong |
| Call | 84300 | 215100 | 118697 | 432.9 | 83927 | 387.1 | 84733 | +803 | +45.8 | strong |
| Call | 84400 | 207680 | 141851 | 392.7 | 83933 | 343.4 | 84793 | +862 | +49.3 | strong |
| Call | 84500 | 582280 | 340336 | 352.1 | 83930 | 306.0 | 84852 | +922 | +46.1 | strong |
| Call | 84600 | 190460 | 133274 | 321.8 | 83948 | 269.9 | 84922 | +991 | +52.0 | strong |
| Call | 84700 | 205180 | 137203 | 295.4 | 83974 | 238.5 | 84995 | +1065 | +56.9 | strong |
| Call | 84800 | 213260 | 107755 | 245.3 | 83940 | 207.8 | 85045 | +1115 | +37.6 | strong |
| Call | 84900 | 167640 | 60976 | 199.2 | 83874 | 182.1 | 85099 | +1169 | +17.1 | strong |
| Call | 85000 | 606760 | 317800 | 205.9 | 83967 | 159.2 | 85206 | +1276 | +46.7 | strong |
| Call | 85100 | 134400 | 76138 | 179.7 | 83964 | 137.2 | 85280 | +1349 | +42.6 | strong |
| Put | 82700 | 159960 | 85763 | 134.6 | 83940 | 123.8 | 82565 | +1365 | +10.8 | strong |
| Put | 82800 | 219240 | 87246 | 154.4 | 84004 | 139.0 | 82646 | +1285 | +15.4 | strong |
| Put | 82900 | 170500 | 84044 | 170.4 | 84007 | 157.2 | 82730 | +1201 | +13.2 | strong |
| Put | 83000 | 706660 | 285613 | 188.5 | 83994 | 176.8 | 82812 | +1119 | +11.7 | strong |
| Put | 83100 | 170060 | 59926 | 214.0 | 83986 | 198.4 | 82886 | +1044 | +15.6 | strong |
| Put | 83200 | 673920 | 90484 | 227.8 | 84004 | 221.8 | 82972 | +958 | +6.0 | strong |
| Put | 83300 | 251420 | 88585 | 262.2 | 83989 | 246.1 | 83038 | +893 | +16.1 | strong |
| Put | 83400 | 351540 | 144880 | 294.7 | 83981 | 275.2 | 83105 | +825 | +19.5 | strong |
| Put | 83500 | 858180 | 333942 | 310.0 | 84030 | 306.6 | 83190 | +740 | +3.4 | strong |
| Put | 83600 | 340200 | 111704 | 353.0 | 84010 | 340.6 | 83247 | +683 | +12.4 | strong |
| Put | 83700 | 348940 | 136698 | 407.0 | 83959 | 377.1 | 83293 | +637 | +29.9 | strong |
| Put | 83800 | 497840 | 295066 | 435.4 | 83963 | 417.4 | 83365 | +566 | +17.9 | strong |
| Put | 83900 | 449880 | 288630 | 460.7 | 84010 | 457.9 | 83439 | +491 | +2.8 | strong |
| Put | 84000 | 897520 | 587075 | 499.2 | 84015 | 502.7 | 83501 | +430 | -3.5 | strong |
| Put | 84100 | 249700 | 176755 | 541.5 | 84029 | 553.9 | 83559 | +372 | -12.4 | medium |
| Put | 84200 | 146160 | 80019 | 591.8 | 84038 | 605.7 | 83608 | +322 | -13.9 | medium |
| Put | 84300 | 68300 | 39561 | 649.3 | 84016 | 661.2 | 83651 | +280 | -11.9 | medium |
| Put | 84400 | 52080 | 24802 | 727.3 | 84001 | 721.2 | 83673 | +258 | +6.1 | medium |
| Put | 84500 | 102760 | 48778 | 753.2 | 84056 | 783.5 | 83747 | +184 | -30.3 | weak |
| Put | 84600 | 27960 | 14809 | 828.5 | 84015 | 846.9 | 83771 | +159 | -18.4 | weak |
| Put | 84700 | 20440 | 10670 | 886.9 | 84010 | 915.0 | 83813 | +117 | -28.0 | weak |
| Put | 84800 | 16180 | 7678 | 958.9 | 83981 | 988.2 | 83841 | +89 | -29.3 | weak |
| Put | 84900 | 8160 | 2833 | 1046.6 | 83971 | 1055.2 | 83853 | +77 | -8.6 | weak |
| Put | 85000 | 59320 | 25958 | 1132.5 | 83986 | 1131.1 | 83867 | +63 | +1.4 | weak |
| Put | 85100 | 3980 | 1382 | 1179.1 | 83986 | 1195.0 | 83921 | +9 | -15.9 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 86000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2148.9 | 84546 | +615 | -303.4 | strong |
| Call | 82800 | 1520 | 1455 | 2270.6 | 83505 | 2198.3 | 85071 | +1140 | +72.3 | strong |
| Call | 82900 | 360 | 331 | 1777.1 | 82912 | 1735.8 | 84677 | +747 | +41.3 | strong |
| Call | 83000 | 5080 | 5034 | 2025.2 | 83547 | 2085.0 | 85025 | +1095 | -59.8 | strong |
| Call | 83100 | 640 | 611 | 1650.1 | 82825 | 1550.0 | 84750 | +820 | +100.1 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +904 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +1121 | -182.9 | strong |
| Call | 83400 | 1140 | 1134 | 1694.2 | 83465 | 1736.8 | 85094 | +1164 | -42.6 | strong |
| Call | 83500 | 15280 | 15234 | 1911.8 | 83821 | 1730.0 | 85412 | +1482 | +181.8 | strong |
| Call | 83600 | 900 | 900 | 1704.2 | 83611 | 1687.0 | 85304 | +1374 | +17.1 | strong |
| Call | 83700 | 1080 | 1080 | 1557.0 | 83533 | 1530.2 | 85257 | +1327 | +26.7 | strong |
| Call | 83800 | 740 | 740 | 1470.3 | 83460 | 1540.0 | 85270 | +1340 | -69.7 | strong |
| Call | 83900 | 2040 | 2028 | 1502.1 | 83738 | 1486.5 | 85402 | +1472 | +15.6 | strong |
| Call | 84000 | 49040 | 49040 | 1512.0 | 83771 | 1460.0 | 85512 | +1582 | +52.0 | strong |
| Call | 84100 | 1180 | 1180 | 1474.4 | 83834 | 1377.0 | 85574 | +1644 | +97.4 | strong |
| Call | 84200 | 2280 | 2276 | 1594.9 | 84154 | 1331.8 | 85795 | +1865 | +263.1 | strong |
| Call | 84300 | 740 | 740 | 1373.9 | 83912 | 1257.4 | 85674 | +1744 | +116.5 | strong |
| Call | 84400 | 920 | 920 | 1346.3 | 83821 | 1207.9 | 85746 | +1816 | +138.4 | strong |
| Call | 84500 | 50820 | 50820 | 1340.1 | 83859 | 1187.8 | 85840 | +1910 | +152.3 | strong |
| Call | 84600 | 6360 | 6360 | 1481.5 | 84369 | 1108.8 | 86082 | +2151 | +372.8 | strong |
| Call | 84700 | 700 | 700 | 1180.9 | 83881 | 1053.1 | 85881 | +1951 | +127.8 | strong |
| Call | 84800 | 460 | 460 | 1274.2 | 84020 | 1001.0 | 86074 | +2144 | +273.2 | strong |
| Call | 84900 | 860 | 860 | 1128.3 | 83941 | 988.4 | 86028 | +2098 | +139.9 | strong |
| Call | 85000 | 36440 | 36440 | 1139.9 | 83920 | 933.3 | 86140 | +2210 | +206.6 | strong |
| Call | 85100 | 620 | 620 | 961.8 | 83722 | 959.7 | 86062 | +2131 | +2.0 | strong |
| Put | 82700 | 940 | 940 | 875.7 | 83636 | 762.5 | 81824 | +2106 | +113.2 | strong |
| Put | 82800 | 1000 | 1000 | 771.6 | 83954 | 604.5 | 82028 | +1902 | +167.2 | strong |
| Put | 82900 | 600 | 600 | 860.4 | 83761 | 700.0 | 82040 | +1891 | +160.4 | strong |
| Put | 83000 | 14020 | 13805 | 949.6 | 83752 | 674.4 | 82050 | +1880 | +275.2 | strong |
| Put | 83100 | 760 | 760 | 980.3 | 83476 | 961.0 | 82120 | +1811 | +19.3 | strong |
| Put | 83200 | 840 | 840 | 1042.9 | 83611 | 731.2 | 82157 | +1773 | +311.7 | strong |
| Put | 83300 | 640 | 640 | 1106.4 | 83603 | 814.9 | 82194 | +1737 | +291.5 | strong |
| Put | 83400 | 1080 | 1080 | 1170.8 | 83505 | 795.5 | 82229 | +1701 | +375.3 | strong |
| Put | 83500 | 18800 | 18613 | 1043.4 | 83918 | 830.3 | 82457 | +1474 | +213.1 | strong |
| Put | 83600 | 1360 | 1360 | 1130.7 | 83703 | 866.6 | 82469 | +1461 | +264.0 | strong |
| Put | 83700 | 800 | 800 | 1295.1 | 83540 | 1030.0 | 82405 | +1525 | +265.1 | strong |
| Put | 83800 | 740 | 740 | 1187.5 | 83850 | 927.6 | 82612 | +1318 | +259.9 | strong |
| Put | 83900 | 1820 | 1815 | 1108.2 | 83850 | 974.0 | 82792 | +1139 | +134.2 | strong |
| Put | 84000 | 48320 | 48320 | 1247.0 | 83873 | 1022.8 | 82753 | +1177 | +224.2 | strong |
| Put | 84100 | 1260 | 1260 | 1329.6 | 83899 | 1060.0 | 82770 | +1160 | +269.6 | strong |
| Put | 84200 | 1040 | 1040 | 1323.6 | 83991 | 1111.5 | 82876 | +1054 | +212.1 | strong |
| Put | 84300 | 1020 | 1020 | 1496.7 | 83885 | 1169.8 | 82803 | +1127 | +326.9 | strong |
| Put | 84400 | 1320 | 1320 | 1525.4 | 83861 | 1216.2 | 82875 | +1056 | +309.3 | strong |
| Put | 84500 | 50460 | 50460 | 1485.1 | 83942 | 1235.7 | 83015 | +915 | +249.4 | strong |
| Put | 84600 | 5820 | 5820 | 1292.2 | 84371 | 1295.0 | 83308 | +622 | -2.8 | strong |
| Put | 84700 | 720 | 720 | 1570.4 | 84059 | 1300.8 | 83130 | +801 | +269.7 | strong |
| Put | 84800 | 940 | 940 | 1613.2 | 84064 | 1409.2 | 83187 | +743 | +204.0 | strong |
| Put | 84900 | 700 | 700 | 2031.2 | 83501 | 1612.2 | 82869 | +1062 | +419.0 | strong |
| Put | 85000 | 27120 | 27120 | 1701.3 | 84007 | 1498.0 | 83299 | +632 | +203.3 | strong |
| Put | 85100 | 800 | 800 | 1706.3 | 84148 | 1539.0 | 83394 | +537 | +167.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 83% | +0.21% | -0.16 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 14 | 69% | -0.07% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 9 | 38% | -0.03% | -0.44 to +0.97% |  | too few (8/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put writing · walls same · near put wall | 7 | 100% | +0.20% | +0.03 to +0.47% | 0% of 2 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls same · mid walls | 6 | 50% | -0.10% | -0.70 to +0.23% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 5 | 25% | -0.47% | -1.30 to +0.20% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 75% | +0.46% | -0.16 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 3 | 50% | -0.02% | -0.06 to +0.02% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 50% | -0.18% | -0.40 to +0.05% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 0% | -0.05% | -0.10 to -0.00% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.34% | -0.69 to +0.01% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 50% | +0.19% | -0.11 to +0.48% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | -0.02% | -0.15 to +0.11% |  | too few (2/10) |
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
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 50% | +0.09% | -0.06 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 0% | -0.11% | -0.11 to -0.11% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.80% | +0.80 to +0.80% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.35% | +0.68 to +2.02% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | -0.25% | -1.17 to +0.68% |  | too few (2/10) |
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
| intraday | monthly | writers even · few weak writers | 101 | 60% | +0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers | 86 | 67% | +0.14% | up |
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
| day | weekly | writers even · weak puts | 2 | 100% | +0.88% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +0.68% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 63 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 37 | 75% | +0.26% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 34 | 55% | +0.11% | no clear direction |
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
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.68% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m down | 1 | 100% | +0.68% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +1.08% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
