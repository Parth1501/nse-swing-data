# Sensex option chain pattern log
Updated 2026-12-11 14:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 207 snapshots over 16 trading days
- 408 patterns logged; 144 different patterns so far

## Latest read (2026-12-11 14:46:00)

Sensex trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (weekly) | 6.0 | 84565 | 1.198 | 84300 | 84000 | 87000 | ±1.57% (83238-85892) | 15.28 |
| 2026-12-31 (monthly) | 20.0 | 84565 | 0.977 | 84500 | 84000 | 85000 | ±2.72% (82265-86865) | 14.43 |

- **Weekly, last 30 min**: `PCR flat · unwinding · walls same · near put wall`. Seen 3 times before; Sensex was up after it 33% of the time, average -0.08%. Too few outcomes (3/20) to trade on.
  - Writers: `put writers stronger · few weak writers`. Seen 7 times before; Sensex was up after it 83% of the time, average +0.16%. Too few outcomes (6/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 1 times before; Sensex was up after it 100% of the time, average +0.13%. Too few outcomes (1/20) to trade on.
- **Weekly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `put writers stronger · few weak writers`. Seen 1 times before; Sensex was up after it 0% of the time, average -0.08%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · put writing · walls same · mid walls`. Seen 2 times before; Sensex was up after it 100% of the time, average +0.42%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 153 times before; Sensex was up after it 55% of the time, average +0.03%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 64 times before; Sensex was up after it 55% of the time, average +0.12%. No direction and the walls have not held reliably: no structure.
- **Monthly, today vs previous day**: `PCR down · put writing · walls up · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 12 times before; Sensex was up after it 42% of the time, average -0.10%. Too few outcomes (12/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 4 times before; Sensex was up after it 50% of the time, average +0.27%. Too few outcomes (4/20) to trade on.

## Strong vs weak writers, weekly 2026-12-17

Strongest call writers at 86500, strongest put writers at 84000; weakest call writers at 84000, weakest put writers at 86500. Covers 61% of near-money call OI and 77% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 13200 | 11270 | 1035.0 | 83812 | 1563.0 | 84335 | -230 | -527.9 | weak |
| Call | 83400 | 51200 | 48363 | 996.8 | 83856 | 1497.0 | 84397 | -168 | -500.2 | weak |
| Call | 83500 | 96040 | 84893 | 931.1 | 83849 | 1435.5 | 84431 | -134 | -504.3 | weak |
| Call | 83600 | 68520 | 66338 | 814.8 | 83755 | 1365.1 | 84415 | -150 | -550.3 | weak |
| Call | 83700 | 92600 | 89315 | 750.3 | 83737 | 1285.4 | 84450 | -114 | -535.1 | weak |
| Call | 83800 | 154060 | 139922 | 718.4 | 83778 | 1215.2 | 84518 | -46 | -496.9 | weak |
| Call | 83900 | 176240 | 138327 | 661.3 | 83766 | 1148.8 | 84561 | -3 | -487.6 | weak |
| Call | 84000 | 387820 | 140347 | 611.0 | 83759 | 1075.5 | 84611 | +46 | -464.5 | weak |
| Call | 84100 | 110280 | 57827 | 577.4 | 83783 | 1006.5 | 84677 | +113 | -429.1 | weak |
| Call | 84200 | 87100 | 57741 | 621.9 | 83973 | 945.0 | 84822 | +257 | -323.2 | medium |
| Call | 84300 | 96480 | 49697 | 556.2 | 83934 | 882.0 | 84856 | +292 | -325.7 | medium |
| Call | 84400 | 144980 | 77111 | 609.3 | 84120 | 822.8 | 85009 | +445 | -213.4 | strong |
| Call | 84500 | 353620 | 129214 | 459.5 | 83886 | 767.8 | 84959 | +395 | -308.3 | strong |
| Call | 84600 | 248700 | 183751 | 545.8 | 84179 | 713.5 | 85146 | +581 | -167.7 | strong |
| Call | 84700 | 203500 | 157567 | 518.2 | 84203 | 660.4 | 85218 | +654 | -142.1 | strong |
| Call | 84800 | 158400 | 123028 | 389.8 | 83976 | 608.5 | 85190 | +625 | -218.7 | strong |
| Call | 84900 | 111880 | 76836 | 345.2 | 83957 | 560.9 | 85245 | +681 | -215.6 | strong |
| Call | 85000 | 417940 | 181298 | 305.3 | 83927 | 517.4 | 85305 | +741 | -212.1 | strong |
| Call | 85100 | 76700 | 51255 | 303.5 | 84007 | 473.9 | 85404 | +839 | -170.4 | strong |
| Call | 85200 | 87260 | 57933 | 252.3 | 83947 | 434.4 | 85452 | +888 | -182.1 | strong |
| Call | 85300 | 71540 | 53113 | 203.1 | 83842 | 395.9 | 85503 | +939 | -192.7 | strong |
| Call | 85400 | 101460 | 64024 | 207.3 | 83943 | 360.4 | 85607 | +1043 | -153.2 | strong |
| Call | 85500 | 268220 | 167298 | 154.6 | 83791 | 326.8 | 85655 | +1090 | -172.1 | strong |
| Call | 85600 | 79220 | 66043 | 152.6 | 83863 | 296.6 | 85753 | +1188 | -143.9 | strong |
| Call | 85700 | 73420 | 54829 | 150.4 | 83947 | 268.6 | 85850 | +1286 | -118.2 | strong |
| Call | 85800 | 126380 | 102686 | 110.2 | 83771 | 242.0 | 85910 | +1346 | -131.8 | strong |
| Put | 83300 | 181380 | 168999 | 410.2 | 83914 | 203.1 | 82890 | +1675 | +207.1 | strong |
| Put | 83400 | 210580 | 192268 | 469.2 | 83863 | 223.2 | 82931 | +1634 | +246.0 | strong |
| Put | 83500 | 475740 | 390065 | 490.4 | 83908 | 245.1 | 83010 | +1555 | +245.3 | strong |
| Put | 83600 | 292840 | 259765 | 561.2 | 83820 | 267.6 | 83039 | +1526 | +293.6 | strong |
| Put | 83700 | 302380 | 275669 | 602.4 | 83812 | 292.9 | 83098 | +1467 | +309.5 | strong |
| Put | 83800 | 332700 | 298626 | 608.0 | 83888 | 319.9 | 83192 | +1373 | +288.1 | strong |
| Put | 83900 | 254920 | 216090 | 633.9 | 83921 | 348.6 | 83266 | +1299 | +285.3 | strong |
| Put | 84000 | 784260 | 475622 | 516.5 | 84226 | 380.0 | 83483 | +1081 | +136.5 | strong |
| Put | 84100 | 179660 | 123582 | 556.3 | 84226 | 412.9 | 83544 | +1021 | +143.4 | strong |
| Put | 84200 | 167320 | 139744 | 583.4 | 84265 | 448.1 | 83617 | +948 | +135.4 | strong |
| Put | 84300 | 189100 | 146352 | 568.6 | 84363 | 485.6 | 83731 | +833 | +83.0 | strong |
| Put | 84400 | 206400 | 184742 | 609.0 | 84371 | 525.1 | 83791 | +774 | +83.9 | strong |
| Put | 84500 | 388480 | 264181 | 605.7 | 84473 | 569.4 | 83894 | +670 | +36.3 | strong |
| Put | 84600 | 194580 | 145264 | 641.1 | 84495 | 613.5 | 83959 | +606 | +27.6 | strong |
| Put | 84700 | 116940 | 91677 | 691.1 | 84492 | 660.8 | 84009 | +556 | +30.3 | strong |
| Put | 84800 | 70680 | 50302 | 760.4 | 84487 | 711.5 | 84040 | +525 | +48.8 | strong |
| Put | 84900 | 50120 | 35438 | 815.7 | 84484 | 763.9 | 84084 | +480 | +51.9 | strong |
| Put | 85000 | 143780 | 64815 | 845.3 | 84518 | 818.1 | 84155 | +410 | +27.2 | strong |
| Put | 85100 | 15600 | 7022 | 935.5 | 84471 | 877.5 | 84164 | +400 | +58.0 | strong |
| Put | 85200 | 9580 | 4732 | 1071.2 | 84396 | 931.2 | 84129 | +436 | +140.0 | strong |
| Put | 85300 | 21520 | 3900 | 1039.3 | 84501 | 1009.5 | 84261 | +304 | +29.8 | medium |
| Put | 85400 | 5480 | 1727 | 1060.2 | 84564 | 1077.3 | 84340 | +225 | -17.2 | medium |
| Put | 85500 | 17620 | 4064 | 1257.1 | 84387 | 1144.2 | 84243 | +322 | +112.9 | medium |
| Put | 85600 | 4080 | 1649 | 1439.7 | 84280 | 1221.2 | 84160 | +404 | +218.5 | strong |
| Put | 85700 | 2260 | 920 | 1289.2 | 84553 | 1282.0 | 84411 | +154 | +7.2 | weak |
| Put | 85800 | 1600 | 720 | 1365.0 | 84456 | 1281.8 | 84435 | +130 | +83.2 | weak |

## Strong vs weak writers, monthly 2026-12-31

Strongest call writers at 84000, strongest put writers at 84000; weakest call writers at 83100, weakest put writers at 87000. Covers 100% of near-money call OI and 100% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 83300 | 500 | 500 | 1731.7 | 83347 | 1717.2 | 85032 | +467 | +14.4 | strong |
| Call | 83400 | 980 | 976 | 1710.6 | 83545 | 1718.7 | 85111 | +546 | -8.1 | strong |
| Call | 83500 | 14800 | 14759 | 1896.7 | 83836 | 2044.0 | 85397 | +832 | -147.3 | strong |
| Call | 83600 | 960 | 960 | 1703.8 | 83750 | 1878.8 | 85304 | +739 | -174.9 | strong |
| Call | 83700 | 1240 | 1240 | 1545.8 | 83738 | 1815.1 | 85246 | +681 | -269.3 | strong |
| Call | 83800 | 760 | 760 | 1452.4 | 83764 | 1752.3 | 85252 | +688 | -299.9 | strong |
| Call | 83900 | 1020 | 1017 | 1467.3 | 83859 | 1655.0 | 85367 | +803 | -187.7 | strong |
| Call | 84000 | 55820 | 55820 | 1530.5 | 83956 | 1662.5 | 85530 | +966 | -131.9 | strong |
| Call | 84100 | 1260 | 1260 | 1434.6 | 84065 | 1580.3 | 85535 | +970 | -145.8 | strong |
| Call | 84200 | 2460 | 2457 | 1539.3 | 84169 | 1477.5 | 85739 | +1175 | +61.7 | strong |
| Call | 84300 | 780 | 780 | 1369.9 | 84128 | 1478.6 | 85670 | +1105 | -108.7 | strong |
| Call | 84400 | 1320 | 1320 | 1285.4 | 84058 | 1394.3 | 85685 | +1121 | -109.0 | strong |
| Call | 84500 | 48000 | 48000 | 1327.6 | 83986 | 1345.7 | 85828 | +1263 | -18.1 | strong |
| Call | 84600 | 6980 | 6980 | 1419.1 | 84348 | 1300.0 | 86019 | +1454 | +119.1 | strong |
| Call | 84700 | 1340 | 1340 | 1211.2 | 84336 | 1258.6 | 85911 | +1347 | -47.4 | strong |
| Call | 84800 | 1240 | 1240 | 1215.8 | 84418 | 1233.2 | 86016 | +1451 | -17.4 | strong |
| Call | 84900 | 1220 | 1220 | 1126.8 | 84346 | 1095.2 | 86027 | +1462 | +31.6 | strong |
| Call | 85000 | 46300 | 46300 | 1096.5 | 84060 | 1090.0 | 86097 | +1532 | +6.5 | strong |
| Call | 85100 | 1360 | 1360 | 1147.3 | 84529 | 1005.0 | 86247 | +1683 | +142.3 | strong |
| Call | 85200 | 980 | 980 | 1009.5 | 84401 | 989.5 | 86210 | +1645 | +20.1 | strong |
| Call | 85300 | 880 | 880 | 899.0 | 83978 | 620.0 | 86199 | +1634 | +279.0 | strong |
| Call | 85400 | 1100 | 1100 | 874.7 | 84061 | 800.0 | 86275 | +1710 | +74.7 | strong |
| Call | 85500 | 8280 | 8280 | 836.8 | 84304 | 855.5 | 86337 | +1772 | -18.6 | strong |
| Call | 85600 | 1060 | 1060 | 695.8 | 84048 | 830.5 | 86296 | +1731 | -134.6 | strong |
| Call | 85700 | 1080 | 1080 | 701.9 | 83944 | 578.5 | 86402 | +1837 | +123.4 | strong |
| Call | 85800 | 1520 | 1520 | 589.7 | 83620 | 750.0 | 86390 | +1825 | -160.3 | strong |
| Put | 83300 | 600 | 600 | 835.2 | 84107 | 511.1 | 82465 | +2100 | +324.1 | strong |
| Put | 83400 | 1340 | 1340 | 865.7 | 83866 | 543.0 | 82534 | +2030 | +322.7 | strong |
| Put | 83500 | 20640 | 20504 | 927.4 | 84006 | 600.0 | 82573 | +1992 | +327.4 | strong |
| Put | 83600 | 1400 | 1400 | 938.5 | 83847 | 608.5 | 82662 | +1903 | +330.0 | strong |
| Put | 83700 | 980 | 980 | 1118.1 | 83696 | 658.9 | 82582 | +1983 | +459.2 | strong |
| Put | 83800 | 1200 | 1200 | 993.3 | 84003 | 683.4 | 82807 | +1758 | +309.9 | strong |
| Put | 83900 | 1040 | 1038 | 1032.9 | 83950 | 763.9 | 82867 | +1698 | +269.0 | strong |
| Put | 84000 | 64300 | 64300 | 1096.2 | 84049 | 746.3 | 82904 | +1661 | +349.9 | strong |
| Put | 84100 | 1840 | 1840 | 1057.5 | 84113 | 795.1 | 83042 | +1522 | +262.4 | strong |
| Put | 84200 | 1380 | 1380 | 1083.2 | 84012 | 825.3 | 83117 | +1448 | +257.9 | strong |
| Put | 84300 | 1280 | 1280 | 1175.4 | 84050 | 821.3 | 83125 | +1440 | +354.1 | strong |
| Put | 84400 | 1620 | 1620 | 1162.8 | 84156 | 884.1 | 83237 | +1327 | +278.7 | strong |
| Put | 84500 | 48240 | 48240 | 1349.3 | 84048 | 947.4 | 83151 | +1414 | +401.9 | strong |
| Put | 84600 | 5800 | 5800 | 1254.0 | 84344 | 1000.0 | 83346 | +1219 | +253.9 | strong |
| Put | 84700 | 1020 | 1020 | 1138.5 | 84474 | 1050.0 | 83561 | +1003 | +88.5 | strong |
| Put | 84800 | 1440 | 1440 | 1249.6 | 84335 | 1112.8 | 83550 | +1014 | +136.7 | strong |
| Put | 84900 | 1140 | 1140 | 1223.7 | 84378 | 1120.0 | 83676 | +888 | +103.7 | strong |
| Put | 85000 | 35100 | 35100 | 1454.5 | 84302 | 1170.0 | 83546 | +1019 | +284.5 | strong |
| Put | 85100 | 1460 | 1460 | 1364.2 | 84543 | 1225.9 | 83736 | +829 | +138.3 | strong |
| Put | 85200 | 1140 | 1140 | 1258.8 | 84731 | 1266.2 | 83941 | +623 | -7.4 | strong |
| Put | 85300 | 1460 | 1460 | 1707.6 | 84207 | 1436.3 | 83592 | +972 | +271.2 | strong |
| Put | 85400 | 660 | 660 | 1717.9 | 84123 | 1531.6 | 83682 | +883 | +186.3 | strong |
| Put | 85500 | 3920 | 3920 | 1488.1 | 84370 | 1436.0 | 84012 | +553 | +52.1 | strong |
| Put | 85600 | 900 | 900 | 1844.9 | 84340 | 1555.8 | 83755 | +810 | +289.1 | strong |
| Put | 85700 | 840 | 840 | 1885.4 | 84368 | 1468.2 | 83815 | +750 | +417.1 | strong |
| Put | 85800 | 880 | 880 | 1998.8 | 84322 | 2266.0 | 83801 | +763 | -267.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · near put wall | 26 | 85% | +0.21% | -0.34 to +0.52% |  | up |
| monthly | PCR up · put writing · walls same · near put wall | 17 | 50% | +0.03% | -1.29 to +1.17% |  | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 15 | 64% | -0.13% | -0.94 to +0.47% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · mid walls | 15 | 53% | +0.18% | -0.56 to +0.97% |  | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 14 | 50% | -0.08% | -0.69 to +1.16% |  | no clear direction |
| weekly | PCR flat · quiet OI · walls same · mid walls | 13 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 11 | 36% | -0.18% | -0.70 to +0.77% | 33% of 3 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 11 | 82% | +0.02% | -0.86 to +0.47% | 0% of 3 | up |
| weekly | PCR up · put writing · walls same · mid walls | 9 | 56% | +0.10% | -0.64 to +0.97% | 67% of 3 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 7 | 80% | +0.20% | -0.05 to +0.48% |  | too few (5/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 7 | 33% | -0.31% | -1.15 to +0.66% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · mid walls | 6 | 33% | -0.23% | -0.95 to +0.44% | 67% of 3 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 6 | 17% | -0.62% | -0.94 to +0.01% | 0% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls same · near put wall | 6 | 67% | -0.01% | -0.56 to +0.29% | 0% of 2 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 6 | 100% | +0.59% | +0.11 to +0.97% | 0% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls same · mid walls | 6 | 25% | -0.04% | -0.11 to +0.06% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 6 | 25% | -0.31% | -1.30 to +0.86% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls up · near put wall | 5 | 60% | +0.20% | -0.33 to +0.80% | 0% of 2 | too few (5/10) |
| weekly | PCR down · call writing · walls same · near call wall | 5 | 20% | -0.10% | -0.52 to +1.19% | 0% of 1 | too few (5/10) |
| weekly | PCR down · unwinding · walls same · near put wall | 5 | 75% | +0.08% | -0.34 to +0.41% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 60% | -0.10% | -0.70 to +0.25% |  | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 4 | 75% | +0.67% | -0.15 to +1.16% | 0% of 1 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 4 | 75% | -0.10% | -0.74 to +0.20% | 0% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls up · near put wall | 4 | 50% | -0.01% | -0.15 to +0.15% |  | too few (4/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 4 | 0% | -0.39% | -0.53 to -0.26% |  | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 4 | 67% | -0.06% | -1.14 to +0.86% |  | too few (3/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 4 | 100% | +0.62% | +0.06 to +1.05% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 4 | 33% | -0.08% | -0.29 to +0.25% | 33% of 3 | too few (3/10) |
| weekly | PCR down · unwinding · walls same · near call wall | 4 | 100% | +0.41% | +0.02 to +0.63% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 25% | -0.08% | -0.80 to +1.05% | 100% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 4 | 75% | +0.10% | -0.44 to +0.58% | 33% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 4 | 25% | -0.31% | -0.63 to +0.07% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 4 | 50% | +0.19% | -0.31 to +1.08% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · put writing · walls same · mid walls | 3 | 100% | +0.42% | +0.24 to +0.59% |  | too few (2/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 3 | 100% | +0.02% | +0.02 to +0.02% | 100% of 3 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 3 | 67% | +0.50% | -0.10 to +0.96% | 0% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 3 | 33% | -0.09% | -0.43 to +0.16% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 3 | 0% | -0.47% | -0.50 to -0.44% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 3 | 100% | +0.06% | +0.05 to +0.07% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.10% | -0.40 to +0.65% | 33% of 3 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 3 | 50% | +0.10% | -0.01 to +0.20% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls down · near call wall | 3 | 67% | +0.09% | -1.14 to +1.17% | 100% of 2 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 3 | 67% | +0.36% | -0.15 to +1.18% |  | too few (3/10) |
| monthly | PCR up · unwinding · walls down · near put wall | 2 | 100% | +0.24% | +0.23 to +0.25% |  | too few (2/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.29% | +0.17 to +0.41% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.68% | -0.78 to -0.57% |  | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near put wall | 2 | 50% | +0.09% | -0.36 to +0.54% |  | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · mid walls | 2 | 100% | +0.36% | +0.34 to +0.38% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 2 | 50% | +0.09% | -0.07 to +0.24% |  | too few (2/10) |
| monthly | PCR up · put writing · walls same · near call wall | 2 | 100% | +0.11% | +0.09 to +0.14% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.93% | +0.89 to +0.97% |  | too few (2/10) |
| monthly | PCR up · call writing · walls down · near call wall | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 2 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 2 | 50% | +0.13% | -0.69 to +0.95% |  | too few (2/10) |
| monthly | PCR down · call writing · walls same · mid walls | 2 | 50% | +0.30% | -0.35 to +0.94% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 2 | 50% | +0.07% | -0.52 to +0.66% |  | too few (2/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 2 | 50% | +0.13% | -0.54 to +0.80% |  | too few (2/10) |
| monthly | PCR down · unwinding · walls up · near put wall | 2 | 50% | +0.01% | -0.18 to +0.20% |  | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 2 | 100% | +0.69% | +0.69 to +0.69% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · near put wall | 2 | 100% | +0.31% | +0.07 to +0.54% |  | too few (2/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 2 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 2 | 0% | -0.03% | -0.03 to -0.03% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.51% | +0.48 to +0.54% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 2 | 100% | +0.57% | +0.19 to +0.95% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 50% | -0.01% | -0.69 to +0.67% | 0% of 2 | too few (2/10) |
| monthly | PCR flat · unwinding · walls up · near put wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +1.09% | +1.09 to +1.09% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 | 100% | +0.67% | +0.67 to +0.67% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 0% | -0.81% | -0.81 to -0.81% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +0.19% | +0.19 to +0.19% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 1 | 100% | +0.54% | +0.54 to +0.54% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 1 | 100% | +0.93% | +0.93 to +0.93% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.01% | -0.01 to -0.01% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 1 | 0% | -0.64% | -0.64 to -0.64% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.41% | +0.41 to +0.41% |  | too few (1/10) |
| monthly | PCR down · quiet OI · walls same · mid walls | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.69% | -0.69 to -0.69% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 100% | +0.12% | +0.12 to +0.12% |  | too few (1/10) |
| monthly | PCR up · put writing · walls down · near put wall | 1 | 0% | -1.15% | -1.15 to -1.15% |  | too few (1/10) |
| monthly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +1.08% | +1.08 to +1.08% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.49% | +0.49 to +0.49% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 1 | 0% | -0.26% | -0.26 to -0.26% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 1 | 0% | -0.42% | -0.42 to -0.42% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 0% | -0.10% | -0.10 to -0.10% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · near call wall | 1 | 0% | -0.74% | -0.74 to -0.74% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.32% | +0.32 to +0.32% |  | too few (1/10) |
| weekly | PCR down · put writing · walls same · mid walls | 1 | 0% | -0.11% | -0.11 to -0.11% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% |  | too few (1/10) |
| weekly | PCR down · call writing · walls up · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -0.28% | -0.28 to -0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · mid walls | 1 | 100% | +0.09% | +0.09 to +0.09% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 1 | 100% | +0.53% | +0.53 to +0.53% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 100% | +0.28% | +0.28 to +0.28% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · mid walls | 1 | 100% | +0.54% | +0.54 to +0.54% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls same · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +1.09% | +1.09 to +1.09% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 1 | 0% | -0.15% | -0.15 to -0.15% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 1 | 0% | -0.03% | -0.03 to -0.03% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 | 0% | -0.01% | -0.01 to -0.01% | 0% of 1 | too few (1/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls down · near put wall | 3 | 100% | +1.68% | +1.33 to +2.02% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 2 | 0% | -0.71% | -0.80 to -0.63% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 50% | +0.08% | -1.17 to +1.33% |  | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 2 | 100% | +1.82% | +1.82 to +1.82% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 2 | 50% | -0.17% | -0.80 to +0.46% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 1 | 0% | -1.17% | -1.17 to -1.17% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.46% | +0.46 to +0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 100% | +1.82% | +1.82 to +1.82% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.31% | -0.31 to -0.31% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -0.31% | -0.31 to -0.31% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.13% | +0.13 to +0.13% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.01% | -1.01 to -1.01% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +0.13% | +0.13 to +0.13% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 0% | -1.01% | -1.01 to -1.01% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -1.77% | -1.77 to -1.77% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 100% | +0.86% | +0.86 to +0.86% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.63% | -0.63 to -0.63% | 0% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 154 | 55% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers | 117 | 62% | +0.16% | up |
| intraday | weekly | call writers stronger · few weak writers | 32 | 48% | -0.12% | no clear direction |
| intraday | monthly | put writers stronger · weak puts | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts | 15 | 36% | +0.02% | no clear direction |
| intraday | monthly | writers even · weak puts | 13 | 62% | +0.26% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 10 | 100% | +0.34% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers | 10 | 20% | -0.45% | no clear direction |
| intraday | weekly | writers even · weak calls | 10 | 50% | -0.31% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers | 8 | 83% | +0.16% | too few (6/10) |
| intraday | weekly | put writers stronger · weak calls | 6 | 0% | -0.58% | too few (5/10) |
| intraday | weekly | writers even · weak on both sides | 6 | 40% | -0.01% | too few (5/10) |
| intraday | weekly | writers even · weak puts | 6 | 50% | -0.07% | too few (4/10) |
| intraday | weekly | call writers stronger · weak on both sides | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 100% | +0.09% | too few (1/10) |
| day | monthly | writers even · few weak writers | 13 | 42% | -0.10% | no clear direction |
| day | weekly | writers even · few weak writers | 8 | 43% | -0.21% | too few (7/10) |
| day | monthly | put writers stronger · weak puts | 2 | 100% | +1.82% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers | 2 | 0% | -0.08% | too few (1/10) |
| day | weekly | writers even · weak puts | 2 | 100% | +1.21% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +1.33% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts | 1 | 100% | +0.86% | too few (1/10) |
| day | weekly | put writers stronger · weak calls | 1 | 0% | -0.63% | too few (1/10) |
| day | weekly | writers even · weak on both sides | 1 | 0% | -1.17% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 81 | 54% | -0.05% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 65 | 55% | +0.12% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 59 | 52% | +0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 55 | 76% | +0.36% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 19 | 56% | +0.02% | no clear direction |
| intraday | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 18 | 0% | -0.21% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 11% | -0.19% | too few (9/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 9 | 22% | -0.44% | too few (9/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 9 | 89% | +0.40% | too few (9/10) |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 8 | 57% | +0.15% | too few (7/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 8 | 38% | -0.43% | too few (8/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 8 | 62% | -0.19% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 7 | 100% | +0.15% | too few (6/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 5 | 40% | -0.10% | too few (5/10) |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 4 | 0% | -0.05% | too few (4/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 4 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 4 | 0% | -0.76% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m sideways | 3 | 100% | +0.74% | too few (3/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 3 | 100% | +0.27% | too few (3/10) |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 3 | 100% | +0.95% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 3 | 0% | -0.04% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 3 | 100% | +0.04% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 2 | 0% | -0.25% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 2 | 50% | +0.62% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.29% | too few (2/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +0.13% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 2 | 0% | -0.31% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m down | 2 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 2 | 0% | -0.41% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 100% | +0.54% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 0% | -0.50% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.09% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 0% | -0.89% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.69% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 7 | 43% | -0.28% | too few (7/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 5 | 50% | +0.27% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 4 | 33% | +0.01% | too few (3/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 3 | 67% | -0.39% | too few (3/10) |
| day | monthly | put writers stronger · weak puts · weekly sideways · 125m sideways | 2 | 100% | +1.82% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +1.33% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.31% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 1 | 100% | +2.02% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +0.86% | too few (1/10) |
| day | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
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
