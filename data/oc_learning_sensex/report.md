# Sensex option chain pattern log
Updated 2026-12-15 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 235 snapshots over 18 trading days
- 464 patterns logged; 155 different patterns so far

## Latest read (2026-12-15 14:46:00)

Sensex trend: weekly **sideways**, 125-min **up**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 2.0 | 84537 | 0.807 | 84500 | 84500 | 85000 | ±1.02% (83679-85396) | 17.05 |
| 2026-12-31 (monthly) | 16.0 | 84537 | 0.925 | 84500 | 84000 | 85000 | ±2.33% (82568-86507) | 13.67 |

- **Weekly, last 30 min**: `PCR down · unwinding · walls same · near put wall`. Seen 5 times before; Sensex was up after it 75% of the time, average +0.08%. Too few outcomes (4/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 136 times before; Sensex was up after it 65% of the time, average +0.16%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 65 times before; Sensex was up after it 52% of the time, average +0.00%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 9 times before; Sensex was up after it 38% of the time, average -0.19%. Too few outcomes (8/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 3 times before; Sensex was up after it 67% of the time, average -0.39%. Too few outcomes (3/20) to trade on.
- **Monthly, last 30 min**: `PCR down · quiet OI · walls same · mid walls`. Seen 2 times before; Sensex was up after it 0% of the time, average -0.07%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 181 times before; Sensex was up after it 59% of the time, average +0.05%. History points to a bull call debit spread, ATM to about the call wall 85000.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 87 times before; Sensex was up after it 54% of the time, average -0.04%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR flat · unwinding · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 14 times before; Sensex was up after it 36% of the time, average -0.09%. Too few outcomes (14/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m up`: Seen 7 times before; Sensex was up after it 43% of the time, average -0.28%. Too few outcomes (7/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 85000, strongest put writers at 84500; weakest call writers at 84000, weakest put writers at 85500. Covers 93% of near-money call OI and 93% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 9460 | 8239 | 1045.8 | 83866 | 1384.2 | 84346 | -192 | -338.4 | weak |
| Call | 83400 | 40440 | 38418 | 1015.1 | 83905 | 1318.7 | 84415 | -122 | -303.5 | weak |
| Call | 83500 | 81440 | 74959 | 988.1 | 84034 | 1230.0 | 84488 | -49 | -241.8 | weak |
| Call | 83600 | 48560 | 47696 | 940.8 | 84072 | 1155.6 | 84541 | +3 | -214.8 | weak |
| Call | 83700 | 56280 | 55023 | 828.6 | 83991 | 1071.2 | 84529 | -9 | -242.6 | weak |
| Call | 83800 | 56740 | 53208 | 747.8 | 83962 | 996.8 | 84548 | +10 | -249.0 | weak |
| Call | 83900 | 65480 | 56775 | 703.9 | 84020 | 908.5 | 84604 | +66 | -204.5 | weak |
| Call | 84000 | 224340 | 154443 | 669.8 | 84170 | 837.7 | 84670 | +132 | -167.9 | weak |
| Call | 84100 | 71840 | 58184 | 587.7 | 84130 | 766.0 | 84688 | +150 | -178.3 | weak |
| Call | 84200 | 131200 | 126900 | 542.4 | 84247 | 697.5 | 84742 | +205 | -155.1 | medium |
| Call | 84300 | 190540 | 185266 | 496.3 | 84287 | 632.1 | 84796 | +259 | -135.8 | medium |
| Call | 84400 | 264380 | 256208 | 471.4 | 84326 | 571.0 | 84871 | +334 | -99.6 | medium |
| Call | 84500 | 1160580 | 1083748 | 491.1 | 84428 | 511.0 | 84991 | +454 | -19.9 | strong |
| Call | 84600 | 605000 | 586718 | 470.9 | 84459 | 458.9 | 85071 | +533 | +12.1 | strong |
| Call | 84700 | 603220 | 585546 | 429.6 | 84464 | 408.6 | 85130 | +592 | +21.0 | strong |
| Call | 84800 | 586500 | 572727 | 360.1 | 84426 | 360.5 | 85160 | +623 | -0.4 | strong |
| Call | 84900 | 429420 | 415812 | 327.6 | 84419 | 317.3 | 85228 | +690 | +10.3 | strong |
| Call | 85000 | 1255820 | 1144040 | 296.7 | 84415 | 279.0 | 85297 | +759 | +17.7 | strong |
| Call | 85100 | 284900 | 276419 | 252.4 | 84407 | 243.6 | 85352 | +815 | +8.8 | strong |
| Call | 85200 | 364820 | 351878 | 237.5 | 84438 | 209.9 | 85437 | +900 | +27.6 | strong |
| Call | 85300 | 351040 | 341842 | 196.7 | 84438 | 180.7 | 85497 | +959 | +16.0 | strong |
| Call | 85400 | 254160 | 234821 | 188.1 | 84387 | 157.7 | 85588 | +1051 | +30.4 | strong |
| Call | 85500 | 801700 | 746162 | 154.7 | 84354 | 133.4 | 85655 | +1117 | +21.3 | strong |
| Call | 85600 | 240920 | 235119 | 129.2 | 84361 | 113.7 | 85729 | +1192 | +15.5 | strong |
| Call | 85700 | 185520 | 177688 | 120.2 | 84364 | 95.8 | 85820 | +1283 | +24.4 | strong |
| Call | 85800 | 263940 | 255107 | 100.2 | 84340 | 80.8 | 85900 | +1363 | +19.5 | strong |
| Put | 83300 | 243800 | 237816 | 210.1 | 84302 | 54.4 | 83090 | +1448 | +155.7 | strong |
| Put | 83400 | 247080 | 238833 | 261.7 | 84245 | 65.0 | 83138 | +1399 | +196.7 | strong |
| Put | 83500 | 541680 | 504119 | 269.6 | 84259 | 77.2 | 83230 | +1307 | +192.4 | strong |
| Put | 83600 | 259180 | 245061 | 338.9 | 84196 | 91.7 | 83261 | +1276 | +247.3 | strong |
| Put | 83700 | 350340 | 340485 | 308.5 | 84265 | 107.7 | 83391 | +1146 | +200.9 | strong |
| Put | 83800 | 332200 | 314155 | 433.2 | 84137 | 127.8 | 83367 | +1171 | +305.5 | strong |
| Put | 83900 | 255840 | 235171 | 463.7 | 84155 | 148.8 | 83436 | +1101 | +314.9 | strong |
| Put | 84000 | 848740 | 721088 | 338.1 | 84424 | 173.9 | 83662 | +876 | +164.2 | strong |
| Put | 84100 | 263700 | 239322 | 381.8 | 84416 | 202.2 | 83718 | +819 | +179.7 | strong |
| Put | 84200 | 294360 | 283984 | 440.7 | 84384 | 233.3 | 83759 | +778 | +207.4 | strong |
| Put | 84300 | 413420 | 399110 | 461.1 | 84403 | 267.9 | 83839 | +699 | +193.3 | strong |
| Put | 84400 | 408060 | 401058 | 485.9 | 84441 | 306.4 | 83914 | +623 | +179.5 | strong |
| Put | 84500 | 1064260 | 1017066 | 445.8 | 84557 | 347.4 | 84054 | +483 | +98.5 | strong |
| Put | 84600 | 509700 | 492484 | 495.9 | 84542 | 393.6 | 84104 | +433 | +102.3 | strong |
| Put | 84700 | 393860 | 383484 | 515.0 | 84591 | 444.5 | 84185 | +353 | +70.5 | medium |
| Put | 84800 | 258320 | 250674 | 595.5 | 84556 | 496.8 | 84205 | +333 | +98.7 | medium |
| Put | 84900 | 110480 | 106127 | 712.3 | 84503 | 555.0 | 84188 | +350 | +157.3 | medium |
| Put | 85000 | 217580 | 199181 | 737.3 | 84528 | 616.6 | 84263 | +275 | +120.7 | medium |
| Put | 85100 | 37220 | 34020 | 840.3 | 84509 | 678.0 | 84260 | +278 | +162.3 | medium |
| Put | 85200 | 37400 | 35459 | 900.8 | 84524 | 748.0 | 84299 | +238 | +152.8 | medium |
| Put | 85300 | 26860 | 19377 | 959.6 | 84532 | 816.6 | 84340 | +197 | +143.0 | medium |
| Put | 85400 | 23740 | 21713 | 950.9 | 84591 | 890.9 | 84449 | +88 | +60.0 | weak |
| Put | 85500 | 32280 | 26966 | 1103.6 | 84507 | 959.0 | 84396 | +141 | +144.6 | weak |
| Put | 85600 | 10300 | 8869 | 1179.5 | 84510 | 1052.3 | 84420 | +117 | +127.2 | weak |
| Put | 85700 | 6440 | 5580 | 1272.1 | 84526 | 1140.8 | 84428 | +110 | +131.3 | weak |
| Put | 85800 | 4980 | 4373 | 1336.1 | 84514 | 1200.7 | 84464 | +74 | +135.4 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at 82900, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +494 | +14.4 | strong |
| Call | 83400 | 920 | 916 | 1710.6 | 83545 | 1947.5 | 85111 | +573 | -236.9 | strong |
| Call | 83500 | 14740 | 14701 | 1889.3 | 83854 | 1834.3 | 85389 | +852 | +55.0 | strong |
| Call | 83600 | 760 | 760 | 1691.7 | 83798 | 1705.8 | 85292 | +754 | -14.2 | strong |
| Call | 83700 | 1120 | 1120 | 1551.6 | 83772 | 1558.8 | 85252 | +714 | -7.3 | strong |
| Call | 83800 | 740 | 740 | 1456.8 | 83795 | 1710.0 | 85257 | +719 | -253.2 | strong |
| Call | 83900 | 1220 | 1217 | 1456.3 | 83927 | 1350.6 | 85356 | +819 | +105.7 | strong |
| Call | 84000 | 42220 | 42220 | 1527.2 | 83973 | 1503.2 | 85527 | +990 | +23.9 | strong |
| Call | 84100 | 1320 | 1320 | 1395.8 | 84138 | 1453.3 | 85496 | +958 | -57.5 | strong |
| Call | 84200 | 2320 | 2318 | 1499.5 | 84196 | 1376.2 | 85699 | +1162 | +123.2 | strong |
| Call | 84300 | 1080 | 1080 | 1285.6 | 84249 | 1338.2 | 85586 | +1048 | -52.5 | strong |
| Call | 84400 | 1500 | 1500 | 1223.3 | 84180 | 1251.7 | 85623 | +1086 | -28.4 | strong |
| Call | 84500 | 47520 | 47520 | 1308.5 | 84034 | 1182.5 | 85808 | +1271 | +125.9 | strong |
| Call | 84600 | 7180 | 7180 | 1376.5 | 84369 | 1116.5 | 85977 | +1439 | +260.0 | strong |
| Call | 84700 | 2200 | 2200 | 1133.5 | 84414 | 1071.0 | 85834 | +1296 | +62.5 | strong |
| Call | 84800 | 1720 | 1720 | 1143.7 | 84425 | 1035.0 | 85944 | +1406 | +108.7 | strong |
| Call | 84900 | 1760 | 1760 | 1076.6 | 84404 | 1031.8 | 85977 | +1439 | +44.8 | strong |
| Call | 85000 | 57820 | 57820 | 1040.3 | 84150 | 917.3 | 86040 | +1503 | +123.0 | strong |
| Call | 85100 | 1460 | 1460 | 1115.1 | 84516 | 880.0 | 86215 | +1678 | +235.1 | strong |
| Call | 85200 | 980 | 980 | 1009.5 | 84401 | 989.5 | 86210 | +1672 | +20.1 | strong |
| Call | 85300 | 820 | 820 | 895.3 | 83986 | 800.0 | 86195 | +1658 | +95.3 | strong |
| Call | 85400 | 1120 | 1120 | 864.1 | 84113 | 789.9 | 86264 | +1727 | +74.2 | strong |
| Call | 85500 | 8520 | 8520 | 820.8 | 84332 | 687.9 | 86321 | +1783 | +132.9 | strong |
| Call | 85600 | 1120 | 1120 | 678.0 | 84300 | 670.4 | 86278 | +1741 | +7.6 | strong |
| Call | 85700 | 820 | 820 | 701.9 | 83944 | 608.3 | 86402 | +1864 | +93.6 | strong |
| Call | 85800 | 1260 | 1260 | 589.0 | 83666 | 576.0 | 86389 | +1852 | +13.0 | strong |
| Put | 83300 | 920 | 920 | 659.4 | 84287 | 365.0 | 82641 | +1897 | +294.4 | strong |
| Put | 83400 | 1300 | 1300 | 819.1 | 83939 | 400.7 | 82581 | +1957 | +418.4 | strong |
| Put | 83500 | 20740 | 20629 | 873.1 | 84050 | 448.9 | 82627 | +1911 | +424.1 | strong |
| Put | 83600 | 1160 | 1160 | 908.0 | 83903 | 452.2 | 82692 | +1846 | +455.9 | strong |
| Put | 83700 | 940 | 940 | 1107.7 | 83711 | 640.1 | 82592 | +1945 | +467.6 | strong |
| Put | 83800 | 960 | 960 | 952.6 | 84051 | 655.0 | 82847 | +1690 | +297.6 | strong |
| Put | 83900 | 820 | 819 | 1032.9 | 83950 | 514.6 | 82867 | +1670 | +518.3 | strong |
| Put | 84000 | 53880 | 53880 | 1075.5 | 84069 | 598.5 | 82924 | +1613 | +477.1 | strong |
| Put | 84100 | 1500 | 1500 | 1035.7 | 84139 | 627.2 | 83064 | +1473 | +408.5 | strong |
| Put | 84200 | 1100 | 1100 | 982.1 | 84159 | 650.0 | 83218 | +1320 | +332.1 | strong |
| Put | 84300 | 1580 | 1580 | 1076.2 | 84174 | 705.0 | 83224 | +1314 | +371.1 | strong |
| Put | 84400 | 1280 | 1280 | 1085.9 | 84255 | 741.0 | 83314 | +1223 | +344.9 | strong |
| Put | 84500 | 47880 | 47880 | 1286.7 | 84100 | 786.8 | 83213 | +1324 | +499.9 | strong |
| Put | 84600 | 7020 | 7020 | 1142.8 | 84403 | 790.0 | 83457 | +1080 | +352.8 | strong |
| Put | 84700 | 920 | 920 | 1109.6 | 84448 | 837.2 | 83590 | +947 | +272.4 | strong |
| Put | 84800 | 1420 | 1420 | 1204.6 | 84395 | 882.4 | 83595 | +942 | +322.2 | strong |
| Put | 84900 | 980 | 980 | 1191.8 | 84410 | 913.3 | 83708 | +829 | +278.5 | strong |
| Put | 85000 | 39160 | 39160 | 1396.5 | 84328 | 1014.7 | 83603 | +934 | +381.8 | strong |
| Put | 85100 | 1420 | 1420 | 1364.2 | 84543 | 1000.8 | 83736 | +802 | +363.4 | strong |
| Put | 85200 | 1120 | 1120 | 1258.8 | 84731 | 1064.3 | 83941 | +596 | +194.5 | strong |
| Put | 85300 | 1520 | 1520 | 1665.3 | 84238 | 1076.7 | 83635 | +903 | +588.6 | strong |
| Put | 85400 | 660 | 660 | 1717.9 | 84123 | 1531.6 | 83682 | +855 | +186.3 | strong |
| Put | 85500 | 3760 | 3760 | 1474.1 | 84399 | 1284.6 | 84026 | +512 | +189.5 | strong |
| Put | 85600 | 940 | 940 | 1818.4 | 84342 | 1376.2 | 83782 | +756 | +442.2 | strong |
| Put | 85700 | 1000 | 1000 | 1834.9 | 84369 | 1617.2 | 83865 | +672 | +217.7 | strong |
| Put | 85800 | 880 | 880 | 1998.8 | 84322 | 2266.0 | 83801 | +736 | -267.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 27 | 86% | +0.23% | -0.34 to +0.52% |  | up |
| monthly | PCR flat · quiet OI · walls same · mid walls | 25 | 71% | +0.19% | -0.56 to +0.97% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 16 | 50% | -0.06% | -0.69 to +1.20% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 12 | 42% | -0.15% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| weekly | PCR down · call writing · walls same · near put wall | 7 | 71% | +0.07% | -0.56 to +0.56% | 0% of 2 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.11% | -0.40 to +0.65% | 33% of 3 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 6 | 50% | -0.16% | -0.63 to +0.24% | 100% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 6 | 100% | +0.38% | +0.02 to +0.63% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.16% | -0.33 to +0.80% | 0% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 5 | 100% | +0.51% | +0.04 to +1.05% | 33% of 3 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.62% | -0.15 to +1.20% | 0% of 1 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 1 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 5 | 20% | -0.30% | -0.53 to +0.06% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 5 | 60% | -0.03% | -0.29 to +0.25% | 33% of 3 | too few (5/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.44% | -0.10 to +1.01% | 0% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 3 | 100% | +0.30% | +0.07 to +0.54% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 100% | +0.41% | +0.05 to +1.00% | 0% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 3 | 67% | +0.10% | -0.69 to +0.67% | 0% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.07% | -0.12 to -0.03% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.29% | +0.05 to +0.59% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.06% | -0.12 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 2 | 50% | +0.01% | -0.02 to +0.04% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.30% | -0.03 to +0.62% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.31% | +0.31 to +0.31% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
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
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 182 | 59% | +0.05% | up |
| intraday | weekly | writers even · few weak writers | 137 | 65% | +0.16% | up |
| intraday | weekly | call writers stronger · few weak writers | 37 | 56% | -0.05% | no clear direction |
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
| day | monthly | writers even · few weak writers | 15 | 36% | -0.09% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 38% | -0.19% | too few (8/10) |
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
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 88 | 54% | -0.04% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 86 | 64% | +0.14% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 68 | 80% | +0.32% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 66 | 52% | +0.00% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 24 | 65% | +0.09% | no clear direction |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.17% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.01% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 67% | -0.39% | too few (3/10) |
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
