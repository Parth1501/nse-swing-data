# Sensex option chain pattern log
Updated 2026-12-30 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 391 snapshots over 29 trading days
- 774 patterns logged; 199 different patterns so far

## Latest read (2026-12-30 15:46:00)

Sensex trend: weekly **bullish**, 125-min **down**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-31 (weekly) | 1.0 | 81546 | 0.623 | 82000 | 81000 | 83000 | ±0.63% (81037-82056) | 14.1 |
| 2027-01-28 (monthly) | 29.0 | 81546 | 1.008 | 82500 | 80000 | 82500 | ±3.0% (79103-83990) | 12.78 |

- **Weekly, last 30 min**: `PCR up · unwinding · walls same · near put wall`. Seen 5 times before; Sensex was up after it 60% of the time, average +0.08%. Too few outcomes (5/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 65 times before; Sensex was up after it 52% of the time, average +0.08%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 45 times before; Sensex was up after it 61% of the time, average +0.11%. No direction and the walls have not held reliably: no structure.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.66%. Too few outcomes (2/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 1 times before; Sensex was up after it 100% of the time, average +0.41%. Too few outcomes (1/20) to trade on.
- **Monthly, last 30 min**: `PCR up · call writing · walls down · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.05%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 84 times before; Sensex was up after it 67% of the time, average +0.15%. History points to a bull call debit spread, ATM to about the call wall 82500.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 46 times before; Sensex was up after it 65% of the time, average +0.14%. History points to a bull call debit spread, ATM to about the call wall 82500.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 6 times before; Sensex was up after it 80% of the time, average +0.22%. Too few outcomes (5/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 3 times before; Sensex was up after it 50% of the time, average -0.19%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2026-12-31

Strongest call writers at 83000, strongest put writers at 81000; weakest call writers at 80600, weakest put writers at 81500. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 80400 | 4760 | 4760 | 1474.1 | 81804 | 1327.5 | 81874 | +328 | +146.7 | medium |
| Call | 80500 | 9420 | 9420 | 1294.2 | 81734 | 1211.0 | 81794 | +248 | +83.1 | medium |
| Call | 80600 | 4780 | 4780 | 1124.9 | 81674 | 1115.4 | 81725 | +178 | +9.5 | weak |
| Call | 80700 | 5240 | 5240 | 1104.6 | 81748 | 1011.5 | 81805 | +258 | +93.0 | medium |
| Call | 80800 | 7460 | 7460 | 1002.4 | 81737 | 921.5 | 81802 | +256 | +80.9 | medium |
| Call | 80900 | 8340 | 8340 | 907.8 | 81736 | 830.1 | 81808 | +261 | +77.7 | medium |
| Call | 81000 | 113360 | 113360 | 901.8 | 81807 | 741.5 | 81902 | +355 | +160.3 | medium |
| Call | 81100 | 16580 | 16580 | 741.3 | 81735 | 656.7 | 81841 | +295 | +84.6 | medium |
| Call | 81200 | 34320 | 34320 | 708.7 | 81778 | 577.4 | 81909 | +362 | +131.3 | medium |
| Call | 81300 | 53280 | 53280 | 505.9 | 81662 | 496.6 | 81806 | +259 | +9.3 | medium |
| Call | 81400 | 79140 | 79140 | 465.1 | 81694 | 424.0 | 81865 | +319 | +41.1 | medium |
| Call | 81500 | 371620 | 371598 | 414.3 | 81711 | 357.6 | 81914 | +368 | +56.8 | strong |
| Call | 81600 | 418700 | 418700 | 320.2 | 81667 | 299.8 | 81920 | +374 | +20.4 | strong |
| Call | 81700 | 651480 | 651480 | 279.1 | 81680 | 245.8 | 81979 | +433 | +33.3 | strong |
| Call | 81800 | 749860 | 749860 | 266.0 | 81737 | 196.2 | 82066 | +520 | +69.8 | strong |
| Call | 81900 | 710040 | 710040 | 257.7 | 81811 | 156.9 | 82158 | +611 | +100.8 | strong |
| Call | 82000 | 2050160 | 2050157 | 248.8 | 81854 | 124.7 | 82249 | +702 | +124.2 | strong |
| Call | 82100 | 1140620 | 1140615 | 241.6 | 81935 | 100.6 | 82342 | +795 | +141.0 | strong |
| Call | 82200 | 1366620 | 1366619 | 275.3 | 82105 | 79.0 | 82475 | +929 | +196.3 | strong |
| Call | 82300 | 1370280 | 1370280 | 242.1 | 82144 | 63.1 | 82542 | +996 | +179.0 | strong |
| Call | 82400 | 1309840 | 1309840 | 212.1 | 82143 | 51.5 | 82612 | +1066 | +160.7 | strong |
| Call | 82500 | 2960220 | 2960219 | 196.1 | 82140 | 41.5 | 82696 | +1150 | +154.5 | strong |
| Call | 82600 | 1844020 | 1844020 | 198.2 | 82260 | 33.9 | 82798 | +1252 | +164.2 | strong |
| Call | 82700 | 1627640 | 1627632 | 229.0 | 82414 | 30.0 | 82929 | +1383 | +199.0 | strong |
| Put | 80400 | 438700 | 438700 | 13.3 | 82052 | 6.8 | 80387 | +1160 | +6.6 | strong |
| Put | 80500 | 1302620 | 1302620 | 14.5 | 82300 | 8.2 | 80486 | +1061 | +6.2 | strong |
| Put | 80600 | 660440 | 660440 | 19.1 | 82107 | 10.9 | 80581 | +966 | +8.2 | strong |
| Put | 80700 | 886860 | 886860 | 23.5 | 81940 | 13.4 | 80677 | +870 | +10.1 | strong |
| Put | 80800 | 1506660 | 1506660 | 22.5 | 82087 | 19.7 | 80777 | +769 | +2.8 | strong |
| Put | 80900 | 1000800 | 1000800 | 31.4 | 81972 | 27.3 | 80869 | +678 | +4.1 | strong |
| Put | 81000 | 2264600 | 2264599 | 39.0 | 82201 | 38.8 | 80961 | +585 | +0.2 | strong |
| Put | 81100 | 694120 | 694120 | 42.3 | 82171 | 52.5 | 81058 | +489 | -10.2 | strong |
| Put | 81200 | 874440 | 874440 | 53.0 | 82196 | 69.0 | 81147 | +399 | -16.0 | strong |
| Put | 81300 | 729740 | 729740 | 57.6 | 82311 | 90.0 | 81242 | +304 | -32.5 | medium |
| Put | 81400 | 924200 | 924200 | 74.4 | 82278 | 118.9 | 81326 | +221 | -44.5 | medium |
| Put | 81500 | 1291040 | 1291020 | 75.8 | 82413 | 152.3 | 81424 | +122 | -76.5 | weak |
| Put | 81600 | 694840 | 694840 | 124.0 | 82213 | 190.3 | 81476 | +70 | -66.4 | weak |
| Put | 81700 | 821100 | 821100 | 131.6 | 82293 | 237.8 | 81568 | -22 | -106.2 | weak |
| Put | 81800 | 589980 | 589980 | 142.9 | 82338 | 290.1 | 81657 | -111 | -147.2 | weak |
| Put | 81900 | 361820 | 361820 | 155.5 | 82373 | 352.6 | 81744 | -198 | -197.1 | weak |
| Put | 82000 | 552120 | 552117 | 111.5 | 82666 | 419.8 | 81888 | -342 | -308.3 | weak |
| Put | 82100 | 254760 | 254760 | 167.7 | 82485 | 495.1 | 81932 | -386 | -327.3 | weak |
| Put | 82200 | 296540 | 296540 | 143.8 | 82669 | 575.0 | 82056 | -510 | -431.2 | weak |
| Put | 82300 | 276360 | 276360 | 105.2 | 82820 | 659.1 | 82195 | -648 | -553.9 | weak |
| Put | 82400 | 226960 | 226960 | 115.3 | 82859 | 747.0 | 82285 | -738 | -631.6 | weak |
| Put | 82500 | 387640 | 387640 | 167.9 | 82819 | 824.0 | 82332 | -786 | -656.1 | weak |
| Put | 82600 | 292720 | 292720 | 154.5 | 82883 | 932.6 | 82445 | -899 | -778.1 | weak |
| Put | 82700 | 219100 | 219100 | 181.7 | 82884 | 1021.9 | 82518 | -972 | -840.2 | weak |

## Strong vs weak writers, monthly 2027-01-28

Strongest call writers at 82000, strongest put writers at 82000; weakest call writers at -, weakest put writers at 83000. Covers 82% of near-money call OI and 87% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81000 | 900 | 900 | 2009.4 | 81767 | 1890.3 | 83009 | +1463 | +119.1 | strong |
| Call | 81500 | 1150 | 1150 | 1820.8 | 81975 | 1594.8 | 83321 | +1774 | +226.0 | strong |
| Call | 81800 | 1100 | 1100 | 1693.8 | 82133 | 1402.0 | 83494 | +1947 | +291.8 | strong |
| Call | 81900 | 550 | 550 | 1373.8 | 81717 | 1373.8 | 83274 | +1727 | +0.0 | strong |
| Call | 82000 | 17275 | 17275 | 1596.7 | 82159 | 1308.2 | 83597 | +2050 | +288.5 | strong |
| Call | 82100 | 1175 | 1175 | 1310.9 | 81794 | 1267.8 | 83411 | +1864 | +43.2 | strong |
| Call | 82200 | 2200 | 2200 | 1410.9 | 82062 | 1178.9 | 83611 | +2064 | +232.0 | strong |
| Call | 82300 | 1775 | 1726 | 1212.8 | 81781 | 1126.0 | 83513 | +1966 | +86.8 | strong |
| Call | 82400 | 2000 | 1986 | 1193.7 | 81838 | 1060.5 | 83594 | +2047 | +133.2 | strong |
| Call | 82500 | 18525 | 16629 | 1169.0 | 81888 | 1061.6 | 83669 | +2123 | +107.4 | strong |
| Call | 82600 | 1375 | 1362 | 1222.4 | 82084 | 983.0 | 83822 | +2276 | +239.5 | strong |
| Call | 82700 | 1550 | 1272 | 1210.5 | 82149 | 962.0 | 83910 | +2364 | +248.5 | strong |
| Put | 80400 | 100 | 75 | 394.6 | 82400 | 546.6 | 80005 | +1541 | -152.0 | strong |
| Put | 80500 | 3600 | 3600 | 545.8 | 81653 | 542.2 | 79954 | +1592 | +3.6 | strong |
| Put | 80600 | 50 | 50 | 389.9 | 82501 | 327.1 | 80210 | +1336 | +62.8 | strong |
| Put | 80700 | 75 | 75 | 410.4 | 82405 | 310.0 | 80290 | +1257 | +100.5 | strong |
| Put | 80800 | 75 | 75 | 462.6 | 82193 | 560.2 | 80337 | +1209 | -97.7 | strong |
| Put | 80900 | 100 | 100 | 546.7 | 82159 | 337.4 | 80353 | +1193 | +209.2 | strong |
| Put | 81000 | 7425 | 4752 | 621.7 | 81922 | 666.5 | 80378 | +1168 | -44.8 | strong |
| Put | 81100 | 1625 | 1625 | 521.8 | 82256 | 650.5 | 80578 | +968 | -128.6 | strong |
| Put | 81200 | 1625 | 1625 | 577.5 | 82156 | 719.7 | 80622 | +924 | -142.2 | strong |
| Put | 81300 | 850 | 850 | 653.5 | 82040 | 786.4 | 80647 | +900 | -132.9 | strong |
| Put | 81400 | 275 | 275 | 526.6 | 82459 | 466.9 | 80873 | +673 | +59.7 | strong |
| Put | 81500 | 2000 | 2000 | 747.9 | 81955 | 849.1 | 80752 | +794 | -101.2 | strong |
| Put | 81600 | 1125 | 1125 | 767.6 | 81924 | 588.8 | 80832 | +714 | +178.9 | strong |
| Put | 81700 | 825 | 825 | 779.9 | 81958 | 903.9 | 80920 | +626 | -124.0 | strong |
| Put | 81800 | 1750 | 1750 | 795.7 | 82280 | 1014.4 | 81004 | +542 | -218.7 | strong |
| Put | 81900 | 2100 | 2100 | 795.5 | 82341 | 986.2 | 81105 | +442 | -190.8 | strong |
| Put | 82000 | 15900 | 15267 | 846.8 | 82199 | 1046.7 | 81153 | +393 | -199.9 | strong |
| Put | 82100 | 725 | 725 | 831.9 | 82395 | 1158.5 | 81268 | +278 | -326.6 | medium |
| Put | 82200 | 750 | 738 | 898.7 | 82338 | 1121.5 | 81301 | +245 | -222.7 | medium |
| Put | 82300 | 850 | 850 | 1030.5 | 82041 | 1169.2 | 81269 | +277 | -138.6 | medium |
| Put | 82400 | 1950 | 1672 | 1070.6 | 82107 | 725.0 | 81329 | +217 | +345.6 | medium |
| Put | 82500 | 10400 | 9134 | 1109.8 | 82019 | 1299.3 | 81390 | +156 | -189.5 | weak |
| Put | 82600 | 350 | 332 | 975.0 | 82199 | 1325.8 | 81625 | -79 | -350.9 | weak |
| Put | 82700 | 825 | 797 | 1125.4 | 82247 | 1390.0 | 81575 | -28 | -264.6 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 43 | 68% | +0.17% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 25 | 50% | +0.00% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 23 | 70% | -0.04% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 22 | 36% | -0.15% | -1.25 to +0.77% | 25% of 4 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 18 | 44% | -0.07% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · near call wall | 16 | 67% | -0.01% | -0.32 to +0.24% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 15 | 0% | -0.16% | -0.22 to -0.10% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put writing · walls same · mid walls | 15 | 53% | +0.06% | -0.64 to +0.97% | 60% of 5 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near call wall | 14 | 85% | +0.11% | -0.40 to +0.65% | 60% of 5 | up |
| weekly | PCR down · put and call writing · walls same · mid walls | 12 | 50% | -0.08% | -0.63 to +0.24% | 50% of 4 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 12 | 75% | +0.01% | -0.86 to +0.47% | 0% of 4 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · mid walls | 12 | 36% | -0.13% | -0.53 to +0.26% |  | no clear direction |
| weekly | PCR down · call writing · walls same · near put wall | 12 | 50% | -0.11% | -0.87 to +0.56% | 0% of 3 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 11 | 40% | -0.15% | -1.15 to +0.66% | 67% of 3 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 11 | 44% | +0.07% | -0.21 to +0.69% |  | too few (9/10) |
| weekly | PCR up · put writing · walls same · near call wall | 10 | 90% | +0.33% | -0.10 to +1.01% | 25% of 4 | up |
| weekly | PCR up · put and call writing · walls same · near put wall | 10 | 70% | +0.24% | -0.69 to +1.05% | 20% of 5 | no clear direction |
| weekly | PCR down · call writing · walls same · near call wall | 9 | 44% | -0.05% | -0.52 to +1.23% | 33% of 3 | too few (9/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 9 | 100% | +0.37% | +0.02 to +0.63% | 50% of 4 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 9 | 44% | -0.25% | -0.94 to +0.61% | 0% of 2 | too few (9/10) |
| weekly | PCR down · call writing · walls down · near call wall | 9 | 56% | +0.11% | -1.14 to +1.17% | 67% of 3 | too few (9/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 8 | 38% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (8/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 8 | 71% | -0.05% | -1.66 to +0.56% | 100% of 1 | too few (7/10) |
| monthly | PCR down · call writing · walls same · near put wall | 8 | 62% | -0.19% | -1.25 to +0.25% |  | too few (8/10) |
| monthly | PCR down · call writing · walls same · near call wall | 7 | 60% | +0.04% | -0.52 to +0.72% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put writing · walls up · near put wall | 7 | 57% | +0.13% | -0.33 to +0.80% | 0% of 4 | too few (7/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 7 | 43% | -0.04% | -0.29 to +0.25% | 25% of 4 | too few (7/10) |
| weekly | PCR up · put writing · walls up · mid walls | 7 | 43% | +0.04% | -0.80 to +1.05% | 100% of 3 | too few (7/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 7 | 57% | +0.12% | -0.12 to +0.54% |  | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 7 | 43% | +0.16% | -0.22 to +0.89% |  | too few (7/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 7 | 33% | -0.18% | -0.50 to +0.34% |  | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 7 | 25% | -0.04% | -0.11 to +0.06% | 67% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 7 | 86% | +0.51% | -0.15 to +1.20% | 33% of 3 | too few (7/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 6 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.27% | -0.28 to +1.00% | 0% of 3 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 75% | +0.09% | -0.25 to +0.32% | 50% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 5 | 60% | +0.16% | -0.31 to +1.08% | 33% of 3 | too few (5/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 5 | 33% | -0.19% | -0.69 to +0.13% |  | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 5 | 50% | -0.16% | -0.51 to +0.07% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 5 | 75% | +0.09% | -1.14 to +0.86% |  | too few (4/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 4 | 50% | -0.03% | -0.51 to +0.54% | 50% of 2 | too few (4/10) |
| monthly | PCR up · put writing · walls same · near call wall | 4 | 100% | +0.09% | +0.05 to +0.14% |  | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 4 | 25% | -0.03% | -0.21 to +0.26% |  | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR up · put writing · walls same · mid walls | 4 | 75% | +0.15% | -0.22 to +0.54% |  | too few (4/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 4 | 50% | -0.02% | -0.10 to +0.06% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 4 | 33% | -0.59% | -1.66 to +0.27% | 50% of 2 | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 3 | 0% | -0.08% | -0.15 to -0.01% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 3 | 33% | -0.47% | -1.42 to +0.17% |  | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| monthly | PCR down · call writing · walls down · near call wall | 3 | 33% | -0.13% | -0.26 to +0.08% |  | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 3 | 33% | +0.17% | -0.12 to +0.62% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 3 | 33% | -0.29% | -0.62 to +0.28% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls down · near call wall | 3 | 33% | -0.00% | -0.06 to +0.12% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 3 | 67% | +0.17% | -0.20 to +0.55% |  | too few (3/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 3 | 100% | +0.23% | +0.13 to +0.41% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 3 | 50% | -0.05% | -0.22 to +0.11% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 2 | 50% | -0.03% | -0.07 to +0.02% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 2 | 100% | +0.39% | +0.24 to +0.53% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 50% of 2 | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 2 | 50% | +0.04% | -0.14 to +0.21% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.15% | -0.11 to +0.42% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.80% | +0.51 to +1.09% | 0% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR up · call writing · walls down · mid walls | 2 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 2 | 100% | +0.44% | +0.21 to +0.67% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.57% | +0.54 to +0.61% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 0% | -0.49% | -0.87 to -0.10% |  | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 0% | -0.35% | -0.35 to -0.35% | 100% of 2 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR down · call writing · walls down · near put wall | 2 | 50% | -0.05% | -0.42 to +0.32% |  | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · near call wall | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls up · near put wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls down · mid walls | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · near put wall | 1 | 100% | +0.16% | +0.16 to +0.16% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 1 | 100% | +0.44% | +0.44 to +0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.11% | +0.11 to +0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.42% | -1.42 to -1.42% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.38% | +0.38 to +0.38% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 0% | -0.25% | -0.25 to -0.25% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 0% | -0.49% | -0.77 to -0.17% | 100% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 33% | -0.26% | -1.17 to +1.33% | 100% of 1 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 2 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 0% | -0.98% | -1.01 to -0.95% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 2 | 50% | +0.03% | -0.41 to +0.46% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.45% | -0.45 to -0.45% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.77% | -0.77 to -0.77% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 0% | -0.41% | -0.41 to -0.41% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 221 | 51% | -0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 188 | 61% | +0.10% | up |
| intraday | monthly | call writers stronger · weak puts | 85 | 67% | +0.15% | up |
| intraday | weekly | call writers stronger · weak puts | 66 | 52% | +0.08% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers | 57 | 49% | -0.08% | no clear direction |
| intraday | monthly | writers even · weak puts | 28 | 52% | +0.07% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 18 | 47% | -0.13% | no clear direction |
| intraday | weekly | writers even · weak calls | 16 | 53% | -0.27% | no clear direction |
| intraday | weekly | writers even · weak puts | 14 | 67% | -0.12% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers | 13 | 92% | +0.22% | up |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak on both sides | 7 | 0% | -0.16% | too few (6/10) |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 18 | 28% | -0.23% | no clear direction |
| day | weekly | writers even · few weak writers | 15 | 29% | -0.37% | no clear direction |
| day | monthly | call writers stronger · weak puts | 7 | 80% | +0.22% | too few (5/10) |
| day | weekly | call writers stronger · weak puts | 3 | 100% | +0.66% | too few (2/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 0% | -0.18% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | writers even · weak puts | 1 | 0% | -0.95% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides | 1 |  |  | too few (0/10) |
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
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 47 | 65% | +0.14% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 46 | 61% | +0.11% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.24% | up |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 23 | 90% | +0.18% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 16 | 29% | -0.18% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m down | 15 | 43% | -0.49% | no clear direction |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m down | 11 | 100% | +0.26% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 9 | 22% | -0.11% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 9 | 78% | +0.01% | too few (9/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 9 | 38% | -0.12% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 7 | 0% | -0.36% | too few (5/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 80% | +0.54% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m down | 6 | 67% | -0.28% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly bullish · 125m sideways | 5 | 75% | -0.11% | too few (4/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly bullish · 125m down | 5 | 0% | -0.11% | too few (4/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly bullish · 125m down | 4 | 75% | +0.04% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m sideways | 3 | 0% | -0.23% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 3 | 67% | +0.14% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 3 | 0% | -0.26% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 3 | 100% | +0.18% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.32% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.26% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m up | 1 | 0% | -0.21% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.51% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m down | 1 | 0% | -1.66% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly bullish · 125m down | 1 | 0% | -1.15% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 100% | +0.16% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 4 | 50% | -0.19% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.49% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m down | 3 | 33% | -0.38% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 2 | 0% | -0.43% | too few (2/10) |
| day | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 2 | 100% | +0.41% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 2 | 0% | -0.68% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m down | 1 | 0% | -0.77% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 0% | -0.95% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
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
