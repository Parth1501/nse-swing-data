# Nifty option chain pattern log
Updated 2026-12-22 10:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 1129 snapshots over 46 trading days
- 1245 patterns logged; 229 different patterns so far

## Latest read (2026-12-22 10:44:49)

Nifty trend: weekly **sideways**, 125-min **down**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-22 (weekly) | 0.2 | 25429 | 0.63 | 25450 | 25400 | 25600 | ±0.34% (25344-25514) | 8.16 |
| 2026-12-29 (monthly) | 7.2 | 25433 | 0.968 | 25600 | 25000 | 26000 | ±1.29% (25107-25760) | 11.71 |

- **Weekly, last 30 min**: `PCR up · put writing · walls same · near put wall`. Seen 23 times before; Nifty was up after it 65% of the time, average +0.13%. No direction and the walls have not held reliably: no structure.
  - Writers: `call writers stronger · weak puts`. Seen 54 times before; Nifty was up after it 78% of the time, average +0.32%. History points to a bull call debit spread, ATM to about the call wall 25600.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 4 times before; Nifty was up after it 75% of the time, average +0.26%. Too few outcomes (4/20) to trade on.
- **Weekly, today vs previous day**: `PCR flat · put and call writing · walls down · near put wall`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. Seen 3 times before; Nifty was up after it 33% of the time, average +0.32%. Too few outcomes (3/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · put and call writing · walls same · mid walls`. Seen 11 times before; Nifty was up after it 62% of the time, average +0.10%. Too few outcomes (8/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 12 times before; Nifty was up after it 83% of the time, average +0.34%. Too few outcomes (12/20) to trade on.
  - Same, only when the trend was `weekly sideways · 125m down`: Seen 7 times before; Nifty was up after it 71% of the time, average +0.10%. Too few outcomes (7/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · put and call writing · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `call writers stronger · weak puts`. New pattern, never seen before. Logged; nothing to go on yet.
  - Same, only when the trend was `weekly sideways · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-22

Strongest call writers at 25600, strongest put writers at 25300; weakest call writers at 25400, weakest put writers at 25450. Covers 98% of near-money call OI and 93% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25050 | 560 | 548 | 448.9 | 25479 | 386.4 | 25499 | +70 | +62.5 | medium |
| Call | 25100 | 2709 | 2557 | 357.7 | 25446 | 337.6 | 25458 | +29 | +20.1 | weak |
| Call | 25150 | 1474 | 1441 | 326.1 | 25459 | 286.4 | 25476 | +47 | +39.7 | weak |
| Call | 25200 | 10989 | 10853 | 261.2 | 25450 | 238.1 | 25461 | +32 | +23.1 | weak |
| Call | 25250 | 8194 | 8167 | 207.7 | 25442 | 188.4 | 25458 | +29 | +19.2 | weak |
| Call | 25300 | 54088 | 53942 | 157.8 | 25439 | 142.6 | 25458 | +29 | +15.2 | weak |
| Call | 25350 | 57300 | 57281 | 112.6 | 25436 | 98.8 | 25463 | +34 | +13.8 | weak |
| Call | 25400 | 257547 | 257501 | 78.0 | 25436 | 62.9 | 25478 | +49 | +15.1 | weak |
| Call | 25450 | 479429 | 479416 | 47.3 | 25433 | 35.9 | 25497 | +68 | +11.4 | medium |
| Call | 25500 | 696283 | 695509 | 39.3 | 25444 | 19.8 | 25539 | +110 | +19.5 | medium |
| Call | 25550 | 429102 | 429095 | 35.1 | 25463 | 10.7 | 25585 | +156 | +24.5 | strong |
| Call | 25600 | 702808 | 702590 | 37.5 | 25485 | 6.3 | 25638 | +209 | +31.2 | strong |
| Call | 25650 | 276776 | 276724 | 37.8 | 25513 | 3.9 | 25688 | +259 | +33.9 | strong |
| Call | 25700 | 324727 | 324043 | 37.0 | 25526 | 2.7 | 25737 | +308 | +34.3 | strong |
| Call | 25750 | 164746 | 164507 | 34.1 | 25539 | 2.3 | 25784 | +355 | +31.8 | strong |
| Call | 25800 | 292073 | 287731 | 43.3 | 25565 | 2.0 | 25843 | +414 | +41.3 | strong |
| Put | 25050 | 57212 | 55144 | 4.9 | 25535 | 0.9 | 25045 | +384 | +4.0 | strong |
| Put | 25100 | 120175 | 111061 | 8.2 | 25540 | 1.1 | 25092 | +337 | +7.2 | strong |
| Put | 25150 | 87145 | 82706 | 7.6 | 25555 | 1.1 | 25142 | +287 | +6.5 | strong |
| Put | 25200 | 201962 | 177178 | 12.2 | 25560 | 1.5 | 25188 | +241 | +10.8 | strong |
| Put | 25250 | 159726 | 154796 | 10.5 | 25508 | 2.5 | 25239 | +189 | +8.1 | strong |
| Put | 25300 | 348791 | 329247 | 12.0 | 25490 | 5.2 | 25288 | +141 | +6.8 | strong |
| Put | 25350 | 296856 | 291632 | 20.5 | 25472 | 11.9 | 25330 | +99 | +8.5 | medium |
| Put | 25400 | 515026 | 504840 | 34.3 | 25467 | 26.1 | 25366 | +63 | +8.3 | medium |
| Put | 25450 | 275278 | 271436 | 54.8 | 25487 | 49.5 | 25395 | +34 | +5.3 | weak |
| Put | 25500 | 198624 | 185673 | 70.9 | 25559 | 83.5 | 25429 | -0 | -12.6 | weak |
| Put | 25550 | 79787 | 78955 | 75.6 | 25613 | 124.0 | 25474 | -45 | -48.4 | weak |
| Put | 25600 | 97316 | 94893 | 96.8 | 25610 | 170.0 | 25503 | -74 | -73.2 | weak |
| Put | 25650 | 21650 | 21208 | 111.1 | 25624 | 217.9 | 25539 | -110 | -106.8 | weak |
| Put | 25700 | 33710 | 30954 | 132.7 | 25689 | 266.9 | 25567 | -138 | -134.2 | weak |
| Put | 25750 | 11695 | 11540 | 128.5 | 25740 | 315.9 | 25622 | -193 | -187.4 | weak |
| Put | 25800 | 42576 | 39312 | 149.6 | 25753 | 366.9 | 25650 | -222 | -217.4 | weak |

## Strong vs weak writers, monthly 2026-12-29

Strongest call writers at 26000, strongest put writers at 25500; weakest call writers at -, weakest put writers at 26000. Covers 92% of near-money call OI and 90% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 25100 | 2200 | 1563 | 662.5 | 25564 | 422.7 | 25762 | +329 | +239.8 | strong |
| Call | 25150 | 466 | 392 | 545.0 | 25543 | 386.0 | 25695 | +262 | +159.0 | strong |
| Call | 25200 | 7368 | 4880 | 570.9 | 25523 | 343.2 | 25771 | +337 | +227.7 | strong |
| Call | 25250 | 1126 | 1046 | 431.6 | 25500 | 306.9 | 25682 | +248 | +124.6 | strong |
| Call | 25300 | 10270 | 8527 | 427.4 | 25493 | 270.2 | 25727 | +294 | +157.2 | strong |
| Call | 25350 | 2780 | 2712 | 306.9 | 25482 | 238.3 | 25657 | +223 | +68.6 | strong |
| Call | 25400 | 29481 | 28471 | 279.8 | 25472 | 207.0 | 25680 | +246 | +72.8 | strong |
| Call | 25450 | 13464 | 13410 | 206.3 | 25454 | 178.4 | 25656 | +223 | +27.9 | strong |
| Call | 25500 | 122416 | 107684 | 298.8 | 25523 | 153.2 | 25799 | +365 | +145.7 | strong |
| Call | 25550 | 31655 | 31648 | 203.9 | 25545 | 130.0 | 25754 | +320 | +73.9 | strong |
| Call | 25600 | 94534 | 93715 | 218.8 | 25554 | 109.2 | 25819 | +385 | +109.6 | strong |
| Call | 25650 | 26092 | 26077 | 154.3 | 25530 | 90.0 | 25804 | +371 | +64.4 | strong |
| Call | 25700 | 128288 | 128076 | 158.1 | 25538 | 74.0 | 25858 | +425 | +84.2 | strong |
| Call | 25750 | 17669 | 17617 | 185.3 | 25592 | 61.1 | 25935 | +502 | +124.2 | strong |
| Call | 25800 | 109308 | 108857 | 183.0 | 25620 | 49.7 | 25983 | +550 | +133.3 | strong |
| Put | 25100 | 27870 | 25050 | 53.8 | 25687 | 41.6 | 25046 | +387 | +12.2 | strong |
| Put | 25150 | 7045 | 7002 | 63.0 | 25643 | 51.0 | 25087 | +346 | +12.0 | strong |
| Put | 25200 | 42060 | 40436 | 90.5 | 25676 | 61.9 | 25109 | +324 | +28.7 | strong |
| Put | 25250 | 10743 | 10686 | 72.7 | 25618 | 74.7 | 25177 | +256 | -2.0 | strong |
| Put | 25300 | 39814 | 36965 | 111.6 | 25695 | 89.8 | 25188 | +245 | +21.8 | strong |
| Put | 25350 | 9235 | 9190 | 93.8 | 25622 | 106.6 | 25256 | +177 | -12.8 | strong |
| Put | 25400 | 42948 | 40764 | 140.2 | 25619 | 127.0 | 25260 | +174 | +13.2 | strong |
| Put | 25450 | 13437 | 13398 | 151.2 | 25528 | 148.5 | 25299 | +135 | +2.7 | strong |
| Put | 25500 | 152173 | 124327 | 235.8 | 25593 | 173.0 | 25264 | +169 | +62.8 | strong |
| Put | 25550 | 23519 | 23500 | 152.2 | 25605 | 199.3 | 25398 | +36 | -47.1 | weak |
| Put | 25600 | 73762 | 72659 | 221.2 | 25616 | 229.1 | 25379 | +55 | -7.8 | weak |
| Put | 25650 | 11757 | 11751 | 208.8 | 25633 | 259.2 | 25441 | -8 | -50.5 | weak |
| Put | 25700 | 65696 | 65561 | 241.8 | 25677 | 295.0 | 25458 | -25 | -53.2 | weak |
| Put | 25750 | 5981 | 5975 | 244.6 | 25715 | 330.0 | 25505 | -72 | -85.4 | weak |
| Put | 25800 | 57577 | 57337 | 299.0 | 25730 | 370.9 | 25501 | -68 | -71.9 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 69 | 61% | +0.21% | -0.44 to +1.38% | 50% of 2 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 57 | 73% | +0.20% | -0.97 to +1.68% | 0% of 1 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 44 | 72% | +0.15% | -0.28 to +1.09% | 0% of 1 | up |
| weekly | PCR up · put writing · walls same · near call wall | 30 | 75% | +0.27% | -0.36 to +0.92% | 29% of 7 | up |
| weekly | PCR down · call writing · walls same · near put wall | 25 | 68% | +0.21% | -1.00 to +1.08% | 38% of 8 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 24 | 65% | +0.13% | -0.61 to +1.21% | 56% of 9 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 24 | 79% | +0.18% | -0.43 to +0.83% | 33% of 9 | up |
| weekly | PCR up · put writing · walls same · mid walls | 24 | 58% | +0.12% | -0.68 to +0.89% | 62% of 8 | no clear direction |
| monthly | PCR flat · put writing · walls same · mid walls | 23 | 68% | +0.20% | -0.67 to +1.02% | 50% of 2 | no clear direction |
| monthly | PCR up · quiet OI · walls same · mid walls | 20 | 65% | +0.16% | -0.39 to +0.91% | 50% of 2 | no clear direction |
| weekly | PCR down · unwinding · walls same · mid walls | 20 | 62% | +0.07% | -0.40 to +0.90% | 62% of 8 | no clear direction |
| monthly | PCR down · quiet OI · walls same · mid walls | 19 | 81% | +0.31% | -0.57 to +0.86% | 0% of 1 | up |
| weekly | PCR down · call writing · walls same · near call wall | 17 | 35% | +0.05% | -0.66 to +0.91% | 43% of 7 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 17 | 71% | +0.33% | -0.07 to +1.52% | 43% of 7 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 16 | 56% | +0.28% | -0.71 to +1.70% | 50% of 2 | no clear direction |
| monthly | PCR down · call writing · walls same · mid walls | 16 | 33% | -0.02% | -0.51 to +0.82% | 50% of 2 | no clear direction |
| monthly | PCR flat · put writing · walls same · near call wall | 14 | 67% | +0.32% | -0.50 to +1.56% | 0% of 1 | no clear direction |
| weekly | PCR down · unwinding · walls same · near put wall | 14 | 67% | +0.13% | -0.29 to +0.60% | 43% of 7 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 14 | 50% | +0.18% | -0.78 to +0.99% | 80% of 5 | no clear direction |
| weekly | PCR up · put writing · walls up · near put wall | 14 | 57% | +0.28% | -0.20 to +1.65% | 43% of 7 | no clear direction |
| weekly | PCR up · put and call writing · walls same · near put wall | 14 | 79% | +0.29% | -1.22 to +1.24% | 50% of 6 | up |
| monthly | PCR flat · put writing · walls same · near put wall | 14 | 75% | +0.11% | -0.83 to +0.98% | 0% of 1 | no clear direction |
| monthly | PCR up · put and call writing · walls same · mid walls | 13 | 69% | +0.15% | -0.24 to +0.63% | 50% of 2 | no clear direction |
| monthly | PCR flat · call writing · walls same · near put wall | 13 | 69% | +0.02% | -1.07 to +0.39% | 100% of 1 | no clear direction |
| monthly | PCR down · quiet OI · walls same · near call wall | 12 | 56% | -0.05% | -0.61 to +0.26% | 0% of 1 | too few (9/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 12 | 58% | +0.04% | -1.01 to +1.12% | 100% of 1 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · mid walls | 12 | 62% | +0.10% | -0.16 to +0.71% | 50% of 2 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 12 | 42% | +0.03% | -0.89 to +1.17% | 50% of 4 | no clear direction |
| weekly | PCR down · call writing · walls down · mid walls | 12 | 58% | +0.10% | -0.70 to +0.54% | 50% of 4 | no clear direction |
| monthly | PCR up · quiet OI · walls same · near call wall | 11 | 82% | +0.20% | -0.49 to +0.62% | 0% of 1 | up |
| weekly | PCR flat · unwinding · walls same · mid walls | 11 | 78% | +0.20% | -0.14 to +0.69% | 60% of 5 | too few (9/10) |
| weekly | PCR up · put writing · walls up · mid walls | 11 | 55% | +0.20% | -0.47 to +1.40% | 50% of 4 | no clear direction |
| monthly | PCR up · put writing · walls same · near call wall | 11 | 50% | +0.18% | -0.40 to +0.93% | 50% of 2 | no clear direction |
| monthly | PCR up · put writing · walls same · mid walls | 10 | 70% | +0.38% | -0.29 to +0.85% | 50% of 2 | no clear direction |
| weekly | PCR up · unwinding · walls same · mid walls | 10 | 89% | +0.31% | -0.05 to +1.06% | 67% of 6 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 10 | 80% | +0.28% | -0.21 to +1.13% | 50% of 2 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · mid walls | 9 | 78% | +0.21% | -0.16 to +0.62% | 50% of 4 | too few (9/10) |
| monthly | PCR flat · call writing · walls same · mid walls | 9 | 75% | +0.40% | -0.37 to +1.25% | 50% of 2 | too few (8/10) |
| monthly | PCR up · quiet OI · walls same · near put wall | 9 | 75% | +0.10% | -0.29 to +0.48% | 0% of 1 | too few (8/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 9 | 71% | +0.19% | -0.11 to +0.90% | 50% of 4 | too few (7/10) |
| monthly | PCR down · call writing · walls same · near call wall | 9 | 71% | +0.22% | -0.78 to +1.18% | 50% of 2 | too few (7/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 9 | 67% | +0.08% | -0.99 to +1.17% | 40% of 5 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 67% | +0.24% | -0.14 to +0.91% | 0% of 1 | too few (6/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 8 | 62% | -0.14% | -0.96 to +0.40% | 0% of 1 | too few (8/10) |
| monthly | PCR down · quiet OI · walls same · near put wall | 8 | 57% | +0.03% | -0.37 to +0.57% | 0% of 1 | too few (7/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 8 | 75% | +0.50% | -1.02 to +1.82% | 33% of 6 | too few (8/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 8 | 38% | -0.02% | -0.74 to +0.62% | 50% of 2 | too few (8/10) |
| weekly | PCR down · call writing · walls down · near call wall | 8 | 75% | +0.53% | -0.35 to +1.68% | 75% of 4 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 8 | 50% | +0.23% | -1.11 to +1.69% | 40% of 5 | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 8 | 50% | -0.03% | -0.83 to +0.75% | 67% of 3 | too few (8/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 7 | 67% | +0.07% | -0.08 to +0.25% | 40% of 5 | too few (6/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 7 | 86% | +0.16% | -0.34 to +0.59% | 0% of 5 | too few (7/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 7 | 33% | +0.07% | -0.29 to +0.76% | 50% of 2 | too few (6/10) |
| weekly | PCR down · call writing · walls down · near put wall | 7 | 57% | +0.08% | -0.51 to +0.73% | 33% of 3 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 7 | 29% | -0.20% | -0.77 to +0.99% | 67% of 3 | too few (7/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 6 | 67% | +0.39% | -0.57 to +1.65% | 0% of 1 | too few (6/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 6 | 100% | +0.54% | +0.47 to +0.61% | 67% of 3 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 6 | 50% | +0.09% | -0.20 to +0.33% | 100% of 1 | too few (6/10) |
| monthly | PCR up · call writing · walls same · mid walls | 6 | 50% | +0.12% | -0.19 to +0.49% | 100% of 2 | too few (4/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 6 | 75% | +0.20% | -0.02 to +0.37% | 100% of 3 | too few (4/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 6 | 83% | +0.11% | -0.20 to +0.30% | 50% of 2 | too few (6/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 6 | 67% | +0.12% | -0.32 to +0.68% | 50% of 6 | too few (6/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 6 | 33% | +0.04% | -0.37 to +0.53% | 67% of 3 | too few (6/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 6 | 100% | +0.22% | +0.06 to +0.59% | 100% of 1 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 67% | +0.18% | -0.10 to +0.59% | 100% of 1 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.17% | -0.57 to +0.78% | 20% of 5 | too few (6/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 6 | 100% | +0.26% | +0.05 to +0.66% | 100% of 4 | too few (4/10) |
| weekly | PCR up · put writing · walls down · near call wall | 5 | 80% | +0.52% | -0.42 to +1.56% | 50% of 4 | too few (5/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 5 | 60% | +0.21% | -0.63 to +0.83% | 67% of 3 | too few (5/10) |
| weekly | PCR flat · call writing · walls down · mid walls | 5 | 80% | +0.15% | -0.25 to +0.48% | 67% of 3 | too few (5/10) |
| monthly | PCR down · put writing · walls same · mid walls | 5 | 60% | +0.09% | -0.20 to +0.50% | 50% of 2 | too few (5/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 60% | -0.06% | -0.37 to +0.21% | 33% of 3 | too few (5/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.41% | -0.31 to +0.85% | 33% of 3 | too few (5/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 5 |  |  |  | 100% of 5 | too few (0/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 5 | 67% | +0.16% | -0.09 to +0.50% | 100% of 3 | too few (3/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 5 | 80% | +0.31% | -0.40 to +1.05% | 25% of 4 | too few (5/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 5 | 33% | -0.12% | -0.33 to +0.03% | 67% of 3 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 5 | 0% | -0.23% | -0.61 to -0.05% | 100% of 1 | too few (4/10) |
| weekly | PCR down · unwinding · walls down · near call wall | 5 | 67% | +0.41% | -0.01 to +1.22% | 67% of 3 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 4 | 100% | +0.10% | +0.02 to +0.21% | 50% of 2 | too few (3/10) |
| weekly | PCR up · call writing · walls same · near call wall | 4 | 50% | -0.01% | -0.51 to +0.62% | 100% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls down · near put wall | 4 | 67% | +0.03% | -0.05 to +0.12% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 4 | 75% | +0.31% | -0.05 to +0.56% | 33% of 3 | too few (4/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 4 | 75% | +0.28% | -0.14 to +0.54% | 50% of 2 | too few (4/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 4 | 100% | +0.53% | +0.02 to +1.21% | 100% of 1 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 4 | 0% | -0.07% | -0.11 to -0.04% | 100% of 1 | too few (3/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 100% | +0.38% | +0.12 to +0.65% | 67% of 3 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 4 | 67% | +0.11% | -0.19 to +0.32% | 0% of 2 | too few (3/10) |
| monthly | PCR up · call writing · walls same · near call wall | 4 | 25% | -0.26% | -0.51 to +0.29% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · put writing · walls same · near put wall | 4 | 75% | +0.32% | -0.18 to +0.91% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 4 | 50% | +0.03% | -0.38 to +0.40% | 50% of 2 | too few (4/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 4 | 100% | +0.13% | +0.08 to +0.25% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 4 | 25% | +0.00% | -0.57 to +0.72% | 50% of 2 | too few (4/10) |
| weekly | PCR down · put writing · walls same · mid walls | 3 | 33% | -0.01% | -0.08 to +0.11% | 67% of 3 | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 3 | 67% | -0.09% | -1.22 to +0.65% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 3 | 100% | +0.35% | +0.17 to +0.65% | 100% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 3 | 33% | +0.01% | -0.19 to +0.23% |  | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 100% | +1.01% | +0.17 to +1.86% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · near call wall | 3 | 100% | +0.33% | +0.33 to +0.33% | 0% of 1 | too few (1/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 3 | 50% | -0.03% | -0.43 to +0.37% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 3 | 67% | -0.03% | -0.44 to +0.19% | 0% of 1 | too few (3/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 3 | 50% | -0.04% | -0.28 to +0.20% | 67% of 3 | too few (2/10) |
| weekly | PCR flat · quiet OI · walls same · near put wall | 3 | 100% | +0.37% | +0.04 to +0.72% | 33% of 3 | too few (3/10) |
| weekly | PCR flat · call writing · walls up · near put wall | 3 | 67% | +0.19% | -0.55 to +1.02% | 33% of 3 | too few (3/10) |
| weekly | PCR up · call writing · walls down · mid walls | 3 | 67% | +0.18% | -0.61 to +0.64% | 50% of 2 | too few (3/10) |
| weekly | PCR down · call writing · walls up · near put wall | 3 | 67% | +0.13% | -0.39 to +0.52% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.14% | -0.49 to +0.34% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put writing · walls same · near put wall | 3 | 100% | +0.16% | +0.04 to +0.25% | 33% of 3 | too few (3/10) |
| weekly | PCR up · quiet OI · walls same · near put wall | 3 | 67% | -0.08% | -0.83 to +0.41% | 50% of 2 | too few (3/10) |
| monthly | PCR up · call writing · walls same · near put wall | 3 | 100% | +0.30% | +0.18 to +0.48% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 3 | 67% | +0.12% | -0.31 to +0.52% | 0% of 1 | too few (3/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 100% | +0.30% | +0.29 to +0.31% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put writing · walls same · near call wall | 2 | 100% | +0.35% | +0.35 to +0.35% | 0% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 2 | 100% | +0.25% | +0.18 to +0.32% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.38% | +0.14 to +0.63% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls down · near call wall | 2 | 100% | +0.30% | +0.30 to +0.30% | 50% of 2 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.67% | -1.33 to -0.02% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 100% | +0.33% | +0.26 to +0.40% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 100% | +0.73% | +0.62 to +0.85% | 0% of 2 | too few (2/10) |
| weekly | PCR down · quiet OI · walls same · mid walls | 2 | 100% | +0.33% | +0.17 to +0.49% | 100% of 2 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 2 | 100% | +0.83% | +0.69 to +0.98% |  | too few (2/10) |
| weekly | PCR flat · put writing · walls down · near call wall | 2 | 50% | -0.01% | -0.24 to +0.21% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 2 | 50% | -0.57% | -1.32 to +0.18% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.45% | +0.35 to +0.55% | 50% of 2 | too few (2/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 2 | 100% | +0.30% | +0.22 to +0.38% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 2 | 50% | +0.14% | -0.35 to +0.63% |  | too few (2/10) |
| monthly | PCR down · call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.03 to +0.03% | 0% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 2 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.17% | +0.02 to +0.33% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +1.14% | +1.14 to +1.14% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 100% | +0.90% | +0.90 to +0.90% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -1.13% | -1.13 to -1.13% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · near put wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +1.21% | +1.21 to +1.21% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.23% | -0.23 to -0.23% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| weekly | PCR down · unwinding · walls up · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| weekly | PCR down · quiet OI · walls up · mid walls | 1 | 100% | +0.18% | +0.18 to +0.18% | 100% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.61% | -0.61 to -0.61% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls up · mid walls | 1 | 100% | +0.78% | +0.78 to +0.78% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.59% | +0.59 to +0.59% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls up · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near put wall | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · near put wall | 1 | 100% | +0.64% | +0.64 to +0.64% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls down · near call wall | 1 | 0% | -0.14% | -0.14 to -0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +0.16% | +0.16 to +0.16% | 100% of 1 | too few (1/10) |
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
| monthly | PCR down · put and call writing · walls same · near put wall | 2 | 50% | -0.74% | -1.75 to +0.27% |  | too few (2/10) |
| monthly | PCR down · put writing · walls up · mid walls | 2 | 0% | -0.50% | -0.98 to -0.02% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | +0.53% | -0.63 to +1.68% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.55% | +0.51 to +0.58% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 2 | 100% | +0.66% | +0.27 to +1.06% | 50% of 2 | too few (2/10) |
| weekly | PCR down · call writing · walls same · near call wall | 2 | 0% | -0.23% | -0.34 to -0.12% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · near put wall | 2 | 50% | +0.81% | -0.51 to +2.12% | 50% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 2 | 100% | +0.34% | +0.06 to +0.63% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.73% | -0.12 to +1.58% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 0% | -0.51% | -0.51 to -0.51% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.65% | -0.65 to -0.65% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 1 | 0% | -0.94% | -0.94 to -0.94% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% |  | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.51% | +0.51 to +0.51% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -0.90% | -0.90 to -0.90% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.58% | +0.58 to +0.58% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +1.68% | +1.68 to +1.68% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 100% | +0.68% | +0.68 to +0.68% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls same · near put wall | 1 | 100% | +1.06% | +1.06 to +1.06% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · near put wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +1.14% | +1.14 to +1.14% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.38% | +0.38 to +0.38% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +1.58% | +1.58 to +1.58% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.61% | -0.61 to -0.61% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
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
| intraday | monthly | writers even · few weak writers | 366 | 59% | +0.11% | up |
| intraday | weekly | writers even · few weak writers | 215 | 61% | +0.13% | up |
| intraday | weekly | call writers stronger · few weak writers | 131 | 65% | +0.10% | up |
| intraday | monthly | writers even · weak calls | 106 | 71% | +0.12% | up |
| intraday | weekly | put writers stronger · weak calls | 88 | 71% | +0.26% | up |
| intraday | monthly | put writers stronger · weak calls | 63 | 85% | +0.57% | up |
| intraday | weekly | call writers stronger · weak puts | 55 | 78% | +0.32% | up |
| intraday | monthly | writers even · weak puts | 51 | 81% | +0.34% | up |
| intraday | weekly | put writers stronger · few weak writers | 47 | 82% | +0.34% | up |
| intraday | weekly | writers even · weak calls | 37 | 57% | +0.20% | no clear direction |
| intraday | weekly | writers even · weak puts | 28 | 61% | +0.16% | no clear direction |
| intraday | monthly | call writers stronger · few weak writers | 19 | 50% | +0.01% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 16 | 53% | +0.08% | no clear direction |
| intraday | monthly | call writers stronger · weak puts | 13 | 83% | +0.34% | up |
| intraday | monthly | put writers stronger · few weak writers | 7 | 29% | -0.51% | too few (7/10) |
| intraday | weekly | call writers stronger · weak calls | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides | 1 | 100% | +0.10% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides | 1 | 0% | -0.29% | too few (1/10) |
| day | monthly | writers even · few weak writers | 27 | 52% | +0.10% | no clear direction |
| day | weekly | writers even · few weak writers | 15 | 60% | +0.23% | no clear direction |
| day | weekly | put writers stronger · weak calls | 9 | 67% | +0.05% | too few (9/10) |
| day | monthly | writers even · weak calls | 8 | 62% | +0.34% | too few (8/10) |
| day | weekly | call writers stronger · few weak writers | 7 | 57% | +0.59% | too few (7/10) |
| day | weekly | writers even · weak puts | 5 | 20% | -0.39% | too few (5/10) |
| day | monthly | put writers stronger · weak calls | 4 | 100% | +0.88% | too few (4/10) |
| day | weekly | call writers stronger · weak puts | 4 | 33% | +0.32% | too few (3/10) |
| day | monthly | call writers stronger · few weak writers | 3 | 33% | +0.27% | too few (3/10) |
| day | monthly | writers even · weak puts | 3 | 67% | +0.70% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 100% | +0.95% | too few (3/10) |
| day | weekly | writers even · weak calls | 2 | 50% | +1.00% | too few (2/10) |
| day | monthly | call writers stronger · weak puts | 1 |  |  | too few (0/10) |
| day | weekly | writers even · weak on both sides | 1 | 100% | +0.11% | too few (1/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 126 | 59% | +0.14% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 124 | 47% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 81 | 52% | -0.00% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 71 | 71% | +0.28% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 63 | 61% | +0.06% | no clear direction |
| intraday | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 57 | 78% | +0.39% | up |
| intraday | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 49 | 85% | +0.68% | up |
| intraday | monthly | writers even · weak calls · weekly bearish · 125m up | 45 | 93% | +0.31% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m up | 44 | 44% | -0.06% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m up | 38 | 79% | +0.23% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 37 | 61% | +0.14% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 35 | 78% | +0.14% | up |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 30 | 58% | +0.01% | no clear direction |
| intraday | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 28 | 92% | +0.34% | up |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m up | 28 | 77% | +0.29% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 22 | 80% | +0.20% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m down | 19 | 69% | +0.09% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m sideways | 19 | 37% | -0.11% | no clear direction |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 18 | 94% | +0.26% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 18 | 94% | +0.48% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m sideways | 17 | 88% | +0.14% | up |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 17 | 35% | -0.11% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 16 | 80% | +0.42% | up |
| intraday | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 14 | 83% | +0.16% | up |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 14 | 62% | +0.29% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 14 | 38% | -0.10% | no clear direction |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m up | 14 | 100% | +0.73% | up |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m down | 12 | 100% | +0.55% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 12 | 91% | +0.33% | up |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 12 | 75% | +0.52% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 11 | 78% | +0.26% | too few (9/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 10 | 56% | +0.05% | too few (9/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 10 | 44% | +0.12% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 10 | 22% | -0.10% | too few (9/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m down | 9 | 88% | +0.37% | too few (8/10) |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 8 | 71% | +0.10% | too few (7/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 8 | 88% | +0.33% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m sideways | 8 | 88% | +0.31% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 8 | 0% | -0.26% | too few (6/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 6 | 50% | +0.02% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m up | 5 | 40% | +0.15% | too few (5/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 5 | 75% | +0.26% | too few (4/10) |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m down | 5 | 50% | -0.20% | too few (4/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 4 | 67% | +0.09% | too few (3/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.23% | too few (3/10) |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m sideways | 4 | 33% | -0.06% | too few (3/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m sideways | 4 | 100% | +0.22% | too few (4/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bearish · 125m down | 3 | 100% | +0.84% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly bearish · 125m sideways | 3 | 0% | -0.83% | too few (3/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 67% | +0.09% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bearish · 125m sideways | 2 | 100% | +0.39% | too few (2/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m sideways | 2 | 100% | +0.59% | too few (2/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 2 | 0% | -0.49% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m up | 2 | 0% | -0.16% | too few (2/10) |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m sideways | 2 | 0% | -0.29% | too few (2/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m up | 2 | 0% | -0.27% | too few (1/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.02% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -1.33% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m down | 1 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 1 | 100% | +0.10% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.18% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.40% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides · weekly sideways · 125m up | 1 | 0% | -0.29% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m down | 1 | 100% | +0.36% | too few (1/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m up | 1 | 100% | +0.91% | too few (1/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m sideways | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 9 | 56% | -0.27% | too few (9/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 8 | 50% | +0.19% | too few (8/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 6 | 67% | -0.11% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 50% | +0.01% | too few (6/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m up | 4 | 75% | +0.75% | too few (4/10) |
| day | monthly | writers even · weak calls · weekly bearish · 125m up | 4 | 75% | +0.88% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.26% | too few (4/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m down | 3 | 33% | -0.08% | too few (3/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m up | 3 | 33% | -0.47% | too few (3/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 3 | 0% | -0.20% | too few (3/10) |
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
| day | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.51% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.58% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.18% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 1 | 0% | -0.54% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m down | 1 | 0% | -0.39% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m up | 1 | 100% | +2.01% | too few (1/10) |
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
