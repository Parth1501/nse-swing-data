# Nifty option chain pattern log
Updated 2026-12-29 11:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 1224 snapshots over 50 trading days
- 1360 patterns logged; 235 different patterns so far

## Latest read (2026-12-29 11:45:59)

Nifty trend: weekly **bullish**, 125-min **down**, 25-min (timing) **sideways**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-29 (weekly) | 0.2 | 25277 | 0.676 | 25300 | 25200 | 25400 | ±0.32% (25195-25358) | 7.52 |
| 2027-01-25 (monthly) | 27.2 | 25276 | 1.178 | 25500 | 25000 | 25500 | ±2.72% (24588-25964) | 12.49 |

- **Weekly, last 30 min**: `PCR down · call writing · walls down · mid walls`. Seen 13 times before; Nifty was up after it 62% of the time, average +0.12%. Too few outcomes (13/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 83 times before; Nifty was up after it 76% of the time, average +0.29%. History points to a bull call debit spread, ATM to about the call wall 25400.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 4 times before; Nifty was up after it 100% of the time, average +0.58%. Too few outcomes (4/20) to trade on.
- **Weekly, today vs previous day**: `PCR down · put and call writing · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 4 times before; Nifty was up after it 50% of the time, average +0.35%. Too few outcomes (4/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls same · mid walls`. Seen 21 times before; Nifty was up after it 72% of the time, average +0.20%. Too few outcomes (18/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 412 times before; Nifty was up after it 60% of the time, average +0.12%. History points to a bull call debit spread, ATM to about the call wall 25500.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 13 times before; Nifty was up after it 100% of the time, average +0.36%. Too few outcomes (13/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls same · mid walls`. Seen 5 times before; Nifty was up after it 60% of the time, average +0.59%. Too few outcomes (5/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 30 times before; Nifty was up after it 50% of the time, average +0.06%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-29

Strongest call writers at 25400, strongest put writers at 25150; weakest call writers at 25250, weakest put writers at 25300. Covers 99% of near-money call OI and 99% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 24900 | 1875 | 1647 | 475.9 | 25327 | 374.8 | 25376 | +99 | +101.2 | medium |
| Call | 24950 | 1332 | 1270 | 388.4 | 25299 | 326.1 | 25338 | +62 | +62.2 | medium |
| Call | 25000 | 28906 | 19024 | 512.2 | 25417 | 278.4 | 25512 | +235 | +233.8 | strong |
| Call | 25050 | 3767 | 3759 | 260.9 | 25279 | 228.2 | 25311 | +34 | +32.7 | weak |
| Call | 25100 | 19966 | 19843 | 210.3 | 25273 | 178.7 | 25310 | +34 | +31.6 | weak |
| Call | 25150 | 25357 | 25342 | 156.5 | 25280 | 132.2 | 25306 | +30 | +24.3 | weak |
| Call | 25200 | 130333 | 130187 | 117.9 | 25282 | 89.8 | 25318 | +41 | +28.2 | weak |
| Call | 25250 | 229893 | 229884 | 70.8 | 25288 | 53.1 | 25321 | +44 | +17.7 | weak |
| Call | 25300 | 553061 | 552979 | 57.4 | 25300 | 28.6 | 25357 | +81 | +28.9 | medium |
| Call | 25350 | 472090 | 472088 | 49.4 | 25333 | 14.3 | 25399 | +123 | +35.1 | strong |
| Call | 25400 | 670714 | 670530 | 50.3 | 25350 | 7.0 | 25450 | +174 | +43.3 | strong |
| Call | 25450 | 328074 | 328020 | 39.3 | 25366 | 3.6 | 25489 | +213 | +35.6 | strong |
| Call | 25500 | 501902 | 498028 | 50.7 | 25367 | 2.5 | 25551 | +274 | +48.2 | strong |
| Call | 25550 | 161994 | 161993 | 23.8 | 25366 | 1.8 | 25574 | +297 | +22.0 | strong |
| Call | 25600 | 254945 | 254713 | 41.8 | 25378 | 1.5 | 25642 | +365 | +40.3 | strong |
| Call | 25650 | 148402 | 148228 | 21.6 | 25347 | 1.3 | 25672 | +395 | +20.3 | strong |
| Put | 24900 | 89217 | 89088 | 12.5 | 25342 | 0.7 | 24887 | +389 | +11.9 | strong |
| Put | 24950 | 73073 | 72893 | 8.5 | 25356 | 0.8 | 24941 | +335 | +7.8 | strong |
| Put | 25000 | 263661 | 253121 | 26.2 | 25376 | 1.1 | 24974 | +303 | +25.1 | strong |
| Put | 25050 | 115382 | 115319 | 14.1 | 25326 | 1.4 | 25036 | +241 | +12.6 | strong |
| Put | 25100 | 217062 | 216368 | 15.5 | 25342 | 2.6 | 25085 | +192 | +12.9 | strong |
| Put | 25150 | 271050 | 271041 | 16.7 | 25323 | 5.2 | 25133 | +143 | +11.4 | strong |
| Put | 25200 | 408887 | 408435 | 31.6 | 25338 | 12.6 | 25168 | +108 | +19.0 | medium |
| Put | 25250 | 304521 | 304505 | 29.1 | 25348 | 27.2 | 25221 | +56 | +1.9 | medium |
| Put | 25300 | 341703 | 341545 | 34.9 | 25366 | 52.8 | 25265 | +12 | -17.9 | weak |
| Put | 25350 | 122225 | 122225 | 40.9 | 25375 | 88.5 | 25309 | -32 | -47.6 | weak |
| Put | 25400 | 104776 | 104706 | 67.7 | 25379 | 130.9 | 25332 | -56 | -63.2 | weak |
| Put | 25450 | 31633 | 31633 | 95.7 | 25380 | 177.9 | 25354 | -78 | -82.2 | weak |
| Put | 25500 | 79747 | 76385 | 159.0 | 25432 | 225.6 | 25341 | -64 | -66.6 | weak |
| Put | 25550 | 14278 | 14276 | 173.6 | 25423 | 276.4 | 25376 | -100 | -102.7 | weak |
| Put | 25600 | 18724 | 18568 | 216.0 | 25524 | 326.1 | 25384 | -107 | -110.1 | weak |
| Put | 25650 | 3617 | 3617 | 248.1 | 25454 | 376.6 | 25402 | -125 | -128.5 | weak |

## Strong vs weak writers, monthly 2027-01-25

Strongest call writers at 25500, strongest put writers at 25500; weakest call writers at -, weakest put writers at 26000. Covers 71% of near-money call OI and 61% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 24900 | 397 | 155 | 723.8 | 25301 | 670.0 | 25624 | +348 | +53.8 | strong |
| Call | 24950 | 48 | 27 | 653.3 | 25279 | 637.0 | 25603 | +327 | +16.4 | strong |
| Call | 25000 | 33985 | 17513 | 677.4 | 25332 | 600.0 | 25677 | +401 | +77.4 | strong |
| Call | 25050 | 191 | 109 | 652.3 | 25342 | 573.4 | 25702 | +426 | +78.9 | strong |
| Call | 25100 | 3277 | 3042 | 588.6 | 25309 | 531.0 | 25689 | +413 | +57.6 | strong |
| Call | 25150 | 271 | 240 | 543.6 | 25305 | 498.2 | 25694 | +418 | +45.4 | strong |
| Call | 25200 | 10441 | 9286 | 498.5 | 25292 | 470.0 | 25699 | +423 | +28.5 | strong |
| Call | 25250 | 11032 | 10958 | 493.6 | 25323 | 440.0 | 25744 | +468 | +53.6 | strong |
| Call | 25300 | 24819 | 23312 | 460.7 | 25316 | 409.2 | 25761 | +485 | +51.5 | strong |
| Call | 25350 | 2058 | 1979 | 414.8 | 25304 | 379.7 | 25765 | +489 | +35.0 | strong |
| Call | 25400 | 30712 | 28862 | 400.6 | 25312 | 353.8 | 25801 | +525 | +46.8 | strong |
| Call | 25450 | 1051 | 931 | 409.1 | 25363 | 325.0 | 25859 | +583 | +84.1 | strong |
| Call | 25500 | 118916 | 96459 | 357.3 | 25317 | 301.2 | 25857 | +581 | +56.1 | strong |
| Call | 25550 | 15935 | 15552 | 335.8 | 25346 | 277.8 | 25886 | +610 | +58.0 | strong |
| Call | 25600 | 21915 | 17911 | 323.1 | 25347 | 256.5 | 25923 | +647 | +66.6 | strong |
| Call | 25650 | 853 | 482 | 281.4 | 25332 | 227.9 | 25931 | +655 | +53.5 | strong |
| Put | 24900 | 8712 | 4251 | 158.4 | 25327 | 146.8 | 24742 | +534 | +11.6 | strong |
| Put | 24950 | 677 | 401 | 164.4 | 25342 | 160.4 | 24786 | +490 | +4.0 | strong |
| Put | 25000 | 91819 | 45029 | 183.5 | 25315 | 171.1 | 24816 | +460 | +12.5 | strong |
| Put | 25050 | 333 | 177 | 200.7 | 25309 | 188.9 | 24849 | +427 | +11.7 | strong |
| Put | 25100 | 11609 | 7409 | 206.1 | 25345 | 205.5 | 24894 | +382 | +0.6 | strong |
| Put | 25150 | 572 | 351 | 230.8 | 25313 | 220.0 | 24919 | +357 | +10.8 | strong |
| Put | 25200 | 18591 | 12995 | 244.8 | 25301 | 238.2 | 24955 | +321 | +6.7 | strong |
| Put | 25250 | 11779 | 11398 | 238.6 | 25333 | 257.1 | 25011 | +265 | -18.6 | strong |
| Put | 25300 | 27878 | 23114 | 276.5 | 25310 | 278.6 | 25023 | +253 | -2.1 | strong |
| Put | 25350 | 1327 | 1000 | 286.5 | 25348 | 301.1 | 25063 | +213 | -14.6 | strong |
| Put | 25400 | 30930 | 25877 | 317.4 | 25319 | 321.5 | 25083 | +193 | -4.1 | strong |
| Put | 25450 | 768 | 506 | 328.5 | 25334 | 346.0 | 25121 | +155 | -17.5 | strong |
| Put | 25500 | 128379 | 89512 | 364.1 | 25322 | 369.8 | 25136 | +140 | -5.7 | strong |
| Put | 25550 | 15836 | 15522 | 344.9 | 25347 | 396.5 | 25205 | +71 | -51.6 | medium |
| Put | 25600 | 22372 | 18826 | 391.0 | 25357 | 425.0 | 25209 | +67 | -34.0 | medium |
| Put | 25650 | 675 | 406 | 406.1 | 25429 | 453.6 | 25244 | +32 | -47.5 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 74 | 64% | +0.23% | -0.44 to +1.38% | 67% of 3 | up |
| monthly | PCR flat · quiet OI · walls same · near call wall | 58 | 73% | +0.20% | -0.97 to +1.68% | 0% of 2 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 44 | 72% | +0.15% | -0.28 to +1.09% | 50% of 2 | up |
| weekly | PCR up · put writing · walls same · near call wall | 31 | 76% | +0.27% | -0.36 to +0.92% | 29% of 7 | up |
| weekly | PCR down · call writing · walls same · near put wall | 29 | 66% | +0.19% | -1.00 to +1.08% | 33% of 9 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 28 | 75% | +0.16% | -0.43 to +0.83% | 40% of 10 | up |
| weekly | PCR up · put writing · walls same · mid walls | 26 | 58% | +0.12% | -0.68 to +0.89% | 67% of 9 | no clear direction |
| monthly | PCR flat · put writing · walls same · mid walls | 26 | 72% | +0.21% | -0.67 to +1.02% | 67% of 3 | up |
| weekly | PCR up · put writing · walls same · near put wall | 25 | 68% | +0.13% | -0.61 to +1.21% | 50% of 10 | no clear direction |
| monthly | PCR up · quiet OI · walls same · mid walls | 24 | 67% | +0.19% | -0.39 to +0.91% | 67% of 3 | no clear direction |
| monthly | PCR down · quiet OI · walls same · mid walls | 23 | 84% | +0.32% | -0.57 to +0.86% | 50% of 2 | up |
| monthly | PCR flat · put and call writing · walls same · mid walls | 22 | 72% | +0.20% | -0.32 to +0.74% | 67% of 3 | no clear direction |
| weekly | PCR down · unwinding · walls same · mid walls | 21 | 62% | +0.07% | -0.40 to +0.90% | 67% of 9 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 20 | 55% | +0.03% | -1.01 to +1.12% | 50% of 2 | no clear direction |
| weekly | PCR down · call writing · walls same · near call wall | 18 | 33% | +0.03% | -0.66 to +0.91% | 50% of 8 | no clear direction |
| monthly | PCR down · call writing · walls same · mid walls | 17 | 33% | -0.02% | -0.51 to +0.82% | 67% of 3 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 17 | 71% | +0.33% | -0.07 to +1.52% | 43% of 7 | no clear direction |
| weekly | PCR up · put writing · walls up · near put wall | 17 | 65% | +0.28% | -0.20 to +1.65% | 38% of 8 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 16 | 56% | +0.28% | -0.71 to +1.70% | 50% of 2 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 16 | 50% | +0.17% | -0.78 to +0.99% | 83% of 6 | no clear direction |
| weekly | PCR up · put and call writing · walls same · near put wall | 16 | 81% | +0.28% | -1.22 to +1.24% | 43% of 7 | up |
| monthly | PCR up · put and call writing · walls same · mid walls | 16 | 69% | +0.17% | -0.24 to +0.63% | 67% of 3 | no clear direction |
| weekly | PCR flat · unwinding · walls same · mid walls | 15 | 85% | +0.16% | -0.14 to +0.69% | 67% of 6 | up |
| monthly | PCR flat · put writing · walls same · near call wall | 15 | 62% | +0.27% | -0.50 to +1.56% | 0% of 2 | no clear direction |
| weekly | PCR down · call writing · walls down · mid walls | 14 | 62% | +0.12% | -0.70 to +0.54% | 50% of 4 | no clear direction |
| weekly | PCR down · unwinding · walls same · near put wall | 14 | 67% | +0.13% | -0.29 to +0.60% | 43% of 7 | no clear direction |
| monthly | PCR flat · call writing · walls same · near put wall | 14 | 71% | +0.05% | -1.07 to +0.54% | 100% of 2 | no clear direction |
| monthly | PCR flat · put writing · walls same · near put wall | 14 | 75% | +0.11% | -0.83 to +0.98% | 0% of 2 | no clear direction |
| monthly | PCR down · quiet OI · walls same · near call wall | 12 | 56% | -0.05% | -0.61 to +0.26% | 0% of 2 | too few (9/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 12 | 42% | +0.04% | -0.89 to +1.17% | 50% of 4 | no clear direction |
| weekly | PCR up · put writing · walls up · mid walls | 12 | 58% | +0.23% | -0.47 to +1.40% | 50% of 4 | no clear direction |
| monthly | PCR up · put writing · walls same · near call wall | 11 | 50% | +0.18% | -0.40 to +0.93% | 50% of 2 | no clear direction |
| monthly | PCR up · quiet OI · walls same · near call wall | 11 | 82% | +0.20% | -0.49 to +0.62% | 0% of 2 | up |
| monthly | PCR down · put and call writing · walls same · mid walls | 11 | 73% | +0.23% | -0.24 to +1.13% | 67% of 3 | no clear direction |
| weekly | PCR flat · unwinding · walls same · near put wall | 10 | 75% | +0.21% | -0.11 to +0.90% | 40% of 5 | too few (8/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 10 | 89% | +0.31% | -0.05 to +1.06% | 67% of 6 | too few (9/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 10 | 78% | +0.39% | -0.37 to +1.25% | 67% of 3 | too few (9/10) |
| monthly | PCR up · put writing · walls same · mid walls | 10 | 70% | +0.38% | -0.29 to +0.85% | 33% of 3 | no clear direction |
| monthly | PCR down · call writing · walls same · near call wall | 9 | 71% | +0.22% | -0.78 to +1.18% | 33% of 3 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 9 | 56% | +0.05% | -0.83 to +0.75% | 75% of 4 | too few (9/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 9 | 78% | +0.21% | -0.16 to +0.62% | 50% of 4 | too few (9/10) |
| weekly | PCR down · call writing · walls down · near put wall | 9 | 67% | +0.20% | -0.51 to +0.73% | 50% of 4 | too few (9/10) |
| weekly | PCR down · call writing · walls down · near call wall | 9 | 67% | +0.43% | -0.35 to +1.68% | 80% of 5 | too few (9/10) |
| monthly | PCR up · quiet OI · walls same · near put wall | 9 | 75% | +0.10% | -0.29 to +0.48% | 50% of 2 | too few (8/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 9 | 83% | +0.11% | -0.52 to +0.66% | 80% of 5 | too few (6/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 9 | 78% | +0.51% | -1.02 to +1.82% | 43% of 7 | too few (9/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 9 | 67% | +0.08% | -0.99 to +1.17% | 40% of 5 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 9 | 71% | +0.23% | -0.14 to +0.91% | 0% of 1 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 8 | 50% | +0.23% | -1.11 to +1.69% | 40% of 5 | too few (8/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 8 | 71% | +0.12% | -0.08 to +0.39% | 33% of 6 | too few (7/10) |
| monthly | PCR down · quiet OI · walls same · near put wall | 8 | 57% | +0.03% | -0.37 to +0.57% | 0% of 2 | too few (7/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 8 | 38% | -0.02% | -0.74 to +0.62% | 33% of 3 | too few (8/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 8 | 62% | -0.14% | -0.96 to +0.40% | 0% of 2 | too few (8/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 7 | 57% | +0.27% | -0.57 to +1.65% | 0% of 2 | too few (7/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 7 | 71% | +0.02% | -0.52 to +0.30% | 33% of 3 | too few (7/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 7 | 33% | +0.07% | -0.29 to +0.76% | 33% of 3 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 7 | 43% | +0.08% | -0.37 to +0.53% | 50% of 4 | too few (7/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 7 | 86% | +0.16% | -0.34 to +0.59% | 0% of 5 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 7 | 29% | -0.20% | -0.77 to +0.99% | 67% of 3 | too few (7/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 7 | 57% | +0.09% | -0.32 to +0.68% | 57% of 7 | too few (7/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 7 | 75% | +0.20% | -0.02 to +0.37% | 75% of 4 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.17% | -0.57 to +0.78% | 20% of 5 | too few (6/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 6 |  |  |  | 100% of 5 | too few (0/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 6 | 100% | +0.54% | +0.47 to +0.61% | 67% of 3 | too few (3/10) |
| monthly | PCR up · call writing · walls same · mid walls | 6 | 50% | +0.12% | -0.19 to +0.49% | 67% of 3 | too few (4/10) |
| weekly | PCR down · unwinding · walls down · near call wall | 6 | 75% | +0.33% | -0.01 to +1.22% | 67% of 3 | too few (4/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 6 | 100% | +0.22% | +0.06 to +0.59% | 50% of 2 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 67% | +0.18% | -0.10 to +0.59% | 50% of 2 | too few (6/10) |
| monthly | PCR down · put writing · walls same · mid walls | 6 | 67% | +0.11% | -0.20 to +0.50% | 33% of 3 | too few (6/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 6 | 50% | +0.09% | -0.20 to +0.33% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls down · near call wall | 6 | 83% | +0.57% | -0.42 to +1.56% | 50% of 4 | too few (6/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 6 | 67% | +0.26% | -0.18 to +0.56% | 50% of 4 | too few (6/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 25% | +0.15% | -0.11 to +0.81% | 100% of 2 | too few (4/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 5 | 80% | +0.29% | -0.14 to +0.54% | 33% of 3 | too few (5/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 5 | 75% | +0.11% | -0.19 to +0.32% | 0% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 60% | -0.06% | -0.37 to +0.21% | 33% of 3 | too few (5/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 5 | 67% | +0.16% | -0.09 to +0.50% | 100% of 3 | too few (3/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 5 | 33% | -0.12% | -0.33 to +0.03% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · unwinding · walls down · near put wall | 5 | 75% | +0.22% | -0.05 to +0.82% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 5 | 60% | +0.21% | -0.63 to +0.83% | 67% of 3 | too few (5/10) |
| weekly | PCR flat · call writing · walls down · mid walls | 5 | 80% | +0.15% | -0.25 to +0.48% | 67% of 3 | too few (5/10) |
| weekly | PCR up · put writing · walls down · mid walls | 5 | 100% | +0.37% | +0.12 to +0.65% | 75% of 4 | too few (5/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 5 | 100% | +0.24% | +0.08 to +0.65% | 75% of 4 | too few (5/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 5 | 80% | +0.31% | -0.40 to +1.05% | 25% of 4 | too few (5/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 5 | 0% | -0.23% | -0.61 to -0.05% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.41% | -0.31 to +0.85% | 33% of 3 | too few (5/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 4 | 50% | +0.03% | -0.38 to +0.40% | 50% of 2 | too few (4/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 4 | 100% | +0.53% | +0.02 to +1.21% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 4 | 25% | +0.00% | -0.57 to +0.72% | 50% of 2 | too few (4/10) |
| weekly | PCR up · call writing · walls same · near call wall | 4 | 50% | -0.01% | -0.51 to +0.62% | 100% of 3 | too few (4/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 4 | 100% | +0.10% | +0.02 to +0.21% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · near put wall | 4 | 75% | +0.32% | -0.18 to +0.91% | 33% of 3 | too few (4/10) |
| monthly | PCR up · call writing · walls same · near call wall | 4 | 25% | -0.26% | -0.51 to +0.29% | 33% of 3 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 3 | 50% | -0.03% | -0.43 to +0.37% | 0% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls down · mid walls | 3 | 67% | +0.18% | -0.61 to +0.64% | 50% of 2 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 3 | 67% | -0.03% | -0.44 to +0.19% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put writing · walls same · near put wall | 3 | 100% | +0.16% | +0.04 to +0.25% | 33% of 3 | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 3 | 67% | -0.09% | -1.22 to +0.65% | 0% of 2 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 3 | 100% | +0.35% | +0.17 to +0.65% | 50% of 2 | too few (3/10) |
| monthly | PCR up · call writing · walls same · near put wall | 3 | 100% | +0.30% | +0.18 to +0.48% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 3 | 100% | +0.11% | +0.04 to +0.23% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 3 | 67% | +0.12% | -0.31 to +0.52% | 0% of 2 | too few (3/10) |
| monthly | PCR down · unwinding · walls same · near call wall | 3 | 100% | +0.33% | +0.33 to +0.33% | 0% of 2 | too few (1/10) |
| weekly | PCR up · quiet OI · walls same · near put wall | 3 | 67% | -0.08% | -0.83 to +0.41% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 3 | 100% | +0.41% | +0.34 to +0.55% | 33% of 3 | too few (3/10) |
| weekly | PCR flat · quiet OI · walls same · near put wall | 3 | 100% | +0.37% | +0.04 to +0.72% | 33% of 3 | too few (3/10) |
| weekly | PCR flat · call writing · walls up · near put wall | 3 | 67% | +0.19% | -0.55 to +1.02% | 33% of 3 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 3 | 67% | +0.06% | -0.19 to +0.23% |  | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.14% | -0.49 to +0.34% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put writing · walls same · mid walls | 3 | 33% | -0.01% | -0.08 to +0.11% | 67% of 3 | too few (3/10) |
| weekly | PCR down · call writing · walls up · near put wall | 3 | 67% | +0.13% | -0.39 to +0.52% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 3 | 50% | -0.04% | -0.28 to +0.20% | 67% of 3 | too few (2/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 100% | +1.01% | +0.17 to +1.86% | 0% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +1.14% | +1.14 to +1.14% | 0% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · near put wall | 2 | 100% | +0.14% | +0.04 to +0.25% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.03 to +0.03% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.38% | +0.14 to +0.63% | 0% of 2 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 2 | 100% | +0.83% | +0.69 to +0.98% | 0% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 100% | +0.33% | +0.26 to +0.40% | 50% of 2 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 2 | 50% | -0.61% | -1.33 to +0.11% | 100% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.17% | +0.02 to +0.33% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 100% | +0.73% | +0.62 to +0.85% | 0% of 2 | too few (2/10) |
| weekly | PCR down · quiet OI · walls same · mid walls | 2 | 100% | +0.33% | +0.17 to +0.49% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 2 | 100% | +0.38% | +0.16 to +0.60% | 100% of 2 | too few (2/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 2 | 100% | +0.30% | +0.22 to +0.38% | 0% of 1 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 2 | 100% | +0.14% | +0.14 to +0.14% | 0% of 2 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 2 | 100% | +0.25% | +0.18 to +0.32% | 0% of 2 | too few (2/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 2 | 50% | +0.14% | -0.35 to +0.63% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls same · near call wall | 2 | 100% | +0.35% | +0.35 to +0.35% | 0% of 2 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 2 | 50% | -0.57% | -1.32 to +0.18% | 0% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 100% | +0.30% | +0.29 to +0.31% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls down · near call wall | 2 | 100% | +0.30% | +0.30 to +0.30% | 50% of 2 | too few (1/10) |
| weekly | PCR flat · put writing · walls down · near call wall | 2 | 50% | -0.01% | -0.24 to +0.21% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -1.13% | -1.13 to -1.13% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% | 100% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +1.21% | +1.21 to +1.21% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 100% | +0.90% | +0.90 to +0.90% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.23% | -0.23 to -0.23% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · quiet OI · walls up · mid walls | 1 | 100% | +0.18% | +0.18 to +0.18% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls up · mid walls | 1 | 100% | +0.78% | +0.78 to +0.78% | 100% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.61% | -0.61 to -0.61% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.59% | +0.59 to +0.59% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 100% | +0.59% | +0.59 to +0.59% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 0% | -0.16% | -0.16 to -0.16% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls up · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls down · near call wall | 1 | 0% | -0.14% | -0.14 to -0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · near put wall | 1 | 100% | +0.64% | +0.64 to +0.64% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls down · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near call wall | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near put wall | 1 | 0% | -0.29% | -0.29 to -0.29% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.35% | -0.35 to -0.35% |  | too few (1/10) |
| weekly | PCR up · quiet OI · walls down · mid walls | 1 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · quiet OI · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR up · quiet OI · walls same · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.23% | +0.23 to +0.23% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls same · mid walls | 6 | 60% | +0.59% | -0.63 to +2.12% | 0% of 2 | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 100% | +0.47% | +0.04 to +1.12% | 100% of 4 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.61 to +1.12% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 33% | +0.16% | -0.34 to +1.05% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.73% | -0.39 to +2.40% | 0% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.50% | -1.75 to +0.79% | 100% of 3 | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 3 | 67% | -0.35% | -1.75 to +0.44% | 0% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.73% | -0.12 to +1.58% | 0% of 2 | too few (2/10) |
| monthly | PCR down · put writing · walls same · mid walls | 2 | 100% | +0.45% | +0.25 to +0.65% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put writing · walls up · mid walls | 2 | 0% | -0.50% | -0.98 to -0.02% | 0% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 2 | 100% | +0.34% | +0.06 to +0.63% | 0% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls same · near call wall | 2 | 0% | -0.23% | -0.34 to -0.12% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 2 | 100% | +0.66% | +0.27 to +1.06% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.55% | +0.51 to +0.58% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 50% | -0.19% | -0.61 to +0.24% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · near put wall | 2 | 50% | +0.87% | -0.38 to +2.12% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | +0.53% | -0.63 to +1.68% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls same · mid walls | 2 | 0% | -0.23% | -0.45 to -0.02% | 100% of 2 | too few (2/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +1.68% | +1.68 to +1.68% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.65% | -0.65 to -0.65% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 1 | 0% | -0.94% | -0.94 to -0.94% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 0% | -0.38% | -0.38 to -0.38% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.45% | -0.45 to -0.45% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 | 100% | +0.04% | +0.04 to +0.04% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls same · near put wall | 1 | 100% | +1.06% | +1.06 to +1.06% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -0.90% | -0.90 to -0.90% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +1.85% | +1.85 to +1.85% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.58% | +0.58 to +0.58% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.08% | -0.08 to -0.08% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.51% | +0.51 to +0.51% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.44% | +0.44 to +0.44% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 100% | +0.68% | +0.68 to +0.68% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 0% of 1 | too few (1/10) |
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
| intraday | monthly | writers even · few weak writers | 413 | 60% | +0.12% | up |
| intraday | weekly | writers even · few weak writers | 221 | 62% | +0.13% | up |
| intraday | weekly | call writers stronger · few weak writers | 134 | 65% | +0.10% | up |
| intraday | monthly | writers even · weak calls | 106 | 71% | +0.12% | up |
| intraday | weekly | put writers stronger · weak calls | 88 | 71% | +0.26% | up |
| intraday | weekly | call writers stronger · weak puts | 84 | 76% | +0.29% | up |
| intraday | monthly | put writers stronger · weak calls | 63 | 85% | +0.57% | up |
| intraday | monthly | writers even · weak puts | 51 | 81% | +0.34% | up |
| intraday | weekly | put writers stronger · few weak writers | 47 | 82% | +0.34% | up |
| intraday | weekly | writers even · weak calls | 40 | 58% | +0.19% | no clear direction |
| intraday | weekly | writers even · weak puts | 39 | 68% | +0.17% | up |
| intraday | monthly | call writers stronger · weak puts | 23 | 95% | +0.37% | up |
| intraday | weekly | writers even · weak on both sides | 21 | 58% | +0.06% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers | 19 | 50% | +0.01% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 7 | 29% | -0.51% | too few (7/10) |
| intraday | weekly | call writers stronger · weak calls | 2 | 50% | +0.21% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides | 1 | 100% | +0.10% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides | 1 | 0% | -0.29% | too few (1/10) |
| day | monthly | writers even · few weak writers | 31 | 50% | +0.06% | no clear direction |
| day | weekly | writers even · few weak writers | 15 | 60% | +0.23% | no clear direction |
| day | weekly | put writers stronger · weak calls | 9 | 67% | +0.05% | too few (9/10) |
| day | monthly | writers even · weak calls | 8 | 62% | +0.34% | too few (8/10) |
| day | weekly | call writers stronger · few weak writers | 7 | 57% | +0.61% | too few (7/10) |
| day | weekly | call writers stronger · weak puts | 5 | 50% | +0.35% | too few (4/10) |
| day | weekly | writers even · weak puts | 5 | 20% | -0.39% | too few (5/10) |
| day | monthly | put writers stronger · weak calls | 4 | 100% | +0.88% | too few (4/10) |
| day | weekly | writers even · weak calls | 4 | 50% | +0.45% | too few (4/10) |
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
| intraday | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 14 | 83% | +0.16% | up |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m down | 14 | 100% | +0.36% | up |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 14 | 62% | +0.29% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 14 | 38% | -0.10% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 14 | 83% | +0.27% | up |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m up | 14 | 100% | +0.73% | up |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 13 | 33% | +0.03% | no clear direction |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m down | 12 | 100% | +0.55% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 12 | 91% | +0.33% | up |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 12 | 75% | +0.52% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 10 | 56% | +0.05% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 10 | 22% | -0.10% | too few (9/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m down | 9 | 88% | +0.37% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 8 | 88% | +0.33% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m sideways | 8 | 88% | +0.31% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 8 | 0% | -0.26% | too few (6/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m down | 7 | 100% | +0.29% | too few (7/10) |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 6 | 0% | -0.33% | too few (5/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 6 | 50% | +0.02% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m up | 5 | 40% | +0.15% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 5 | 100% | +0.58% | too few (4/10) |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m down | 5 | 50% | -0.20% | too few (4/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 4 | 67% | +0.09% | too few (3/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.19% | too few (3/10) |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m sideways | 4 | 33% | -0.06% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m sideways | 4 | 100% | +0.22% | too few (4/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bearish · 125m down | 3 | 100% | +0.84% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly bearish · 125m sideways | 3 | 0% | -0.83% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 67% | +0.09% | too few (3/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 3 | 100% | +0.37% | too few (2/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bearish · 125m sideways | 2 | 100% | +0.39% | too few (2/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m sideways | 2 | 100% | +0.59% | too few (2/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 2 | 0% | -0.49% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m up | 2 | 0% | -0.16% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m sideways | 2 | 0% | -0.18% | too few (2/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 2 | 100% | +0.11% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 2 | 0% | -0.29% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly bullish · 125m down | 2 | 100% | +0.16% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m up | 2 | 0% | -0.27% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m sideways | 2 | 0% | -0.30% | too few (2/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.02% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -1.33% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m down | 1 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m down | 1 | 100% | +0.48% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 1 | 100% | +0.10% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.18% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.40% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides · weekly sideways · 125m up | 1 | 0% | -0.29% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m down | 1 | 100% | +0.36% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m up | 1 | 100% | +0.91% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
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
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.58% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.18% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 1 | 0% | -0.54% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.44% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m down | 1 | 0% | -0.39% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m up | 1 | 100% | +2.01% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bullish · 125m sideways | 1 | 0% | -0.45% | too few (1/10) |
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
