# Sensex option chain pattern log
Updated 2026-12-18 10:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 269 snapshots over 21 trading days
- 531 patterns logged; 165 different patterns so far

## Latest read (2026-12-18 10:46:00)

Sensex trend: weekly **sideways**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 (weekly) | 6.2 | 83660 | 0.996 | 83500 | 83300 | 84000 | ±1.41% (82478-84842) | 13.57 |
| 2026-12-31 (monthly) | 13.2 | 83660 | 0.881 | 84000 | 83500 | 85000 | ±1.96% (82017-85304) | 12.88 |

- **Weekly, last 30 min**: `PCR down · put and call writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 145 times before; Sensex was up after it 61% of the time, average +0.13%. History points to a bull call debit spread, ATM to about the call wall 84000.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 5 times before; Sensex was up after it 100% of the time, average +0.68%. Too few outcomes (4/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 10 times before; Sensex was up after it 33% of the time, average -0.30%. Too few outcomes (9/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.31%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR down · put writing · walls up · near put wall`. Seen 1 times before; Sensex was up after it 100% of the time, average +0.49%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 189 times before; Sensex was up after it 56% of the time, average +0.03%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 8 times before; Sensex was up after it 57% of the time, average +0.18%. Too few outcomes (7/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 15 times before; Sensex was up after it 33% of the time, average -0.16%. Too few outcomes (15/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.31%. Too few outcomes (1/20) to trade on.

## Strong vs weak writers, weekly 2026-12-24

Strongest call writers at 84000, strongest put writers at 83300; weakest call writers at 83000, weakest put writers at 85000. Covers 64% of near-money call OI and 65% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82500 | 10620 | 4529 | 1173.1 | 83316 | 1394.6 | 83673 | +13 | -221.5 | weak |
| Call | 82600 | 2620 | 941 | 1101.5 | 83316 | 1331.9 | 83702 | +41 | -230.4 | weak |
| Call | 82700 | 5600 | 3353 | 1001.0 | 83283 | 1238.7 | 83701 | +41 | -237.7 | weak |
| Call | 82800 | 8480 | 5687 | 928.7 | 83266 | 1165.1 | 83729 | +68 | -236.4 | weak |
| Call | 82900 | 12080 | 7019 | 870.1 | 83266 | 1093.3 | 83770 | +110 | -223.2 | weak |
| Call | 83000 | 85220 | 57012 | 815.0 | 83266 | 1014.9 | 83815 | +155 | -199.9 | weak |
| Call | 83100 | 30980 | 23717 | 757.0 | 83266 | 954.6 | 83857 | +197 | -197.6 | medium |
| Call | 83200 | 101820 | 90652 | 700.9 | 83266 | 889.6 | 83901 | +241 | -188.8 | medium |
| Call | 83300 | 259420 | 244413 | 648.0 | 83266 | 829.2 | 83948 | +288 | -181.2 | medium |
| Call | 83400 | 286040 | 263906 | 614.1 | 83308 | 767.5 | 84014 | +354 | -153.3 | medium |
| Call | 83500 | 578720 | 282137 | 554.8 | 83278 | 710.7 | 84055 | +394 | -155.9 | strong |
| Call | 83600 | 280360 | 217720 | 547.3 | 83373 | 656.8 | 84147 | +487 | -109.5 | strong |
| Call | 83700 | 219220 | 163328 | 489.2 | 83344 | 602.5 | 84189 | +529 | -113.3 | strong |
| Call | 83800 | 172900 | 116120 | 438.2 | 83319 | 554.0 | 84238 | +578 | -115.7 | strong |
| Call | 83900 | 114900 | 83920 | 400.1 | 83319 | 507.2 | 84300 | +640 | -107.1 | strong |
| Call | 84000 | 530520 | 313872 | 356.1 | 83290 | 462.1 | 84356 | +696 | -105.9 | strong |
| Call | 84100 | 135000 | 68600 | 352.7 | 83398 | 419.8 | 84453 | +792 | -67.1 | strong |
| Call | 84200 | 127300 | 72000 | 297.7 | 83310 | 382.0 | 84498 | +837 | -84.3 | strong |
| Call | 84300 | 97480 | 59763 | 265.6 | 83297 | 345.2 | 84566 | +905 | -79.6 | strong |
| Call | 84400 | 99340 | 65700 | 246.9 | 83343 | 310.6 | 84647 | +987 | -63.7 | strong |
| Call | 84500 | 348300 | 179040 | 218.1 | 83309 | 280.2 | 84718 | +1058 | -62.1 | strong |
| Call | 84600 | 105520 | 59709 | 191.0 | 83279 | 252.3 | 84791 | +1131 | -61.3 | strong |
| Call | 84700 | 101620 | 76881 | 179.4 | 83338 | 225.9 | 84879 | +1219 | -46.5 | strong |
| Call | 84800 | 103480 | 62540 | 158.7 | 83330 | 202.3 | 84959 | +1298 | -43.6 | strong |
| Call | 84900 | 81520 | 56640 | 144.6 | 83357 | 179.4 | 85045 | +1384 | -34.8 | strong |
| Put | 82500 | 326680 | 172160 | 256.1 | 83377 | 175.8 | 82244 | +1416 | +80.3 | strong |
| Put | 82600 | 105760 | 84140 | 279.3 | 83392 | 196.9 | 82321 | +1340 | +82.4 | strong |
| Put | 82700 | 118380 | 96790 | 343.9 | 83283 | 219.7 | 82356 | +1304 | +124.2 | strong |
| Put | 82800 | 111780 | 80120 | 359.8 | 83335 | 244.1 | 82440 | +1220 | +115.7 | strong |
| Put | 82900 | 95460 | 76589 | 405.4 | 83313 | 272.9 | 82495 | +1166 | +132.5 | strong |
| Put | 83000 | 446560 | 295840 | 415.9 | 83379 | 302.2 | 82584 | +1076 | +113.7 | strong |
| Put | 83100 | 156260 | 98920 | 476.7 | 83324 | 333.7 | 82623 | +1037 | +143.0 | strong |
| Put | 83200 | 499680 | 432620 | 484.4 | 83399 | 368.9 | 82716 | +945 | +115.5 | strong |
| Put | 83300 | 576960 | 536453 | 549.8 | 83355 | 405.4 | 82750 | +910 | +144.4 | strong |
| Put | 83400 | 503000 | 445160 | 566.7 | 83412 | 442.8 | 82833 | +827 | +124.0 | strong |
| Put | 83500 | 525040 | 197540 | 536.4 | 83562 | 484.9 | 82964 | +697 | +51.5 | strong |
| Put | 83600 | 175080 | 118660 | 577.6 | 83575 | 531.0 | 83022 | +638 | +46.6 | strong |
| Put | 83700 | 96760 | 61140 | 678.3 | 83489 | 579.3 | 83022 | +639 | +99.0 | strong |
| Put | 83800 | 63840 | 31600 | 696.8 | 83550 | 630.2 | 83103 | +557 | +66.6 | strong |
| Put | 83900 | 42500 | 27940 | 782.4 | 83508 | 686.0 | 83118 | +543 | +96.3 | strong |
| Put | 84000 | 192360 | 51080 | 768.2 | 83616 | 739.0 | 83232 | +429 | +29.2 | strong |
| Put | 84100 | 14260 | 6340 | 935.7 | 83468 | 800.0 | 83164 | +496 | +135.8 | strong |
| Put | 84200 | 10740 | 1280 | 861.2 | 83660 | 861.2 | 83339 | +322 | +0.0 | medium |
| Put | 84300 | 10720 | 1480 | 1165.5 | 83354 | 922.0 | 83135 | +526 | +243.5 | strong |
| Put | 84400 | 6280 | 360 | 988.4 | 83660 | 988.4 | 83412 | +249 | +0.0 | medium |
| Put | 84500 | 49540 | 18460 | 1221.7 | 83448 | 1060.5 | 83278 | +382 | +161.1 | strong |
| Put | 84600 | 8080 | 97 | 1261.5 | 83432 | 1128.8 | 83339 | +322 | +132.7 | medium |
| Put | 84700 | 5660 | 117 | 1356.0 | 83432 | 1202.2 | 83344 | +316 | +153.8 | medium |
| Put | 84900 | 3640 | 160 | 1458.0 | 83575 | 1356.9 | 83442 | +218 | +101.1 | medium |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 85000, strongest put writers at 84000; weakest call writers at -, weakest put writers at 85000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82500 | 1020 | 1004 | 2209.8 | 83596 | 1582.0 | 84710 | +1050 | +627.8 | strong |
| Call | 82600 | 140 | 140 | 1727.8 | 82536 | 1423.8 | 84328 | +668 | +304.0 | strong |
| Call | 82700 | 460 | 241 | 1741.7 | 83063 | 1370.5 | 84442 | +781 | +371.3 | strong |
| Call | 82800 | 1940 | 1884 | 2083.2 | 83590 | 1400.0 | 84883 | +1223 | +683.2 | strong |
| Call | 82900 | 900 | 885 | 1287.9 | 83173 | 1300.0 | 84188 | +528 | -12.1 | strong |
| Call | 83000 | 11900 | 11879 | 1567.9 | 83567 | 1328.8 | 84568 | +908 | +239.0 | strong |
| Call | 83100 | 1140 | 1121 | 1326.1 | 83152 | 1220.0 | 84426 | +766 | +106.1 | strong |
| Call | 83200 | 1840 | 1815 | 1118.9 | 83357 | 1190.5 | 84319 | +659 | -71.6 | strong |
| Call | 83300 | 2340 | 2340 | 1076.6 | 83299 | 1130.0 | 84377 | +716 | -53.5 | strong |
| Call | 83400 | 2300 | 2298 | 1132.1 | 83366 | 1070.1 | 84532 | +872 | +62.0 | strong |
| Call | 83500 | 42240 | 42209 | 1180.4 | 83476 | 1011.2 | 84680 | +1020 | +169.1 | strong |
| Call | 83600 | 3200 | 3200 | 1086.5 | 83483 | 960.0 | 84686 | +1026 | +126.5 | strong |
| Call | 83700 | 4980 | 4980 | 1029.3 | 83528 | 899.2 | 84729 | +1069 | +130.1 | strong |
| Call | 83800 | 3940 | 3940 | 978.7 | 83563 | 826.0 | 84779 | +1118 | +152.8 | strong |
| Call | 83900 | 2820 | 2817 | 1096.5 | 83708 | 795.0 | 84997 | +1336 | +301.5 | strong |
| Call | 84000 | 76540 | 76540 | 1132.6 | 83658 | 750.0 | 85133 | +1472 | +382.6 | strong |
| Call | 84100 | 3320 | 3320 | 1118.3 | 83912 | 700.0 | 85218 | +1558 | +418.3 | strong |
| Call | 84200 | 3700 | 3698 | 1209.4 | 83917 | 655.0 | 85409 | +1749 | +554.4 | strong |
| Call | 84300 | 2160 | 2160 | 944.4 | 83823 | 595.0 | 85244 | +1584 | +349.4 | strong |
| Call | 84400 | 2340 | 2340 | 1014.5 | 83966 | 570.0 | 85414 | +1754 | +444.5 | strong |
| Call | 84500 | 58640 | 58640 | 1143.6 | 83910 | 535.0 | 85644 | +1983 | +608.6 | strong |
| Call | 84600 | 7260 | 7260 | 1245.3 | 84233 | 495.1 | 85845 | +2185 | +750.2 | strong |
| Call | 84700 | 2940 | 2940 | 899.8 | 84079 | 465.0 | 85600 | +1940 | +434.8 | strong |
| Call | 84800 | 2920 | 2920 | 791.1 | 83915 | 429.1 | 85591 | +1931 | +362.0 | strong |
| Call | 84900 | 3260 | 3260 | 755.4 | 83984 | 388.9 | 85655 | +1995 | +366.5 | strong |
| Put | 82500 | 11160 | 11150 | 446.1 | 83704 | 331.0 | 82054 | +1606 | +115.1 | strong |
| Put | 82600 | 1080 | 1080 | 600.9 | 83886 | 397.7 | 81999 | +1661 | +203.2 | strong |
| Put | 82700 | 1440 | 1440 | 612.2 | 83702 | 384.3 | 82088 | +1573 | +227.9 | strong |
| Put | 82800 | 1300 | 1300 | 605.7 | 83865 | 442.1 | 82194 | +1466 | +163.6 | strong |
| Put | 82900 | 1680 | 1680 | 555.2 | 83675 | 446.9 | 82345 | +1316 | +108.4 | strong |
| Put | 83000 | 24180 | 24084 | 645.4 | 83841 | 471.0 | 82355 | +1306 | +174.4 | strong |
| Put | 83100 | 2080 | 2080 | 662.3 | 83668 | 518.0 | 82438 | +1223 | +144.4 | strong |
| Put | 83200 | 1620 | 1620 | 640.7 | 83778 | 545.5 | 82559 | +1101 | +95.2 | strong |
| Put | 83300 | 3140 | 3140 | 695.9 | 83607 | 581.0 | 82604 | +1056 | +114.9 | strong |
| Put | 83400 | 4320 | 4320 | 720.7 | 83615 | 616.7 | 82679 | +981 | +104.0 | strong |
| Put | 83500 | 49640 | 49543 | 848.9 | 83592 | 658.4 | 82651 | +1009 | +190.5 | strong |
| Put | 83600 | 2860 | 2860 | 777.1 | 83677 | 700.0 | 82823 | +837 | +77.1 | strong |
| Put | 83700 | 3020 | 3020 | 817.0 | 83593 | 744.5 | 82883 | +777 | +72.5 | strong |
| Put | 83800 | 940 | 940 | 957.2 | 83619 | 800.0 | 82843 | +818 | +157.2 | strong |
| Put | 83900 | 1360 | 1359 | 923.8 | 83671 | 850.0 | 82976 | +684 | +73.8 | strong |
| Put | 84000 | 62280 | 62280 | 1049.3 | 83905 | 885.0 | 82951 | +710 | +164.3 | strong |
| Put | 84100 | 1780 | 1780 | 1037.0 | 83812 | 953.5 | 83063 | +597 | +83.5 | strong |
| Put | 84200 | 1120 | 1120 | 1018.8 | 83798 | 995.1 | 83181 | +479 | +23.7 | strong |
| Put | 84300 | 920 | 920 | 1096.7 | 84059 | 1070.0 | 83203 | +457 | +26.7 | strong |
| Put | 84400 | 960 | 960 | 1107.3 | 84160 | 1120.0 | 83293 | +368 | -12.7 | medium |
| Put | 84500 | 56760 | 56760 | 1265.0 | 83934 | 1179.8 | 83235 | +425 | +85.1 | strong |
| Put | 84600 | 5520 | 5520 | 1145.1 | 84384 | 1240.0 | 83455 | +205 | -95.0 | medium |
| Put | 84700 | 760 | 760 | 1112.9 | 84427 | 1409.2 | 83587 | +73 | -296.4 | weak |
| Put | 84800 | 1920 | 1920 | 1087.0 | 84363 | 1367.2 | 83713 | -53 | -280.2 | weak |
| Put | 84900 | 860 | 860 | 1199.8 | 84393 | 1539.0 | 83700 | -40 | -339.1 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 29 | 70% | +0.18% | -0.56 to +0.97% |  | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 29 | 75% | +0.20% | -0.34 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 18 | 53% | +0.06% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 17 | 47% | -0.08% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 17 | 41% | -0.12% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 16 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR up · put writing · walls same · mid walls | 12 | 58% | +0.08% | -0.64 to +0.97% | 75% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.35% | -0.94 to +0.61% | 0% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 7 | 71% | +0.06% | -0.40 to +0.65% | 50% of 4 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 7 | 57% | -0.13% | -0.63 to +0.24% | 67% of 3 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 7 | 86% | +0.48% | -0.05 to +1.05% | 25% of 4 | too few (7/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 7 | 100% | +0.38% | +0.02 to +0.63% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 6 | 83% | +0.58% | -0.15 to +1.20% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 6 | 33% | -0.21% | -0.53 to +0.27% |  | too few (6/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 5 | 20% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.09% | -0.52 to +1.23% | 0% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 4 | 75% | +0.20% | -0.01 to +0.54% |  | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR down · call writing · walls same · near call wall | 4 | 0% | -0.44% | -0.52 to -0.37% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| weekly | PCR up · put writing · walls same · near call wall | 4 | 75% | +0.42% | -0.10 to +1.01% | 0% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR up · put writing · walls same · mid walls | 3 | 67% | +0.02% | -0.22 to +0.15% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 3 | 50% | -0.05% | -0.37 to +0.27% | 100% of 1 | too few (2/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 3 | 67% | +0.38% | -0.04 to +1.00% | 0% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.56% | +0.56 to +0.56% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 2 | 0% | -0.18% | -0.21 to -0.15% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.55% | +0.47 to +0.62% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.08% | -0.21 to +0.06% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 2 | 50% | -0.04% | -0.32 to +0.24% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.21% | -0.21 to -0.21% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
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
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.09% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.09% | +0.09 to +0.09% |  | too few (1/10) |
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
| intraday | monthly | writers even · few weak writers | 190 | 56% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 146 | 61% | +0.13% | up |
| intraday | weekly | call writers stronger · few weak writers | 47 | 44% | -0.08% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 29 | 85% | +0.27% | up |
| intraday | monthly | writers even · weak puts | 19 | 42% | +0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 17 | 44% | +0.09% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 10 | 88% | +0.15% | too few (8/10) |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | writers even · weak puts | 7 | 60% | +0.02% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | monthly | call writers stronger · few weak writers | 1 | 100% | +0.27% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 16 | 33% | -0.16% | no clear direction |
| day | weekly | writers even · few weak writers | 11 | 33% | -0.30% | too few (9/10) |
| day | monthly | call writers stronger · weak puts | 3 | 100% | +0.49% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 50% | -0.08% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 87 | 62% | +0.12% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 48% | -0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 69 | 76% | +0.30% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.24% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 9 | 57% | +0.18% | too few (7/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 100% | +0.68% | too few (4/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 4 | 100% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.18% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.33% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.27% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.49% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 2 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 2 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 100% | +0.09% | too few (1/10) |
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
