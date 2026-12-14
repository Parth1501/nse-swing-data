# Sensex option chain pattern log
Updated 2026-12-14 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 223 snapshots over 17 trading days
- 440 patterns logged; 151 different patterns so far

## Latest read (2026-12-14 15:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 3.0 | 84603 | 0.775 | 84400 | 80500 | 85000 | ±1.29% (83514-85692) | 18.04 |
| 2026-12-31 (monthly) | 17.0 | 84603 | 0.952 | 84500 | 84000 | 85000 | ±2.51% (82481-86724) | 14.54 |

- **Weekly, last 30 min**: `PCR down · unwinding · walls same · near call wall`. Seen 5 times before; Sensex was up after it 100% of the time, average +0.38%. Too few outcomes (4/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 127 times before; Sensex was up after it 66% of the time, average +0.17%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 65 times before; Sensex was up after it 81% of the time, average +0.33%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 8 times before; Sensex was up after it 43% of the time, average -0.21%. Too few outcomes (7/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 4 times before; Sensex was up after it 33% of the time, average +0.01%. Too few outcomes (3/20) to trade on.
- **Monthly, last 30 min**: `PCR down · call writing · walls same · mid walls`. Seen 2 times before; Sensex was up after it 50% of the time, average +0.30%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 169 times before; Sensex was up after it 58% of the time, average +0.05%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 80 times before; Sensex was up after it 63% of the time, average +0.14%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR flat · call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 13 times before; Sensex was up after it 38% of the time, average -0.09%. Too few outcomes (13/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 5 times before; Sensex was up after it 40% of the time, average +0.22%. Too few outcomes (5/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 85000, strongest put writers at 83000; weakest call writers at 84000, weakest put writers at 86500. Covers 85% of near-money call OI and 87% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83400 | 46520 | 44183 | 1013.5 | 83902 | 1215.4 | 84413 | -189 | -201.9 | weak |
| Call | 83500 | 76420 | 68565 | 953.3 | 83912 | 1129.8 | 84453 | -149 | -176.6 | weak |
| Call | 83600 | 42980 | 41829 | 865.2 | 83864 | 1056.7 | 84465 | -137 | -191.5 | weak |
| Call | 83700 | 57380 | 55516 | 761.9 | 83780 | 987.1 | 84462 | -141 | -225.2 | weak |
| Call | 83800 | 99840 | 91852 | 735.4 | 83845 | 921.1 | 84535 | -67 | -185.8 | weak |
| Call | 83900 | 135100 | 110286 | 683.9 | 83860 | 851.0 | 84584 | -19 | -167.1 | weak |
| Call | 84000 | 220040 | 120798 | 664.7 | 84027 | 780.0 | 84665 | +62 | -115.3 | weak |
| Call | 84100 | 82660 | 58732 | 596.2 | 84011 | 707.6 | 84696 | +94 | -111.4 | weak |
| Call | 84200 | 112680 | 103173 | 580.0 | 84173 | 650.0 | 84780 | +177 | -70.0 | weak |
| Call | 84300 | 204320 | 184488 | 555.1 | 84236 | 609.4 | 84855 | +253 | -54.2 | medium |
| Call | 84400 | 259800 | 233506 | 559.1 | 84335 | 550.2 | 84959 | +357 | +8.9 | medium |
| Call | 84500 | 612280 | 520663 | 543.5 | 84402 | 513.9 | 85044 | +441 | +29.7 | strong |
| Call | 84600 | 351640 | 326218 | 539.0 | 84445 | 460.0 | 85139 | +536 | +79.0 | strong |
| Call | 84700 | 298800 | 276572 | 497.4 | 84423 | 420.0 | 85197 | +595 | +77.4 | strong |
| Call | 84800 | 252900 | 233385 | 430.4 | 84367 | 380.0 | 85230 | +628 | +50.5 | strong |
| Call | 84900 | 234900 | 216653 | 376.1 | 84381 | 343.0 | 85276 | +674 | +33.1 | strong |
| Call | 85000 | 794320 | 648776 | 353.1 | 84414 | 313.9 | 85353 | +751 | +39.3 | strong |
| Call | 85100 | 141980 | 130135 | 309.7 | 84397 | 283.0 | 85410 | +807 | +26.7 | strong |
| Call | 85200 | 181540 | 167297 | 273.2 | 84386 | 247.0 | 85473 | +871 | +26.2 | strong |
| Call | 85300 | 122360 | 111916 | 238.4 | 84317 | 221.6 | 85538 | +936 | +16.8 | strong |
| Call | 85400 | 142020 | 121269 | 222.3 | 84305 | 202.0 | 85622 | +1020 | +20.4 | strong |
| Call | 85500 | 452460 | 385098 | 196.0 | 84298 | 180.2 | 85696 | +1093 | +15.8 | strong |
| Call | 85600 | 106920 | 99313 | 168.3 | 84234 | 158.9 | 85768 | +1166 | +9.3 | strong |
| Call | 85700 | 126760 | 115731 | 157.2 | 84349 | 143.3 | 85857 | +1255 | +13.9 | strong |
| Call | 85800 | 141020 | 129997 | 118.7 | 84172 | 125.3 | 85919 | +1316 | -6.7 | strong |
| Put | 83400 | 185760 | 176194 | 342.9 | 84124 | 177.9 | 83057 | +1545 | +165.0 | strong |
| Put | 83500 | 321980 | 275726 | 420.0 | 84050 | 195.0 | 83080 | +1523 | +225.0 | strong |
| Put | 83600 | 158860 | 144367 | 488.6 | 83957 | 220.0 | 83111 | +1491 | +268.6 | strong |
| Put | 83700 | 198640 | 186763 | 481.8 | 84031 | 250.0 | 83218 | +1384 | +231.8 | strong |
| Put | 83800 | 298400 | 275917 | 522.3 | 84027 | 275.3 | 83278 | +1325 | +247.0 | strong |
| Put | 83900 | 281640 | 252726 | 536.3 | 84064 | 308.9 | 83364 | +1239 | +227.3 | strong |
| Put | 84000 | 492220 | 357641 | 436.2 | 84351 | 350.0 | 83564 | +1039 | +86.2 | strong |
| Put | 84100 | 156820 | 130523 | 471.1 | 84337 | 385.2 | 83629 | +974 | +85.9 | strong |
| Put | 84200 | 177840 | 166162 | 499.6 | 84348 | 426.9 | 83700 | +902 | +72.7 | strong |
| Put | 84300 | 224240 | 207250 | 496.8 | 84407 | 471.4 | 83803 | +799 | +25.3 | strong |
| Put | 84400 | 250600 | 242669 | 534.3 | 84435 | 530.0 | 83866 | +737 | +4.3 | strong |
| Put | 84500 | 443480 | 386814 | 551.2 | 84512 | 576.8 | 83949 | +654 | -25.5 | strong |
| Put | 84600 | 259540 | 232806 | 597.6 | 84520 | 629.0 | 84002 | +600 | -31.4 | strong |
| Put | 84700 | 206840 | 190714 | 578.4 | 84623 | 693.1 | 84122 | +481 | -114.8 | strong |
| Put | 84800 | 105860 | 94409 | 700.5 | 84529 | 750.0 | 84100 | +503 | -49.6 | strong |
| Put | 84900 | 53720 | 46708 | 768.6 | 84510 | 809.8 | 84131 | +471 | -41.2 | strong |
| Put | 85000 | 150360 | 109038 | 806.2 | 84530 | 886.0 | 84194 | +409 | -79.8 | strong |
| Put | 85100 | 28740 | 23585 | 883.2 | 84514 | 943.8 | 84217 | +386 | -60.5 | strong |
| Put | 85200 | 27180 | 24776 | 965.3 | 84496 | 1006.4 | 84235 | +368 | -41.1 | medium |
| Put | 85300 | 21020 | 12304 | 1017.8 | 84511 | 1085.8 | 84282 | +320 | -68.0 | medium |
| Put | 85400 | 8600 | 6023 | 1082.2 | 84527 | 1157.8 | 84318 | +285 | -75.6 | medium |
| Put | 85500 | 16980 | 9302 | 1173.4 | 84500 | 1244.0 | 84327 | +276 | -70.6 | medium |
| Put | 85600 | 4860 | 3281 | 1313.6 | 84427 | 1305.8 | 84286 | +316 | +7.8 | medium |
| Put | 85700 | 3640 | 2682 | 1290.2 | 84559 | 1380.2 | 84410 | +193 | -90.0 | medium |
| Put | 85800 | 2220 | 1428 | 1367.2 | 84488 | 1467.5 | 84433 | +170 | -100.3 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 83100, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83400 | 920 | 916 | 1710.6 | 83545 | 1947.5 | 85111 | +508 | -236.9 | strong |
| Call | 83500 | 14700 | 14660 | 1895.6 | 83842 | 1801.0 | 85396 | +793 | +94.6 | strong |
| Call | 83600 | 700 | 700 | 1703.8 | 83750 | 1598.7 | 85304 | +701 | +105.2 | strong |
| Call | 83700 | 1120 | 1120 | 1551.6 | 83772 | 1623.0 | 85252 | +649 | -71.4 | strong |
| Call | 83800 | 780 | 780 | 1456.8 | 83795 | 1582.7 | 85257 | +654 | -125.8 | strong |
| Call | 83900 | 1220 | 1217 | 1456.3 | 83927 | 1384.8 | 85356 | +754 | +71.5 | strong |
| Call | 84000 | 44340 | 44340 | 1529.5 | 83966 | 1448.0 | 85530 | +927 | +81.5 | strong |
| Call | 84100 | 1360 | 1360 | 1427.3 | 84098 | 1374.3 | 85527 | +925 | +53.0 | strong |
| Call | 84200 | 2600 | 2597 | 1522.0 | 84187 | 1329.9 | 85722 | +1119 | +192.1 | strong |
| Call | 84300 | 960 | 960 | 1342.7 | 84188 | 1257.5 | 85643 | +1040 | +85.2 | strong |
| Call | 84400 | 1520 | 1520 | 1262.9 | 84124 | 1237.1 | 85663 | +1060 | +25.8 | strong |
| Call | 84500 | 49400 | 49400 | 1318.8 | 84015 | 1148.0 | 85819 | +1216 | +170.8 | strong |
| Call | 84600 | 7660 | 7660 | 1394.9 | 84364 | 1099.0 | 85995 | +1392 | +295.9 | strong |
| Call | 84700 | 1900 | 1900 | 1170.9 | 84374 | 1079.2 | 85871 | +1268 | +91.8 | strong |
| Call | 84800 | 1520 | 1520 | 1180.2 | 84433 | 997.7 | 85980 | +1378 | +182.5 | strong |
| Call | 84900 | 1400 | 1400 | 1112.2 | 84368 | 968.9 | 86012 | +1410 | +143.3 | strong |
| Call | 85000 | 51800 | 51800 | 1077.2 | 84103 | 903.3 | 86077 | +1475 | +173.9 | strong |
| Call | 85100 | 1380 | 1380 | 1141.3 | 84527 | 859.1 | 86241 | +1639 | +282.1 | strong |
| Call | 85200 | 980 | 980 | 1009.5 | 84401 | 989.5 | 86210 | +1607 | +20.1 | strong |
| Call | 85300 | 880 | 880 | 899.0 | 83978 | 620.0 | 86199 | +1596 | +279.0 | strong |
| Call | 85400 | 1160 | 1160 | 869.8 | 84083 | 722.2 | 86270 | +1667 | +147.6 | strong |
| Call | 85500 | 8800 | 8800 | 828.5 | 84323 | 703.8 | 86328 | +1726 | +124.7 | strong |
| Call | 85600 | 1520 | 1520 | 676.6 | 84284 | 655.4 | 86277 | +1674 | +21.3 | strong |
| Call | 85700 | 1080 | 1080 | 701.9 | 83944 | 578.5 | 86402 | +1799 | +123.4 | strong |
| Call | 85800 | 1480 | 1480 | 590.0 | 83657 | 624.4 | 86390 | +1787 | -34.5 | strong |
| Put | 83400 | 1460 | 1460 | 839.3 | 83910 | 572.0 | 82561 | +2042 | +267.4 | strong |
| Put | 83500 | 21740 | 21623 | 874.6 | 84048 | 576.4 | 82625 | +1977 | +298.2 | strong |
| Put | 83600 | 1300 | 1300 | 924.4 | 83878 | 611.2 | 82676 | +1927 | +313.2 | strong |
| Put | 83700 | 940 | 940 | 1107.7 | 83711 | 640.1 | 82592 | +2010 | +467.6 | strong |
| Put | 83800 | 1180 | 1180 | 958.5 | 84044 | 684.7 | 82842 | +1761 | +273.8 | strong |
| Put | 83900 | 880 | 878 | 1032.9 | 83950 | 694.9 | 82867 | +1735 | +338.1 | strong |
| Put | 84000 | 52520 | 52520 | 1093.4 | 84053 | 759.5 | 82907 | +1696 | +333.9 | strong |
| Put | 84100 | 1880 | 1880 | 1043.6 | 84129 | 759.0 | 83056 | +1546 | +284.7 | strong |
| Put | 84200 | 1420 | 1420 | 1049.2 | 84076 | 827.9 | 83151 | +1452 | +221.3 | strong |
| Put | 84300 | 1760 | 1760 | 1093.5 | 84158 | 853.2 | 83206 | +1396 | +240.3 | strong |
| Put | 84400 | 1780 | 1780 | 1108.3 | 84233 | 966.7 | 83292 | +1311 | +141.6 | strong |
| Put | 84500 | 50380 | 50380 | 1313.4 | 84079 | 964.5 | 83187 | +1416 | +348.9 | strong |
| Put | 84600 | 6400 | 6400 | 1202.3 | 84383 | 1022.4 | 83398 | +1205 | +179.9 | strong |
| Put | 84700 | 1340 | 1340 | 1113.2 | 84450 | 1046.8 | 83587 | +1016 | +66.4 | strong |
| Put | 84800 | 1880 | 1880 | 1215.0 | 84392 | 1104.8 | 83585 | +1018 | +110.1 | strong |
| Put | 84900 | 1120 | 1120 | 1219.8 | 84386 | 1145.0 | 83680 | +922 | +74.8 | strong |
| Put | 85000 | 41300 | 41300 | 1407.6 | 84333 | 1219.8 | 83592 | +1010 | +187.8 | strong |
| Put | 85100 | 1460 | 1460 | 1364.2 | 84543 | 1272.7 | 83736 | +867 | +91.6 | strong |
| Put | 85200 | 1140 | 1140 | 1258.8 | 84731 | 1266.2 | 83941 | +661 | -7.4 | strong |
| Put | 85300 | 1500 | 1500 | 1679.9 | 84229 | 1368.7 | 83620 | +982 | +311.3 | strong |
| Put | 85400 | 660 | 660 | 1717.9 | 84123 | 1531.6 | 83682 | +920 | +186.3 | strong |
| Put | 85500 | 4020 | 4020 | 1485.0 | 84391 | 1453.6 | 84015 | +588 | +31.4 | strong |
| Put | 85600 | 920 | 920 | 1832.1 | 84345 | 1759.9 | 83768 | +835 | +72.2 | strong |
| Put | 85700 | 920 | 920 | 1853.9 | 84370 | 1632.3 | 83846 | +756 | +221.5 | strong |
| Put | 85800 | 880 | 880 | 1998.8 | 84322 | 2266.0 | 83801 | +801 | -267.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 27 | 86% | +0.23% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 22 | 67% | +0.19% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 15 | 53% | -0.05% | -0.69 to +1.20% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 12 | 42% | -0.15% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| weekly | PCR down · call writing · walls same · near put wall | 7 | 71% | +0.07% | -0.56 to +0.56% | 0% of 2 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 50% | -0.16% | -0.63 to +0.24% | 100% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 0% of 2 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 60% | -0.03% | -0.29 to +0.25% | 33% of 3 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 1 | too few (5/10) |
| weekly | PCR up · put writing · walls up · near put wall | 5 | 60% | +0.21% | -0.33 to +0.80% | 0% of 2 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 75% | +0.70% | -0.15 to +1.20% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR up · put writing · walls same · near call wall | 3 | 67% | +0.52% | -0.10 to +1.01% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 3 | 67% | +0.10% | -0.69 to +0.67% | 0% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 100% | +0.59% | +0.19 to +1.00% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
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
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 170 | 58% | +0.05% | up |
| intraday | weekly | writers even · few weak writers | 128 | 66% | +0.17% | up |
| intraday | weekly | call writers stronger · few weak writers | 34 | 52% | -0.08% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | writers even · weak puts | 13 | 62% | +0.27% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 10 | 100% | +0.35% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 14 | 38% | -0.09% | no clear direction |
| day | weekly | writers even · few weak writers | 9 | 43% | -0.21% | too few (7/10) |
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
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 81 | 63% | +0.14% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 66 | 81% | +0.33% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 21 | 60% | +0.07% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 9 | 89% | +0.41% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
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
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 40% | +0.22% | too few (5/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 33% | +0.01% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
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
