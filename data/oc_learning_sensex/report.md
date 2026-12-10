# Sensex option chain pattern log
Updated 2026-12-10 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 187 snapshots over 15 trading days
- 369 patterns logged; 132 different patterns so far

## Latest read (2026-12-10 11:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 0.2 | 84343 | 0.853 | 84400 | 84000 | 85000 | ±0.35% (84045-84641) | 21.06 |
| 2026-12-31 (monthly) | 21.2 | 84343 | 1.056 | 84500 | 84000 | 84500 | ±2.65% (82110-86576) | 13.54 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls same · mid walls`. Seen 6 times before; Sensex was up after it 40% of the time, average -0.13%. Too few outcomes (5/20) to trade on.
  - Writers: `writers even · weak puts`. Seen 5 times before; Sensex was up after it 67% of the time, average +0.11%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.22%. Too few outcomes (1/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · mid walls`. Seen 2 times before; Sensex was up after it 100% of the time, average +1.82%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · weak puts`. Seen 2 times before; Sensex was up after it 100% of the time, average +1.21%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · near call wall`. Seen 9 times before; Sensex was up after it 44% of the time, average -0.16%. Too few outcomes (9/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 136 times before; Sensex was up after it 57% of the time, average +0.05%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 51 times before; Sensex was up after it 65% of the time, average +0.24%. History points to a bull call debit spread, ATM to about the call wall 84500.
- **Monthly, today vs previous day**: `PCR flat · quiet OI · walls down · near call wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 11 times before; Sensex was up after it 36% of the time, average -0.14%. Too few outcomes (11/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 33% of the time, average +0.27%. Too few outcomes (3/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 84300, weakest put writers at 84300. Covers 98% of near-money call OI and 97% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83100 | 20080 | 7073 | 1177.5 | 83975 | 1258.3 | 84278 | -65 | -80.8 | weak |
| Call | 83200 | 28740 | 7482 | 1191.3 | 84227 | 1171.5 | 84391 | +48 | +19.8 | weak |
| Call | 83300 | 27860 | 6259 | 1129.0 | 84236 | 1069.5 | 84429 | +86 | +59.6 | weak |
| Call | 83400 | 44180 | 5724 | 930.5 | 83981 | 962.5 | 84330 | -13 | -32.0 | weak |
| Call | 83500 | 112520 | 51994 | 923.6 | 84270 | 863.0 | 84424 | +81 | +60.6 | weak |
| Call | 83600 | 48840 | 19163 | 768.2 | 84084 | 769.0 | 84368 | +25 | -0.8 | weak |
| Call | 83700 | 54400 | 32694 | 718.4 | 84203 | 667.2 | 84418 | +75 | +51.2 | weak |
| Call | 83800 | 65940 | 54735 | 620.8 | 84257 | 579.4 | 84421 | +78 | +41.4 | weak |
| Call | 83900 | 138980 | 127956 | 544.7 | 84255 | 484.9 | 84445 | +102 | +59.8 | weak |
| Call | 84000 | 519440 | 470910 | 504.0 | 84291 | 403.6 | 84504 | +161 | +100.4 | weak |
| Call | 84100 | 418480 | 404923 | 373.9 | 84343 | 321.1 | 84474 | +131 | +52.8 | weak |
| Call | 84200 | 1164860 | 1158893 | 276.4 | 84341 | 245.9 | 84476 | +133 | +30.4 | weak |
| Call | 84300 | 3112680 | 3106577 | 210.4 | 84340 | 179.1 | 84510 | +167 | +31.4 | weak |
| Call | 84400 | 5375960 | 5373853 | 181.6 | 84373 | 127.5 | 84582 | +239 | +54.1 | medium |
| Call | 84500 | 7484000 | 7456602 | 176.9 | 84404 | 93.0 | 84677 | +334 | +84.0 | medium |
| Call | 84600 | 5227540 | 5221118 | 163.6 | 84468 | 65.2 | 84764 | +421 | +98.3 | strong |
| Call | 84700 | 5466900 | 5459258 | 135.6 | 84472 | 46.4 | 84836 | +493 | +89.2 | strong |
| Call | 84800 | 5415160 | 5394332 | 114.5 | 84480 | 33.0 | 84914 | +572 | +81.5 | strong |
| Call | 84900 | 3449760 | 3437833 | 103.6 | 84495 | 24.1 | 85004 | +661 | +79.5 | strong |
| Call | 85000 | 9297420 | 9223102 | 78.2 | 84474 | 17.6 | 85078 | +735 | +60.5 | strong |
| Call | 85100 | 3159080 | 3149513 | 73.6 | 84501 | 12.3 | 85174 | +831 | +61.2 | strong |
| Call | 85200 | 3149560 | 3133068 | 76.3 | 84527 | 9.4 | 85276 | +933 | +67.0 | strong |
| Call | 85300 | 3217640 | 3198039 | 48.7 | 84447 | 7.0 | 85349 | +1006 | +41.7 | strong |
| Call | 85400 | 2813720 | 2799282 | 38.2 | 84480 | 5.6 | 85438 | +1095 | +32.6 | strong |
| Call | 85500 | 4662000 | 4581992 | 44.6 | 84524 | 4.8 | 85545 | +1202 | +39.7 | strong |
| Call | 85600 | 1997440 | 1972293 | 39.5 | 84534 | 4.1 | 85640 | +1297 | +35.4 | strong |
| Put | 83100 | 1030880 | 982617 | 20.6 | 84538 | 2.6 | 83079 | +1264 | +18.0 | strong |
| Put | 83200 | 1514160 | 1250079 | 24.0 | 84513 | 3.0 | 83176 | +1167 | +20.9 | strong |
| Put | 83300 | 1924420 | 1875188 | 20.6 | 84495 | 3.6 | 83279 | +1064 | +17.0 | strong |
| Put | 83400 | 2505280 | 2451598 | 21.4 | 84445 | 4.6 | 83379 | +964 | +16.8 | strong |
| Put | 83500 | 4149880 | 3959130 | 34.1 | 84506 | 6.0 | 83466 | +877 | +28.1 | strong |
| Put | 83600 | 2347700 | 2254245 | 34.2 | 84464 | 8.0 | 83566 | +777 | +26.3 | strong |
| Put | 83700 | 3014920 | 2942359 | 39.5 | 84476 | 11.8 | 83660 | +683 | +27.7 | strong |
| Put | 83800 | 2983680 | 2930902 | 54.2 | 84470 | 17.6 | 83746 | +597 | +36.7 | strong |
| Put | 83900 | 3001600 | 2956723 | 63.6 | 84458 | 26.2 | 83836 | +507 | +37.5 | strong |
| Put | 84000 | 9205380 | 9128355 | 74.1 | 84483 | 40.3 | 83926 | +417 | +33.8 | strong |
| Put | 84100 | 4321760 | 4307760 | 87.5 | 84433 | 58.4 | 84013 | +330 | +29.1 | medium |
| Put | 84200 | 4931540 | 4914176 | 111.6 | 84460 | 84.5 | 84088 | +255 | +27.1 | medium |
| Put | 84300 | 5690100 | 5684199 | 141.8 | 84435 | 118.7 | 84158 | +185 | +23.1 | weak |
| Put | 84400 | 4108220 | 4103768 | 177.4 | 84468 | 165.0 | 84223 | +120 | +12.4 | weak |
| Put | 84500 | 2752960 | 2747047 | 245.7 | 84530 | 229.0 | 84254 | +89 | +16.7 | weak |
| Put | 84600 | 1427660 | 1427290 | 298.6 | 84507 | 303.3 | 84301 | +42 | -4.7 | weak |
| Put | 84700 | 719920 | 719762 | 359.9 | 84519 | 384.4 | 84340 | +3 | -24.5 | weak |
| Put | 84800 | 453600 | 453275 | 432.1 | 84537 | 471.1 | 84368 | -25 | -39.0 | weak |
| Put | 84900 | 206400 | 206164 | 491.5 | 84579 | 564.4 | 84408 | -65 | -72.8 | weak |
| Put | 85000 | 370240 | 366605 | 537.9 | 84662 | 656.9 | 84462 | -119 | -119.0 | weak |
| Put | 85100 | 68860 | 68615 | 527.0 | 84845 | 750.2 | 84573 | -230 | -223.2 | weak |
| Put | 85200 | 80860 | 80490 | 532.7 | 84947 | 850.0 | 84667 | -324 | -317.3 | weak |
| Put | 85300 | 32880 | 31849 | 597.0 | 84933 | 952.0 | 84703 | -360 | -354.9 | weak |
| Put | 85400 | 19920 | 19414 | 723.2 | 84841 | 1036.8 | 84677 | -334 | -313.6 | weak |
| Put | 85500 | 69320 | 64218 | 842.6 | 84772 | 1149.0 | 84657 | -314 | -306.4 | weak |
| Put | 85600 | 11500 | 11384 | 886.4 | 84805 | 1240.0 | 84714 | -371 | -353.6 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82600, weakest put writers at 86200. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83100 | 620 | 591 | 1650.1 | 82825 | 2150.0 | 84750 | +407 | -499.9 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +491 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +708 | -182.9 | strong |
| Call | 83400 | 1120 | 1115 | 1726.2 | 83535 | 2147.3 | 85126 | +783 | -421.1 | strong |
| Call | 83500 | 14840 | 14797 | 1919.1 | 83839 | 1860.0 | 85419 | +1076 | +59.1 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +990 | -642.7 | strong |
| Call | 83700 | 1100 | 1100 | 1612.4 | 83689 | 1741.6 | 85312 | +969 | -129.2 | strong |
| Call | 83800 | 520 | 520 | 1472.3 | 83474 | 1830.0 | 85272 | +929 | -357.7 | strong |
| Call | 83900 | 1260 | 1254 | 1537.6 | 83852 | 1830.5 | 85438 | +1095 | -292.9 | strong |
| Call | 84000 | 52120 | 52120 | 1564.7 | 83949 | 1558.2 | 85565 | +1222 | +6.4 | strong |
| Call | 84100 | 940 | 940 | 1552.1 | 84095 | 1610.0 | 85652 | +1309 | -57.9 | strong |
| Call | 84200 | 2360 | 2357 | 1587.9 | 84195 | 1430.2 | 85788 | +1445 | +157.7 | strong |
| Call | 84300 | 860 | 860 | 1398.0 | 84054 | 1342.2 | 85698 | +1355 | +55.8 | strong |
| Call | 84400 | 1280 | 1280 | 1360.0 | 84062 | 1316.7 | 85760 | +1417 | +43.2 | strong |
| Call | 84500 | 50320 | 50320 | 1366.4 | 83990 | 1271.2 | 85866 | +1523 | +95.2 | strong |
| Call | 84600 | 6660 | 6660 | 1457.4 | 84383 | 1160.2 | 86057 | +1714 | +297.1 | strong |
| Call | 84700 | 1480 | 1480 | 1271.1 | 84379 | 1157.4 | 85971 | +1628 | +113.7 | strong |
| Call | 84800 | 1340 | 1340 | 1275.2 | 84496 | 1094.5 | 86075 | +1732 | +180.7 | strong |
| Call | 84900 | 1500 | 1500 | 1174.8 | 84363 | 1043.8 | 86075 | +1732 | +131.0 | strong |
| Call | 85000 | 42240 | 42240 | 1125.6 | 84061 | 1006.8 | 86126 | +1783 | +118.8 | strong |
| Call | 85100 | 1580 | 1580 | 1153.9 | 84527 | 926.7 | 86254 | +1911 | +227.2 | strong |
| Call | 85200 | 1120 | 1120 | 1090.8 | 84462 | 1070.3 | 86291 | +1948 | +20.5 | strong |
| Call | 85300 | 820 | 820 | 926.9 | 83997 | 1031.7 | 86227 | +1884 | -104.8 | strong |
| Call | 85400 | 840 | 840 | 946.5 | 84020 | 823.5 | 86346 | +2003 | +123.0 | strong |
| Call | 85500 | 6880 | 6880 | 917.0 | 84425 | 771.8 | 86417 | +2074 | +145.2 | strong |
| Call | 85600 | 380 | 380 | 987.7 | 84542 | 842.4 | 86588 | +2245 | +145.3 | strong |
| Put | 83100 | 900 | 900 | 747.2 | 83957 | 461.4 | 82353 | +1990 | +285.8 | strong |
| Put | 83200 | 720 | 720 | 736.1 | 84120 | 541.2 | 82464 | +1879 | +194.9 | strong |
| Put | 83300 | 600 | 600 | 835.2 | 84107 | 511.1 | 82465 | +1878 | +324.1 | strong |
| Put | 83400 | 860 | 860 | 974.2 | 83816 | 550.0 | 82426 | +1917 | +424.2 | strong |
| Put | 83500 | 18300 | 18138 | 989.7 | 83992 | 605.5 | 82510 | +1833 | +384.2 | strong |
| Put | 83600 | 980 | 980 | 1023.4 | 83870 | 650.0 | 82577 | +1766 | +373.4 | strong |
| Put | 83700 | 680 | 680 | 1257.9 | 83600 | 633.1 | 82442 | +1901 | +624.8 | strong |
| Put | 83800 | 700 | 700 | 1101.1 | 83975 | 721.5 | 82699 | +1644 | +379.6 | strong |
| Put | 83900 | 1080 | 1077 | 1034.6 | 83981 | 736.4 | 82865 | +1478 | +298.2 | strong |
| Put | 84000 | 56100 | 56100 | 1120.0 | 84072 | 771.8 | 82880 | +1463 | +348.2 | strong |
| Put | 84100 | 1380 | 1380 | 1081.9 | 84221 | 848.4 | 83018 | +1325 | +233.5 | strong |
| Put | 84200 | 1220 | 1220 | 1166.2 | 84131 | 858.6 | 83034 | +1309 | +307.6 | strong |
| Put | 84300 | 1560 | 1560 | 1211.3 | 84140 | 891.1 | 83089 | +1254 | +320.2 | strong |
| Put | 84400 | 1380 | 1380 | 1267.5 | 84116 | 927.0 | 83133 | +1210 | +340.5 | strong |
| Put | 84500 | 47140 | 47140 | 1392.9 | 84038 | 971.1 | 83107 | +1236 | +421.8 | strong |
| Put | 84600 | 5840 | 5840 | 1236.2 | 84400 | 1030.0 | 83364 | +979 | +206.2 | strong |
| Put | 84700 | 1040 | 1040 | 1192.0 | 84405 | 1091.0 | 83508 | +835 | +101.0 | strong |
| Put | 84800 | 1200 | 1200 | 1205.1 | 84463 | 1099.4 | 83595 | +748 | +105.7 | strong |
| Put | 84900 | 1060 | 1060 | 1260.7 | 84342 | 1169.8 | 83639 | +704 | +91.0 | strong |
| Put | 85000 | 36120 | 36120 | 1461.7 | 84305 | 1214.0 | 83538 | +805 | +247.7 | strong |
| Put | 85100 | 1380 | 1380 | 1372.2 | 84542 | 1110.0 | 83728 | +615 | +262.2 | strong |
| Put | 85200 | 1240 | 1240 | 1258.8 | 84731 | 1338.0 | 83941 | +402 | -79.1 | strong |
| Put | 85300 | 1480 | 1480 | 1707.6 | 84207 | 1424.0 | 83592 | +751 | +283.6 | strong |
| Put | 85400 | 600 | 600 | 1736.5 | 84122 | 1326.7 | 83663 | +680 | +409.9 | strong |
| Put | 85500 | 5720 | 5720 | 1491.7 | 84354 | 1473.2 | 84008 | +335 | +18.5 | medium |
| Put | 85600 | 900 | 900 | 1844.9 | 84340 | 1556.2 | 83755 | +588 | +288.7 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 13 | 62% | +0.29% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 10 | 44% | -0.16% | -0.61 to +0.19% |  | too few (9/10) |
| weekly | PCR down · call writing · walls same · mid walls | 10 | 40% | -0.13% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | -0.01% | -0.86 to +0.47% | 33% of 3 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 100% of 3 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 40% | -0.13% | -1.15 to +0.66% | 50% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 5 | 40% | -0.25% | -0.95 to +0.44% | 67% of 3 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near put wall | 5 | 100% | +0.21% | +0.06 to +0.29% | 50% of 2 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 67% of 3 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 4 | 25% | -0.16% | -0.63 to +0.07% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 4 | 25% | -0.24% | -0.40 to +0.06% |  | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | +0.05% | -0.14 to +0.20% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 4 | 100% | +0.22% | +0.07 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls up · near put wall | 3 | 67% | +0.27% | -0.33 to +0.80% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 3 | 33% | -0.08% | -0.29 to +0.25% | 67% of 3 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 2 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 2 | 50% | +0.27% | -0.10 to +0.65% | 0% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 2 | 50% | +0.07% | -0.02 to +0.16% | 100% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 2 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.38% | -0.57 to -0.18% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.30% | -0.15 to +0.76% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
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
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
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
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 100% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| weekly | PCR flat · put and call writing · walls same · mid walls | 3 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | +0.13% | -0.20 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.42% | -0.63 to -0.20% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 137 | 57% | +0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers | 111 | 60% | +0.13% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers | 32 | 52% | -0.10% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 10 | 50% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak calls | 9 | 56% | -0.27% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 67% | +0.11% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.69% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 12 | 36% | -0.14% | no clear direction |
| day | weekly | writers even · few weak writers | 8 | 43% | -0.13% | too few (7/10) |
| day | weekly | writers even · weak puts | 3 | 100% | +1.21% | too few (2/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 52 | 65% | +0.24% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 51 | 74% | +0.35% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 19 | 61% | +0.05% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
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
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.27% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.20% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +1.08% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
