# Nifty option chain pattern log
Updated 2026-12-29 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 1239 snapshots over 50 trading days
- 1376 patterns logged; 235 different patterns so far

## Latest read (2026-12-29 15:44:59)

Nifty trend: weekly **bullish**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-29 (weekly) | 0.0 | 25275 | 0.637 | 25200 | 25150 | 25300 | ±0.29% (25202-25347) | 16.38 |
| 2027-01-25 (monthly) | 27.0 | 25275 | 1.139 | 25500 | 25000 | 25500 | ±2.71% (24590-25960) | 12.29 |

- **Weekly, last 30 min**: `PCR down · unwinding · walls up · near call wall`. Seen 1 times before. Too few outcomes (0/20) to trade on.
  - Writers: `writers even · weak calls`. Seen 40 times before; Nifty was up after it 58% of the time, average +0.19%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Weekly, today vs previous day**: `PCR down · call writing · walls same · near call wall`. Seen 2 times before; Nifty was up after it 0% of the time, average -0.23%. Too few outcomes (2/20) to trade on.
  - Writers: `writers even · weak calls`. Seen 4 times before; Nifty was up after it 50% of the time, average +0.44%. Too few outcomes (4/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR down · call writing · walls same · mid walls`. Seen 17 times before; Nifty was up after it 33% of the time, average -0.02%. Too few outcomes (15/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 413 times before; Nifty was up after it 60% of the time, average +0.11%. History points to a bull call debit spread, ATM to about the call wall 25500.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 14 times before; Nifty was up after it 93% of the time, average +0.34%. Too few outcomes (14/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls same · mid walls`. Seen 3 times before; Nifty was up after it 33% of the time, average +0.16%. Too few outcomes (3/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 30 times before; Nifty was up after it 50% of the time, average +0.06%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-29

Strongest call writers at 26000, strongest put writers at 25150; weakest call writers at 25200, weakest put writers at 25300. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 24900 | 1827 | 1682 | 411.0 | 25277 | 277.1 | 25311 | +36 | +133.9 | weak |
| Call | 24950 | 1272 | 1240 | 327.3 | 25252 | 227.2 | 25277 | +2 | +100.1 | weak |
| Call | 25000 | 26021 | 19991 | 385.3 | 25326 | 177.1 | 25385 | +110 | +208.2 | medium |
| Call | 25050 | 6947 | 6944 | 175.8 | 25212 | 127.3 | 25226 | -49 | +48.5 | weak |
| Call | 25100 | 38254 | 38219 | 111.6 | 25199 | 77.5 | 25212 | -63 | +34.1 | weak |
| Call | 25150 | 124274 | 124269 | 48.0 | 25186 | 27.6 | 25198 | -77 | +20.5 | weak |
| Call | 25200 | 611128 | 611049 | 31.7 | 25196 | 0.1 | 25232 | -43 | +31.5 | weak |
| Call | 25250 | 253223 | 253220 | 38.3 | 25238 | 0.1 | 25288 | +13 | +38.1 | weak |
| Call | 25300 | 266896 | 266867 | 45.3 | 25278 | 0.1 | 25345 | +70 | +45.2 | medium |
| Call | 25350 | 147536 | 147535 | 48.0 | 25330 | 0.1 | 25398 | +123 | +48.0 | strong |
| Call | 25400 | 172275 | 172228 | 50.3 | 25350 | 0.1 | 25450 | +175 | +50.3 | strong |
| Call | 25450 | 85557 | 85543 | 39.3 | 25366 | 0.1 | 25489 | +214 | +39.2 | strong |
| Call | 25500 | 160815 | 159574 | 50.7 | 25367 | 0.1 | 25551 | +276 | +50.5 | strong |
| Call | 25550 | 69315 | 69315 | 23.8 | 25366 | 0.1 | 25574 | +299 | +23.7 | strong |
| Call | 25600 | 114426 | 114327 | 40.0 | 25370 | 0.1 | 25640 | +365 | +39.9 | strong |
| Call | 25650 | 72529 | 72444 | 21.6 | 25347 | 0.1 | 25672 | +397 | +21.5 | strong |
| Put | 24900 | 67756 | 67680 | 9.8 | 25310 | 0.1 | 24890 | +385 | +9.8 | strong |
| Put | 24950 | 48567 | 48470 | 7.1 | 25326 | 0.1 | 24943 | +332 | +7.0 | strong |
| Put | 25000 | 154823 | 149329 | 23.3 | 25357 | 0.1 | 24977 | +298 | +23.2 | strong |
| Put | 25050 | 71642 | 71619 | 8.9 | 25273 | 0.1 | 25041 | +234 | +8.8 | strong |
| Put | 25100 | 184601 | 184345 | 8.2 | 25252 | 0.1 | 25092 | +183 | +8.1 | strong |
| Put | 25150 | 398543 | 398537 | 11.2 | 25247 | 0.1 | 25139 | +136 | +11.2 | strong |
| Put | 25200 | 196403 | 196271 | 27.0 | 25285 | 22.2 | 25173 | +102 | +4.8 | medium |
| Put | 25250 | 53111 | 53109 | 33.9 | 25309 | 72.3 | 25216 | +59 | -38.4 | medium |
| Put | 25300 | 69710 | 69680 | 39.1 | 25354 | 122.0 | 25261 | +14 | -82.9 | weak |
| Put | 25350 | 20793 | 20793 | 40.9 | 25375 | 172.4 | 25309 | -34 | -131.6 | weak |
| Put | 25400 | 36926 | 36903 | 76.2 | 25367 | 221.9 | 25324 | -49 | -145.8 | weak |
| Put | 25450 | 12326 | 12326 | 95.7 | 25380 | 271.8 | 25354 | -79 | -176.0 | weak |
| Put | 25500 | 46502 | 44541 | 159.0 | 25432 | 321.9 | 25341 | -66 | -162.9 | weak |
| Put | 25550 | 10856 | 10855 | 173.6 | 25423 | 374.1 | 25376 | -102 | -200.4 | weak |
| Put | 25600 | 11667 | 11570 | 216.0 | 25524 | 422.9 | 25384 | -109 | -206.9 | weak |
| Put | 25650 | 2535 | 2535 | 248.1 | 25454 | 470.9 | 25402 | -127 | -222.8 | weak |

## Strong vs weak writers, monthly 2027-01-25

Strongest call writers at 25500, strongest put writers at 25500; weakest call writers at -, weakest put writers at 26000. Covers 75% of near-money call OI and 66% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 24900 | 460 | 240 | 682.7 | 25258 | 662.0 | 25583 | +308 | +20.7 | strong |
| Call | 24950 | 68 | 49 | 625.9 | 25240 | 626.4 | 25576 | +301 | -0.5 | strong |
| Call | 25000 | 43380 | 26908 | 635.6 | 25282 | 586.3 | 25636 | +361 | +49.3 | strong |
| Call | 25050 | 199 | 120 | 636.5 | 25323 | 553.1 | 25687 | +412 | +83.4 | strong |
| Call | 25100 | 5728 | 5494 | 546.0 | 25255 | 524.0 | 25646 | +371 | +22.1 | strong |
| Call | 25150 | 558 | 528 | 499.6 | 25245 | 487.9 | 25650 | +375 | +11.7 | strong |
| Call | 25200 | 18612 | 17457 | 466.7 | 25243 | 458.0 | 25667 | +392 | +8.7 | strong |
| Call | 25250 | 11153 | 11079 | 491.9 | 25321 | 424.7 | 25742 | +467 | +67.2 | strong |
| Call | 25300 | 39370 | 37863 | 432.4 | 25281 | 403.9 | 25732 | +458 | +28.5 | strong |
| Call | 25350 | 2010 | 1934 | 413.4 | 25302 | 369.0 | 25763 | +489 | +44.4 | strong |
| Call | 25400 | 37968 | 36132 | 386.4 | 25292 | 345.0 | 25786 | +512 | +41.4 | strong |
| Call | 25450 | 1355 | 1237 | 381.1 | 25323 | 320.5 | 25831 | +556 | +60.6 | strong |
| Call | 25500 | 135922 | 113679 | 344.1 | 25298 | 293.1 | 25844 | +569 | +51.0 | strong |
| Call | 25550 | 15970 | 15587 | 335.6 | 25345 | 272.5 | 25886 | +611 | +63.1 | strong |
| Call | 25600 | 22181 | 18196 | 321.3 | 25344 | 250.0 | 25921 | +646 | +71.3 | strong |
| Call | 25650 | 978 | 621 | 263.6 | 25294 | 228.0 | 25914 | +639 | +35.6 | strong |
| Put | 24900 | 8925 | 4543 | 158.4 | 25318 | 150.4 | 24742 | +533 | +8.0 | strong |
| Put | 24950 | 742 | 468 | 165.6 | 25322 | 164.0 | 24784 | +490 | +1.6 | strong |
| Put | 25000 | 105576 | 58786 | 185.0 | 25286 | 174.3 | 24815 | +460 | +10.7 | strong |
| Put | 25050 | 373 | 229 | 201.9 | 25275 | 191.2 | 24848 | +427 | +10.8 | strong |
| Put | 25100 | 13084 | 9002 | 209.4 | 25315 | 209.6 | 24891 | +384 | -0.2 | strong |
| Put | 25150 | 3585 | 3385 | 240.4 | 25208 | 223.8 | 24910 | +365 | +16.7 | strong |
| Put | 25200 | 26947 | 21351 | 251.8 | 25258 | 244.8 | 24948 | +327 | +7.1 | strong |
| Put | 25250 | 11544 | 11174 | 238.8 | 25332 | 260.6 | 25011 | +264 | -21.8 | strong |
| Put | 25300 | 38210 | 33446 | 284.0 | 25279 | 283.6 | 25016 | +259 | +0.4 | strong |
| Put | 25350 | 1383 | 1065 | 290.4 | 25334 | 303.2 | 25060 | +215 | -12.9 | strong |
| Put | 25400 | 38249 | 33217 | 324.1 | 25295 | 330.0 | 25076 | +199 | -5.9 | strong |
| Put | 25450 | 880 | 625 | 335.9 | 25311 | 351.9 | 25114 | +161 | -16.0 | strong |
| Put | 25500 | 134816 | 97168 | 368.3 | 25308 | 376.9 | 25132 | +143 | -8.6 | strong |
| Put | 25550 | 15776 | 15464 | 345.1 | 25346 | 405.1 | 25205 | +70 | -60.0 | medium |
| Put | 25600 | 21959 | 18504 | 391.8 | 25356 | 427.7 | 25208 | +67 | -36.0 | medium |
| Put | 25650 | 677 | 411 | 407.9 | 25423 | 466.0 | 25242 | +33 | -58.0 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 75 | 64% | +0.23% | -0.44 to +1.38% | 67% of 3 | up |
| monthly | PCR flat · quiet OI · walls same · near call wall | 58 | 73% | +0.20% | -0.97 to +1.68% | 0% of 2 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 44 | 72% | +0.15% | -0.28 to +1.09% | 50% of 2 | up |
| weekly | PCR up · put writing · walls same · near call wall | 31 | 76% | +0.27% | -0.36 to +0.92% | 29% of 7 | up |
| weekly | PCR down · call writing · walls same · near put wall | 29 | 66% | +0.19% | -1.00 to +1.08% | 33% of 9 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 28 | 75% | +0.16% | -0.43 to +0.83% | 40% of 10 | up |
| weekly | PCR up · put writing · walls same · mid walls | 26 | 58% | +0.12% | -0.68 to +0.89% | 67% of 9 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · mid walls | 26 | 74% | +0.22% | -0.32 to +0.74% | 67% of 3 | up |
| monthly | PCR flat · put writing · walls same · mid walls | 26 | 72% | +0.21% | -0.67 to +1.02% | 67% of 3 | up |
| weekly | PCR up · put writing · walls same · near put wall | 26 | 69% | +0.14% | -0.61 to +1.21% | 50% of 10 | up |
| monthly | PCR up · quiet OI · walls same · mid walls | 24 | 67% | +0.19% | -0.39 to +0.91% | 67% of 3 | no clear direction |
| monthly | PCR down · quiet OI · walls same · mid walls | 23 | 84% | +0.32% | -0.57 to +0.86% | 50% of 2 | up |
| weekly | PCR down · unwinding · walls same · mid walls | 21 | 62% | +0.07% | -0.40 to +0.90% | 67% of 9 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 20 | 55% | +0.03% | -1.01 to +1.12% | 50% of 2 | no clear direction |
| weekly | PCR down · call writing · walls same · near call wall | 18 | 33% | +0.03% | -0.66 to +0.91% | 50% of 8 | no clear direction |
| monthly | PCR down · call writing · walls same · mid walls | 18 | 33% | -0.02% | -0.51 to +0.82% | 67% of 3 | no clear direction |
| weekly | PCR up · put writing · walls up · near put wall | 18 | 67% | +0.28% | -0.20 to +1.65% | 38% of 8 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 17 | 71% | +0.33% | -0.07 to +1.52% | 43% of 7 | no clear direction |
| monthly | PCR up · put and call writing · walls same · mid walls | 17 | 71% | +0.16% | -0.24 to +0.63% | 67% of 3 | no clear direction |
| weekly | PCR up · put and call writing · walls same · near put wall | 16 | 81% | +0.28% | -1.22 to +1.24% | 43% of 7 | up |
| weekly | PCR up · put and call writing · walls same · mid walls | 16 | 50% | +0.17% | -0.78 to +0.99% | 83% of 6 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 16 | 56% | +0.28% | -0.71 to +1.70% | 50% of 2 | no clear direction |
| monthly | PCR flat · put writing · walls same · near call wall | 15 | 62% | +0.27% | -0.50 to +1.56% | 0% of 2 | no clear direction |
| weekly | PCR flat · unwinding · walls same · mid walls | 15 | 85% | +0.16% | -0.14 to +0.69% | 67% of 6 | up |
| weekly | PCR down · unwinding · walls same · near put wall | 14 | 67% | +0.13% | -0.29 to +0.60% | 43% of 7 | no clear direction |
| weekly | PCR down · call writing · walls down · mid walls | 14 | 57% | +0.11% | -0.70 to +0.54% | 50% of 4 | no clear direction |
| monthly | PCR flat · put writing · walls same · near put wall | 14 | 75% | +0.11% | -0.83 to +0.98% | 0% of 2 | no clear direction |
| monthly | PCR flat · call writing · walls same · near put wall | 14 | 71% | +0.05% | -1.07 to +0.54% | 100% of 2 | no clear direction |
| monthly | PCR down · quiet OI · walls same · near call wall | 12 | 56% | -0.05% | -0.61 to +0.26% | 0% of 2 | too few (9/10) |
| weekly | PCR up · put writing · walls up · mid walls | 12 | 58% | +0.23% | -0.47 to +1.40% | 50% of 4 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near put wall | 12 | 42% | +0.04% | -0.89 to +1.17% | 50% of 4 | no clear direction |
| monthly | PCR up · quiet OI · walls same · near call wall | 11 | 82% | +0.20% | -0.49 to +0.62% | 0% of 2 | up |
| monthly | PCR up · put writing · walls same · near call wall | 11 | 50% | +0.18% | -0.40 to +0.93% | 50% of 2 | no clear direction |
| monthly | PCR down · put and call writing · walls same · mid walls | 11 | 73% | +0.23% | -0.24 to +1.13% | 67% of 3 | no clear direction |
| monthly | PCR flat · call writing · walls same · mid walls | 11 | 80% | +0.39% | -0.37 to +1.25% | 67% of 3 | no clear direction |
| weekly | PCR up · unwinding · walls same · mid walls | 11 | 90% | +0.32% | -0.05 to +1.06% | 67% of 6 | up |
| weekly | PCR flat · unwinding · walls same · near put wall | 10 | 75% | +0.21% | -0.11 to +0.90% | 40% of 5 | too few (8/10) |
| monthly | PCR up · put writing · walls same · mid walls | 10 | 70% | +0.38% | -0.29 to +0.85% | 33% of 3 | no clear direction |
| weekly | PCR down · call writing · walls down · near put wall | 10 | 70% | +0.21% | -0.51 to +0.73% | 50% of 4 | no clear direction |
| weekly | PCR down · call writing · walls down · near call wall | 9 | 67% | +0.43% | -0.35 to +1.68% | 80% of 5 | too few (9/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 9 | 67% | +0.08% | -0.99 to +1.17% | 40% of 5 | too few (9/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 9 | 83% | +0.11% | -0.52 to +0.66% | 80% of 5 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 9 | 56% | +0.05% | -0.83 to +0.75% | 75% of 4 | too few (9/10) |
| monthly | PCR up · quiet OI · walls same · near put wall | 9 | 75% | +0.10% | -0.29 to +0.48% | 50% of 2 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 9 | 78% | +0.21% | -0.16 to +0.62% | 50% of 4 | too few (9/10) |
| monthly | PCR down · call writing · walls same · near call wall | 9 | 71% | +0.22% | -0.78 to +1.18% | 33% of 3 | too few (7/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 9 | 78% | +0.51% | -1.02 to +1.82% | 43% of 7 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 9 | 71% | +0.23% | -0.14 to +0.91% | 0% of 1 | too few (7/10) |
| monthly | PCR down · quiet OI · walls same · near put wall | 8 | 57% | +0.03% | -0.37 to +0.57% | 0% of 2 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 8 | 50% | +0.23% | -1.11 to +1.69% | 40% of 5 | too few (8/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 8 | 71% | +0.12% | -0.08 to +0.39% | 33% of 6 | too few (7/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 8 | 62% | -0.14% | -0.96 to +0.40% | 0% of 2 | too few (8/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 8 | 38% | -0.02% | -0.74 to +0.62% | 33% of 3 | too few (8/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 7 | 33% | +0.07% | -0.29 to +0.76% | 33% of 3 | too few (6/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 7 | 71% | +0.02% | -0.52 to +0.30% | 33% of 3 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 7 | 29% | -0.20% | -0.77 to +0.99% | 67% of 3 | too few (7/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 7 | 57% | +0.27% | -0.57 to +1.65% | 0% of 2 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 7 | 43% | +0.08% | -0.37 to +0.53% | 50% of 4 | too few (7/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 7 | 86% | +0.16% | -0.34 to +0.59% | 0% of 5 | too few (7/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 7 | 75% | +0.20% | -0.02 to +0.37% | 75% of 4 | too few (4/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 7 | 57% | +0.09% | -0.32 to +0.68% | 57% of 7 | too few (7/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 6 | 50% | +0.01% | -0.33 to +0.41% | 67% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls down · near call wall | 6 | 83% | +0.57% | -0.42 to +1.56% | 50% of 4 | too few (6/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 6 |  |  |  | 100% of 5 | too few (0/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 6 | 100% | +0.54% | +0.47 to +0.61% | 67% of 3 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 6 | 50% | +0.09% | -0.20 to +0.33% | 50% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls down · near call wall | 6 | 75% | +0.33% | -0.01 to +1.22% | 67% of 3 | too few (4/10) |
| monthly | PCR up · call writing · walls same · mid walls | 6 | 50% | +0.12% | -0.19 to +0.49% | 67% of 3 | too few (4/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 6 | 100% | +0.22% | +0.06 to +0.59% | 50% of 2 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 67% | +0.18% | -0.10 to +0.59% | 50% of 2 | too few (6/10) |
| monthly | PCR down · put writing · walls same · mid walls | 6 | 67% | +0.11% | -0.20 to +0.50% | 33% of 3 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.17% | -0.57 to +0.78% | 20% of 5 | too few (6/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 6 | 67% | +0.26% | -0.18 to +0.56% | 50% of 4 | too few (6/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 5 | 0% | -0.23% | -0.61 to -0.05% | 100% of 2 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 25% | +0.15% | -0.11 to +0.81% | 100% of 2 | too few (4/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 5 | 80% | +0.29% | -0.14 to +0.54% | 33% of 3 | too few (5/10) |
| weekly | PCR up · put writing · walls down · mid walls | 5 | 100% | +0.37% | +0.12 to +0.65% | 75% of 4 | too few (5/10) |
| weekly | PCR flat · unwinding · walls down · near put wall | 5 | 75% | +0.22% | -0.05 to +0.82% | 0% of 1 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 5 | 67% | +0.16% | -0.09 to +0.50% | 100% of 3 | too few (3/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 5 | 75% | +0.11% | -0.19 to +0.32% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 5 | 60% | +0.21% | -0.63 to +0.83% | 67% of 3 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.41% | -0.31 to +0.85% | 33% of 3 | too few (5/10) |
| weekly | PCR flat · call writing · walls down · mid walls | 5 | 80% | +0.15% | -0.25 to +0.48% | 67% of 3 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 60% | -0.06% | -0.37 to +0.21% | 33% of 3 | too few (5/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 5 | 100% | +0.24% | +0.08 to +0.65% | 75% of 4 | too few (5/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 5 | 80% | +0.31% | -0.40 to +1.05% | 25% of 4 | too few (5/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 4 | 100% | +0.10% | +0.02 to +0.21% | 50% of 2 | too few (3/10) |
| monthly | PCR up · call writing · walls same · near call wall | 4 | 25% | -0.26% | -0.51 to +0.29% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 4 | 50% | +0.03% | -0.38 to +0.40% | 50% of 2 | too few (4/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 4 | 100% | +0.53% | +0.02 to +1.21% | 50% of 2 | too few (4/10) |
| weekly | PCR up · call writing · walls same · near call wall | 4 | 50% | -0.01% | -0.51 to +0.62% | 100% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 4 | 25% | +0.00% | -0.57 to +0.72% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · put writing · walls same · near put wall | 4 | 75% | +0.32% | -0.18 to +0.91% | 33% of 3 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 3 | 50% | -0.03% | -0.43 to +0.37% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 3 | 67% | -0.03% | -0.44 to +0.19% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · call writing · walls up · near put wall | 3 | 67% | +0.19% | -0.55 to +1.02% | 33% of 3 | too few (3/10) |
| weekly | PCR up · quiet OI · walls same · near put wall | 3 | 67% | -0.08% | -0.83 to +0.41% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put writing · walls same · near put wall | 3 | 100% | +0.16% | +0.04 to +0.25% | 33% of 3 | too few (3/10) |
| weekly | PCR down · put writing · walls same · mid walls | 3 | 33% | -0.01% | -0.08 to +0.11% | 67% of 3 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 3 | 100% | +0.35% | +0.17 to +0.65% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 3 | 67% | -0.09% | -1.22 to +0.65% | 0% of 2 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 100% | +1.01% | +0.17 to +1.86% | 0% of 2 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 3 | 100% | +0.11% | +0.04 to +0.23% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 3 | 67% | +0.12% | -0.31 to +0.52% | 0% of 2 | too few (3/10) |
| monthly | PCR down · unwinding · walls same · near call wall | 3 | 100% | +0.33% | +0.33 to +0.33% | 0% of 2 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 3 | 100% | +0.41% | +0.34 to +0.55% | 33% of 3 | too few (3/10) |
| weekly | PCR flat · quiet OI · walls same · near put wall | 3 | 100% | +0.37% | +0.04 to +0.72% | 33% of 3 | too few (3/10) |
| monthly | PCR up · call writing · walls same · near put wall | 3 | 100% | +0.30% | +0.18 to +0.48% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.14% | -0.49 to +0.34% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 3 | 67% | +0.06% | -0.19 to +0.23% |  | too few (3/10) |
| weekly | PCR down · call writing · walls up · near put wall | 3 | 67% | +0.13% | -0.39 to +0.52% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 3 | 50% | -0.04% | -0.28 to +0.20% | 67% of 3 | too few (2/10) |
| weekly | PCR up · call writing · walls down · mid walls | 3 | 67% | +0.18% | -0.61 to +0.64% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.38% | +0.14 to +0.63% | 0% of 2 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 100% | +0.30% | +0.29 to +0.31% | 100% of 2 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 2 | 100% | +0.14% | +0.14 to +0.14% | 0% of 2 | too few (1/10) |
| monthly | PCR down · call writing · walls up · near put wall | 2 | 100% | +0.14% | +0.04 to +0.25% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.03 to +0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 100% | +0.33% | +0.26 to +0.40% | 50% of 2 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 100% | +0.73% | +0.62 to +0.85% | 0% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 2 | 50% | -0.61% | -1.33 to +0.11% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.17% | +0.02 to +0.33% | 100% of 1 | too few (2/10) |
| weekly | PCR down · quiet OI · walls same · mid walls | 2 | 100% | +0.33% | +0.17 to +0.49% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 2 | 100% | +0.38% | +0.16 to +0.60% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · put writing · walls down · near call wall | 2 | 50% | -0.01% | -0.24 to +0.21% | 50% of 2 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 2 | 100% | +0.25% | +0.18 to +0.32% | 0% of 2 | too few (2/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 2 | 100% | +0.30% | +0.22 to +0.38% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 2 | 100% | +0.83% | +0.69 to +0.98% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 2 | 50% | +0.14% | -0.35 to +0.63% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls same · near call wall | 2 | 100% | +0.35% | +0.35 to +0.35% | 0% of 2 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +1.14% | +1.14 to +1.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near call wall | 2 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR flat · call writing · walls down · near put wall | 2 | 100% | +0.17% | +0.02 to +0.33% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · unwinding · walls down · near call wall | 2 | 100% | +0.30% | +0.30 to +0.30% | 50% of 2 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 2 | 50% | -0.57% | -1.32 to +0.18% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -1.13% | -1.13 to -1.13% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% | 100% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +1.21% | +1.21 to +1.21% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 100% | +0.90% | +0.90 to +0.90% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.23% | -0.23 to -0.23% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
| weekly | PCR down · quiet OI · walls up · mid walls | 1 | 100% | +0.18% | +0.18 to +0.18% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls up · mid walls | 1 | 100% | +0.78% | +0.78 to +0.78% | 100% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.61% | -0.61 to -0.61% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 0% | -0.16% | -0.16 to -0.16% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 100% | +0.59% | +0.59 to +0.59% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.59% | +0.59 to +0.59% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls up · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · quiet OI · walls down · near call wall | 1 | 0% | -0.14% | -0.14 to -0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · near put wall | 1 | 100% | +0.64% | +0.64 to +0.64% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls down · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near put wall | 1 | 0% | -0.29% | -0.29 to -0.29% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near call wall | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| weekly | PCR up · call writing · walls same · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.36% | -0.36 to -0.36% |  | too few (1/10) |
| weekly | PCR up · quiet OI · walls down · mid walls | 1 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · quiet OI · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR up · quiet OI · walls same · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.23% | +0.23 to +0.23% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls same · mid walls | 5 | 60% | +0.59% | -0.63 to +2.12% | 0% of 2 | too few (5/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 4 | 33% | +0.16% | -0.34 to +1.05% | 50% of 2 | too few (3/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 100% | +0.47% | +0.04 to +1.12% | 100% of 4 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.61 to +1.12% | 50% of 2 | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 3 | 67% | -0.35% | -1.75 to +0.44% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.73% | -0.39 to +2.40% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 3 | 0% | -0.23% | -0.34 to -0.12% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.50% | -1.75 to +0.79% | 100% of 3 | too few (3/10) |
| monthly | PCR down · put writing · walls up · mid walls | 2 | 0% | -0.50% | -0.98 to -0.02% | 0% of 2 | too few (2/10) |
| monthly | PCR down · put writing · walls same · mid walls | 2 | 100% | +0.45% | +0.25 to +0.65% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | +0.53% | -0.63 to +1.68% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 2 | 100% | +0.66% | +0.27 to +1.06% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.55% | +0.51 to +0.58% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 50% | -0.19% | -0.61 to +0.24% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · near put wall | 2 | 50% | +0.87% | -0.38 to +2.12% | 50% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.73% | -0.12 to +1.58% | 0% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 2 | 100% | +0.34% | +0.06 to +0.63% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls same · mid walls | 2 | 0% | -0.24% | -0.46 to -0.02% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.46% | -0.46 to -0.46% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.65% | -0.65 to -0.65% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 1 | 0% | -0.94% | -0.94 to -0.94% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 0% | -0.38% | -0.38 to -0.38% | 0% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 | 100% | +0.04% | +0.04 to +0.04% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -0.90% | -0.90 to -0.90% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +1.85% | +1.85 to +1.85% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.58% | +0.58 to +0.58% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.08% | -0.08 to -0.08% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +1.68% | +1.68 to +1.68% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.51% | +0.51 to +0.51% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.44% | +0.44 to +0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 100% | +0.68% | +0.68 to +0.68% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls same · near put wall | 1 | 100% | +1.06% | +1.06 to +1.06% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +1.14% | +1.14 to +1.14% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.38% | +0.38 to +0.38% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +1.58% | +1.58 to +1.58% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.96% | -0.96 to -0.96% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.90% | -0.90 to -0.90% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.39% | -0.39 to -0.39% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · near call wall | 1 | 0% | -0.65% | -0.65 to -0.65% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +0.84% | +0.84 to +0.84% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 100% | +0.63% | +0.63 to +0.63% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.98% | -0.98 to -0.98% | 100% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 414 | 60% | +0.11% | up |
| intraday | weekly | writers even · few weak writers | 221 | 62% | +0.13% | up |
| intraday | weekly | call writers stronger · few weak writers | 134 | 65% | +0.10% | up |
| intraday | monthly | writers even · weak calls | 106 | 71% | +0.12% | up |
| intraday | weekly | call writers stronger · weak puts | 91 | 77% | +0.29% | up |
| intraday | weekly | put writers stronger · weak calls | 88 | 71% | +0.26% | up |
| intraday | monthly | put writers stronger · weak calls | 63 | 85% | +0.57% | up |
| intraday | monthly | writers even · weak puts | 51 | 81% | +0.34% | up |
| intraday | weekly | put writers stronger · few weak writers | 47 | 82% | +0.34% | up |
| intraday | weekly | writers even · weak calls | 41 | 58% | +0.19% | no clear direction |
| intraday | weekly | writers even · weak puts | 39 | 68% | +0.17% | up |
| intraday | monthly | call writers stronger · weak puts | 26 | 96% | +0.37% | up |
| intraday | monthly | call writers stronger · few weak writers | 23 | 60% | +0.06% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 21 | 58% | +0.06% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 7 | 29% | -0.51% | too few (7/10) |
| intraday | weekly | call writers stronger · weak calls | 2 | 50% | +0.21% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides | 1 | 100% | +0.10% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides | 1 | 0% | -0.29% | too few (1/10) |
| day | monthly | writers even · few weak writers | 31 | 50% | +0.06% | no clear direction |
| day | weekly | writers even · few weak writers | 15 | 60% | +0.23% | no clear direction |
| day | weekly | put writers stronger · weak calls | 9 | 67% | +0.05% | too few (9/10) |
| day | monthly | writers even · weak calls | 8 | 62% | +0.34% | too few (8/10) |
| day | weekly | call writers stronger · few weak writers | 7 | 57% | +0.61% | too few (7/10) |
| day | weekly | writers even · weak calls | 5 | 50% | +0.44% | too few (4/10) |
| day | weekly | writers even · weak puts | 5 | 20% | -0.39% | too few (5/10) |
| day | monthly | put writers stronger · weak calls | 4 | 100% | +0.88% | too few (4/10) |
| day | weekly | call writers stronger · weak puts | 4 | 50% | +0.35% | too few (4/10) |
| day | monthly | call writers stronger · few weak writers | 3 | 33% | +0.31% | too few (3/10) |
| day | monthly | writers even · weak puts | 3 | 67% | +0.70% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 100% | +0.95% | too few (3/10) |
| day | weekly | writers even · weak on both sides | 2 | 50% | -0.43% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +0.24% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 136 | 58% | +0.12% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 124 | 47% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 81 | 52% | -0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 74 | 71% | +0.27% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 64 | 60% | +0.05% | no clear direction |
| intraday | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 57 | 78% | +0.39% | up |
| intraday | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 49 | 85% | +0.68% | up |
| intraday | monthly | writers even · weak calls · weekly bearish · 125m up | 45 | 93% | +0.31% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m up | 44 | 44% | -0.06% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 39 | 78% | +0.21% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m up | 38 | 79% | +0.23% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 37 | 61% | +0.14% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 37 | 79% | +0.17% | up |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 30 | 58% | +0.01% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 28 | 92% | +0.34% | up |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m up | 28 | 77% | +0.29% | up |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 24 | 83% | +0.27% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m down | 19 | 69% | +0.09% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m sideways | 19 | 37% | -0.11% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 18 | 94% | +0.28% | up |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 18 | 94% | +0.26% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 18 | 94% | +0.48% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m sideways | 17 | 88% | +0.14% | up |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 17 | 35% | -0.11% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 16 | 80% | +0.42% | up |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m down | 15 | 93% | +0.34% | up |
| intraday | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 14 | 83% | +0.16% | up |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 14 | 62% | +0.29% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 14 | 38% | -0.10% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 14 | 83% | +0.27% | up |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m up | 14 | 100% | +0.73% | up |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 13 | 33% | +0.03% | no clear direction |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m down | 12 | 100% | +0.55% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 12 | 91% | +0.33% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 12 | 92% | +0.38% | up |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 12 | 75% | +0.52% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 10 | 56% | +0.05% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 10 | 22% | -0.10% | too few (9/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m down | 9 | 88% | +0.37% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 8 | 88% | +0.33% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m sideways | 8 | 88% | +0.31% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 8 | 0% | -0.26% | too few (6/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m down | 7 | 100% | +0.29% | too few (7/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 6 | 0% | -0.34% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 6 | 50% | +0.02% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m up | 5 | 40% | +0.15% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m down | 5 | 50% | -0.20% | too few (4/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 4 | 67% | +0.09% | too few (3/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m down | 4 | 100% | +0.26% | too few (4/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.19% | too few (3/10) |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m sideways | 4 | 33% | -0.06% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m sideways | 4 | 100% | +0.22% | too few (4/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bearish · 125m down | 3 | 100% | +0.84% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 3 | 100% | +0.39% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly bearish · 125m sideways | 3 | 0% | -0.83% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 3 | 100% | +0.37% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bearish · 125m sideways | 2 | 100% | +0.39% | too few (2/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m sideways | 2 | 100% | +0.59% | too few (2/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 2 | 0% | -0.49% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m up | 2 | 0% | -0.16% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m sideways | 2 | 0% | -0.19% | too few (2/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 2 | 100% | +0.11% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 2 | 0% | -0.29% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly bullish · 125m down | 2 | 100% | +0.16% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m up | 2 | 0% | -0.27% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m sideways | 2 | 0% | -0.31% | too few (2/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.02% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -1.33% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m down | 1 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m down | 1 | 100% | +0.48% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 1 | 100% | +0.10% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.18% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.40% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides · weekly sideways · 125m up | 1 | 0% | -0.29% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak calls · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m down | 1 | 100% | +0.36% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m up | 1 | 100% | +0.91% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bullish · 125m sideways | 1 | 0% | -0.46% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 1 | 100% | +0.12% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 9 | 44% | +0.06% | too few (9/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 9 | 56% | -0.27% | too few (9/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 6 | 67% | -0.11% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 50% | +0.01% | too few (6/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m up | 4 | 75% | +0.75% | too few (4/10) |
| day | monthly | writers even · weak calls · weekly bearish · 125m up | 4 | 75% | +0.88% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.26% | too few (4/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m down | 3 | 33% | -0.08% | too few (3/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 3 | 67% | +0.47% | too few (3/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m up | 3 | 33% | -0.47% | too few (3/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 3 | 0% | -0.16% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 100% | +0.95% | too few (3/10) |
| day | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 3 | 67% | +0.37% | too few (3/10) |
| day | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 2 | 100% | +1.32% | too few (2/10) |
| day | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 2 | 100% | +0.45% | too few (2/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m down | 2 | 50% | +0.12% | too few (2/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.45% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m up | 2 | 100% | +1.73% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.66% | too few (2/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 0% | -0.77% | too few (2/10) |
| day | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.38% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.24% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.46% | too few (1/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.58% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.18% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 1 | 0% | -0.54% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.44% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m down | 1 | 0% | -0.39% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m up | 1 | 100% | +2.01% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | writers even · weak calls · weekly bullish · 125m sideways | 1 | 0% | -0.46% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 100% | +0.24% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m sideways | 1 | 0% | -0.96% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m up | 1 | 100% | +0.11% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly bearish · 125m down | 1 | 100% | +0.68% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly bearish · 125m up | 1 | 0% | -0.22% | too few (1/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 0% | -0.86% | too few (1/10) |

## How to read this
- A pattern is: near-money PCR change · where new OI near the money went · how the put and call walls (biggest OI strikes) moved · where spot sits between the walls.
- A pattern shows a lean only after 10 outcomes, and only when the 95% range of 'up after' sits fully above or below 50%. It points to a structure only after 20 outcomes.
- Every reading is also tagged with the Nifty trend at the time on the weekly chart (10 years of candles) and the 125-min chart, and each pattern is learned again within each trend pair, so a lean that only held in a bearish market shows up as such. The 25-min trend is shown for timing entries but does not split the learning.
- Credit spreads and condors are suggested only after 8+ expiries showed the real move smaller than the straddle priced in (or the walls holding 70%+ of the time); otherwise debit spreads.
- 30-minute patterns from one day move together, so trust a lean more once it has held across several weeks, not one busy day.
- Roughly: common 30-minute patterns reach 20 outcomes in 3 to 6 weeks, day patterns in 3 to 6 months, and the walls/expiry numbers need about 5 months of weekly expiries and a year of monthly ones.
- Walls held means every daily close stayed between the walls; an intraday breach that closed back inside counts as held.
