# Sensex option chain pattern log
Updated 2026-11-30 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 99 snapshots over 8 trading days
- 194 patterns logged; 86 different patterns so far

## Latest read (2026-11-30 15:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 (weekly) | 3.0 | 85021 | 0.926 | 84400 | 84000 | 88500 | ±1.36% (83864-86178) | 18.79 |
| 2026-12-31 (monthly) | 31.0 | 85021 | 0.959 | 84200 | 84500 | 86000 | ±3.32% (82196-87846) | 14.2 |

- **Weekly, last 30 min**: `PCR down · unwinding · walls same · near put wall`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.29%. Too few outcomes (2/20) to trade on.
  - Writers: `put writers stronger · weak calls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.50%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: New pattern, never seen before. Logged; nothing to go on yet.
- **Weekly, today vs previous day**: `PCR up · put writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `put writers stronger · weak calls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m up`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · put writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 67 times before; Sensex was up after it 65% of the time, average +0.11%. History points to a bull call debit spread, ATM to about the call wall 86000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 49 times before; Sensex was up after it 69% of the time, average +0.08%. History points to a bull call debit spread, ATM to about the call wall 86000.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 5 times before; Sensex was up after it 60% of the time, average +0.12%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 4 times before; Sensex was up after it 50% of the time, average -0.35%. Too few outcomes (4/20) to trade on.

## Strong vs weak writers, weekly 2026-12-03

Strongest call writers at 86000, strongest put writers at 84000; weakest call writers at 84000, weakest put writers at 87000. Covers 86% of near-money call OI and 93% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83800 | 61140 | 55911 | 705.3 | 83804 | 1308.7 | 84505 | -516 | -603.4 | weak |
| Call | 83900 | 71820 | 63816 | 703.9 | 83947 | 1213.4 | 84604 | -417 | -509.5 | weak |
| Call | 84000 | 399160 | 306001 | 682.2 | 83960 | 1145.0 | 84682 | -339 | -462.8 | weak |
| Call | 84100 | 148420 | 132146 | 667.9 | 84074 | 1070.0 | 84768 | -253 | -402.1 | weak |
| Call | 84200 | 173080 | 159035 | 624.5 | 84086 | 995.0 | 84825 | -196 | -370.4 | weak |
| Call | 84300 | 179360 | 126643 | 597.0 | 84066 | 929.6 | 84897 | -124 | -332.6 | weak |
| Call | 84400 | 134600 | 112288 | 536.2 | 84141 | 854.2 | 84936 | -85 | -318.0 | weak |
| Call | 84500 | 302840 | 226113 | 499.9 | 84079 | 792.0 | 85000 | -21 | -292.1 | weak |
| Call | 84600 | 157980 | 144901 | 529.0 | 84301 | 740.1 | 85129 | +108 | -211.2 | weak |
| Call | 84700 | 190820 | 178237 | 477.7 | 84284 | 683.4 | 85178 | +157 | -205.6 | weak |
| Call | 84800 | 198060 | 185951 | 434.4 | 84261 | 629.6 | 85234 | +213 | -195.2 | medium |
| Call | 84900 | 122120 | 113581 | 358.7 | 84147 | 584.4 | 85259 | +238 | -225.7 | medium |
| Call | 85000 | 588260 | 480925 | 334.6 | 84122 | 532.0 | 85335 | +314 | -197.4 | medium |
| Call | 85100 | 168900 | 159521 | 309.4 | 84231 | 490.2 | 85409 | +388 | -180.8 | strong |
| Call | 85200 | 135040 | 127293 | 282.8 | 84207 | 443.6 | 85483 | +462 | -160.8 | strong |
| Call | 85300 | 113060 | 99243 | 256.1 | 84183 | 401.9 | 85556 | +535 | -145.8 | strong |
| Call | 85400 | 115020 | 105312 | 236.3 | 84269 | 365.1 | 85636 | +615 | -128.8 | strong |
| Call | 85500 | 302920 | 255028 | 208.2 | 84097 | 327.0 | 85708 | +687 | -118.8 | strong |
| Call | 85600 | 116440 | 101435 | 174.7 | 84033 | 290.9 | 85775 | +754 | -116.1 | strong |
| Call | 85700 | 113420 | 95464 | 149.8 | 83873 | 265.0 | 85850 | +829 | -115.2 | strong |
| Call | 85800 | 129660 | 121478 | 140.4 | 84050 | 235.0 | 85940 | +919 | -94.5 | strong |
| Call | 85900 | 111280 | 98406 | 135.0 | 84188 | 206.1 | 86035 | +1014 | -71.1 | strong |
| Call | 86000 | 537780 | 413013 | 108.6 | 83932 | 185.0 | 86109 | +1088 | -76.4 | strong |
| Call | 86100 | 103920 | 96123 | 107.3 | 84184 | 163.0 | 86207 | +1186 | -55.7 | strong |
| Call | 86200 | 136380 | 130780 | 83.6 | 84167 | 145.0 | 86284 | +1263 | -61.4 | strong |
| Put | 83800 | 238820 | 227414 | 436.9 | 84151 | 196.0 | 83363 | +1658 | +240.9 | strong |
| Put | 83900 | 262140 | 242462 | 492.2 | 84119 | 215.0 | 83408 | +1613 | +277.2 | strong |
| Put | 84000 | 1098100 | 1007965 | 456.3 | 84258 | 242.3 | 83544 | +1477 | +214.0 | strong |
| Put | 84100 | 445420 | 430982 | 541.9 | 84162 | 258.4 | 83558 | +1463 | +283.5 | strong |
| Put | 84200 | 389240 | 380421 | 556.8 | 84225 | 293.2 | 83643 | +1378 | +263.6 | strong |
| Put | 84300 | 301260 | 275817 | 568.6 | 84278 | 324.2 | 83731 | +1290 | +244.3 | strong |
| Put | 84400 | 247720 | 223543 | 564.5 | 84366 | 352.1 | 83836 | +1186 | +212.4 | strong |
| Put | 84500 | 468620 | 418849 | 585.3 | 84416 | 395.7 | 83915 | +1106 | +189.6 | strong |
| Put | 84600 | 273780 | 269062 | 554.7 | 84544 | 431.8 | 84045 | +976 | +122.9 | strong |
| Put | 84700 | 224160 | 219587 | 596.6 | 84557 | 478.4 | 84103 | +918 | +118.2 | strong |
| Put | 84800 | 131220 | 126859 | 657.6 | 84601 | 524.9 | 84142 | +879 | +132.7 | strong |
| Put | 84900 | 73860 | 70342 | 709.6 | 84641 | 574.0 | 84190 | +831 | +135.6 | strong |
| Put | 85000 | 364980 | 347777 | 688.8 | 84849 | 625.0 | 84311 | +710 | +63.8 | strong |
| Put | 85100 | 35680 | 32063 | 776.3 | 84753 | 677.7 | 84324 | +697 | +98.6 | strong |
| Put | 85200 | 18440 | 15689 | 915.2 | 84517 | 729.2 | 84285 | +736 | +186.0 | strong |
| Put | 85300 | 25320 | 17211 | 895.6 | 84654 | 797.4 | 84404 | +617 | +98.2 | strong |
| Put | 85400 | 18800 | 17284 | 977.4 | 84617 | 849.3 | 84423 | +598 | +128.1 | strong |
| Put | 85500 | 25300 | 23858 | 1114.3 | 84528 | 901.5 | 84386 | +635 | +212.8 | strong |
| Put | 85600 | 4920 | 4464 | 1140.0 | 84666 | 977.1 | 84460 | +561 | +162.8 | strong |
| Put | 85700 | 3760 | 2870 | 1175.0 | 84670 | 1054.7 | 84525 | +496 | +120.3 | strong |
| Put | 85800 | 6680 | 5934 | 1123.0 | 84999 | 1111.7 | 84677 | +344 | +11.3 | medium |
| Put | 85900 | 780 | 600 | 1839.5 | 84144 | 1412.4 | 84060 | +961 | +427.1 | strong |
| Put | 86000 | 26100 | 19836 | 1614.5 | 84519 | 1286.8 | 84385 | +636 | +327.7 | strong |
| Put | 86100 | 600 | 600 | 1312.1 | 85021 | 1312.1 | 84788 | +233 | +0.0 | medium |
| Put | 86200 | 80 | 80 | 1398.7 | 85021 | 1398.7 | 84801 | +220 | +0.0 | medium |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84500, strongest put writers at 84500; weakest call writers at 83000, weakest put writers at -. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83800 | 520 | 520 | 1540.0 | 83472 | 2181.8 | 85340 | +319 | -641.7 | medium |
| Call | 83900 | 680 | 663 | 1490.7 | 83446 | 1373.4 | 85391 | +370 | +117.3 | medium |
| Call | 84000 | 32960 | 32960 | 1723.9 | 83984 | 2184.1 | 85724 | +703 | -460.2 | strong |
| Call | 84100 | 660 | 660 | 1601.3 | 83856 | 2107.9 | 85701 | +680 | -506.6 | strong |
| Call | 84200 | 520 | 516 | 1520.1 | 83724 | 2057.3 | 85720 | +699 | -537.2 | strong |
| Call | 84300 | 500 | 500 | 1582.2 | 83989 | 1867.7 | 85882 | +861 | -285.6 | strong |
| Call | 84400 | 760 | 760 | 1442.8 | 83790 | 1630.8 | 85843 | +822 | -188.1 | strong |
| Call | 84500 | 36860 | 36860 | 1378.5 | 83813 | 1857.4 | 85879 | +858 | -478.9 | strong |
| Call | 84600 | 3800 | 3800 | 1567.2 | 84430 | 1813.7 | 86167 | +1146 | -246.6 | strong |
| Call | 84700 | 640 | 640 | 1283.1 | 83727 | 1473.1 | 85983 | +962 | -190.0 | strong |
| Call | 84800 | 700 | 700 | 1293.3 | 83935 | 1335.7 | 86093 | +1072 | -42.3 | strong |
| Call | 84900 | 860 | 860 | 1210.3 | 83799 | 1492.5 | 86110 | +1089 | -282.2 | strong |
| Call | 85000 | 16300 | 16300 | 1271.5 | 83982 | 1566.9 | 86271 | +1250 | -295.4 | strong |
| Call | 85100 | 620 | 620 | 990.7 | 83548 | 1532.6 | 86091 | +1070 | -541.9 | strong |
| Call | 85200 | 600 | 600 | 1025.6 | 83665 | 1300.0 | 86226 | +1205 | -274.4 | strong |
| Call | 85300 | 160 | 160 | 1003.2 | 83797 | 1235.2 | 86303 | +1282 | -232.0 | strong |
| Call | 85400 | 420 | 420 | 854.2 | 83301 | 1233.1 | 86254 | +1233 | -378.9 | strong |
| Call | 85500 | 3900 | 3900 | 1065.3 | 84025 | 1311.4 | 86565 | +1544 | -246.1 | strong |
| Call | 85600 | 180 | 180 | 854.8 | 83587 | 1261.2 | 86455 | +1434 | -406.4 | strong |
| Call | 85700 | 1260 | 1260 | 805.0 | 83472 | 868.0 | 86505 | +1484 | -63.0 | strong |
| Call | 85800 | 960 | 960 | 785.8 | 83406 | 657.3 | 86586 | +1565 | +128.5 | strong |
| Call | 85900 | 2360 | 2360 | 756.3 | 83420 | 1113.4 | 86656 | +1635 | -357.1 | strong |
| Call | 86000 | 9280 | 9280 | 893.6 | 84107 | 1055.5 | 86894 | +1873 | -161.9 | strong |
| Call | 86100 | 400 | 400 | 774.9 | 83959 | 889.2 | 86875 | +1854 | -114.3 | strong |
| Call | 86200 | 560 | 560 | 774.7 | 83786 | 886.8 | 86975 | +1954 | -112.1 | strong |
| Put | 83800 | 820 | 820 | 1269.4 | 83916 | 814.2 | 82531 | +2490 | +455.1 | strong |
| Put | 83900 | 420 | 411 | 1462.9 | 83661 | 932.6 | 82437 | +2584 | +530.2 | strong |
| Put | 84000 | 29760 | 29760 | 1245.9 | 84080 | 872.5 | 82754 | +2267 | +373.4 | strong |
| Put | 84100 | 1320 | 1320 | 1442.8 | 83903 | 913.8 | 82657 | +2364 | +529.0 | strong |
| Put | 84200 | 1120 | 1120 | 1335.2 | 84046 | 912.8 | 82865 | +2156 | +422.5 | strong |
| Put | 84300 | 1020 | 1020 | 1572.5 | 83837 | 980.6 | 82728 | +2293 | +591.8 | strong |
| Put | 84400 | 1260 | 1260 | 1645.3 | 83780 | 1014.3 | 82755 | +2266 | +631.0 | strong |
| Put | 84500 | 36260 | 36260 | 1595.8 | 83859 | 1055.3 | 82904 | +2117 | +540.5 | strong |
| Put | 84600 | 1280 | 1280 | 1399.5 | 84333 | 1108.9 | 83200 | +1821 | +290.6 | strong |
| Put | 84700 | 780 | 780 | 1611.4 | 84114 | 1125.9 | 83089 | +1932 | +485.5 | strong |
| Put | 84800 | 920 | 920 | 1608.7 | 84225 | 1235.0 | 83191 | +1830 | +373.7 | strong |
| Put | 84900 | 800 | 800 | 2188.7 | 83272 | 1313.0 | 82711 | +2310 | +875.7 | strong |
| Put | 85000 | 15600 | 15600 | 1681.7 | 84164 | 1258.0 | 83318 | +1703 | +423.8 | strong |
| Put | 85100 | 480 | 480 | 1944.0 | 83826 | 1300.0 | 83156 | +1865 | +644.0 | strong |
| Put | 85200 | 920 | 920 | 1986.4 | 83882 | 1351.1 | 83214 | +1807 | +635.3 | strong |
| Put | 85300 | 1080 | 1080 | 2052.1 | 83824 | 1396.2 | 83248 | +1773 | +656.0 | strong |
| Put | 85400 | 680 | 680 | 1862.7 | 84099 | 1470.5 | 83537 | +1484 | +392.2 | strong |
| Put | 85500 | 2000 | 2000 | 2330.8 | 83599 | 1475.9 | 83169 | +1852 | +854.9 | strong |
| Put | 85600 | 1760 | 1760 | 2077.2 | 84179 | 1539.2 | 83523 | +1498 | +538.1 | strong |
| Put | 85700 | 1240 | 1240 | 2103.4 | 84209 | 1599.7 | 83597 | +1424 | +503.7 | strong |
| Put | 85800 | 1580 | 1580 | 2094.7 | 84242 | 2142.8 | 83705 | +1316 | -48.0 | strong |
| Put | 85900 | 1260 | 1260 | 2178.6 | 84342 | 1679.1 | 83721 | +1300 | +499.5 | strong |
| Put | 86000 | 4680 | 4680 | 2216.4 | 84252 | 1730.6 | 83784 | +1237 | +485.8 | strong |
| Put | 86100 | 460 | 460 | 2312.4 | 84318 | 1936.8 | 83788 | +1233 | +375.7 | strong |
| Put | 86200 | 1820 | 1820 | 1858.2 | 85021 | 1858.2 | 84342 | +679 | +0.0 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put writing · walls same · near put wall | 16 | 53% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 14 | 100% | +0.52% | +0.52 to +0.52% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 67% | -0.10% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 75% | +0.24% | -0.05 to +0.48% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put writing · walls same · mid walls | 5 | 40% | +0.17% | -0.64 to +0.97% | 100% of 1 | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 5 | 100% | +0.63% | +0.11 to +0.97% | 0% of 1 | too few (5/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 4 | 25% | -0.04% | -0.44 to +0.97% |  | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 4 | 33% | -0.02% | -0.07 to +0.06% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 1 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · put writing · walls same · near put wall | 3 | 100% | +0.24% | +0.03 to +0.47% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 50% | -0.24% | -1.15 to +0.66% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 3 | 33% | -0.61% | -0.94 to +0.01% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 3 | 100% | +0.29% | +0.18 to +0.41% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 2 | 0% | -0.33% | -0.40 to -0.26% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 2 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | -0.18% | -0.40 to +0.05% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 2 | 50% | +0.07% | -0.44 to +0.58% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 100% | +0.97% | +0.90 to +1.05% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.86% | -1.30 to -0.43% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.08% | +1.08 to +1.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.63% | -0.63 to -0.63% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 0% | -0.70% | -0.70 to -0.70% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 0% | -0.95% | -0.95 to -0.95% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 1 | 100% | +0.25% | +0.25 to +0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +0.48% | +0.48 to +0.48% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 1 | 100% | +0.20% | +0.20 to +0.20% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR up · put writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.80% | +0.80 to +0.80% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 100% | +2.02% | +2.02 to +2.02% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 | 100% | +0.46% | +0.46 to +0.46% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 68 | 65% | +0.11% | up |
| intraday | weekly | writers even · few weak writers | 57 | 70% | +0.22% | up |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · few weak writers | 16 | 20% | -0.31% | down |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts | 6 | 17% | +0.06% | too few (6/10) |
| intraday | weekly | writers even · weak on both sides | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | put writers stronger · weak calls | 2 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · weak puts | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | writers even · weak puts | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 6 | 60% | +0.12% | too few (5/10) |
| day | weekly | writers even · few weak writers | 4 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 |  |  | too few (0/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts | 1 | 100% | +1.08% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 50 | 69% | +0.08% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 35 | 67% | +0.13% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 22 | 86% | +0.62% | too few (7/10) |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 18 | 53% | +0.20% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 10 | 22% | -0.11% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 6 | 17% | -0.60% | too few (6/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 4 | 0% | -0.21% | too few (4/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 2 | 100% | +0.48% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.22% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 5 | 50% | -0.35% | too few (4/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 2 | 50% | -0.65% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 |  |  | too few (0/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 0% | -1.17% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 1 | 100% | +1.08% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
