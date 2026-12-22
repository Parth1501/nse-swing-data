# Sensex option chain pattern log
Updated 2026-12-22 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 307 snapshots over 23 trading days
- 607 patterns logged; 182 different patterns so far

## Latest read (2026-12-22 15:46:00)

Sensex trend: weekly **bullish**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-24 (weekly) | 2.0 | 82832 | 0.947 | 82900 | 80000 | 85000 | ±0.84% (82132-83531) | 14.17 |
| 2026-12-31 (monthly) | 9.0 | 82832 | 0.927 | 83500 | 81500 | 84000 | ±1.54% (81556-84108) | 12.09 |

- **Weekly, last 30 min**: `PCR down · call writing · walls up · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.35%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 158 times before; Sensex was up after it 57% of the time, average +0.11%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 4 times before; Sensex was up after it 33% of the time, average -0.17%. Too few outcomes (3/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 11 times before; Sensex was up after it 30% of the time, average -0.33%. Too few outcomes (10/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.54%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls up · mid walls`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.06%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 55 times before; Sensex was up after it 82% of the time, average +0.21%. History points to a bull call debit spread, ATM to about the call wall 84000.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 22 times before; Sensex was up after it 90% of the time, average +0.17%. History points to a bull call debit spread, ATM to about the call wall 84000.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 4 times before; Sensex was up after it 75% of the time, average +0.23%. Too few outcomes (4/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 1 times before; Sensex was up after it 0% of the time, average -0.54%. Too few outcomes (1/20) to trade on.

## Strong vs weak writers, weekly 2026-12-24

Strongest call writers at 85000, strongest put writers at 81000; weakest call writers at 82500, weakest put writers at 83500. Covers 96% of near-money call OI and 93% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81600 | 4560 | 4560 | 905.8 | 82295 | 1341.0 | 82506 | -326 | -435.2 | weak |
| Call | 81700 | 10860 | 10860 | 913.1 | 82389 | 1235.8 | 82613 | -218 | -322.7 | weak |
| Call | 81800 | 10340 | 10340 | 771.8 | 82314 | 1158.0 | 82572 | -260 | -386.2 | weak |
| Call | 81900 | 11220 | 11220 | 674.3 | 82291 | 1058.5 | 82574 | -257 | -384.3 | weak |
| Call | 82000 | 57200 | 54538 | 649.1 | 82322 | 976.5 | 82649 | -182 | -327.4 | weak |
| Call | 82100 | 34620 | 34620 | 544.6 | 82284 | 888.5 | 82645 | -187 | -344.0 | weak |
| Call | 82200 | 67100 | 67042 | 473.5 | 82262 | 810.4 | 82673 | -158 | -336.9 | weak |
| Call | 82300 | 132860 | 132767 | 438.6 | 82287 | 731.8 | 82739 | -93 | -293.2 | weak |
| Call | 82400 | 187720 | 187586 | 419.6 | 82354 | 653.5 | 82820 | -12 | -233.9 | weak |
| Call | 82500 | 388360 | 387316 | 416.1 | 82424 | 581.8 | 82916 | +85 | -165.7 | weak |
| Call | 82600 | 171580 | 171253 | 416.8 | 82513 | 521.0 | 83017 | +185 | -104.2 | medium |
| Call | 82700 | 288840 | 288101 | 452.9 | 82679 | 457.0 | 83153 | +321 | -4.1 | medium |
| Call | 82800 | 561780 | 561154 | 429.8 | 82716 | 399.0 | 83230 | +398 | +30.8 | strong |
| Call | 82900 | 397780 | 396470 | 364.0 | 82656 | 347.9 | 83264 | +432 | +16.1 | strong |
| Call | 83000 | 996460 | 991046 | 372.2 | 82769 | 295.1 | 83372 | +541 | +77.1 | strong |
| Call | 83100 | 335340 | 334492 | 334.8 | 82776 | 254.4 | 83435 | +603 | +80.4 | strong |
| Call | 83200 | 588460 | 587151 | 391.4 | 82988 | 213.1 | 83591 | +760 | +178.3 | strong |
| Call | 83300 | 718560 | 716305 | 359.6 | 82989 | 177.1 | 83660 | +828 | +182.5 | strong |
| Call | 83400 | 592420 | 588475 | 349.8 | 83037 | 149.8 | 83750 | +918 | +199.9 | strong |
| Call | 83500 | 1346680 | 1247092 | 334.8 | 83087 | 123.9 | 83835 | +1003 | +210.9 | strong |
| Call | 83600 | 409820 | 399050 | 269.8 | 83004 | 103.7 | 83870 | +1038 | +166.1 | strong |
| Call | 83700 | 362680 | 349596 | 265.8 | 83036 | 84.8 | 83966 | +1134 | +181.0 | strong |
| Call | 83800 | 403260 | 390409 | 198.5 | 82909 | 69.2 | 83998 | +1167 | +129.2 | strong |
| Call | 83900 | 362380 | 353850 | 234.4 | 83131 | 55.7 | 84134 | +1303 | +178.8 | strong |
| Call | 84000 | 1338340 | 1243670 | 162.8 | 82986 | 46.8 | 84163 | +1331 | +116.1 | strong |
| Put | 81600 | 332500 | 321352 | 56.8 | 82935 | 31.9 | 81543 | +1288 | +24.8 | strong |
| Put | 81700 | 197760 | 190711 | 89.8 | 83018 | 39.8 | 81610 | +1221 | +50.0 | strong |
| Put | 81800 | 468040 | 463285 | 74.9 | 82930 | 48.0 | 81725 | +1106 | +26.9 | strong |
| Put | 81900 | 250640 | 245001 | 134.4 | 82756 | 60.5 | 81766 | +1066 | +73.9 | strong |
| Put | 82000 | 1006200 | 863651 | 153.8 | 82752 | 74.0 | 81846 | +985 | +79.8 | strong |
| Put | 82100 | 329440 | 320627 | 192.4 | 82704 | 88.1 | 81908 | +924 | +104.3 | strong |
| Put | 82200 | 423000 | 417011 | 228.7 | 82674 | 108.2 | 81971 | +860 | +120.4 | strong |
| Put | 82300 | 402680 | 394896 | 259.4 | 82619 | 129.4 | 82041 | +791 | +130.0 | strong |
| Put | 82400 | 477240 | 466728 | 257.4 | 82673 | 153.5 | 82143 | +689 | +103.9 | strong |
| Put | 82500 | 915040 | 883051 | 217.2 | 82811 | 183.0 | 82283 | +549 | +34.2 | strong |
| Put | 82600 | 310640 | 306894 | 287.5 | 82741 | 219.0 | 82312 | +519 | +68.5 | strong |
| Put | 82700 | 354880 | 352162 | 287.2 | 82805 | 255.2 | 82413 | +419 | +31.9 | strong |
| Put | 82800 | 542680 | 536971 | 320.4 | 82821 | 300.5 | 82480 | +352 | +19.9 | medium |
| Put | 82900 | 292540 | 289611 | 369.9 | 82882 | 347.6 | 82530 | +301 | +22.3 | medium |
| Put | 83000 | 447280 | 414190 | 364.6 | 83150 | 395.2 | 82635 | +196 | -30.6 | medium |
| Put | 83100 | 162200 | 152635 | 424.6 | 83079 | 450.4 | 82675 | +156 | -25.8 | weak |
| Put | 83200 | 204780 | 194447 | 423.9 | 83348 | 514.5 | 82776 | +55 | -90.5 | weak |
| Put | 83300 | 136920 | 131655 | 499.7 | 83311 | 573.0 | 82800 | +31 | -73.3 | weak |
| Put | 83400 | 229040 | 211498 | 528.2 | 83404 | 640.9 | 82872 | -40 | -112.6 | weak |
| Put | 83500 | 511940 | 444177 | 723.1 | 82980 | 721.8 | 82777 | +55 | +1.4 | weak |
| Put | 83600 | 59760 | 51790 | 542.9 | 83541 | 796.7 | 83057 | -226 | -253.8 | weak |
| Put | 83700 | 39200 | 35700 | 525.9 | 83714 | 875.4 | 83174 | -343 | -349.4 | weak |
| Put | 83800 | 54820 | 50784 | 546.3 | 83741 | 970.0 | 83254 | -422 | -423.7 | weak |
| Put | 83900 | 36180 | 34657 | 580.0 | 83787 | 1052.0 | 83320 | -488 | -472.0 | weak |
| Put | 84000 | 153400 | 122958 | 951.1 | 83166 | 1132.2 | 83049 | -217 | -181.1 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 81500; weakest call writers at 81900, weakest put writers at 84000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81700 | 40 | 40 | 1260.0 | 82391 | 1479.7 | 82960 | +128 | -219.7 | weak |
| Call | 81800 | 340 | 340 | 1142.2 | 82301 | 1250.5 | 82942 | +111 | -108.3 | weak |
| Call | 81900 | 640 | 640 | 1102.7 | 82316 | 1355.5 | 83003 | +171 | -252.8 | weak |
| Call | 82000 | 12780 | 12690 | 1319.9 | 82666 | 1320.0 | 83320 | +488 | -0.1 | strong |
| Call | 82100 | 620 | 514 | 1051.3 | 82464 | 1265.0 | 83151 | +320 | -213.7 | medium |
| Call | 82200 | 2000 | 1971 | 926.7 | 82300 | 1161.8 | 83127 | +295 | -235.0 | medium |
| Call | 82300 | 2180 | 2180 | 831.9 | 82276 | 1087.2 | 83132 | +300 | -255.2 | medium |
| Call | 82400 | 3340 | 3340 | 829.1 | 82385 | 1016.4 | 83229 | +398 | -187.2 | strong |
| Call | 82500 | 22320 | 22310 | 838.3 | 82480 | 960.8 | 83338 | +507 | -122.4 | strong |
| Call | 82600 | 4600 | 4600 | 788.8 | 82518 | 886.2 | 83389 | +557 | -97.4 | strong |
| Call | 82700 | 7680 | 7620 | 753.9 | 82571 | 833.0 | 83454 | +622 | -79.1 | strong |
| Call | 82800 | 28180 | 28138 | 860.0 | 82797 | 775.0 | 83660 | +828 | +85.0 | strong |
| Call | 82900 | 8880 | 8872 | 758.1 | 82763 | 717.0 | 83658 | +827 | +41.1 | strong |
| Call | 83000 | 82980 | 82968 | 780.0 | 82869 | 662.7 | 83780 | +948 | +117.3 | strong |
| Call | 83100 | 12080 | 12077 | 696.3 | 82849 | 607.4 | 83796 | +965 | +88.9 | strong |
| Call | 83200 | 7580 | 7572 | 784.6 | 83082 | 556.5 | 83985 | +1153 | +228.1 | strong |
| Call | 83300 | 12440 | 12440 | 705.5 | 83020 | 518.4 | 84005 | +1174 | +187.1 | strong |
| Call | 83400 | 19400 | 19399 | 647.7 | 82980 | 470.3 | 84048 | +1216 | +177.4 | strong |
| Call | 83500 | 86600 | 86584 | 740.6 | 83136 | 426.4 | 84241 | +1409 | +314.2 | strong |
| Call | 83600 | 10080 | 10080 | 630.7 | 83054 | 393.1 | 84231 | +1399 | +237.6 | strong |
| Call | 83700 | 8940 | 8940 | 725.8 | 83287 | 352.3 | 84426 | +1594 | +373.5 | strong |
| Call | 83800 | 12380 | 12380 | 596.7 | 83166 | 318.7 | 84397 | +1565 | +278.0 | strong |
| Call | 83900 | 6720 | 6718 | 679.1 | 83286 | 291.6 | 84579 | +1748 | +387.5 | strong |
| Call | 84000 | 150640 | 150640 | 723.5 | 83261 | 259.6 | 84724 | +1892 | +463.9 | strong |
| Put | 81600 | 6120 | 6120 | 197.6 | 82821 | 162.8 | 81402 | +1429 | +34.8 | strong |
| Put | 81700 | 4020 | 4020 | 216.1 | 83070 | 180.9 | 81484 | +1348 | +35.1 | strong |
| Put | 81800 | 4860 | 4860 | 253.3 | 83070 | 199.2 | 81547 | +1285 | +54.1 | strong |
| Put | 81900 | 4040 | 4040 | 259.9 | 82976 | 220.4 | 81640 | +1191 | +39.5 | strong |
| Put | 82000 | 67920 | 67829 | 276.4 | 83209 | 243.0 | 81724 | +1108 | +33.4 | strong |
| Put | 82100 | 5780 | 5780 | 331.0 | 82810 | 268.2 | 81769 | +1063 | +62.8 | strong |
| Put | 82200 | 5400 | 5400 | 397.0 | 82901 | 292.2 | 81803 | +1029 | +104.8 | strong |
| Put | 82300 | 14260 | 14260 | 393.8 | 82721 | 324.9 | 81906 | +925 | +69.0 | strong |
| Put | 82400 | 4520 | 4520 | 452.3 | 82913 | 349.9 | 81948 | +884 | +102.3 | strong |
| Put | 82500 | 48500 | 48493 | 399.6 | 83179 | 382.0 | 82100 | +731 | +17.6 | strong |
| Put | 82600 | 5760 | 5760 | 466.3 | 83006 | 418.9 | 82134 | +698 | +47.3 | strong |
| Put | 82700 | 8460 | 8460 | 463.8 | 82947 | 461.3 | 82236 | +595 | +2.5 | strong |
| Put | 82800 | 8780 | 8780 | 556.1 | 82885 | 501.0 | 82244 | +588 | +55.1 | strong |
| Put | 82900 | 4480 | 4480 | 568.0 | 83050 | 538.2 | 82332 | +500 | +29.8 | strong |
| Put | 83000 | 72220 | 72158 | 598.4 | 83138 | 587.1 | 82402 | +430 | +11.3 | strong |
| Put | 83100 | 8080 | 8080 | 646.6 | 82977 | 639.3 | 82453 | +378 | +7.3 | strong |
| Put | 83200 | 4700 | 4700 | 640.0 | 83186 | 684.2 | 82560 | +272 | -44.3 | medium |
| Put | 83300 | 4160 | 4160 | 665.1 | 83232 | 739.4 | 82635 | +197 | -74.3 | medium |
| Put | 83400 | 4520 | 4520 | 720.6 | 83252 | 796.8 | 82679 | +152 | -76.1 | weak |
| Put | 83500 | 50540 | 50503 | 786.0 | 83371 | 852.6 | 82714 | +118 | -66.6 | weak |
| Put | 83600 | 3140 | 3140 | 759.2 | 83517 | 904.6 | 82841 | -9 | -145.4 | weak |
| Put | 83700 | 2500 | 2500 | 815.2 | 83425 | 947.5 | 82885 | -53 | -132.3 | weak |
| Put | 83800 | 2900 | 2900 | 924.1 | 83191 | 1004.5 | 82876 | -44 | -80.4 | weak |
| Put | 83900 | 2160 | 2160 | 873.3 | 83548 | 1123.0 | 83027 | -195 | -249.7 | weak |
| Put | 84000 | 76620 | 76620 | 985.8 | 83752 | 1192.8 | 83014 | -183 | -207.0 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 30 | 68% | +0.17% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 20 | 47% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 18 | 62% | -0.12% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 18 | 44% | -0.07% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 17 | 41% | -0.12% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 14 | 0% | -0.10% | -0.10 to -0.10% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · mid walls | 13 | 54% | +0.06% | -0.64 to +0.97% | 75% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.03% | -0.86 to +0.47% | 0% of 4 | up |
| weekly | PCR down · put and call writing · walls same · mid walls | 10 | 50% | -0.09% | -0.63 to +0.24% | 67% of 3 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near call wall | 10 | 80% | +0.07% | -0.40 to +0.65% | 50% of 4 | no clear direction |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 38% | -0.35% | -0.94 to +0.61% | 0% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls same · near put wall | 8 | 62% | +0.06% | -0.56 to +0.56% | 0% of 3 | too few (8/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 8 | 43% | -0.16% | -0.53 to +0.26% |  | too few (7/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 8 | 100% | +0.37% | +0.02 to +0.63% | 33% of 3 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 8 | 50% | -0.03% | -0.52 to +1.23% | 0% of 2 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 7 | 86% | +0.48% | -0.05 to +1.05% | 25% of 4 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls same · near call wall | 7 | 86% | +0.37% | -0.10 to +1.01% | 0% of 3 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 7 | 86% | +0.51% | -0.15 to +1.20% | 0% of 2 | too few (7/10) |
| monthly | PCR down · call writing · walls same · near call wall | 6 | 50% | -0.02% | -0.52 to +0.72% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR up · put writing · walls up · near put wall | 6 | 50% | +0.14% | -0.33 to +0.80% | 0% of 3 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.27% | -0.28 to +1.00% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 6 | 50% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · near call wall | 6 | 50% | +0.06% | -1.14 to +1.17% | 100% of 2 | too few (6/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 5 | 20% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (5/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 5 | 60% | +0.13% | -0.12 to +0.54% |  | too few (5/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 4 | 67% | -0.13% | -0.51 to +0.07% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 4 | 100% | +0.39% | +0.05 to +0.69% |  | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 4 | 67% | +0.08% | -0.25 to +0.32% | 100% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 3 | 100% | +0.59% | +0.10 to +0.89% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 3 | 67% | -0.01% | -0.32 to +0.24% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 3 | 50% | -0.05% | -0.37 to +0.27% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 3 | 33% | -0.03% | -0.21 to +0.26% |  | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR up · put writing · walls same · near call wall | 3 | 100% | +0.09% | +0.05 to +0.14% |  | too few (3/10) |
| monthly | PCR up · put writing · walls same · mid walls | 3 | 67% | +0.02% | -0.22 to +0.15% |  | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 3 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 3 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.25% | -0.12 to +0.62% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 2 | 100% | +0.56% | +0.56 to +0.56% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 2 | 50% | -0.06% | -0.21 to +0.08% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 2 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 2 | 50% | +0.00% | -0.17 to +0.17% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 2 | 50% | -0.02% | -0.20 to +0.15% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.08% | -0.21 to +0.06% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 2 | 50% | -0.17% | -0.62 to +0.28% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls up · near put wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 1 | 100% | +0.44% | +0.44 to +0.44% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.07% | -0.07 to -0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put writing · walls down · near call wall | 1 | 0% | -0.06% | -0.06 to -0.06% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 2 | 0% | -0.35% | -0.54 to -0.17% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.45% | -0.45 to -0.45% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 200 | 53% | +0.02% | no clear direction |
| intraday | weekly | writers even · few weak writers | 159 | 57% | +0.11% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 56 | 82% | +0.21% | up |
| intraday | weekly | call writers stronger · few weak writers | 53 | 51% | -0.06% | no clear direction |
| intraday | weekly | call writers stronger · weak puts | 26 | 64% | +0.18% | no clear direction |
| intraday | monthly | writers even · weak puts | 19 | 42% | +0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 17 | 50% | -0.02% | no clear direction |
| intraday | weekly | writers even · weak calls | 15 | 57% | -0.20% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak puts | 10 | 75% | +0.08% | too few (8/10) |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | monthly | call writers stronger · few weak writers | 2 | 50% | -0.03% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 16 | 31% | -0.18% | no clear direction |
| day | weekly | writers even · few weak writers | 12 | 30% | -0.33% | no clear direction |
| day | monthly | call writers stronger · weak puts | 5 | 75% | +0.23% | too few (4/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.18% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak calls | 1 | 100% | +0.08% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 95 | 56% | +0.09% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 94 | 50% | -0.08% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 72 | 72% | +0.27% | up |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 71 | 48% | -0.04% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 23 | 90% | +0.17% | up |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.24% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 9 | 100% | +0.34% | too few (9/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 9 | 38% | -0.12% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 6 | 100% | +0.10% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 80% | +0.54% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 5 | 33% | -0.17% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 5 | 20% | -0.07% | too few (5/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 4 | 25% | -0.01% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 3 | 67% | +0.14% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m down | 3 | 100% | +0.18% | too few (3/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.18% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.32% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.26% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.49% | too few (3/10) |
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 2 | 0% | -0.54% | too few (1/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m down | 2 | 0% | -0.54% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.00% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -0.08% | too few (1/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 100% | +0.08% | too few (1/10) |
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
