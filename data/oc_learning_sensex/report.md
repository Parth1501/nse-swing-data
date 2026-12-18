# Sensex option chain pattern log
Updated 2026-12-18 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 271 snapshots over 21 trading days
- 535 patterns logged; 166 different patterns so far

## Latest read (2026-12-18 11:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 (weekly) | 6.2 | 83890 | 1.183 | 83600 | 83500 | 84000 | ±1.37% (82738-85043) | 13.21 |
| 2026-12-31 (monthly) | 13.2 | 83890 | 0.915 | 84000 | 83500 | 85000 | ±1.92% (82279-85502) | 12.61 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls same · near call wall`. Seen 3 times before; Sensex was up after it 67% of the time, average +0.38%. Too few outcomes (3/20) to trade on.
  - Writers: `put writers stronger · few weak writers`. Seen 11 times before; Sensex was up after it 89% of the time, average +0.14%. Too few outcomes (9/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 4 times before; Sensex was up after it 100% of the time, average +0.09%. Too few outcomes (3/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `put writers stronger · few weak writers`. Seen 2 times before; Sensex was up after it 0% of the time, average -0.04%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.00%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls same · near put wall`. Seen 16 times before; Sensex was up after it 64% of the time, average -0.13%. Too few outcomes (14/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 191 times before; Sensex was up after it 56% of the time, average +0.03%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 87 times before; Sensex was up after it 62% of the time, average +0.12%. History points to a bull call debit spread, ATM to about the call wall 85000.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 15 times before; Sensex was up after it 33% of the time, average -0.16%. Too few outcomes (15/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 6 times before; Sensex was up after it 33% of the time, average +0.16%. Too few outcomes (6/20) to trade on.

## Strong vs weak writers, weekly 2026-12-24

Strongest call writers at 84000, strongest put writers at 83300; weakest call writers at 83500, weakest put writers at 85000. Covers 66% of near-money call OI and 72% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82700 | 5080 | 3042 | 1001.0 | 83283 | 1380.0 | 83701 | -189 | -379.0 | weak |
| Call | 82800 | 6640 | 4453 | 928.7 | 83266 | 1352.0 | 83729 | -162 | -423.4 | weak |
| Call | 82900 | 10040 | 5892 | 880.0 | 83281 | 1285.0 | 83780 | -110 | -405.0 | weak |
| Call | 83000 | 72780 | 51510 | 880.0 | 83369 | 1207.8 | 83880 | -10 | -327.8 | weak |
| Call | 83100 | 24520 | 18771 | 757.0 | 83266 | 1138.2 | 83857 | -33 | -381.1 | weak |
| Call | 83200 | 76320 | 67949 | 700.9 | 83266 | 1053.2 | 83901 | +10 | -352.3 | weak |
| Call | 83300 | 176140 | 165951 | 648.0 | 83266 | 989.9 | 83948 | +58 | -341.9 | weak |
| Call | 83400 | 221600 | 204452 | 614.1 | 83308 | 922.1 | 84014 | +124 | -308.0 | weak |
| Call | 83500 | 433540 | 211359 | 554.8 | 83278 | 853.6 | 84055 | +164 | -298.9 | weak |
| Call | 83600 | 191780 | 148931 | 547.3 | 83373 | 792.6 | 84147 | +257 | -245.3 | medium |
| Call | 83700 | 183080 | 136402 | 489.2 | 83344 | 734.1 | 84189 | +299 | -244.9 | medium |
| Call | 83800 | 250640 | 193860 | 529.6 | 83538 | 676.9 | 84330 | +439 | -147.3 | strong |
| Call | 83900 | 222660 | 191680 | 521.0 | 83631 | 621.6 | 84421 | +531 | -100.6 | strong |
| Call | 84000 | 531720 | 323640 | 370.8 | 83331 | 570.1 | 84371 | +480 | -199.3 | strong |
| Call | 84100 | 137660 | 75214 | 376.6 | 83468 | 520.1 | 84477 | +586 | -143.6 | strong |
| Call | 84200 | 120760 | 68301 | 297.7 | 83310 | 473.0 | 84498 | +607 | -175.3 | strong |
| Call | 84300 | 105220 | 67503 | 284.1 | 83362 | 430.9 | 84584 | +694 | -146.8 | strong |
| Call | 84400 | 79200 | 52841 | 250.7 | 83357 | 391.2 | 84651 | +760 | -140.6 | strong |
| Call | 84500 | 326520 | 167844 | 218.1 | 83309 | 352.4 | 84718 | +828 | -134.3 | strong |
| Call | 84600 | 115480 | 69669 | 208.9 | 83365 | 316.7 | 84809 | +919 | -107.8 | strong |
| Call | 84700 | 101340 | 79883 | 196.9 | 83429 | 285.1 | 84897 | +1006 | -88.2 | strong |
| Call | 84800 | 98120 | 61809 | 168.5 | 83388 | 253.9 | 84969 | +1078 | -85.4 | strong |
| Call | 84900 | 73860 | 51367 | 144.8 | 83359 | 226.8 | 85045 | +1154 | -82.0 | strong |
| Call | 85000 | 455800 | 233544 | 130.1 | 83356 | 201.0 | 85130 | +1240 | -70.9 | strong |
| Call | 85100 | 87080 | 62997 | 107.1 | 83289 | 178.0 | 85207 | +1317 | -70.9 | strong |
| Put | 82700 | 137760 | 116170 | 313.1 | 83382 | 154.5 | 82387 | +1503 | +158.6 | strong |
| Put | 82800 | 126180 | 94520 | 333.1 | 83417 | 173.2 | 82467 | +1423 | +159.8 | strong |
| Put | 82900 | 116540 | 97669 | 361.0 | 83436 | 194.3 | 82539 | +1351 | +166.6 | strong |
| Put | 83000 | 521540 | 370820 | 377.6 | 83479 | 217.2 | 82622 | +1268 | +160.5 | strong |
| Put | 83100 | 165100 | 107912 | 458.4 | 83371 | 242.7 | 82642 | +1249 | +215.7 | strong |
| Put | 83200 | 532760 | 471788 | 452.5 | 83476 | 270.1 | 82747 | +1143 | +182.4 | strong |
| Put | 83300 | 564740 | 525091 | 549.8 | 83355 | 298.9 | 82750 | +1140 | +250.9 | strong |
| Put | 83400 | 530060 | 472554 | 553.5 | 83440 | 330.9 | 82846 | +1044 | +222.7 | strong |
| Put | 83500 | 602980 | 275480 | 495.5 | 83648 | 366.4 | 83005 | +886 | +129.1 | strong |
| Put | 83600 | 259040 | 202620 | 515.9 | 83695 | 402.1 | 83084 | +806 | +113.8 | strong |
| Put | 83700 | 236660 | 201040 | 532.7 | 83752 | 443.8 | 83167 | +723 | +88.9 | strong |
| Put | 83800 | 243640 | 211400 | 535.5 | 83824 | 485.3 | 83264 | +626 | +50.2 | strong |
| Put | 83900 | 170780 | 156220 | 591.2 | 83809 | 530.9 | 83309 | +582 | +60.3 | strong |
| Put | 84000 | 297120 | 155840 | 659.0 | 83787 | 578.9 | 83341 | +549 | +80.1 | strong |
| Put | 84100 | 54060 | 46140 | 694.0 | 83817 | 632.6 | 83406 | +484 | +61.4 | strong |
| Put | 84200 | 47540 | 38080 | 707.1 | 83871 | 686.0 | 83493 | +397 | +21.1 | strong |
| Put | 84300 | 24560 | 15320 | 797.0 | 83827 | 741.0 | 83503 | +387 | +56.1 | strong |
| Put | 84400 | 13880 | 7960 | 834.3 | 83863 | 802.4 | 83566 | +325 | +32.0 | medium |
| Put | 84500 | 48420 | 20583 | 1159.8 | 83529 | 865.0 | 83340 | +550 | +294.8 | strong |
| Put | 84600 | 11700 | 3717 | 958.3 | 83862 | 918.0 | 83642 | +249 | +40.3 | medium |
| Put | 84700 | 8000 | 2457 | 1044.3 | 83847 | 989.4 | 83656 | +235 | +54.9 | medium |
| Put | 84800 | 13940 | 1140 | 1095.7 | 83872 | 1065.0 | 83704 | +186 | +30.7 | medium |
| Put | 84900 | 3520 | 155 | 1458.0 | 83575 | 1131.5 | 83442 | +448 | +326.4 | strong |
| Put | 85000 | 38880 | 4060 | 1265.0 | 83841 | 1200.0 | 83735 | +155 | +65.0 | weak |
| Put | 85100 | 2580 | 20 | 1277.7 | 83890 | 1277.7 | 83822 | +68 | +0.0 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85500. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82700 | 460 | 241 | 1741.7 | 83063 | 1582.2 | 84442 | +551 | +159.5 | strong |
| Call | 82800 | 1900 | 1845 | 2083.2 | 83590 | 1600.0 | 84883 | +993 | +483.2 | strong |
| Call | 82900 | 920 | 905 | 1292.4 | 83188 | 1495.2 | 84192 | +302 | -202.8 | medium |
| Call | 83000 | 10460 | 10442 | 1567.9 | 83567 | 1468.8 | 84568 | +678 | +99.1 | strong |
| Call | 83100 | 1260 | 1241 | 1330.9 | 83221 | 1375.8 | 84431 | +541 | -44.8 | strong |
| Call | 83200 | 1840 | 1815 | 1121.1 | 83363 | 1280.0 | 84321 | +431 | -158.9 | strong |
| Call | 83300 | 2060 | 2060 | 1076.6 | 83299 | 1260.2 | 84377 | +486 | -183.6 | strong |
| Call | 83400 | 2040 | 2038 | 1132.1 | 83366 | 1200.0 | 84532 | +642 | -67.9 | strong |
| Call | 83500 | 41840 | 41809 | 1180.2 | 83478 | 1136.4 | 84680 | +790 | +43.8 | strong |
| Call | 83600 | 2960 | 2960 | 1086.1 | 83497 | 1075.0 | 84686 | +796 | +11.1 | strong |
| Call | 83700 | 5000 | 5000 | 1029.0 | 83540 | 1018.2 | 84729 | +839 | +10.7 | strong |
| Call | 83800 | 5300 | 5300 | 970.0 | 83643 | 945.6 | 84770 | +880 | +24.3 | strong |
| Call | 83900 | 3600 | 3597 | 1052.5 | 83744 | 893.6 | 84953 | +1062 | +158.9 | strong |
| Call | 84000 | 69120 | 69120 | 1132.6 | 83658 | 850.0 | 85133 | +1242 | +282.6 | strong |
| Call | 84100 | 3500 | 3500 | 1101.7 | 83910 | 792.8 | 85202 | +1311 | +309.0 | strong |
| Call | 84200 | 4420 | 4418 | 1134.2 | 83908 | 735.8 | 85334 | +1444 | +398.4 | strong |
| Call | 84300 | 2320 | 2320 | 927.6 | 83826 | 700.0 | 85228 | +1337 | +227.6 | strong |
| Call | 84400 | 2460 | 2460 | 996.9 | 83961 | 650.6 | 85397 | +1507 | +346.3 | strong |
| Call | 84500 | 61760 | 61760 | 1116.6 | 83909 | 610.4 | 85617 | +1726 | +506.2 | strong |
| Call | 84600 | 9200 | 9200 | 1103.1 | 84155 | 573.4 | 85703 | +1813 | +529.7 | strong |
| Call | 84700 | 2600 | 2600 | 899.8 | 84079 | 530.0 | 85600 | +1709 | +369.8 | strong |
| Call | 84800 | 2640 | 2640 | 777.2 | 83914 | 485.1 | 85577 | +1687 | +292.1 | strong |
| Call | 84900 | 2880 | 2880 | 755.4 | 83984 | 449.9 | 85655 | +1765 | +305.5 | strong |
| Call | 85000 | 90560 | 90560 | 787.6 | 83903 | 419.9 | 85788 | +1897 | +367.7 | strong |
| Call | 85100 | 1940 | 1940 | 802.4 | 84116 | 384.4 | 85902 | +2012 | +417.9 | strong |
| Put | 82700 | 1640 | 1640 | 576.3 | 83724 | 311.8 | 82124 | +1767 | +264.6 | strong |
| Put | 82800 | 1500 | 1500 | 558.9 | 83869 | 335.7 | 82241 | +1649 | +223.2 | strong |
| Put | 82900 | 1460 | 1460 | 555.2 | 83675 | 362.6 | 82345 | +1546 | +192.6 | strong |
| Put | 83000 | 24040 | 23945 | 645.4 | 83841 | 384.0 | 82355 | +1536 | +261.4 | strong |
| Put | 83100 | 2240 | 2240 | 643.4 | 83685 | 418.1 | 82457 | +1434 | +225.3 | strong |
| Put | 83200 | 1720 | 1720 | 622.4 | 83789 | 443.6 | 82578 | +1313 | +178.8 | strong |
| Put | 83300 | 3840 | 3840 | 662.0 | 83653 | 483.7 | 82638 | +1252 | +178.3 | strong |
| Put | 83400 | 4480 | 4480 | 714.5 | 83624 | 517.2 | 82686 | +1205 | +197.2 | strong |
| Put | 83500 | 48700 | 48605 | 848.4 | 83592 | 545.1 | 82652 | +1239 | +303.3 | strong |
| Put | 83600 | 4720 | 4720 | 706.7 | 83758 | 588.0 | 82893 | +997 | +118.7 | strong |
| Put | 83700 | 5000 | 5000 | 750.8 | 83702 | 625.2 | 82949 | +941 | +125.6 | strong |
| Put | 83800 | 2900 | 2900 | 778.1 | 83786 | 665.7 | 83022 | +869 | +112.5 | strong |
| Put | 83900 | 2140 | 2139 | 855.9 | 83745 | 718.1 | 83044 | +846 | +137.8 | strong |
| Put | 84000 | 64880 | 64880 | 1035.6 | 83904 | 760.0 | 82964 | +926 | +275.6 | strong |
| Put | 84100 | 2260 | 2260 | 995.5 | 83825 | 810.0 | 83104 | +786 | +185.5 | strong |
| Put | 84200 | 1740 | 1740 | 960.5 | 83831 | 854.1 | 83239 | +651 | +106.5 | strong |
| Put | 84300 | 1200 | 1200 | 1063.0 | 84016 | 930.0 | 83237 | +653 | +133.0 | strong |
| Put | 84400 | 1260 | 1260 | 1077.8 | 84094 | 970.0 | 83322 | +568 | +107.8 | strong |
| Put | 84500 | 55960 | 55960 | 1265.0 | 83934 | 1016.6 | 83235 | +655 | +248.3 | strong |
| Put | 84600 | 5480 | 5480 | 1145.0 | 84381 | 1140.2 | 83455 | +435 | +4.9 | strong |
| Put | 84700 | 940 | 940 | 1128.3 | 84320 | 1170.0 | 83572 | +319 | -41.7 | medium |
| Put | 84800 | 2260 | 2260 | 1106.2 | 84291 | 1209.1 | 83694 | +197 | -103.0 | medium |
| Put | 84900 | 1060 | 1060 | 1220.8 | 84294 | 1270.0 | 83679 | +211 | -49.3 | medium |
| Put | 85000 | 49000 | 49000 | 1395.3 | 84194 | 1330.0 | 83605 | +286 | +65.3 | medium |
| Put | 85100 | 1380 | 1380 | 1374.0 | 84507 | 1464.5 | 83726 | +164 | -90.5 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 29 | 70% | +0.18% | -0.56 to +0.97% |  | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 29 | 75% | +0.20% | -0.34 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 19 | 56% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 17 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 17 | 47% | -0.08% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 17 | 41% | -0.12% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 12 | 58% | +0.08% | -0.64 to +0.97% | 75% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.35% | -0.94 to +0.61% | 0% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 7 | 57% | -0.13% | -0.63 to +0.24% | 67% of 3 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 7 | 86% | +0.48% | -0.05 to +1.05% | 25% of 4 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 50% of 4 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 7 | 100% | +0.38% | +0.02 to +0.63% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 6 | 83% | +0.63% | -0.15 to +1.20% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 6 | 33% | -0.16% | -0.53 to +0.55% |  | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR up · put writing · walls up · mid walls | 5 | 20% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 2 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.44% | -0.52 to -0.37% |  | too few (2/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 4 | 75% | +0.20% | -0.01 to +0.54% |  | too few (4/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.42% | -0.10 to +1.01% | 0% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 4 | 67% | +0.38% | -0.04 to +1.00% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 3 | 50% | +0.09% | -0.37 to +0.55% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put writing · walls same · mid walls | 3 | 67% | +0.02% | -0.22 to +0.15% |  | too few (3/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.56% | +0.56 to +0.56% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 0% | -0.18% | -0.21 to -0.15% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 100% | +0.38% | +0.28 to +0.49% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.68% | +0.62 to +0.75% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.08% | -0.21 to +0.06% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.21% | -0.21 to -0.21% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.27% | +0.27 to +0.27% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.03% | +0.03 to +0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 1 | 100% | +0.32% | +0.32 to +0.32% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.70% | -1.77 to +0.36% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.36% | +0.36 to +0.36% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.17% | -0.17 to -0.17% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 192 | 56% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 146 | 62% | +0.13% | up |
| intraday | weekly | call writers stronger · few weak writers | 47 | 44% | -0.08% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 29 | 85% | +0.29% | up |
| intraday | monthly | writers even · weak puts | 19 | 42% | +0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 17 | 44% | +0.09% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 12 | 89% | +0.14% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak puts | 7 | 60% | +0.02% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | monthly | call writers stronger · few weak writers | 1 | 100% | +0.55% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 16 | 33% | -0.16% | no clear direction |
| day | weekly | writers even · few weak writers | 10 | 33% | -0.30% | too few (9/10) |
| day | monthly | call writers stronger · weak puts | 3 | 100% | +0.58% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.04% | too few (2/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak calls | 1 | 100% | +0.36% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 50% | -0.08% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 88 | 62% | +0.12% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 48% | -0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 69 | 76% | +0.30% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.27% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 67% | +0.17% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 100% | +0.71% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 5 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 3 | 100% | +0.23% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.18% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.55% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 7 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.58% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 0% | -0.00% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 100% | +0.36% | too few (1/10) |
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
