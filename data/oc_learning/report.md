# Nifty option chain pattern log
Updated 2026-12-23 15:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 1169 snapshots over 47 trading days
- 1292 patterns logged; 230 different patterns so far

## Latest read (2026-12-23 15:45:00)

Nifty trend: weekly **sideways**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-29 (weekly) | 6.0 | 25526 | 0.884 | 25500 | 25500 | 26000 | ±1.02% (25266-25786) | 10.04 |
| 2027-01-25 (monthly) | 33.0 | 25526 | 1.405 | 25800 | 25000 | 26000 | ±3.03% (24752-26300) | 12.53 |

- **Weekly, last 30 min**: `PCR down · unwinding · walls up · near put wall`. Seen 6 times before; Nifty was up after it 75% of the time, average +0.20%. Too few outcomes (4/20) to trade on.
  - Writers: `writers even · weak on both sides`. Seen 17 times before; Nifty was up after it 56% of the time, average +0.08%. Too few outcomes (16/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls up · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · weak on both sides`. Seen 1 times before; Nifty was up after it 100% of the time, average +0.11%. Too few outcomes (1/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR down · quiet OI · walls same · mid walls`. Seen 21 times before; Nifty was up after it 83% of the time, average +0.32%. Too few outcomes (18/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 378 times before; Nifty was up after it 60% of the time, average +0.12%. History points to a bull call debit spread, ATM to about the call wall 26000.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 130 times before; Nifty was up after it 61% of the time, average +0.14%. History points to a bull call debit spread, ATM to about the call wall 26000.
- **Monthly, today vs previous day**: `-`. No pattern yet (needs an earlier snapshot to compare with).
  - Writers: `writers even · few weak writers`. Seen 27 times before; Nifty was up after it 52% of the time, average +0.10%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly sideways · 125m sideways`: Seen 8 times before; Nifty was up after it 50% of the time, average +0.19%. Too few outcomes (8/20) to trade on.

## Strong vs weak writers, weekly 2026-12-29

Strongest call writers at 26000, strongest put writers at 25500; weakest call writers at 25400, weakest put writers at 26000. Covers 96% of near-money call OI and 95% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25150 | 2204 | 2178 | 322.9 | 25376 | 393.0 | 25473 | -53 | -70.0 | weak |
| Call | 25200 | 13041 | 11780 | 325.3 | 25382 | 347.0 | 25525 | -1 | -21.7 | weak |
| Call | 25250 | 14236 | 14199 | 226.5 | 25320 | 308.4 | 25477 | -49 | -81.9 | weak |
| Call | 25300 | 39123 | 38527 | 215.2 | 25352 | 270.0 | 25515 | -11 | -54.8 | weak |
| Call | 25350 | 15589 | 15579 | 176.4 | 25372 | 232.9 | 25526 | +0 | -56.5 | weak |
| Call | 25400 | 103705 | 103204 | 177.6 | 25400 | 197.5 | 25578 | +52 | -19.9 | weak |
| Call | 25450 | 40574 | 40535 | 149.8 | 25424 | 166.0 | 25600 | +74 | -16.2 | medium |
| Call | 25500 | 198865 | 190258 | 174.3 | 25436 | 137.3 | 25674 | +148 | +37.0 | strong |
| Call | 25550 | 55454 | 55450 | 128.4 | 25446 | 113.4 | 25678 | +152 | +15.0 | strong |
| Call | 25600 | 110714 | 110239 | 146.9 | 25478 | 90.2 | 25747 | +221 | +56.8 | strong |
| Call | 25650 | 36832 | 36826 | 89.5 | 25444 | 71.2 | 25739 | +213 | +18.2 | strong |
| Call | 25700 | 144847 | 144713 | 112.7 | 25490 | 55.4 | 25813 | +287 | +57.3 | strong |
| Call | 25750 | 38388 | 38356 | 79.6 | 25450 | 43.0 | 25830 | +304 | +36.6 | strong |
| Call | 25800 | 118193 | 117872 | 131.0 | 25550 | 32.2 | 25931 | +405 | +98.7 | strong |
| Call | 25850 | 34974 | 34950 | 65.0 | 25483 | 24.6 | 25915 | +389 | +40.4 | strong |
| Call | 25900 | 102703 | 102527 | 97.3 | 25508 | 18.2 | 25997 | +471 | +79.1 | strong |
| Put | 25150 | 19032 | 19007 | 53.8 | 25464 | 28.2 | 25096 | +430 | +25.6 | strong |
| Put | 25200 | 84812 | 83594 | 73.1 | 25505 | 35.6 | 25127 | +399 | +37.5 | strong |
| Put | 25250 | 42634 | 42557 | 85.4 | 25421 | 43.9 | 25165 | +361 | +41.6 | strong |
| Put | 25300 | 110294 | 108864 | 105.4 | 25436 | 54.9 | 25195 | +331 | +50.6 | strong |
| Put | 25350 | 47896 | 47877 | 109.9 | 25428 | 68.2 | 25240 | +286 | +41.7 | strong |
| Put | 25400 | 148620 | 147288 | 123.4 | 25460 | 82.6 | 25277 | +249 | +40.8 | strong |
| Put | 25450 | 51422 | 51409 | 131.5 | 25448 | 101.8 | 25318 | +208 | +29.7 | strong |
| Put | 25500 | 183980 | 165647 | 196.0 | 25514 | 122.9 | 25304 | +222 | +73.1 | strong |
| Put | 25550 | 27810 | 27798 | 160.8 | 25532 | 146.8 | 25389 | +137 | +14.0 | strong |
| Put | 25600 | 56214 | 55559 | 216.4 | 25578 | 173.4 | 25384 | +142 | +42.9 | strong |
| Put | 25650 | 7543 | 7541 | 224.7 | 25539 | 206.5 | 25425 | +101 | +18.2 | medium |
| Put | 25700 | 49577 | 49478 | 243.1 | 25669 | 240.8 | 25457 | +69 | +2.3 | medium |
| Put | 25750 | 5442 | 5436 | 265.4 | 25637 | 278.1 | 25485 | +41 | -12.8 | weak |
| Put | 25800 | 54344 | 54131 | 305.0 | 25710 | 317.9 | 25495 | +31 | -12.9 | weak |
| Put | 25850 | 3414 | 3389 | 272.3 | 25762 | 358.2 | 25578 | -52 | -85.9 | weak |
| Put | 25900 | 21564 | 21509 | 334.7 | 25802 | 397.7 | 25565 | -39 | -63.0 | weak |

## Strong vs weak writers, monthly 2027-01-25

Strongest call writers at 25500, strongest put writers at 25000; weakest call writers at -, weakest put writers at 26200. Covers 12% of near-money call OI and 10% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25150 | 76 | 40 | 625.3 | 25359 | 705.9 | 25775 | +249 | -80.5 | strong |
| Call | 25200 | 1408 | 180 | 617.7 | 25406 | 679.0 | 25818 | +292 | -61.4 | strong |
| Call | 25250 | 108 | 3 | 591.4 | 25384 | 639.9 | 25841 | +315 | -48.5 | strong |
| Call | 25300 | 2208 | 637 | 575.0 | 25425 | 612.8 | 25875 | +349 | -37.8 | strong |
| Call | 25350 | 177 | 54 | 499.3 | 25353 | 575.5 | 25849 | +323 | -76.2 | strong |
| Call | 25400 | 2718 | 694 | 498.8 | 25398 | 544.0 | 25899 | +373 | -45.2 | strong |
| Call | 25450 | 796 | 571 | 495.6 | 25472 | 514.5 | 25946 | +420 | -18.9 | strong |
| Call | 25500 | 27471 | 4816 | 449.3 | 25414 | 482.9 | 25949 | +423 | -33.6 | strong |
| Call | 25550 | 485 | 59 | 421.3 | 25432 | 453.5 | 25971 | +445 | -32.2 | strong |
| Call | 25600 | 6171 | 1645 | 397.7 | 25415 | 425.0 | 25998 | +472 | -27.3 | strong |
| Call | 25650 | 628 | 56 | 375.9 | 25427 | 398.6 | 26026 | +500 | -22.8 | strong |
| Call | 25700 | 8972 | 1289 | 345.5 | 25415 | 373.7 | 26045 | +519 | -28.2 | strong |
| Call | 25750 | 812 | 19 | 314.8 | 25405 | 347.2 | 26065 | +539 | -32.5 | strong |
| Call | 25800 | 11316 | 732 | 303.8 | 25441 | 322.9 | 26104 | +578 | -19.2 | strong |
| Call | 25850 | 540 | 47 | 264.9 | 25385 | 300.5 | 26115 | +589 | -35.6 | strong |
| Call | 25900 | 5821 | 171 | 270.5 | 25446 | 279.2 | 26171 | +645 | -8.7 | strong |
| Put | 25150 | 340 | 57 | 205.3 | 25440 | 184.9 | 24945 | +581 | +20.4 | strong |
| Put | 25200 | 6412 | 314 | 224.2 | 25414 | 196.8 | 24976 | +550 | +27.4 | strong |
| Put | 25250 | 756 | 318 | 238.5 | 25446 | 213.6 | 25011 | +515 | +24.9 | strong |
| Put | 25300 | 6112 | 1053 | 263.9 | 25404 | 228.8 | 25036 | +490 | +35.1 | strong |
| Put | 25350 | 740 | 348 | 284.3 | 25399 | 247.1 | 25066 | +460 | +37.2 | strong |
| Put | 25400 | 7446 | 1894 | 285.5 | 25441 | 264.7 | 25115 | +411 | +20.8 | strong |
| Put | 25450 | 674 | 179 | 308.3 | 25417 | 280.5 | 25142 | +384 | +27.8 | strong |
| Put | 25500 | 43576 | 4715 | 330.7 | 25420 | 298.4 | 25169 | +357 | +32.3 | strong |
| Put | 25550 | 402 | 34 | 348.2 | 25432 | 320.1 | 25202 | +324 | +28.1 | strong |
| Put | 25600 | 5489 | 1393 | 370.0 | 25431 | 341.0 | 25230 | +296 | +29.0 | strong |
| Put | 25650 | 786 | 434 | 403.4 | 25448 | 364.4 | 25247 | +279 | +39.0 | strong |
| Put | 25700 | 10471 | 1184 | 436.6 | 25407 | 389.1 | 25263 | +263 | +47.5 | strong |
| Put | 25750 | 529 | 21 | 417.6 | 25462 | 409.2 | 25332 | +194 | +8.3 | strong |
| Put | 25800 | 11943 | 952 | 471.2 | 25460 | 439.8 | 25329 | +197 | +31.4 | strong |
| Put | 25850 | 321 | 46 | 484.8 | 25439 | 468.4 | 25365 | +161 | +16.3 | strong |
| Put | 25900 | 3252 | 113 | 502.6 | 25456 | 494.4 | 25397 | +129 | +8.2 | strong |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 73 | 63% | +0.23% | -0.44 to +1.38% | 50% of 2 | up |
| monthly | PCR flat · quiet OI · walls same · near call wall | 57 | 73% | +0.20% | -0.97 to +1.68% | 0% of 1 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 44 | 72% | +0.15% | -0.28 to +1.09% | 0% of 1 | up |
| weekly | PCR up · put writing · walls same · near call wall | 31 | 76% | +0.27% | -0.36 to +0.92% | 29% of 7 | up |
| weekly | PCR down · call writing · walls same · near put wall | 27 | 70% | +0.22% | -1.00 to +1.08% | 38% of 8 | up |
| monthly | PCR flat · put writing · walls same · mid walls | 26 | 72% | +0.21% | -0.67 to +1.02% | 50% of 2 | up |
| weekly | PCR up · put writing · walls same · near put wall | 25 | 68% | +0.13% | -0.61 to +1.21% | 56% of 9 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 24 | 79% | +0.18% | -0.43 to +0.83% | 33% of 9 | up |
| weekly | PCR up · put writing · walls same · mid walls | 24 | 58% | +0.12% | -0.68 to +0.89% | 62% of 8 | no clear direction |
| monthly | PCR up · quiet OI · walls same · mid walls | 23 | 70% | +0.20% | -0.39 to +0.91% | 50% of 2 | no clear direction |
| monthly | PCR down · quiet OI · walls same · mid walls | 22 | 83% | +0.32% | -0.57 to +0.86% | 0% of 1 | up |
| weekly | PCR down · unwinding · walls same · mid walls | 20 | 62% | +0.07% | -0.40 to +0.90% | 62% of 8 | no clear direction |
| monthly | PCR down · call writing · walls same · mid walls | 17 | 33% | -0.02% | -0.51 to +0.82% | 50% of 2 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 17 | 71% | +0.33% | -0.07 to +1.52% | 43% of 7 | no clear direction |
| weekly | PCR down · call writing · walls same · near call wall | 17 | 35% | +0.05% | -0.66 to +0.91% | 43% of 7 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 16 | 56% | +0.28% | -0.71 to +1.70% | 50% of 2 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · mid walls | 15 | 75% | +0.20% | -0.16 to +0.71% | 50% of 2 | no clear direction |
| weekly | PCR up · put and call writing · walls same · near put wall | 15 | 80% | +0.29% | -1.22 to +1.24% | 50% of 6 | up |
| weekly | PCR up · put writing · walls up · near put wall | 15 | 60% | +0.29% | -0.20 to +1.65% | 43% of 7 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 15 | 53% | +0.22% | -0.78 to +0.99% | 80% of 5 | no clear direction |
| monthly | PCR up · put and call writing · walls same · mid walls | 14 | 71% | +0.17% | -0.24 to +0.63% | 50% of 2 | no clear direction |
| weekly | PCR down · unwinding · walls same · near put wall | 14 | 67% | +0.13% | -0.29 to +0.60% | 43% of 7 | no clear direction |
| monthly | PCR flat · call writing · walls same · near put wall | 14 | 71% | +0.05% | -1.07 to +0.54% | 100% of 1 | no clear direction |
| monthly | PCR flat · put writing · walls same · near call wall | 14 | 67% | +0.32% | -0.50 to +1.56% | 0% of 1 | no clear direction |
| monthly | PCR flat · put writing · walls same · near put wall | 14 | 75% | +0.11% | -0.83 to +0.98% | 0% of 1 | no clear direction |
| weekly | PCR down · call writing · walls down · mid walls | 13 | 62% | +0.12% | -0.70 to +0.54% | 50% of 4 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 13 | 62% | +0.09% | -1.01 to +1.12% | 100% of 1 | no clear direction |
| monthly | PCR down · quiet OI · walls same · near call wall | 12 | 56% | -0.05% | -0.61 to +0.26% | 0% of 1 | too few (9/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 12 | 42% | +0.04% | -0.89 to +1.17% | 50% of 4 | no clear direction |
| weekly | PCR up · put writing · walls up · mid walls | 12 | 58% | +0.23% | -0.47 to +1.40% | 50% of 4 | no clear direction |
| monthly | PCR up · quiet OI · walls same · near call wall | 11 | 82% | +0.20% | -0.49 to +0.62% | 0% of 1 | up |
| monthly | PCR up · put writing · walls same · near call wall | 11 | 50% | +0.18% | -0.40 to +0.93% | 50% of 2 | no clear direction |
| weekly | PCR flat · unwinding · walls same · mid walls | 11 | 78% | +0.20% | -0.14 to +0.69% | 60% of 5 | too few (9/10) |
| monthly | PCR up · put writing · walls same · mid walls | 10 | 70% | +0.38% | -0.29 to +0.85% | 50% of 2 | no clear direction |
| weekly | PCR flat · unwinding · walls same · near put wall | 10 | 75% | +0.21% | -0.11 to +0.90% | 50% of 4 | too few (8/10) |
| weekly | PCR up · unwinding · walls same · mid walls | 10 | 89% | +0.31% | -0.05 to +1.06% | 67% of 6 | too few (9/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 10 | 78% | +0.39% | -0.37 to +1.25% | 50% of 2 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 10 | 80% | +0.28% | -0.21 to +1.13% | 50% of 2 | no clear direction |
| monthly | PCR down · call writing · walls same · near call wall | 9 | 71% | +0.22% | -0.78 to +1.18% | 50% of 2 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 9 | 56% | +0.05% | -0.83 to +0.75% | 67% of 3 | too few (9/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 9 | 67% | +0.08% | -0.99 to +1.17% | 40% of 5 | too few (9/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 9 | 78% | +0.21% | -0.16 to +0.62% | 50% of 4 | too few (9/10) |
| monthly | PCR up · quiet OI · walls same · near put wall | 9 | 75% | +0.10% | -0.29 to +0.48% | 0% of 1 | too few (8/10) |
| monthly | PCR down · quiet OI · walls same · near put wall | 8 | 57% | +0.03% | -0.37 to +0.57% | 0% of 1 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 67% | +0.24% | -0.14 to +0.91% | 0% of 1 | too few (6/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 8 | 62% | -0.14% | -0.96 to +0.40% | 0% of 1 | too few (8/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 8 | 75% | +0.50% | -1.02 to +1.82% | 33% of 6 | too few (8/10) |
| weekly | PCR down · call writing · walls down · near call wall | 8 | 75% | +0.53% | -0.35 to +1.68% | 75% of 4 | too few (8/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 8 | 71% | +0.12% | -0.08 to +0.39% | 40% of 5 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 8 | 50% | +0.23% | -1.11 to +1.69% | 40% of 5 | too few (8/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 8 | 38% | -0.02% | -0.74 to +0.62% | 50% of 2 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 7 | 43% | +0.08% | -0.37 to +0.53% | 67% of 3 | too few (7/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 7 | 33% | +0.07% | -0.29 to +0.76% | 50% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 7 | 75% | +0.20% | -0.02 to +0.37% | 100% of 3 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 7 | 29% | -0.20% | -0.77 to +0.99% | 67% of 3 | too few (7/10) |
| weekly | PCR down · call writing · walls down · near put wall | 7 | 57% | +0.08% | -0.51 to +0.73% | 33% of 3 | too few (7/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 7 | 86% | +0.16% | -0.34 to +0.59% | 0% of 5 | too few (7/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 6 | 100% | +0.54% | +0.47 to +0.61% | 67% of 3 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 6 | 50% | +0.09% | -0.20 to +0.33% | 100% of 1 | too few (6/10) |
| monthly | PCR up · call writing · walls same · mid walls | 6 | 50% | +0.12% | -0.19 to +0.49% | 100% of 2 | too few (4/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 6 | 67% | +0.12% | -0.32 to +0.68% | 50% of 6 | too few (6/10) |
| weekly | PCR down · unwinding · walls down · near call wall | 6 | 75% | +0.33% | -0.01 to +1.22% | 67% of 3 | too few (4/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 6 | 67% | +0.39% | -0.57 to +1.65% | 0% of 1 | too few (6/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 6 | 83% | +0.11% | -0.20 to +0.30% | 50% of 2 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 67% | +0.18% | -0.10 to +0.59% | 100% of 1 | too few (6/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 6 | 100% | +0.22% | +0.06 to +0.59% | 100% of 1 | too few (6/10) |
| weekly | PCR up · put writing · walls down · near call wall | 6 | 83% | +0.57% | -0.42 to +1.56% | 50% of 4 | too few (6/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 6 | 100% | +0.26% | +0.05 to +0.66% | 100% of 4 | too few (4/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.17% | -0.57 to +0.78% | 20% of 5 | too few (6/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 6 |  |  |  | 100% of 5 | too few (0/10) |
| monthly | PCR down · put writing · walls same · mid walls | 5 | 60% | +0.09% | -0.20 to +0.50% | 50% of 2 | too few (5/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 5 | 80% | +0.29% | -0.14 to +0.54% | 50% of 2 | too few (5/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 5 | 75% | +0.11% | -0.19 to +0.32% | 0% of 2 | too few (4/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 5 | 60% | +0.21% | -0.63 to +0.83% | 67% of 3 | too few (5/10) |
| weekly | PCR flat · unwinding · walls down · near put wall | 5 | 75% | +0.22% | -0.05 to +0.82% | 0% of 1 | too few (4/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 5 | 33% | -0.12% | -0.33 to +0.03% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 5 | 67% | +0.16% | -0.09 to +0.50% | 100% of 3 | too few (3/10) |
| monthly | PCR down · call writing · walls same · near put wall | 5 | 25% | +0.15% | -0.11 to +0.81% | 100% of 1 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.41% | -0.31 to +0.85% | 33% of 3 | too few (5/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 5 | 80% | +0.35% | -0.05 to +0.56% | 33% of 3 | too few (5/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 5 | 80% | +0.31% | -0.40 to +1.05% | 25% of 4 | too few (5/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 5 | 100% | +0.24% | +0.08 to +0.65% | 67% of 3 | too few (5/10) |
| weekly | PCR flat · call writing · walls down · mid walls | 5 | 80% | +0.15% | -0.25 to +0.48% | 67% of 3 | too few (5/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 5 | 0% | -0.23% | -0.61 to -0.05% | 100% of 1 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 60% | -0.06% | -0.37 to +0.21% | 33% of 3 | too few (5/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 4 | 100% | +0.53% | +0.02 to +1.21% | 100% of 1 | too few (4/10) |
| weekly | PCR up · call writing · walls same · near call wall | 4 | 50% | -0.01% | -0.51 to +0.62% | 100% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 100% | +0.38% | +0.12 to +0.65% | 67% of 3 | too few (4/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 4 | 100% | +0.10% | +0.02 to +0.21% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · near put wall | 4 | 75% | +0.32% | -0.18 to +0.91% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 4 | 25% | +0.00% | -0.57 to +0.72% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 4 | 50% | +0.03% | -0.38 to +0.40% | 50% of 2 | too few (4/10) |
| monthly | PCR up · call writing · walls same · near call wall | 4 | 25% | -0.26% | -0.51 to +0.29% | 50% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 3 | 50% | -0.03% | -0.43 to +0.37% | 0% of 1 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 3 | 67% | +0.06% | -0.19 to +0.23% |  | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 3 | 67% | -0.09% | -1.22 to +0.65% | 0% of 1 | too few (3/10) |
| monthly | PCR up · call writing · walls same · near put wall | 3 | 100% | +0.30% | +0.18 to +0.48% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 3 | 67% | +0.12% | -0.31 to +0.52% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 3 | 100% | +0.35% | +0.17 to +0.65% | 100% of 1 | too few (3/10) |
| monthly | PCR down · unwinding · walls same · near call wall | 3 | 100% | +0.33% | +0.33 to +0.33% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near put wall | 3 | 100% | +0.37% | +0.04 to +0.72% | 33% of 3 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 3 | 67% | -0.03% | -0.44 to +0.19% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 3 | 50% | -0.04% | -0.28 to +0.20% | 67% of 3 | too few (2/10) |
| weekly | PCR up · call writing · walls down · mid walls | 3 | 67% | +0.18% | -0.61 to +0.64% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · call writing · walls up · near put wall | 3 | 67% | +0.19% | -0.55 to +1.02% | 33% of 3 | too few (3/10) |
| weekly | PCR down · call writing · walls up · near put wall | 3 | 67% | +0.13% | -0.39 to +0.52% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.14% | -0.49 to +0.34% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put writing · walls same · mid walls | 3 | 33% | -0.01% | -0.08 to +0.11% | 67% of 3 | too few (3/10) |
| weekly | PCR down · put writing · walls same · near put wall | 3 | 100% | +0.16% | +0.04 to +0.25% | 33% of 3 | too few (3/10) |
| weekly | PCR up · quiet OI · walls same · near put wall | 3 | 67% | -0.08% | -0.83 to +0.41% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 100% | +1.01% | +0.17 to +1.86% | 0% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 100% | +0.30% | +0.29 to +0.31% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls down · near call wall | 2 | 100% | +0.30% | +0.30 to +0.30% | 50% of 2 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 2 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 2 | 50% | +0.14% | -0.35 to +0.63% |  | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.38% | +0.14 to +0.63% | 0% of 2 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 2 | 100% | +0.83% | +0.69 to +0.98% |  | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 2 | 50% | -0.61% | -1.33 to +0.11% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 100% | +0.33% | +0.26 to +0.40% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 100% | +0.73% | +0.62 to +0.85% | 0% of 2 | too few (2/10) |
| weekly | PCR down · quiet OI · walls same · mid walls | 2 | 100% | +0.33% | +0.17 to +0.49% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 2 | 100% | +0.38% | +0.16 to +0.60% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls down · near call wall | 2 | 50% | -0.01% | -0.24 to +0.21% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 2 | 50% | -0.57% | -1.32 to +0.18% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.45% | +0.35 to +0.55% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 2 | 100% | +0.30% | +0.22 to +0.38% | 0% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.03 to +0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 2 | 100% | +0.25% | +0.18 to +0.32% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls same · near call wall | 2 | 100% | +0.35% | +0.35 to +0.35% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.17% | +0.02 to +0.33% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 100% | +0.90% | +0.90 to +0.90% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · call writing · walls up · near put wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -1.13% | -1.13 to -1.13% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.14% | +1.14 to +1.14% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +1.21% | +1.21 to +1.21% |  | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.23% | -0.23 to -0.23% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · quiet OI · walls up · mid walls | 1 | 100% | +0.18% | +0.18 to +0.18% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.59% | +0.59 to +0.59% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.61% | -0.61 to -0.61% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls up · mid walls | 1 | 100% | +0.78% | +0.78 to +0.78% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls up · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · near put wall | 1 | 100% | +0.64% | +0.64 to +0.64% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls down · near call wall | 1 | 0% | -0.14% | -0.14 to -0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls down · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near call wall | 1 | 0% | -0.12% | -0.12 to -0.12% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near put wall | 1 | 0% | -0.29% | -0.29 to -0.29% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR up · quiet OI · walls down · mid walls | 1 |  |  |  | 0% of 1 | too few (0/10) |
| weekly | PCR up · quiet OI · walls same · mid walls | 1 | 100% | +0.17% | +0.17 to +0.17% | 0% of 1 | too few (1/10) |
| weekly | PCR up · quiet OI · walls same · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.23% | +0.23 to +0.23% |  | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |

## Day patterns (Nifty move next day)

| Expiry | Pattern | Seen | Up after | Avg move next day | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR up · put and call writing · walls same · mid walls | 5 | 60% | +0.59% | -0.63 to +2.12% | 0% of 1 | too few (5/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 100% | +0.47% | +0.04 to +1.12% | 100% of 4 | too few (4/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.73% | -0.39 to +2.40% | 0% of 1 | too few (3/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.61 to +1.12% | 100% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.50% | -1.75 to +0.79% | 100% of 3 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 33% | +0.16% | -0.34 to +1.05% | 50% of 2 | too few (3/10) |
| monthly | PCR down · put writing · walls same · mid walls | 2 | 100% | +0.45% | +0.25 to +0.65% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.73% | -0.12 to +1.58% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls up · mid walls | 2 | 0% | -0.50% | -0.98 to -0.02% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 2 | 100% | +0.66% | +0.27 to +1.06% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.55% | +0.51 to +0.58% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 50% | -0.19% | -0.61 to +0.24% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls same · near call wall | 2 | 0% | -0.23% | -0.34 to -0.12% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · near put wall | 2 | 50% | +0.87% | -0.38 to +2.12% | 50% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 2 | 50% | -0.74% | -1.75 to +0.27% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 2 | 100% | +0.34% | +0.06 to +0.63% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | +0.53% | -0.63 to +1.68% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.65% | -0.65 to -0.65% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 1 | 0% | -0.94% | -0.94 to -0.94% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.51% | +0.51 to +0.51% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -0.90% | -0.90 to -0.90% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.58% | +0.58 to +0.58% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +1.68% | +1.68 to +1.68% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 0% | -0.38% | -0.38 to -0.38% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 100% | +0.68% | +0.68 to +0.68% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls same · near put wall | 1 | 100% | +1.06% | +1.06 to +1.06% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +1.14% | +1.14 to +1.14% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.38% | +0.38 to +0.38% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +1.58% | +1.58 to +1.58% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.90% | -0.90 to -0.90% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +0.84% | +0.84 to +0.84% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.39% | -0.39 to -0.39% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · near call wall | 1 | 0% | -0.65% | -0.65 to -0.65% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 100% | +0.63% | +0.63 to +0.63% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.98% | -0.98 to -0.98% | 100% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 379 | 60% | +0.12% | up |
| intraday | weekly | writers even · few weak writers | 220 | 62% | +0.13% | up |
| intraday | weekly | call writers stronger · few weak writers | 133 | 65% | +0.11% | up |
| intraday | monthly | writers even · weak calls | 106 | 71% | +0.12% | up |
| intraday | weekly | put writers stronger · weak calls | 88 | 71% | +0.26% | up |
| intraday | weekly | call writers stronger · weak puts | 65 | 84% | +0.35% | up |
| intraday | monthly | put writers stronger · weak calls | 63 | 85% | +0.57% | up |
| intraday | monthly | writers even · weak puts | 51 | 81% | +0.34% | up |
| intraday | weekly | put writers stronger · few weak writers | 47 | 82% | +0.34% | up |
| intraday | weekly | writers even · weak calls | 39 | 58% | +0.19% | no clear direction |
| intraday | weekly | writers even · weak puts | 30 | 64% | +0.18% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 23 | 95% | +0.37% | up |
| intraday | monthly | call writers stronger · few weak writers | 19 | 50% | +0.01% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 18 | 56% | +0.08% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 7 | 29% | -0.51% | too few (7/10) |
| intraday | weekly | call writers stronger · weak calls | 2 | 50% | +0.21% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides | 1 | 100% | +0.10% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides | 1 | 0% | -0.29% | too few (1/10) |
| day | monthly | writers even · few weak writers | 28 | 52% | +0.10% | no clear direction |
| day | weekly | writers even · few weak writers | 15 | 60% | +0.23% | no clear direction |
| day | weekly | put writers stronger · weak calls | 9 | 67% | +0.05% | too few (9/10) |
| day | monthly | writers even · weak calls | 8 | 62% | +0.34% | too few (8/10) |
| day | weekly | call writers stronger · few weak writers | 7 | 57% | +0.61% | too few (7/10) |
| day | weekly | writers even · weak puts | 5 | 20% | -0.39% | too few (5/10) |
| day | monthly | put writers stronger · weak calls | 4 | 100% | +0.88% | too few (4/10) |
| day | monthly | call writers stronger · few weak writers | 3 | 33% | +0.31% | too few (3/10) |
| day | monthly | writers even · weak puts | 3 | 67% | +0.70% | too few (3/10) |
| day | weekly | call writers stronger · weak puts | 3 | 33% | +0.32% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 100% | +0.95% | too few (3/10) |
| day | weekly | writers even · weak calls | 3 | 67% | +0.75% | too few (3/10) |
| day | weekly | writers even · weak on both sides | 2 | 100% | +0.11% | too few (1/10) |
| day | monthly | call writers stronger · weak puts | 1 | 100% | +0.24% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 131 | 61% | +0.14% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 124 | 47% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 81 | 52% | -0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 73 | 72% | +0.28% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 63 | 61% | +0.06% | no clear direction |
| intraday | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 57 | 78% | +0.39% | up |
| intraday | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 49 | 85% | +0.68% | up |
| intraday | monthly | writers even · weak calls · weekly bearish · 125m up | 45 | 93% | +0.31% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m up | 44 | 44% | -0.06% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m up | 38 | 79% | +0.23% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 37 | 61% | +0.14% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 37 | 79% | +0.17% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 30 | 86% | +0.29% | up |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 30 | 58% | +0.01% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 28 | 92% | +0.34% | up |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m up | 28 | 77% | +0.29% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m down | 19 | 69% | +0.09% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m sideways | 19 | 37% | -0.11% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 18 | 94% | +0.28% | up |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 18 | 94% | +0.26% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 18 | 94% | +0.48% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m sideways | 17 | 88% | +0.14% | up |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 17 | 35% | -0.11% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 16 | 80% | +0.42% | up |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 15 | 100% | +0.46% | up |
| intraday | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 14 | 83% | +0.16% | up |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 14 | 62% | +0.29% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 14 | 38% | -0.10% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 14 | 83% | +0.27% | up |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m up | 14 | 100% | +0.73% | up |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m down | 12 | 100% | +0.55% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 12 | 91% | +0.33% | up |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 12 | 75% | +0.52% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 10 | 56% | +0.05% | too few (9/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 44% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 10 | 22% | -0.10% | too few (9/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m down | 9 | 88% | +0.37% | too few (8/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 8 | 88% | +0.33% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m sideways | 8 | 88% | +0.31% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 8 | 0% | -0.26% | too few (6/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 6 | 50% | +0.02% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m up | 5 | 40% | +0.15% | too few (5/10) |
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
| intraday | weekly | writers even · weak calls · weekly sideways · 125m down | 2 | 100% | +0.11% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 2 | 0% | -0.29% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m up | 2 | 0% | -0.27% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.02% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -1.33% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m down | 1 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m down | 1 | 100% | +0.48% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 1 | 100% | +0.10% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.18% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.40% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides · weekly sideways · 125m up | 1 | 0% | -0.29% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m down | 1 | 100% | +0.36% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m up | 1 | 100% | +0.91% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m down | 1 | 100% | +0.12% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 9 | 50% | +0.19% | too few (8/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 9 | 56% | -0.27% | too few (9/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 6 | 67% | -0.11% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 50% | +0.01% | too few (6/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m up | 4 | 75% | +0.75% | too few (4/10) |
| day | monthly | writers even · weak calls · weekly bearish · 125m up | 4 | 75% | +0.88% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.26% | too few (4/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m down | 3 | 33% | -0.08% | too few (3/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m up | 3 | 33% | -0.47% | too few (3/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 3 | 0% | -0.16% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 100% | +0.95% | too few (3/10) |
| day | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 3 | 67% | +0.37% | too few (3/10) |
| day | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 2 | 100% | +1.32% | too few (2/10) |
| day | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 2 | 100% | +0.45% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 2 | 50% | +0.49% | too few (2/10) |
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
| day | monthly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.58% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.18% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 1 | 0% | -0.54% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m down | 1 | 0% | -0.39% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m up | 1 | 100% | +2.01% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 100% | +0.24% | too few (1/10) |
| day | weekly | writers even · weak on both sides · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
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
