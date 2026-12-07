# Sensex option chain pattern log
Updated 2026-12-07 10:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 145 snapshots over 12 trading days
- 285 patterns logged; 108 different patterns so far

## Latest read (2026-12-07 10:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 3.2 | 83842 | 1.206 | 83900 | 83500 | 84000 | ±1.34% (82717-84966) | 17.87 |
| 2026-12-31 (monthly) | 24.2 | 83842 | 1.069 | 84500 | 83500 | 84500 | ±3.25% (81116-86568) | 15.61 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls same · near call wall`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.15%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 79 times before; Sensex was up after it 68% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 84000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 30 times before; Sensex was up after it 86% of the time, average +0.36%. Too few outcomes (14/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 6 times before; Sensex was up after it 40% of the time, average -0.16%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 50% of the time, average +0.41%. Too few outcomes (2/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · mid walls`. Seen 5 times before; Sensex was up after it 20% of the time, average -0.09%. Too few outcomes (5/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 94 times before; Sensex was up after it 60% of the time, average +0.05%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 27 times before; Sensex was up after it 56% of the time, average +0.12%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR down · unwinding · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 38% of the time, average -0.17%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 2 times before; Sensex was up after it 50% of the time, average +0.50%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 84000, strongest put writers at 83500; weakest call writers at 82000, weakest put writers at 84500. Covers 42% of near-money call OI and 33% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82600 | 2580 | 300 | 1500.0 | 83831 | 1493.9 | 84100 | +258 | +6.2 | medium |
| Call | 82700 | 4500 | 220 | 1465.0 | 83842 | 1465.0 | 84165 | +323 | +0.0 | medium |
| Call | 82800 | 6280 | 220 | 1328.3 | 83842 | 1328.3 | 84128 | +286 | +0.0 | medium |
| Call | 82900 | 6180 | 360 | 1252.4 | 83842 | 1252.4 | 84152 | +310 | +0.0 | medium |
| Call | 83000 | 50240 | 1520 | 1164.5 | 83827 | 1181.0 | 84164 | +323 | -16.5 | medium |
| Call | 83100 | 23400 | 4480 | 1039.8 | 83782 | 1098.2 | 84140 | +298 | -58.5 | medium |
| Call | 83200 | 41900 | 4100 | 976.2 | 83786 | 1027.1 | 84176 | +334 | -50.9 | medium |
| Call | 83300 | 56900 | 400 | 914.7 | 83793 | 959.6 | 84215 | +373 | -44.9 | medium |
| Call | 83400 | 89620 | 3120 | 852.0 | 83802 | 890.3 | 84252 | +410 | -38.3 | strong |
| Call | 83500 | 269700 | 25256 | 757.0 | 83760 | 825.0 | 84257 | +415 | -68.0 | strong |
| Call | 83600 | 135860 | 26440 | 731.0 | 83798 | 766.3 | 84331 | +489 | -35.3 | strong |
| Call | 83700 | 177260 | 42420 | 662.5 | 83787 | 700.5 | 84362 | +521 | -38.0 | strong |
| Call | 83800 | 323900 | 114360 | 617.9 | 83804 | 642.8 | 84418 | +576 | -24.9 | strong |
| Call | 83900 | 359280 | 211320 | 592.7 | 83859 | 588.8 | 84493 | +651 | +3.9 | strong |
| Call | 84000 | 847700 | 405780 | 589.8 | 83941 | 537.9 | 84590 | +748 | +51.9 | strong |
| Call | 84100 | 365760 | 173277 | 582.3 | 84027 | 489.4 | 84682 | +840 | +92.9 | strong |
| Call | 84200 | 267460 | 147160 | 507.2 | 83976 | 442.5 | 84707 | +865 | +64.7 | strong |
| Call | 84300 | 230500 | 112980 | 448.7 | 83949 | 399.3 | 84749 | +907 | +49.4 | strong |
| Call | 84400 | 175520 | 107700 | 401.6 | 83941 | 358.6 | 84802 | +960 | +43.0 | strong |
| Call | 84500 | 570620 | 295180 | 366.8 | 83950 | 322.9 | 84867 | +1025 | +43.9 | strong |
| Call | 84600 | 206960 | 132120 | 339.5 | 83978 | 288.6 | 84939 | +1098 | +50.8 | strong |
| Call | 84700 | 196000 | 116320 | 305.6 | 83982 | 254.6 | 85006 | +1164 | +51.0 | strong |
| Call | 84800 | 189560 | 64540 | 262.1 | 83950 | 225.2 | 85062 | +1220 | +36.8 | strong |
| Call | 84900 | 133560 | 25620 | 216.6 | 83897 | 199.4 | 85117 | +1275 | +17.2 | strong |
| Call | 85000 | 533700 | 244740 | 216.2 | 83985 | 175.2 | 85216 | +1374 | +41.0 | strong |
| Put | 82600 | 140420 | 50660 | 132.4 | 83961 | 139.2 | 82468 | +1374 | -6.9 | strong |
| Put | 82700 | 116440 | 31180 | 150.8 | 83947 | 155.6 | 82549 | +1293 | -4.8 | strong |
| Put | 82800 | 216280 | 73661 | 154.4 | 84032 | 175.8 | 82646 | +1196 | -21.4 | strong |
| Put | 82900 | 154040 | 61780 | 168.7 | 84052 | 195.1 | 82731 | +1111 | -26.4 | strong |
| Put | 83000 | 627400 | 169760 | 195.6 | 84009 | 218.9 | 82804 | +1038 | -23.3 | strong |
| Put | 83100 | 154420 | 36360 | 224.7 | 83989 | 242.3 | 82875 | +967 | -17.7 | strong |
| Put | 83200 | 646140 | 36794 | 240.0 | 84008 | 268.1 | 82960 | +882 | -28.1 | strong |
| Put | 83300 | 228980 | 59780 | 269.0 | 84001 | 296.9 | 83031 | +811 | -27.9 | strong |
| Put | 83400 | 298960 | 92300 | 296.3 | 84018 | 329.8 | 83104 | +738 | -33.4 | strong |
| Put | 83500 | 878200 | 270406 | 310.8 | 84067 | 360.2 | 83189 | +653 | -49.5 | strong |
| Put | 83600 | 334160 | 94379 | 356.9 | 84015 | 399.6 | 83243 | +599 | -42.8 | strong |
| Put | 83700 | 344260 | 122000 | 412.2 | 83959 | 438.4 | 83288 | +554 | -26.1 | strong |
| Put | 83800 | 413500 | 194500 | 446.6 | 83967 | 481.7 | 83353 | +489 | -35.1 | strong |
| Put | 83900 | 394700 | 195460 | 461.9 | 84047 | 525.5 | 83438 | +404 | -63.5 | strong |
| Put | 84000 | 698920 | 354560 | 496.1 | 84067 | 573.9 | 83504 | +338 | -77.8 | medium |
| Put | 84100 | 205140 | 116477 | 541.7 | 84067 | 623.9 | 83558 | +284 | -82.2 | medium |
| Put | 84200 | 146880 | 67005 | 591.1 | 84067 | 679.0 | 83609 | +233 | -87.9 | medium |
| Put | 84300 | 63680 | 26808 | 646.0 | 84067 | 736.9 | 83654 | +188 | -90.8 | medium |
| Put | 84400 | 52000 | 21245 | 726.9 | 84022 | 796.3 | 83673 | +169 | -69.4 | weak |
| Put | 84500 | 105880 | 48214 | 750.7 | 84067 | 857.1 | 83749 | +93 | -106.5 | weak |
| Put | 84600 | 20840 | 6907 | 817.4 | 84067 | 925.0 | 83783 | +59 | -107.7 | weak |
| Put | 84700 | 15280 | 4274 | 869.8 | 84067 | 992.0 | 83830 | +12 | -122.2 | weak |
| Put | 84800 | 13380 | 2916 | 939.8 | 84067 | 1067.0 | 83860 | -18 | -127.2 | weak |
| Put | 84900 | 7760 | 468 | 1103.7 | 83913 | 1140.0 | 83796 | +46 | -36.3 | weak |
| Put | 85000 | 58300 | 20970 | 1148.4 | 83980 | 1222.0 | 83852 | -10 | -73.6 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at -, weakest put writers at 86000. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82600 | 120 | 120 | 1778.5 | 82439 | 1789.5 | 84378 | +537 | -10.9 | strong |
| Call | 82700 | 360 | 141 | 1845.6 | 82665 | 2148.9 | 84546 | +704 | -303.4 | strong |
| Call | 82800 | 1520 | 1455 | 2270.6 | 83505 | 2198.3 | 85071 | +1229 | +72.3 | strong |
| Call | 82900 | 360 | 331 | 1777.1 | 82912 | 1735.8 | 84677 | +835 | +41.3 | strong |
| Call | 83000 | 5060 | 5014 | 2025.0 | 83541 | 2020.0 | 85025 | +1183 | +5.0 | strong |
| Call | 83100 | 640 | 611 | 1650.1 | 82825 | 1550.0 | 84750 | +908 | +100.1 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +992 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +1210 | -182.9 | strong |
| Call | 83400 | 1160 | 1154 | 1694.2 | 83465 | 1912.3 | 85094 | +1252 | -218.1 | strong |
| Call | 83500 | 15380 | 15334 | 1912.5 | 83821 | 1708.0 | 85413 | +1571 | +204.5 | strong |
| Call | 83600 | 960 | 960 | 1704.2 | 83611 | 1676.1 | 85304 | +1462 | +28.1 | strong |
| Call | 83700 | 1060 | 1060 | 1558.5 | 83507 | 1588.0 | 85259 | +1417 | -29.5 | strong |
| Call | 83800 | 740 | 740 | 1468.4 | 83450 | 1670.0 | 85268 | +1426 | -201.6 | strong |
| Call | 83900 | 2040 | 2027 | 1502.9 | 83732 | 1473.6 | 85403 | +1561 | +29.3 | strong |
| Call | 84000 | 49420 | 49420 | 1512.9 | 83766 | 1420.0 | 85513 | +1671 | +92.9 | strong |
| Call | 84100 | 1200 | 1200 | 1474.4 | 83834 | 1363.0 | 85574 | +1732 | +111.4 | strong |
| Call | 84200 | 2260 | 2256 | 1597.4 | 84157 | 1329.3 | 85797 | +1955 | +268.1 | strong |
| Call | 84300 | 660 | 660 | 1390.9 | 83917 | 1251.0 | 85691 | +1849 | +140.0 | strong |
| Call | 84400 | 880 | 880 | 1352.6 | 83816 | 1186.8 | 85753 | +1911 | +165.7 | strong |
| Call | 84500 | 51340 | 51340 | 1340.7 | 83859 | 1144.2 | 85841 | +1999 | +196.4 | strong |
| Call | 84600 | 5860 | 5860 | 1513.9 | 84409 | 1047.7 | 86114 | +2272 | +466.2 | strong |
| Call | 84700 | 440 | 440 | 1239.8 | 83859 | 1096.3 | 85940 | +2098 | +143.5 | strong |
| Call | 84800 | 460 | 460 | 1274.2 | 84020 | 1001.0 | 86074 | +2232 | +273.2 | strong |
| Call | 84900 | 720 | 720 | 1157.0 | 83942 | 1031.8 | 86057 | +2215 | +125.2 | strong |
| Call | 85000 | 36000 | 36000 | 1142.7 | 83920 | 911.0 | 86143 | +2301 | +231.7 | strong |
| Put | 82600 | 1240 | 1240 | 846.4 | 83818 | 619.0 | 81754 | +2088 | +227.3 | strong |
| Put | 82700 | 940 | 940 | 875.7 | 83636 | 762.5 | 81824 | +2018 | +113.2 | strong |
| Put | 82800 | 980 | 980 | 775.1 | 83955 | 644.5 | 82025 | +1817 | +130.6 | strong |
| Put | 82900 | 600 | 600 | 860.4 | 83761 | 700.0 | 82040 | +1802 | +160.4 | strong |
| Put | 83000 | 13960 | 13743 | 953.7 | 83749 | 708.2 | 82046 | +1796 | +245.4 | strong |
| Put | 83100 | 760 | 760 | 980.3 | 83476 | 961.0 | 82120 | +1722 | +19.3 | strong |
| Put | 83200 | 840 | 840 | 1042.9 | 83611 | 732.6 | 82157 | +1685 | +310.3 | strong |
| Put | 83300 | 640 | 640 | 1106.4 | 83603 | 814.9 | 82194 | +1648 | +291.5 | strong |
| Put | 83400 | 1060 | 1060 | 1177.8 | 83497 | 862.2 | 82222 | +1620 | +315.6 | strong |
| Put | 83500 | 18740 | 18550 | 1047.1 | 83918 | 878.1 | 82453 | +1389 | +169.0 | strong |
| Put | 83600 | 1360 | 1360 | 1130.7 | 83703 | 923.4 | 82469 | +1373 | +207.3 | strong |
| Put | 83700 | 800 | 800 | 1295.1 | 83540 | 1030.0 | 82405 | +1437 | +265.1 | strong |
| Put | 83800 | 880 | 880 | 1199.0 | 83842 | 1055.7 | 82601 | +1241 | +143.3 | strong |
| Put | 83900 | 1040 | 1035 | 1208.4 | 83777 | 973.5 | 82692 | +1150 | +234.9 | strong |
| Put | 84000 | 49260 | 49260 | 1257.1 | 83868 | 1086.8 | 82743 | +1099 | +170.3 | strong |
| Put | 84100 | 1460 | 1460 | 1329.6 | 83899 | 1117.0 | 82770 | +1072 | +212.7 | strong |
| Put | 84200 | 1060 | 1060 | 1323.6 | 83991 | 1158.2 | 82876 | +966 | +165.3 | strong |
| Put | 84300 | 940 | 940 | 1522.5 | 83876 | 1203.4 | 82777 | +1064 | +319.1 | strong |
| Put | 84400 | 1300 | 1300 | 1535.7 | 83857 | 1250.2 | 82864 | +978 | +285.6 | strong |
| Put | 84500 | 49840 | 49840 | 1488.0 | 83943 | 1299.3 | 83012 | +830 | +188.8 | strong |
| Put | 84600 | 5840 | 5840 | 1292.2 | 84374 | 1367.5 | 83308 | +534 | -75.2 | strong |
| Put | 84700 | 720 | 720 | 1570.4 | 84059 | 1643.7 | 83130 | +712 | -73.2 | strong |
| Put | 84800 | 960 | 960 | 1613.2 | 84064 | 1471.9 | 83187 | +655 | +141.3 | strong |
| Put | 84900 | 700 | 700 | 2031.2 | 83501 | 1612.2 | 82869 | +973 | +419.0 | strong |
| Put | 85000 | 27640 | 27640 | 1701.3 | 84007 | 1571.9 | 83299 | +543 | +129.4 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 83% | +0.20% | -0.27 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 14 | 69% | -0.07% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 8 | 50% | +0.10% | -0.64 to +0.97% | 100% of 2 | too few (8/10) |
| weekly | PCR up · put writing · walls same · near put wall | 7 | 100% | +0.20% | +0.03 to +0.47% | 0% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 6 | 20% | -0.09% | -0.44 to +0.97% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 5 | 25% | -0.50% | -1.30 to +0.10% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 5 | 50% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (4/10) |
| weekly | PCR down · call writing · walls same · mid walls | 5 | 40% | -0.14% | -0.70 to +0.23% | 50% of 2 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 4 | 25% | -0.55% | -0.94 to +0.01% | 0% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 75% | +0.43% | -0.27 to +1.05% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 0% | -0.35% | -0.40 to -0.26% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 3 | 67% | +0.13% | -0.44 to +0.58% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · mid walls | 3 | 33% | -0.24% | -0.95 to +0.44% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 3 | 33% | -0.21% | -0.63 to +0.07% | 100% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near put wall | 3 | 100% | +0.24% | +0.20 to +0.28% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +0.11% | +0.04 to +0.20% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 2 | 50% | -0.02% | -0.29 to +0.25% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 2 | 100% | +0.02% | +0.02 to +0.02% | 100% of 2 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +0.61% | +0.15 to +1.08% | 50% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 2 | 100% | +0.07% | +0.04 to +0.11% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.10% | +0.10 to +0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.80% | +0.80 to +0.80% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.29% | +0.57 to +2.02% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | -0.30% | -1.17 to +0.57% |  | too few (2/10) |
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
| intraday | monthly | writers even · few weak writers | 95 | 60% | +0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers | 80 | 68% | +0.15% | up |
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
| day | weekly | writers even · weak puts | 2 | 100% | +0.83% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +0.57% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 63 | 66% | +0.05% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 48 | 63% | +0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 31 | 86% | +0.36% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 28 | 56% | +0.12% | no clear direction |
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
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.57% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m down | 1 | 100% | +0.57% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +1.08% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
