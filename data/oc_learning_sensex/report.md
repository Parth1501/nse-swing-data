# Sensex option chain pattern log
Updated 2026-12-10 12:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 189 snapshots over 15 trading days
- 373 patterns logged; 133 different patterns so far

## Latest read (2026-12-10 12:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 (weekly) | 0.1 | 84311 | 0.777 | 84400 | 84000 | 85000 | ±0.28% (84071-84550) | 20.16 |
| 2026-12-31 (monthly) | 21.1 | 84311 | 1.041 | 84500 | 84000 | 84500 | ±2.71% (82022-86600) | 13.85 |

- **Weekly, last 30 min**: `PCR down · call writing · walls same · near put wall`. Seen 5 times before; Sensex was up after it 100% of the time, average +0.21%. Too few outcomes (5/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 10 times before; Sensex was up after it 50% of the time, average +0.16%. Too few outcomes (10/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 5 times before; Sensex was up after it 20% of the time, average -0.09%. Too few outcomes (5/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls same · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · mid walls`. Seen 13 times before; Sensex was up after it 62% of the time, average +0.29%. Too few outcomes (13/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 138 times before; Sensex was up after it 56% of the time, average +0.05%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 53 times before; Sensex was up after it 62% of the time, average +0.22%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR flat · call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 11 times before; Sensex was up after it 36% of the time, average -0.14%. Too few outcomes (11/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 3 times before; Sensex was up after it 33% of the time, average +0.26%. Too few outcomes (3/20) to trade on.

## Strong vs weak writers, weekly 2026-12-10

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 84300, weakest put writers at 84300. Covers 99% of near-money call OI and 97% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83100 | 19120 | 6735 | 1177.5 | 83975 | 1233.5 | 84278 | -33 | -56.0 | weak |
| Call | 83200 | 29980 | 8722 | 1183.2 | 84246 | 1097.8 | 84383 | +72 | +85.3 | weak |
| Call | 83300 | 27100 | 6538 | 1116.9 | 84243 | 992.1 | 84417 | +106 | +124.8 | weak |
| Call | 83400 | 37860 | 4905 | 930.5 | 83981 | 891.6 | 84330 | +20 | +38.8 | weak |
| Call | 83500 | 108860 | 53219 | 910.1 | 84274 | 790.6 | 84410 | +99 | +119.5 | weak |
| Call | 83600 | 48380 | 18983 | 768.2 | 84084 | 691.8 | 84368 | +57 | +76.5 | weak |
| Call | 83700 | 51340 | 31757 | 709.8 | 84210 | 597.5 | 84410 | +99 | +112.3 | weak |
| Call | 83800 | 83740 | 72535 | 600.6 | 84277 | 503.3 | 84401 | +90 | +97.3 | weak |
| Call | 83900 | 134840 | 126609 | 512.1 | 84268 | 411.8 | 84412 | +101 | +100.3 | weak |
| Call | 84000 | 583520 | 538726 | 469.4 | 84295 | 324.6 | 84469 | +159 | +144.7 | weak |
| Call | 84100 | 511400 | 500065 | 332.2 | 84333 | 244.8 | 84432 | +121 | +87.3 | weak |
| Call | 84200 | 1782240 | 1776489 | 237.5 | 84330 | 171.8 | 84438 | +127 | +65.8 | weak |
| Call | 84300 | 4661120 | 4655350 | 174.5 | 84329 | 113.1 | 84474 | +164 | +61.4 | weak |
| Call | 84400 | 6668760 | 6666653 | 162.3 | 84363 | 73.2 | 84562 | +252 | +89.1 | medium |
| Call | 84500 | 8525200 | 8498429 | 158.8 | 84390 | 49.6 | 84659 | +348 | +109.2 | medium |
| Call | 84600 | 6140940 | 6134518 | 146.3 | 84449 | 33.3 | 84746 | +436 | +113.0 | strong |
| Call | 84700 | 6154540 | 6146898 | 125.5 | 84461 | 22.4 | 84825 | +515 | +103.1 | strong |
| Call | 84800 | 5736580 | 5715752 | 109.9 | 84474 | 16.1 | 84910 | +599 | +93.7 | strong |
| Call | 84900 | 3528700 | 3517520 | 97.5 | 84490 | 11.4 | 84997 | +687 | +86.0 | strong |
| Call | 85000 | 9994740 | 9920422 | 74.0 | 84468 | 8.8 | 85074 | +763 | +65.2 | strong |
| Call | 85100 | 2819540 | 2811002 | 73.6 | 84501 | 6.7 | 85174 | +863 | +66.9 | strong |
| Call | 85200 | 3315960 | 3299622 | 72.5 | 84521 | 5.3 | 85272 | +962 | +67.2 | strong |
| Call | 85300 | 2914060 | 2896308 | 48.7 | 84447 | 4.5 | 85349 | +1038 | +44.2 | strong |
| Call | 85400 | 3049400 | 3034962 | 35.6 | 84469 | 3.8 | 85436 | +1125 | +31.9 | strong |
| Call | 85500 | 4827480 | 4748611 | 42.7 | 84519 | 3.4 | 85543 | +1232 | +39.3 | strong |
| Put | 83100 | 947020 | 902683 | 20.6 | 84538 | 2.1 | 83079 | +1231 | +18.5 | strong |
| Put | 83200 | 1590200 | 1332308 | 22.2 | 84505 | 2.4 | 83178 | +1133 | +19.8 | strong |
| Put | 83300 | 1805880 | 1759681 | 20.6 | 84495 | 2.8 | 83279 | +1031 | +17.8 | strong |
| Put | 83400 | 2473300 | 2422089 | 20.8 | 84444 | 3.4 | 83379 | +932 | +17.4 | strong |
| Put | 83500 | 3922680 | 3742373 | 34.1 | 84506 | 4.5 | 83466 | +845 | +29.6 | strong |
| Put | 83600 | 2302240 | 2211828 | 33.8 | 84461 | 6.2 | 83566 | +745 | +27.7 | strong |
| Put | 83700 | 2821580 | 2755590 | 38.6 | 84472 | 9.2 | 83661 | +649 | +29.4 | strong |
| Put | 83800 | 3163240 | 3113639 | 49.6 | 84451 | 14.4 | 83750 | +560 | +35.2 | strong |
| Put | 83900 | 3373760 | 3328883 | 59.0 | 84443 | 22.7 | 83841 | +470 | +36.3 | strong |
| Put | 84000 | 9134820 | 9061498 | 72.6 | 84476 | 37.4 | 83927 | +383 | +35.2 | strong |
| Put | 84100 | 4668340 | 4654716 | 84.4 | 84421 | 56.5 | 84016 | +295 | +27.9 | medium |
| Put | 84200 | 5449720 | 5432356 | 108.6 | 84448 | 86.0 | 84091 | +219 | +22.7 | medium |
| Put | 84300 | 5559480 | 5553723 | 141.7 | 84435 | 126.3 | 84158 | +152 | +15.4 | weak |
| Put | 84400 | 3898040 | 3894291 | 170.4 | 84463 | 185.3 | 84230 | +81 | -14.9 | weak |
| Put | 84500 | 2516460 | 2511561 | 238.4 | 84520 | 262.4 | 84262 | +49 | -23.9 | weak |
| Put | 84600 | 1293360 | 1293047 | 294.3 | 84501 | 346.6 | 84306 | +5 | -52.3 | weak |
| Put | 84700 | 673560 | 673415 | 359.1 | 84517 | 433.1 | 84341 | -30 | -74.1 | weak |
| Put | 84800 | 426680 | 426394 | 429.4 | 84530 | 528.8 | 84371 | -60 | -99.3 | weak |
| Put | 84900 | 182440 | 182234 | 491.4 | 84577 | 622.3 | 84409 | -98 | -130.9 | weak |
| Put | 85000 | 343440 | 340305 | 540.4 | 84645 | 719.9 | 84460 | -149 | -179.5 | weak |
| Put | 85100 | 58820 | 58611 | 527.0 | 84845 | 821.4 | 84573 | -262 | -294.4 | weak |
| Put | 85200 | 69540 | 69222 | 532.7 | 84947 | 921.2 | 84667 | -357 | -388.5 | weak |
| Put | 85300 | 29000 | 28090 | 597.0 | 84933 | 1020.0 | 84703 | -392 | -422.9 | weak |
| Put | 85400 | 20140 | 19656 | 735.5 | 84819 | 1110.0 | 84664 | -354 | -374.5 | weak |
| Put | 85500 | 67900 | 62951 | 846.5 | 84767 | 1219.0 | 84653 | -343 | -372.4 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 82600, weakest put writers at 86200. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83100 | 620 | 591 | 1650.1 | 82825 | 2150.0 | 84750 | +439 | -499.9 | strong |
| Call | 83200 | 500 | 427 | 1634.3 | 82910 | 1774.5 | 84834 | +524 | -140.2 | strong |
| Call | 83300 | 460 | 460 | 1751.5 | 83327 | 1934.4 | 85051 | +741 | -182.9 | strong |
| Call | 83400 | 1120 | 1115 | 1726.2 | 83535 | 2147.3 | 85126 | +815 | -421.1 | strong |
| Call | 83500 | 14840 | 14797 | 1919.1 | 83839 | 1860.0 | 85419 | +1108 | +59.1 | strong |
| Call | 83600 | 820 | 820 | 1733.4 | 83672 | 2376.1 | 85333 | +1023 | -642.7 | strong |
| Call | 83700 | 1100 | 1100 | 1612.4 | 83689 | 1741.6 | 85312 | +1002 | -129.2 | strong |
| Call | 83800 | 520 | 520 | 1472.3 | 83474 | 1830.0 | 85272 | +962 | -357.7 | strong |
| Call | 83900 | 1260 | 1254 | 1537.6 | 83852 | 1830.5 | 85438 | +1127 | -292.9 | strong |
| Call | 84000 | 52320 | 52320 | 1564.6 | 83950 | 1537.0 | 85565 | +1254 | +27.6 | strong |
| Call | 84100 | 940 | 940 | 1552.1 | 84095 | 1610.0 | 85652 | +1341 | -57.9 | strong |
| Call | 84200 | 2340 | 2337 | 1587.9 | 84195 | 1397.2 | 85788 | +1477 | +190.7 | strong |
| Call | 84300 | 920 | 920 | 1398.6 | 84076 | 1400.0 | 85699 | +1388 | -1.4 | strong |
| Call | 84400 | 1400 | 1400 | 1356.1 | 84091 | 1314.3 | 85756 | +1445 | +41.8 | strong |
| Call | 84500 | 50820 | 50820 | 1365.6 | 83994 | 1260.5 | 85866 | +1555 | +105.2 | strong |
| Call | 84600 | 6780 | 6780 | 1452.8 | 84382 | 1200.0 | 86053 | +1742 | +252.8 | strong |
| Call | 84700 | 1820 | 1820 | 1242.5 | 84368 | 1115.5 | 85943 | +1632 | +127.0 | strong |
| Call | 84800 | 1440 | 1440 | 1265.0 | 84491 | 1128.4 | 86065 | +1754 | +136.6 | strong |
| Call | 84900 | 1840 | 1840 | 1145.9 | 84354 | 1018.3 | 86046 | +1735 | +127.6 | strong |
| Call | 85000 | 42280 | 42280 | 1125.5 | 84061 | 997.3 | 86126 | +1815 | +128.2 | strong |
| Call | 85100 | 1580 | 1580 | 1153.9 | 84527 | 926.7 | 86254 | +1943 | +227.2 | strong |
| Call | 85200 | 1600 | 1600 | 1038.7 | 84439 | 885.0 | 86239 | +1928 | +153.7 | strong |
| Call | 85300 | 820 | 820 | 926.9 | 83997 | 1031.7 | 86227 | +1916 | -104.8 | strong |
| Call | 85400 | 1100 | 1100 | 914.0 | 84101 | 808.0 | 86314 | +2003 | +106.0 | strong |
| Call | 85500 | 7400 | 7400 | 908.4 | 84423 | 764.0 | 86408 | +2098 | +144.4 | strong |
| Put | 83100 | 900 | 900 | 747.2 | 83957 | 461.4 | 82353 | +1958 | +285.8 | strong |
| Put | 83200 | 600 | 600 | 736.1 | 84120 | 517.9 | 82464 | +1847 | +218.3 | strong |
| Put | 83300 | 600 | 600 | 835.2 | 84107 | 511.1 | 82465 | +1846 | +324.1 | strong |
| Put | 83400 | 840 | 840 | 974.2 | 83816 | 564.6 | 82426 | +1885 | +409.6 | strong |
| Put | 83500 | 18620 | 18458 | 982.9 | 83998 | 602.0 | 82517 | +1794 | +380.9 | strong |
| Put | 83600 | 980 | 980 | 1023.4 | 83870 | 612.5 | 82577 | +1734 | +411.0 | strong |
| Put | 83700 | 680 | 680 | 1257.9 | 83600 | 633.1 | 82442 | +1869 | +624.8 | strong |
| Put | 83800 | 700 | 700 | 1101.1 | 83975 | 721.5 | 82699 | +1612 | +379.6 | strong |
| Put | 83900 | 1080 | 1077 | 1034.6 | 83981 | 736.4 | 82865 | +1445 | +298.2 | strong |
| Put | 84000 | 56560 | 56560 | 1117.0 | 84075 | 774.0 | 82883 | +1428 | +343.0 | strong |
| Put | 84100 | 1380 | 1380 | 1081.9 | 84221 | 848.4 | 83018 | +1293 | +233.5 | strong |
| Put | 84200 | 1040 | 1040 | 1166.2 | 84131 | 822.5 | 83034 | +1277 | +343.7 | strong |
| Put | 84300 | 1400 | 1400 | 1197.5 | 84148 | 889.0 | 83102 | +1208 | +308.5 | strong |
| Put | 84400 | 1340 | 1340 | 1262.7 | 84119 | 950.9 | 83137 | +1173 | +311.9 | strong |
| Put | 84500 | 46680 | 46680 | 1391.2 | 84039 | 960.0 | 83109 | +1202 | +431.2 | strong |
| Put | 84600 | 5780 | 5780 | 1236.2 | 84400 | 1027.7 | 83364 | +947 | +208.5 | strong |
| Put | 84700 | 1020 | 1020 | 1192.0 | 84405 | 1066.2 | 83508 | +803 | +125.8 | strong |
| Put | 84800 | 1220 | 1220 | 1203.5 | 84460 | 1108.7 | 83596 | +714 | +94.9 | strong |
| Put | 84900 | 1260 | 1260 | 1237.0 | 84355 | 1165.2 | 83663 | +648 | +71.8 | strong |
| Put | 85000 | 35480 | 35480 | 1461.7 | 84305 | 1181.6 | 83538 | +772 | +280.1 | strong |
| Put | 85100 | 1380 | 1380 | 1372.2 | 84542 | 1110.0 | 83728 | +583 | +262.2 | strong |
| Put | 85200 | 1240 | 1240 | 1258.8 | 84731 | 1338.0 | 83941 | +370 | -79.1 | medium |
| Put | 85300 | 1480 | 1480 | 1707.6 | 84207 | 1424.0 | 83592 | +718 | +283.6 | strong |
| Put | 85400 | 600 | 600 | 1736.5 | 84122 | 1326.7 | 83663 | +647 | +409.9 | strong |
| Put | 85500 | 5760 | 5760 | 1490.9 | 84347 | 1487.3 | 84009 | +302 | +3.6 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 25 | 92% | +0.26% | -0.03 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 14 | 62% | +0.29% | -0.44 to +0.97% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · quiet OI · walls same · near call wall | 11 | 36% | -0.15% | -0.61 to +0.19% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 11 | 36% | -0.13% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 9 | 78% | -0.01% | -0.86 to +0.47% | 33% of 3 | too few (9/10) |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 100% of 3 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.12% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls same · near put wall | 6 | 100% | +0.21% | +0.03 to +0.29% | 50% of 2 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 50% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 100% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 5 | 40% | -0.25% | -0.95 to +0.44% | 67% of 3 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 67% of 3 | too few (4/10) |
| weekly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.42% | -0.52 to -0.35% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 4 | 25% | -0.17% | -0.63 to +0.07% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 4 | 25% | -0.25% | -0.40 to +0.03% |  | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | +0.04% | -0.18 to +0.20% | 0% of 1 | too few (4/10) |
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
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.40% | -0.57 to -0.22% |  | too few (2/10) |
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
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.18% | -0.18 to -0.18% |  | too few (1/10) |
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
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.44% | -0.63 to -0.24% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | +0.11% | -0.24 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 139 | 56% | +0.05% | no clear direction |
| intraday | weekly | writers even · few weak writers | 111 | 60% | +0.13% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers | 32 | 52% | -0.10% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts | 11 | 55% | +0.09% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 11 | 50% | +0.16% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.26% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 9 | 100% | +0.22% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | +0.07% | too few (4/10) |
| intraday | weekly | put writers stronger · weak calls | 5 | 0% | -0.69% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 12 | 36% | -0.14% | no clear direction |
| day | weekly | writers even · few weak writers | 8 | 43% | -0.13% | too few (7/10) |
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
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 54 | 62% | +0.22% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 51 | 74% | +0.35% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 19 | 61% | +0.05% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 7 | 86% | +0.17% | too few (7/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 20% | -0.09% | too few (5/10) |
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
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.13% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.13% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.26% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.19% | too few (3/10) |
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
