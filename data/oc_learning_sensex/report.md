# Sensex option chain pattern log
Updated 2026-12-30 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 379 snapshots over 29 trading days
- 750 patterns logged; 195 different patterns so far

## Latest read (2026-12-30 09:46:00)

Sensex trend: weekly **bullish**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-31 (weekly) | 1.2 | 82920 | 1.35 | 82800 | 82000 | 83500 | ±0.67% (82366-83474) | 14.18 |
| 2027-01-28 (monthly) | 29.2 | 82921 | 0.8 | 82500 | 82000 | 84000 | ±2.78% (80612-85230) | 11.99 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls up · mid walls`. Seen 3 times before; Sensex was up after it 50% of the time, average -0.05%. Too few outcomes (2/20) to trade on.
  - Writers: `put writers stronger · few weak writers`. Seen 17 times before; Sensex was up after it 50% of the time, average -0.02%. Too few outcomes (14/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls up · mid walls`. Seen 1 times before; Sensex was up after it 0% of the time, average -1.09%. Too few outcomes (1/20) to trade on.
  - Writers: `put writers stronger · few weak writers`. Seen 3 times before; Sensex was up after it 0% of the time, average -0.18%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR down · put and call writing · walls same · mid walls`. Seen 7 times before; Sensex was up after it 83% of the time, average +0.22%. Too few outcomes (6/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 215 times before; Sensex was up after it 53% of the time, average +0.01%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 9 times before; Sensex was up after it 88% of the time, average +0.18%. Too few outcomes (8/20) to trade on.
- **Monthly, today vs previous day**: `PCR down · put and call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 18 times before; Sensex was up after it 33% of the time, average -0.13%. Too few outcomes (18/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 1 times before; Sensex was up after it 100% of the time, average +0.90%. Too few outcomes (1/20) to trade on.

## Strong vs weak writers, weekly 2026-12-31

Strongest call writers at 83500, strongest put writers at 82000; weakest call writers at 82500, weakest put writers at 83500. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 81700 | 27680 | 27680 | 605.6 | 81994 | 1309.1 | 82306 | -615 | -703.5 | weak |
| Call | 81800 | 57000 | 57000 | 534.8 | 81982 | 1220.0 | 82335 | -585 | -685.3 | weak |
| Call | 81900 | 59420 | 59420 | 460.7 | 81957 | 1125.7 | 82361 | -560 | -665.0 | weak |
| Call | 82000 | 362340 | 362334 | 454.6 | 82034 | 1025.5 | 82455 | -466 | -570.8 | weak |
| Call | 82100 | 172960 | 172951 | 423.8 | 82063 | 934.5 | 82524 | -396 | -510.7 | weak |
| Call | 82200 | 297840 | 297838 | 425.5 | 82156 | 849.9 | 82626 | -295 | -424.4 | weak |
| Call | 82300 | 194400 | 194400 | 395.9 | 82223 | 762.2 | 82696 | -224 | -366.3 | weak |
| Call | 82400 | 335280 | 335280 | 383.9 | 82294 | 681.5 | 82784 | -136 | -297.5 | weak |
| Call | 82500 | 948500 | 948498 | 359.9 | 82235 | 597.1 | 82860 | -60 | -237.2 | weak |
| Call | 82600 | 558740 | 558740 | 342.7 | 82384 | 516.2 | 82943 | +22 | -173.5 | weak |
| Call | 82700 | 803780 | 803767 | 342.0 | 82550 | 446.9 | 83042 | +122 | -104.9 | weak |
| Call | 82800 | 1425040 | 1425027 | 340.2 | 82733 | 380.6 | 83140 | +220 | -40.4 | medium |
| Call | 82900 | 1325860 | 1325858 | 291.0 | 82763 | 320.6 | 83191 | +271 | -29.7 | medium |
| Call | 83000 | 2258340 | 2258333 | 243.2 | 82587 | 267.1 | 83243 | +323 | -23.9 | medium |
| Call | 83100 | 1027740 | 1027738 | 197.0 | 82700 | 217.9 | 83297 | +377 | -21.0 | strong |
| Call | 83200 | 1029120 | 1029119 | 159.9 | 82727 | 175.5 | 83360 | +440 | -15.6 | strong |
| Call | 83300 | 1214920 | 1214920 | 129.9 | 82736 | 137.1 | 83430 | +510 | -7.1 | strong |
| Call | 83400 | 873840 | 873840 | 105.6 | 82715 | 108.1 | 83506 | +585 | -2.5 | strong |
| Call | 83500 | 2261620 | 2261611 | 96.7 | 82668 | 84.4 | 83597 | +676 | +12.2 | strong |
| Call | 83600 | 703240 | 703240 | 62.2 | 82504 | 64.9 | 83662 | +742 | -2.7 | strong |
| Call | 83700 | 663900 | 663900 | 47.4 | 82523 | 49.4 | 83747 | +827 | -2.0 | strong |
| Call | 83800 | 1114040 | 1114040 | 39.6 | 82631 | 36.9 | 83840 | +919 | +2.7 | strong |
| Call | 83900 | 624800 | 624800 | 25.6 | 82501 | 28.1 | 83926 | +1005 | -2.6 | strong |
| Call | 84000 | 2125900 | 2125900 | 63.3 | 82555 | 20.8 | 84063 | +1143 | +42.5 | strong |
| Call | 84100 | 416000 | 416000 | 22.7 | 82612 | 15.8 | 84123 | +1202 | +6.9 | strong |
| Put | 81700 | 962420 | 962420 | 99.1 | 82601 | 22.8 | 81601 | +1319 | +76.3 | strong |
| Put | 81800 | 1384520 | 1384520 | 82.7 | 82693 | 27.3 | 81717 | +1203 | +55.4 | strong |
| Put | 81900 | 1042060 | 1042060 | 148.8 | 82495 | 33.0 | 81751 | +1169 | +115.8 | strong |
| Put | 82000 | 3695460 | 3695433 | 94.0 | 82757 | 40.6 | 81906 | +1014 | +53.4 | strong |
| Put | 82100 | 829660 | 829660 | 162.6 | 82607 | 49.2 | 81937 | +983 | +113.4 | strong |
| Put | 82200 | 1487220 | 1487220 | 126.3 | 82755 | 60.0 | 82074 | +847 | +66.3 | strong |
| Put | 82300 | 1281280 | 1281280 | 97.0 | 82868 | 73.3 | 82203 | +717 | +23.7 | strong |
| Put | 82400 | 1980220 | 1980220 | 113.3 | 82873 | 89.2 | 82287 | +634 | +24.2 | strong |
| Put | 82500 | 3609140 | 3609138 | 168.8 | 82824 | 108.9 | 82331 | +589 | +59.9 | strong |
| Put | 82600 | 2282060 | 2282060 | 154.5 | 82883 | 131.7 | 82445 | +475 | +22.8 | strong |
| Put | 82700 | 2277480 | 2277480 | 179.3 | 82893 | 161.1 | 82521 | +400 | +18.2 | strong |
| Put | 82800 | 2015600 | 2015600 | 207.8 | 82903 | 194.8 | 82592 | +328 | +13.0 | medium |
| Put | 82900 | 1134800 | 1134800 | 251.7 | 82897 | 233.2 | 82648 | +272 | +18.5 | medium |
| Put | 83000 | 1228620 | 1228602 | 341.6 | 82861 | 280.1 | 82658 | +262 | +61.5 | medium |
| Put | 83100 | 188280 | 188280 | 401.9 | 82842 | 329.9 | 82698 | +222 | +72.0 | medium |
| Put | 83200 | 139620 | 139620 | 472.4 | 82830 | 390.9 | 82728 | +193 | +81.5 | medium |
| Put | 83300 | 135440 | 135440 | 489.2 | 82887 | 452.2 | 82811 | +109 | +36.9 | weak |
| Put | 83400 | 40560 | 40560 | 611.3 | 82839 | 525.5 | 82789 | +132 | +85.7 | weak |
| Put | 83500 | 385120 | 385101 | 655.1 | 82910 | 600.0 | 82845 | +75 | +55.1 | weak |
| Put | 83600 | 28060 | 28060 | 790.0 | 82828 | 678.6 | 82810 | +110 | +111.4 | weak |
| Put | 83700 | 9380 | 9380 | 928.2 | 82799 | 764.0 | 82772 | +148 | +164.2 | weak |
| Put | 83800 | 8400 | 8400 | 1008.2 | 82803 | 849.0 | 82792 | +128 | +159.2 | weak |
| Put | 83900 | 7760 | 7760 | 1040.8 | 82912 | 939.0 | 82859 | +61 | +101.8 | weak |
| Put | 84000 | 105940 | 105940 | 1125.2 | 83289 | 1028.8 | 82875 | +45 | +96.4 | weak |
| Put | 84100 | 3140 | 3140 | 1188.7 | 83088 | 1127.9 | 82911 | +9 | +60.8 | weak |

## Strong vs weak writers, monthly 2027-01-28

Strongest call writers at 84000, strongest put writers at 82000; weakest call writers at -, weakest put writers at 85000. Covers 71% of near-money call OI and 80% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 82000 | 14375 | 14375 | 1806.5 | 82496 | 2036.2 | 83807 | +886 | -229.7 | strong |
| Call | 82100 | 300 | 300 | 1534.0 | 82088 | 1534.0 | 83634 | +713 | +0.0 | strong |
| Call | 82200 | 950 | 950 | 1519.5 | 82170 | 1459.8 | 83720 | +799 | +59.7 | strong |
| Call | 82300 | 325 | 275 | 1416.2 | 82088 | 1416.2 | 83716 | +795 | +0.0 | strong |
| Call | 82400 | 650 | 634 | 1350.2 | 82062 | 1775.2 | 83750 | +829 | -425.1 | strong |
| Call | 82500 | 9925 | 7982 | 1256.8 | 82024 | 1624.2 | 83757 | +836 | -367.4 | strong |
| Call | 82600 | 875 | 861 | 1241.9 | 82075 | 1130.2 | 83842 | +921 | +111.7 | strong |
| Call | 82700 | 1150 | 866 | 1263.3 | 82213 | 1544.0 | 83963 | +1042 | -280.7 | strong |
| Call | 82800 | 1200 | 500 | 1157.1 | 82077 | 1430.2 | 83957 | +1036 | -273.1 | strong |
| Call | 82900 | 1275 | 463 | 1154.0 | 82233 | 1350.5 | 84054 | +1133 | -196.5 | strong |
| Call | 83000 | 13575 | 7054 | 1095.2 | 82192 | 1400.0 | 84095 | +1174 | -304.7 | strong |
| Call | 83100 | 1200 | 369 | 1053.8 | 82247 | 1127.7 | 84154 | +1233 | -73.8 | strong |
| Call | 83200 | 1450 | 740 | 974.4 | 82144 | 1109.5 | 84174 | +1253 | -135.1 | strong |
| Call | 83300 | 1475 | 450 | 942.6 | 82193 | 1132.0 | 84243 | +1322 | -189.3 | strong |
| Call | 83400 | 975 | 350 | 857.9 | 82093 | 1080.3 | 84258 | +1337 | -222.4 | strong |
| Call | 83500 | 3725 | 2106 | 864.3 | 82218 | 1043.7 | 84364 | +1443 | -179.4 | strong |
| Call | 83600 | 1025 | 669 | 789.9 | 82155 | 951.0 | 84390 | +1469 | -161.1 | strong |
| Call | 83700 | 225 | 87 | 853.4 | 82425 | 932.5 | 84553 | +1632 | -79.2 | strong |
| Call | 83800 | 750 | 585 | 738.2 | 82204 | 887.5 | 84538 | +1617 | -149.4 | strong |
| Call | 83900 | 450 | 225 | 753.0 | 82369 | 842.2 | 84653 | +1732 | -89.2 | strong |
| Call | 84000 | 24800 | 17707 | 665.4 | 82154 | 850.0 | 84665 | +1744 | -184.6 | strong |
| Call | 84100 | 1100 | 799 | 602.4 | 82146 | 690.8 | 84702 | +1781 | -88.4 | strong |
| Put | 81700 | 650 | 650 | 792.1 | 81957 | 807.3 | 80908 | +2013 | -15.2 | strong |
| Put | 81800 | 2275 | 2275 | 795.7 | 82280 | 521.1 | 81004 | +1917 | +274.6 | strong |
| Put | 81900 | 2425 | 2425 | 796.4 | 82342 | 563.0 | 81104 | +1817 | +233.4 | strong |
| Put | 82000 | 14275 | 13337 | 710.3 | 82542 | 555.1 | 81290 | +1631 | +155.2 | strong |
| Put | 82100 | 1400 | 1400 | 823.7 | 82415 | 954.5 | 81276 | +1645 | -130.9 | strong |
| Put | 82200 | 1100 | 1078 | 878.6 | 82442 | 684.4 | 81321 | +1600 | +194.3 | strong |
| Put | 82300 | 800 | 800 | 941.4 | 82302 | 659.8 | 81359 | +1562 | +281.6 | strong |
| Put | 82400 | 1950 | 1672 | 1070.6 | 82107 | 725.0 | 81329 | +1592 | +345.6 | strong |
| Put | 82500 | 11100 | 9686 | 1112.4 | 82018 | 727.2 | 81388 | +1533 | +385.1 | strong |
| Put | 82600 | 275 | 229 | 1009.5 | 82443 | 1182.2 | 81591 | +1330 | -172.8 | strong |
| Put | 82700 | 550 | 516 | 1107.6 | 82349 | 805.5 | 81592 | +1329 | +302.0 | strong |
| Put | 82800 | 525 | 486 | 1181.2 | 82273 | 1182.0 | 81619 | +1302 | -0.9 | strong |
| Put | 82900 | 875 | 849 | 1203.5 | 82301 | 958.4 | 81697 | +1224 | +245.1 | strong |
| Put | 83000 | 15175 | 10889 | 1226.3 | 82381 | 891.0 | 81774 | +1147 | +335.3 | strong |
| Put | 83100 | 1600 | 1555 | 1226.4 | 82451 | 986.2 | 81874 | +1047 | +240.1 | strong |
| Put | 83200 | 450 | 431 | 1200.8 | 82530 | 1024.0 | 81999 | +922 | +176.8 | strong |
| Put | 83300 | 225 | 142 | 1314.2 | 82393 | 1214.9 | 81986 | +935 | +99.3 | strong |
| Put | 83400 | 475 | 425 | 1414.9 | 82380 | 1099.2 | 81985 | +936 | +315.8 | strong |
| Put | 83500 | 1850 | 1153 | 1318.3 | 82592 | 1103.9 | 82182 | +739 | +214.4 | strong |
| Put | 83600 | 125 | 75 | 1695.7 | 82088 | 1695.7 | 81904 | +1017 | +0.0 | strong |
| Put | 84000 | 2750 | 1398 | 1846.1 | 82218 | 1346.3 | 82154 | +767 | +499.8 | strong |
| Put | 84100 | 550 | 300 | 1928.6 | 82227 | 1615.5 | 82171 | +750 | +313.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 43 | 68% | +0.17% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near put wall | 32 | 63% | +0.14% | -0.34 to +0.52% |  | no clear direction |
| monthly | PCR up · put writing · walls same · near put wall | 24 | 52% | +0.04% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 23 | 70% | -0.04% | -0.94 to +0.47% |  | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 20 | 40% | -0.09% | -0.70 to +0.77% | 25% of 4 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 18 | 44% | -0.07% | -0.69 to +1.20% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · near call wall | 16 | 67% | -0.01% | -0.32 to +0.24% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 15 | 0% | -0.16% | -0.22 to -0.10% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 14 | 85% | +0.11% | -0.40 to +0.65% | 60% of 5 | up |
| weekly | PCR up · put writing · walls same · mid walls | 14 | 57% | +0.08% | -0.64 to +0.97% | 60% of 5 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 12 | 75% | +0.01% | -0.86 to +0.47% | 0% of 4 | no clear direction |
| weekly | PCR down · put and call writing · walls same · mid walls | 12 | 50% | -0.08% | -0.63 to +0.24% | 50% of 4 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 11 | 40% | -0.15% | -1.15 to +0.66% | 67% of 3 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 11 | 44% | +0.07% | -0.21 to +0.69% |  | too few (9/10) |
| weekly | PCR up · put writing · walls same · near call wall | 10 | 90% | +0.33% | -0.10 to +1.01% | 25% of 4 | up |
| monthly | PCR flat · put and call writing · walls same · mid walls | 9 | 50% | -0.11% | -0.53 to +0.26% |  | too few (8/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 9 | 100% | +0.37% | +0.02 to +0.63% | 50% of 4 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near put wall | 9 | 67% | +0.07% | -0.56 to +0.56% | 0% of 3 | too few (9/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 9 | 78% | +0.35% | -0.41 to +1.05% | 20% of 5 | too few (9/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 9 | 44% | -0.25% | -0.94 to +0.61% | 0% of 2 | too few (9/10) |
| weekly | PCR down · call writing · walls same · near call wall | 9 | 44% | -0.05% | -0.52 to +1.23% | 33% of 3 | too few (9/10) |
| weekly | PCR down · call writing · walls down · near call wall | 9 | 56% | +0.11% | -1.14 to +1.17% | 67% of 3 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 8 | 83% | +0.22% | -0.51 to +0.56% | 100% of 1 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 8 | 38% | -0.20% | -0.74 to +0.20% | 50% of 2 | too few (8/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 7 | 25% | -0.04% | -0.11 to +0.06% | 67% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near call wall | 7 | 60% | +0.04% | -0.52 to +0.72% |  | too few (5/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 7 | 43% | +0.16% | -0.22 to +0.89% |  | too few (7/10) |
| monthly | PCR down · call writing · walls same · near put wall | 7 | 71% | -0.04% | -0.70 to +0.25% |  | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 7 | 57% | +0.12% | -0.12 to +0.54% |  | too few (7/10) |
| weekly | PCR up · put writing · walls up · mid walls | 7 | 43% | +0.04% | -0.80 to +1.05% | 100% of 3 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 7 | 86% | +0.51% | -0.15 to +1.20% | 33% of 3 | too few (7/10) |
| weekly | PCR up · put writing · walls up · near put wall | 7 | 57% | +0.13% | -0.33 to +0.80% | 0% of 4 | too few (7/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 7 | 33% | -0.18% | -0.50 to +0.34% |  | too few (6/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.27% | -0.28 to +1.00% | 0% of 3 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 6 | 60% | +0.05% | -0.34 to +0.41% | 0% of 2 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 6 | 50% | -0.03% | -0.29 to +0.25% | 25% of 4 | too few (6/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 5 | 100% | +0.03% | +0.02 to +0.05% | 100% of 4 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 5 | 75% | +0.09% | -1.14 to +0.86% |  | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 75% | +0.09% | -0.25 to +0.32% | 50% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 5 | 60% | +0.08% | -0.44 to +0.58% | 50% of 4 | too few (5/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 5 | 60% | +0.16% | -0.31 to +1.08% | 33% of 3 | too few (5/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 5 | 50% | -0.16% | -0.51 to +0.07% |  | too few (4/10) |
| monthly | PCR up · put writing · walls same · near call wall | 4 | 100% | +0.09% | +0.05 to +0.14% |  | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 4 | 75% | +0.08% | -0.69 to +0.67% | 33% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 4 | 50% | -0.03% | -0.51 to +0.54% | 50% of 2 | too few (4/10) |
| monthly | PCR up · put writing · walls same · mid walls | 4 | 75% | +0.15% | -0.22 to +0.54% |  | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.28% | +0.05 to +0.59% |  | too few (4/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 4 | 50% | -0.05% | -0.37 to +0.27% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 25% | -0.20% | -0.51 to +0.16% | 67% of 3 | too few (4/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 4 | 50% | +0.05% | -0.02 to +0.13% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 4 | 25% | -0.03% | -0.21 to +0.26% |  | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 3 | 100% | +0.23% | +0.13 to +0.41% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 3 | 33% | -0.29% | -0.62 to +0.28% | 50% of 2 | too few (3/10) |
| monthly | PCR down · call writing · walls same · mid walls | 3 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.54 to +0.80% |  | too few (3/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 3 | 100% | +0.17% | +0.04 to +0.41% |  | too few (3/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 3 | 0% | -0.11% | -0.12 to -0.09% |  | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 3 | 33% | +0.17% | -0.12 to +0.62% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 3 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| weekly | PCR up · put writing · walls down · near call wall | 3 | 33% | -0.00% | -0.06 to +0.12% | 100% of 1 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 3 | 0% | -0.08% | -0.15 to -0.01% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 3 | 50% | -0.05% | -0.22 to +0.11% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 3 | 33% | -0.01% | -0.05 to +0.03% |  | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.37% | -0.15 to +1.23% |  | too few (3/10) |
| monthly | PCR flat · put writing · walls same · near put wall | 3 | 67% | +0.17% | -0.20 to +0.55% |  | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 50% | +0.16% | -0.69 to +1.00% |  | too few (2/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 2 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 2 | 50% | +0.16% | -0.23 to +0.54% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 2 | 50% | -0.03% | -0.07 to +0.02% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put writing · walls same · mid walls | 2 | 50% | +0.15% | -0.11 to +0.42% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 2 | 50% | +0.04% | -0.14 to +0.21% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · near put wall | 2 | 50% | +0.24% | -0.01 to +0.49% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 2 | 50% | +0.00% | -0.17 to +0.17% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · near call wall | 2 | 50% | -0.06% | -0.21 to +0.08% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 100% | +0.54% | +0.47 to +0.62% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 2 | 0% | -0.16% | -0.31 to -0.01% | 0% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.80% | +0.51 to +1.09% | 0% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 50% | -0.03% | -0.31 to +0.26% | 50% of 2 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 2 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 2 | 100% | +0.39% | +0.24 to +0.53% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.10% | -0.26 to +0.46% | 50% of 2 | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.38% | +0.34 to +0.42% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 2 | 100% | +0.44% | +0.21 to +0.67% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 2 | 50% | +0.02% | -0.21 to +0.24% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.57% | +0.54 to +0.61% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 2 | 100% | +0.19% | +0.12 to +0.26% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 2 | 50% | -0.01% | -0.20 to +0.17% | 0% of 2 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 0% | -0.35% | -0.35 to -0.35% | 100% of 2 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 2 | 50% | -0.02% | -0.13 to +0.09% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · near call wall | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls up · near put wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.34% | +0.34 to +0.34% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.98% | +0.98 to +0.98% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near call wall | 1 | 100% | +0.51% | +0.51 to +0.51% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 1 | 0% | -0.04% | -0.04 to -0.04% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.22% | +0.22 to +0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 1 | 100% | +0.44% | +0.44 to +0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.11% | +0.11 to +0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · near put wall | 1 | 100% | +0.16% | +0.16 to +0.16% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.38% | +0.38 to +0.38% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.89% | +0.89 to +0.89% | 0% of 1 | too few (1/10) |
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
| weekly | PCR up · put and call writing · walls same · mid walls | 3 | 33% | -0.26% | -1.17 to +1.33% | 100% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | +0.06% | -0.54 to +0.90% | 100% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 2 | 0% | -1.09% | -1.09 to -1.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 2 | 100% | +0.08% | +0.08 to +0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 2 | 50% | +0.03% | -0.41 to +0.46% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | -0.13% | -0.31 to +0.06% | 100% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 2 | 0% | -0.98% | -1.01 to -0.95% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 50% | -0.84% | -1.77 to +0.08% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.06% | +0.06 to +0.06% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 0% | -0.00% | -0.00 to -0.00% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.90% | +0.90 to +0.90% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.54% | -0.54 to -0.54% |  | too few (1/10) |
| monthly | PCR up · call writing · walls same · mid walls | 1 | 0% | -1.09% | -1.09 to -1.09% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.45% | -0.45 to -0.45% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.91% | +0.91 to +0.91% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 0% | -0.41% | -0.41 to -0.41% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 216 | 53% | +0.01% | no clear direction |
| intraday | weekly | writers even · few weak writers | 188 | 61% | +0.10% | up |
| intraday | monthly | call writers stronger · weak puts | 79 | 71% | +0.18% | up |
| intraday | weekly | call writers stronger · weak puts | 58 | 60% | +0.16% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers | 55 | 51% | -0.06% | no clear direction |
| intraday | monthly | writers even · weak puts | 27 | 54% | +0.09% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | put writers stronger · few weak writers | 18 | 50% | -0.02% | no clear direction |
| intraday | weekly | writers even · weak calls | 16 | 60% | -0.16% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers | 13 | 92% | +0.22% | up |
| intraday | weekly | writers even · weak on both sides | 12 | 64% | +0.10% | no clear direction |
| intraday | weekly | writers even · weak puts | 12 | 80% | +0.13% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | call writers stronger · weak on both sides | 7 | 0% | -0.16% | too few (6/10) |
| intraday | weekly | put writers stronger · weak calls | 7 | 0% | -0.51% | too few (6/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 19 | 33% | -0.13% | no clear direction |
| day | weekly | writers even · few weak writers | 15 | 36% | -0.25% | no clear direction |
| day | monthly | call writers stronger · weak puts | 6 | 80% | +0.22% | too few (5/10) |
| day | weekly | put writers stronger · few weak writers | 4 | 0% | -0.18% | too few (3/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 2 | 100% | +1.04% | too few (2/10) |
| day | weekly | call writers stronger · weak puts | 2 | 100% | +0.66% | too few (2/10) |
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
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 41 | 74% | +0.18% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 38 | 79% | +0.25% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 31 | 50% | +0.03% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 95% | +0.24% | up |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m down | 23 | 90% | +0.18% | up |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 16 | 29% | -0.18% | no clear direction |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 13 | 62% | +0.21% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m down | 11 | 100% | +0.26% | up |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m down | 10 | 88% | +0.18% | too few (8/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 10 | 44% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 10 | 30% | -0.40% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 9 | 22% | -0.11% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 9 | 38% | -0.12% | too few (8/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 9 | 56% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 7 | 0% | -0.36% | too few (5/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 7 | 100% | +0.16% | too few (7/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 6 | 50% | +0.36% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 6 | 40% | -0.10% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 6 | 80% | +0.54% | too few (5/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 6 | 60% | -0.12% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly bullish · 125m sideways | 5 | 75% | -0.11% | too few (4/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 5 | 0% | -0.05% | too few (5/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly bullish · 125m down | 5 | 0% | -0.11% | too few (4/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 100% | +0.40% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m down | 4 | 100% | +0.25% | too few (4/10) |
| intraday | monthly | writers even · weak puts · weekly bullish · 125m down | 3 | 100% | +0.20% | too few (3/10) |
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
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly bullish · 125m down | 1 | 100% | +0.51% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 100% | +0.16% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.38% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 33% | +0.16% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 25% | -0.04% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.57% | too few (4/10) |
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 3 | 50% | -0.19% | too few (2/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.49% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m down | 3 | 67% | +0.17% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m down | 2 | 100% | +0.90% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 2 | 0% | -0.43% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 2 | 0% | -0.68% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly bullish · 125m sideways | 1 | 0% | -0.95% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.06% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak on both sides · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 1 | 100% | +0.41% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.91% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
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
