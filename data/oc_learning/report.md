# Nifty option chain pattern log
Updated 2026-12-28 09:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 1196 snapshots over 49 trading days
- 1324 patterns logged; 232 different patterns so far

## Latest read (2026-12-28 09:45:18)

Nifty trend: weekly **bullish**, 125-min **down**, 25-min (timing) **down**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2026-12-29 (weekly) | 1.2 | 25239 | 1.045 | 25300 | 25200 | 26000 | ±0.68% (25068-25409) | 16.13 |
| 2027-01-25 (monthly) | 28.2 | 25241 | 1.562 | 25500 | 25000 | 25500 | ±2.89% (24512-25969) | 13.07 |

- **Weekly, last 30 min**: `PCR up · put and call writing · walls up · near put wall`. Seen 8 times before; Nifty was up after it 75% of the time, average +0.50%. Too few outcomes (8/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 78 times before; Nifty was up after it 76% of the time, average +0.28%. History points to a bull call debit spread, ATM to about the call wall 26000.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 1 times before; Nifty was up after it 0% of the time, average -0.14%. Too few outcomes (1/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls up · near put wall`. Seen 1 times before; Nifty was up after it 100% of the time, average +0.84%. Too few outcomes (1/20) to trade on.
  - Writers: `call writers stronger · weak puts`. Seen 4 times before; Nifty was up after it 25% of the time, average +0.20%. Too few outcomes (4/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR up · unwinding · walls down · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 394 times before; Nifty was up after it 59% of the time, average +0.11%. History points to a bull call debit spread, ATM to about the call wall 25500.
  - Same, only when the trend was `weekly bullish · 125m down`: Seen 1 times before; Nifty was up after it 0% of the time, average -0.16%. Too few outcomes (1/20) to trade on.
- **Monthly, today vs previous day**: `PCR up · put and call writing · walls down · mid walls`. Seen 1 times before; Nifty was up after it 0% of the time, average -0.08%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 29 times before; Nifty was up after it 48% of the time, average +0.06%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m down`: New pattern, never seen before. Logged; nothing to go on yet.

## Strong vs weak writers, weekly 2026-12-29

Strongest call writers at 25500, strongest put writers at 25000; weakest call writers at -, weakest put writers at 25300. Covers 98% of near-money call OI and 98% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 24900 | 2907 | 2398 | 509.1 | 25340 | 370.6 | 25409 | +170 | +138.5 | strong |
| Call | 24950 | 1697 | 1565 | 399.6 | 25300 | 323.9 | 25350 | +111 | +75.8 | medium |
| Call | 25000 | 43036 | 24443 | 615.3 | 25481 | 282.0 | 25615 | +377 | +333.3 | strong |
| Call | 25050 | 4425 | 4394 | 293.3 | 25283 | 236.8 | 25343 | +105 | +56.4 | medium |
| Call | 25100 | 24063 | 23667 | 251.0 | 25281 | 197.5 | 25351 | +112 | +53.5 | medium |
| Call | 25150 | 33520 | 33416 | 179.2 | 25257 | 157.8 | 25329 | +91 | +21.4 | medium |
| Call | 25200 | 148116 | 147213 | 146.7 | 25258 | 122.2 | 25347 | +108 | +24.5 | medium |
| Call | 25250 | 144837 | 144727 | 119.7 | 25258 | 92.8 | 25370 | +131 | +26.9 | strong |
| Call | 25300 | 282130 | 281701 | 110.6 | 25276 | 68.0 | 25411 | +172 | +42.6 | strong |
| Call | 25350 | 145378 | 145371 | 97.9 | 25293 | 47.8 | 25448 | +209 | +50.1 | strong |
| Call | 25400 | 303740 | 303303 | 114.9 | 25338 | 32.9 | 25515 | +276 | +82.0 | strong |
| Call | 25450 | 130331 | 130232 | 90.1 | 25347 | 22.8 | 25540 | +301 | +67.3 | strong |
| Call | 25500 | 323132 | 316858 | 107.5 | 25371 | 15.6 | 25607 | +369 | +91.9 | strong |
| Call | 25550 | 100755 | 100752 | 81.2 | 25378 | 10.5 | 25631 | +393 | +70.7 | strong |
| Call | 25600 | 179839 | 179475 | 87.7 | 25397 | 7.6 | 25688 | +449 | +80.0 | strong |
| Put | 24900 | 128291 | 128062 | 14.3 | 25353 | 9.2 | 24886 | +353 | +5.2 | strong |
| Put | 24950 | 57922 | 57570 | 17.0 | 25354 | 12.2 | 24933 | +306 | +4.7 | strong |
| Put | 25000 | 277115 | 260365 | 38.0 | 25389 | 17.0 | 24962 | +277 | +21.0 | strong |
| Put | 25050 | 76361 | 76267 | 25.5 | 25304 | 23.2 | 25024 | +214 | +2.3 | strong |
| Put | 25100 | 161708 | 160206 | 34.2 | 25321 | 31.5 | 25066 | +173 | +2.7 | strong |
| Put | 25150 | 173452 | 173432 | 44.0 | 25267 | 43.4 | 25106 | +133 | +0.6 | strong |
| Put | 25200 | 352097 | 351208 | 60.3 | 25296 | 58.7 | 25140 | +99 | +1.6 | medium |
| Put | 25250 | 197874 | 197822 | 77.7 | 25277 | 77.8 | 25172 | +66 | -0.1 | medium |
| Put | 25300 | 192973 | 192171 | 99.9 | 25321 | 102.0 | 25200 | +39 | -2.2 | weak |
| Put | 25350 | 49298 | 49292 | 115.4 | 25340 | 133.1 | 25235 | +4 | -17.7 | weak |
| Put | 25400 | 116859 | 116167 | 125.8 | 25421 | 169.5 | 25274 | -36 | -43.7 | weak |
| Put | 25450 | 32040 | 32036 | 133.7 | 25423 | 208.0 | 25316 | -78 | -74.3 | weak |
| Put | 25500 | 104841 | 96019 | 189.4 | 25496 | 251.2 | 25311 | -72 | -61.8 | weak |
| Put | 25550 | 22327 | 22320 | 174.9 | 25488 | 296.6 | 25375 | -136 | -121.7 | weak |
| Put | 25600 | 40578 | 40147 | 217.3 | 25562 | 340.6 | 25383 | -144 | -123.4 | weak |

## Strong vs weak writers, monthly 2027-01-25

Strongest call writers at 25500, strongest put writers at 25500; weakest call writers at -, weakest put writers at 25600. Covers 57% of near-money call OI and 45% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 24900 | 378 | 120 | 733.2 | 25298 | 646.0 | 25633 | +393 | +87.2 | strong |
| Call | 24950 | 26 | 8 | 699.7 | 25303 | 624.0 | 25650 | +409 | +75.6 | strong |
| Call | 25000 | 27867 | 11097 | 710.9 | 25350 | 584.9 | 25711 | +470 | +126.0 | strong |
| Call | 25050 | 161 | 70 | 686.2 | 25361 | 549.1 | 25736 | +496 | +137.1 | strong |
| Call | 25100 | 1955 | 1712 | 606.6 | 25307 | 519.8 | 25707 | +466 | +86.9 | strong |
| Call | 25150 | 126 | 89 | 558.3 | 25304 | 485.9 | 25708 | +468 | +72.3 | strong |
| Call | 25200 | 4413 | 3200 | 499.5 | 25275 | 458.5 | 25699 | +459 | +41.0 | strong |
| Call | 25250 | 368 | 262 | 486.8 | 25283 | 430.8 | 25737 | +496 | +56.0 | strong |
| Call | 25300 | 9593 | 8057 | 461.6 | 25292 | 402.9 | 25762 | +521 | +58.6 | strong |
| Call | 25350 | 779 | 664 | 426.7 | 25290 | 374.1 | 25777 | +536 | +52.6 | strong |
| Call | 25400 | 13958 | 11955 | 406.0 | 25294 | 345.5 | 25806 | +565 | +60.5 | strong |
| Call | 25450 | 839 | 675 | 443.4 | 25396 | 322.2 | 25893 | +653 | +121.1 | strong |
| Call | 25500 | 78380 | 55728 | 371.7 | 25314 | 297.0 | 25872 | +631 | +74.7 | strong |
| Call | 25550 | 643 | 231 | 360.1 | 25340 | 276.9 | 25910 | +670 | +83.2 | strong |
| Call | 25600 | 14501 | 10104 | 347.7 | 25357 | 253.1 | 25948 | +707 | +94.7 | strong |
| Put | 24900 | 8908 | 4011 | 161.0 | 25327 | 175.7 | 24739 | +502 | -14.7 | strong |
| Put | 24950 | 604 | 314 | 167.7 | 25349 | 192.1 | 24782 | +458 | -24.4 | strong |
| Put | 25000 | 83535 | 36164 | 188.5 | 25315 | 205.1 | 24812 | +429 | -16.6 | strong |
| Put | 25050 | 371 | 164 | 209.6 | 25297 | 221.2 | 24840 | +400 | -11.6 | strong |
| Put | 25100 | 9678 | 5346 | 209.0 | 25355 | 239.6 | 24891 | +350 | -30.6 | strong |
| Put | 25150 | 538 | 258 | 234.4 | 25332 | 260.0 | 24916 | +325 | -25.6 | strong |
| Put | 25200 | 8779 | 2779 | 265.0 | 25284 | 277.6 | 24935 | +306 | -12.6 | strong |
| Put | 25250 | 1528 | 1138 | 254.5 | 25385 | 297.4 | 24995 | +245 | -42.9 | strong |
| Put | 25300 | 13574 | 8712 | 303.4 | 25287 | 319.7 | 24997 | +244 | -16.3 | strong |
| Put | 25350 | 747 | 401 | 297.5 | 25364 | 343.0 | 25053 | +188 | -45.5 | strong |
| Put | 25400 | 17886 | 12337 | 336.8 | 25314 | 364.6 | 25063 | +177 | -27.8 | strong |
| Put | 25450 | 497 | 192 | 335.5 | 25364 | 390.6 | 25115 | +126 | -55.1 | strong |
| Put | 25500 | 87941 | 49025 | 379.6 | 25315 | 412.8 | 25120 | +120 | -33.2 | strong |
| Put | 25550 | 420 | 96 | 383.2 | 25365 | 442.9 | 25167 | +74 | -59.8 | medium |
| Put | 25600 | 12506 | 8578 | 408.4 | 25364 | 468.2 | 25192 | +49 | -59.8 | weak |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 73 | 63% | +0.23% | -0.44 to +1.38% | 50% of 2 | up |
| monthly | PCR flat · quiet OI · walls same · near call wall | 57 | 73% | +0.20% | -0.97 to +1.68% | 0% of 1 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 44 | 72% | +0.15% | -0.28 to +1.09% | 0% of 1 | up |
| weekly | PCR up · put writing · walls same · near call wall | 31 | 76% | +0.27% | -0.36 to +0.92% | 29% of 7 | up |
| weekly | PCR down · call writing · walls same · near put wall | 27 | 70% | +0.22% | -1.00 to +1.08% | 38% of 8 | up |
| weekly | PCR down · call writing · walls same · mid walls | 27 | 74% | +0.15% | -0.43 to +0.83% | 33% of 9 | up |
| monthly | PCR flat · put writing · walls same · mid walls | 26 | 72% | +0.21% | -0.67 to +1.02% | 50% of 2 | up |
| weekly | PCR up · put writing · walls same · mid walls | 25 | 56% | +0.11% | -0.68 to +0.89% | 62% of 8 | no clear direction |
| weekly | PCR up · put writing · walls same · near put wall | 25 | 68% | +0.13% | -0.61 to +1.21% | 56% of 9 | no clear direction |
| monthly | PCR up · quiet OI · walls same · mid walls | 23 | 70% | +0.20% | -0.39 to +0.91% | 50% of 2 | no clear direction |
| monthly | PCR down · quiet OI · walls same · mid walls | 22 | 83% | +0.32% | -0.57 to +0.86% | 0% of 1 | up |
| monthly | PCR flat · put and call writing · walls same · near put wall | 20 | 55% | +0.03% | -1.01 to +1.12% | 100% of 1 | no clear direction |
| weekly | PCR down · unwinding · walls same · mid walls | 20 | 62% | +0.07% | -0.40 to +0.90% | 62% of 8 | no clear direction |
| weekly | PCR down · call writing · walls same · near call wall | 18 | 33% | +0.03% | -0.66 to +0.91% | 43% of 7 | no clear direction |
| monthly | PCR down · call writing · walls same · mid walls | 17 | 33% | -0.02% | -0.51 to +0.82% | 50% of 2 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 17 | 71% | +0.33% | -0.07 to +1.52% | 43% of 7 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · mid walls | 16 | 69% | +0.16% | -0.32 to +0.71% | 50% of 2 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 16 | 56% | +0.28% | -0.71 to +1.70% | 50% of 2 | no clear direction |
| weekly | PCR up · put and call writing · walls same · near put wall | 15 | 80% | +0.29% | -1.22 to +1.24% | 50% of 6 | up |
| weekly | PCR up · put writing · walls up · near put wall | 15 | 60% | +0.29% | -0.20 to +1.65% | 43% of 7 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 15 | 53% | +0.22% | -0.78 to +0.99% | 80% of 5 | no clear direction |
| monthly | PCR up · put and call writing · walls same · mid walls | 15 | 67% | +0.14% | -0.24 to +0.63% | 50% of 2 | no clear direction |
| weekly | PCR flat · unwinding · walls same · mid walls | 14 | 83% | +0.15% | -0.14 to +0.69% | 60% of 5 | up |
| monthly | PCR flat · put writing · walls same · near put wall | 14 | 75% | +0.11% | -0.83 to +0.98% | 0% of 1 | no clear direction |
| weekly | PCR down · unwinding · walls same · near put wall | 14 | 67% | +0.13% | -0.29 to +0.60% | 43% of 7 | no clear direction |
| monthly | PCR flat · call writing · walls same · near put wall | 14 | 71% | +0.05% | -1.07 to +0.54% | 100% of 1 | no clear direction |
| monthly | PCR flat · put writing · walls same · near call wall | 14 | 67% | +0.32% | -0.50 to +1.56% | 0% of 1 | no clear direction |
| weekly | PCR down · call writing · walls down · mid walls | 13 | 62% | +0.12% | -0.70 to +0.54% | 50% of 4 | no clear direction |
| monthly | PCR down · quiet OI · walls same · near call wall | 12 | 56% | -0.05% | -0.61 to +0.26% | 0% of 1 | too few (9/10) |
| weekly | PCR up · put writing · walls up · mid walls | 12 | 58% | +0.23% | -0.47 to +1.40% | 50% of 4 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near put wall | 12 | 42% | +0.04% | -0.89 to +1.17% | 50% of 4 | no clear direction |
| monthly | PCR up · quiet OI · walls same · near call wall | 11 | 82% | +0.20% | -0.49 to +0.62% | 0% of 1 | up |
| monthly | PCR up · put writing · walls same · near call wall | 11 | 50% | +0.18% | -0.40 to +0.93% | 50% of 2 | no clear direction |
| monthly | PCR down · put and call writing · walls same · mid walls | 11 | 73% | +0.23% | -0.24 to +1.13% | 50% of 2 | no clear direction |
| weekly | PCR up · unwinding · walls same · mid walls | 10 | 89% | +0.31% | -0.05 to +1.06% | 67% of 6 | too few (9/10) |
| weekly | PCR flat · unwinding · walls same · near put wall | 10 | 75% | +0.21% | -0.11 to +0.90% | 50% of 4 | too few (8/10) |
| monthly | PCR up · put writing · walls same · mid walls | 10 | 70% | +0.38% | -0.29 to +0.85% | 50% of 2 | no clear direction |
| monthly | PCR flat · call writing · walls same · mid walls | 10 | 78% | +0.39% | -0.37 to +1.25% | 50% of 2 | too few (9/10) |
| monthly | PCR down · call writing · walls same · near call wall | 9 | 71% | +0.22% | -0.78 to +1.18% | 50% of 2 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 9 | 78% | +0.21% | -0.16 to +0.62% | 50% of 4 | too few (9/10) |
| monthly | PCR up · quiet OI · walls same · near put wall | 9 | 75% | +0.10% | -0.29 to +0.48% | 0% of 1 | too few (8/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 9 | 67% | +0.08% | -0.99 to +1.17% | 40% of 5 | too few (9/10) |
| weekly | PCR down · call writing · walls down · near call wall | 9 | 67% | +0.43% | -0.35 to +1.68% | 75% of 4 | too few (9/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 9 | 75% | +0.50% | -1.02 to +1.82% | 33% of 6 | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 9 | 56% | +0.05% | -0.83 to +0.75% | 67% of 3 | too few (9/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 8 | 62% | -0.14% | -0.96 to +0.40% | 0% of 1 | too few (8/10) |
| monthly | PCR down · quiet OI · walls same · near put wall | 8 | 57% | +0.03% | -0.37 to +0.57% | 0% of 1 | too few (7/10) |
| weekly | PCR flat · unwinding · walls up · near put wall | 8 | 80% | +0.10% | -0.52 to +0.66% | 100% of 4 | too few (5/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 8 | 38% | -0.02% | -0.74 to +0.62% | 50% of 2 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 8 | 50% | +0.23% | -1.11 to +1.69% | 40% of 5 | too few (8/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 8 | 71% | +0.12% | -0.08 to +0.39% | 40% of 5 | too few (7/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 8 | 67% | +0.24% | -0.14 to +0.91% | 0% of 1 | too few (6/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 7 | 71% | +0.02% | -0.52 to +0.30% | 50% of 2 | too few (7/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 7 | 33% | +0.07% | -0.29 to +0.76% | 50% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 7 | 75% | +0.20% | -0.02 to +0.37% | 100% of 3 | too few (4/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 7 | 86% | +0.16% | -0.34 to +0.59% | 0% of 5 | too few (7/10) |
| weekly | PCR down · call writing · walls down · near put wall | 7 | 57% | +0.08% | -0.51 to +0.73% | 33% of 3 | too few (7/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 7 | 43% | +0.08% | -0.37 to +0.53% | 67% of 3 | too few (7/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 7 | 57% | +0.09% | -0.32 to +0.68% | 50% of 6 | too few (7/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 7 | 29% | -0.20% | -0.77 to +0.99% | 67% of 3 | too few (7/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 6 | 50% | +0.09% | -0.20 to +0.33% | 100% of 1 | too few (6/10) |
| weekly | PCR up · put writing · walls down · near call wall | 6 | 83% | +0.57% | -0.42 to +1.56% | 50% of 4 | too few (6/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 6 | 100% | +0.54% | +0.47 to +0.61% | 67% of 3 | too few (3/10) |
| weekly | PCR down · unwinding · walls down · near call wall | 6 | 75% | +0.33% | -0.01 to +1.22% | 67% of 3 | too few (4/10) |
| monthly | PCR up · call writing · walls same · mid walls | 6 | 50% | +0.12% | -0.19 to +0.49% | 100% of 2 | too few (4/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 6 | 100% | +0.22% | +0.06 to +0.59% | 100% of 1 | too few (6/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 67% | +0.18% | -0.10 to +0.59% | 100% of 1 | too few (6/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 6 | 67% | +0.17% | -0.57 to +0.78% | 20% of 5 | too few (6/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 6 | 67% | +0.39% | -0.57 to +1.65% | 0% of 1 | too few (6/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 6 | 67% | +0.26% | -0.18 to +0.56% | 33% of 3 | too few (6/10) |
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
| weekly | PCR flat · call writing · walls down · mid walls | 5 | 80% | +0.15% | -0.25 to +0.48% | 67% of 3 | too few (5/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 5 | 80% | +0.31% | -0.40 to +1.05% | 25% of 4 | too few (5/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 5 | 100% | +0.24% | +0.08 to +0.65% | 67% of 3 | too few (5/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 5 | 0% | -0.23% | -0.61 to -0.05% | 100% of 1 | too few (4/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 5 | 60% | -0.06% | -0.37 to +0.21% | 33% of 3 | too few (5/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 4 | 100% | +0.53% | +0.02 to +1.21% | 100% of 1 | too few (4/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 4 | 50% | +0.03% | -0.38 to +0.40% | 50% of 2 | too few (4/10) |
| weekly | PCR up · call writing · walls same · near call wall | 4 | 50% | -0.01% | -0.51 to +0.62% | 100% of 3 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 4 | 100% | +0.38% | +0.12 to +0.65% | 67% of 3 | too few (4/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 4 | 100% | +0.10% | +0.02 to +0.21% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · near put wall | 4 | 75% | +0.32% | -0.18 to +0.91% | 33% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 4 | 25% | +0.00% | -0.57 to +0.72% | 50% of 2 | too few (4/10) |
| monthly | PCR up · call writing · walls same · near call wall | 4 | 25% | -0.26% | -0.51 to +0.29% | 50% of 2 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 3 | 50% | -0.03% | -0.43 to +0.37% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 3 | 67% | -0.03% | -0.44 to +0.19% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 3 | 67% | +0.12% | -0.31 to +0.52% | 0% of 1 | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 3 | 67% | -0.09% | -1.22 to +0.65% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 3 | 100% | +0.35% | +0.17 to +0.65% | 100% of 1 | too few (3/10) |
| monthly | PCR up · call writing · walls same · near put wall | 3 | 100% | +0.30% | +0.18 to +0.48% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 100% | +1.01% | +0.17 to +1.86% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · near call wall | 3 | 100% | +0.33% | +0.33 to +0.33% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls same · near put wall | 3 | 100% | +0.37% | +0.04 to +0.72% | 33% of 3 | too few (3/10) |
| weekly | PCR up · quiet OI · walls same · near put wall | 3 | 67% | -0.08% | -0.83 to +0.41% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 3 | 50% | -0.04% | -0.28 to +0.20% | 67% of 3 | too few (2/10) |
| weekly | PCR up · call writing · walls down · mid walls | 3 | 67% | +0.18% | -0.61 to +0.64% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · call writing · walls up · near put wall | 3 | 67% | +0.19% | -0.55 to +1.02% | 33% of 3 | too few (3/10) |
| weekly | PCR down · call writing · walls up · near put wall | 3 | 67% | +0.13% | -0.39 to +0.52% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 3 | 67% | +0.06% | -0.19 to +0.23% |  | too few (3/10) |
| weekly | PCR down · put writing · walls same · mid walls | 3 | 33% | -0.01% | -0.08 to +0.11% | 67% of 3 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.14% | -0.49 to +0.34% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put writing · walls same · near put wall | 3 | 100% | +0.16% | +0.04 to +0.25% | 33% of 3 | too few (3/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 100% | +0.30% | +0.29 to +0.31% | 100% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.38% | +0.14 to +0.63% | 0% of 2 | too few (2/10) |
| monthly | PCR down · put writing · walls same · near call wall | 2 | 100% | +0.35% | +0.35 to +0.35% | 0% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 2 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 2 | 100% | +0.30% | +0.22 to +0.38% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 2 | 100% | +0.83% | +0.69 to +0.98% |  | too few (2/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 100% | +0.33% | +0.26 to +0.40% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 2 | 50% | -0.61% | -1.33 to +0.11% |  | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.17% | +0.02 to +0.33% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 100% | +0.73% | +0.62 to +0.85% | 0% of 2 | too few (2/10) |
| weekly | PCR down · quiet OI · walls same · mid walls | 2 | 100% | +0.33% | +0.17 to +0.49% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 2 | 100% | +0.38% | +0.16 to +0.60% | 100% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls down · near call wall | 2 | 50% | -0.01% | -0.24 to +0.21% | 50% of 2 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 2 | 100% | +0.25% | +0.18 to +0.32% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 2 | 100% | +0.05% | +0.04 to +0.05% | 100% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 2 | 50% | +0.14% | -0.35 to +0.63% |  | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +1.14% | +1.14 to +1.14% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.03 to +0.03% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 2 | 100% | +0.45% | +0.35 to +0.55% | 50% of 2 | too few (2/10) |
| weekly | PCR flat · unwinding · walls down · near call wall | 2 | 100% | +0.30% | +0.30 to +0.30% | 50% of 2 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 2 | 50% | -0.57% | -1.32 to +0.18% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% |  | too few (1/10) |
| monthly | PCR down · call writing · walls up · near put wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% |  | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -1.13% | -1.13 to -1.13% | 100% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +1.21% | +1.21 to +1.21% |  | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 100% | +0.90% | +0.90 to +0.90% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.23% | -0.23 to -0.23% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR down · unwinding · walls up · near call wall | 1 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR down · quiet OI · walls up · mid walls | 1 | 100% | +0.18% | +0.18 to +0.18% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls up · mid walls | 1 | 100% | +0.78% | +0.78 to +0.78% | 100% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.61% | -0.61 to -0.61% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.59% | +0.59 to +0.59% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 0% | -0.16% | -0.16 to -0.16% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR up · unwinding · walls up · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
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
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.61 to +1.12% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.73% | -0.39 to +2.40% | 0% of 1 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · mid walls | 3 | 33% | +0.16% | -0.34 to +1.05% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.50% | -1.75 to +0.79% | 100% of 3 | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 3 | 33% | -0.55% | -1.75 to +0.27% |  | too few (3/10) |
| monthly | PCR down · put writing · walls up · mid walls | 2 | 0% | -0.50% | -0.98 to -0.02% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls same · mid walls | 2 | 100% | +0.45% | +0.25 to +0.65% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 2 | 0% | -0.08% | -0.08 to -0.08% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 2 | 100% | +0.66% | +0.27 to +1.06% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.55% | +0.51 to +0.58% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 50% | -0.19% | -0.61 to +0.24% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls same · near call wall | 2 | 0% | -0.23% | -0.34 to -0.12% | 100% of 1 | too few (2/10) |
| weekly | PCR down · call writing · walls up · near put wall | 2 | 50% | +0.87% | -0.38 to +2.12% | 50% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 2 | 100% | +0.34% | +0.06 to +0.63% | 0% of 1 | too few (2/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 2 | 100% | +0.84% | +0.84 to +0.84% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | +0.53% | -0.63 to +1.68% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.73% | -0.12 to +1.58% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.65% | -0.65 to -0.65% |  | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% |  | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% |  | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 1 | 0% | -0.94% | -0.94 to -0.94% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% |  | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 | 100% | +0.04% | +0.04 to +0.04% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -0.90% | -0.90 to -0.90% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.58% | +0.58 to +0.58% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 0% | -0.38% | -0.38 to -0.38% |  | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +1.68% | +1.68 to +1.68% | 0% of 1 | too few (1/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 1 | 100% | +0.51% | +0.51 to +0.51% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 0% | -0.17% | -0.17 to -0.17% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 100% | +0.68% | +0.68 to +0.68% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls same · near put wall | 1 | 100% | +1.06% | +1.06 to +1.06% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +1.14% | +1.14 to +1.14% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.38% | +0.38 to +0.38% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +1.58% | +1.58 to +1.58% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.96% | -0.96 to -0.96% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.39% | -0.39 to -0.39% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.90% | -0.90 to -0.90% |  | too few (1/10) |
| weekly | PCR up · put writing · walls down · near call wall | 1 | 0% | -0.65% | -0.65 to -0.65% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · mid walls | 1 | 0% | -0.02% | -0.02 to -0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 100% | +0.63% | +0.63 to +0.63% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.98% | -0.98 to -0.98% | 100% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 395 | 59% | +0.11% | up |
| intraday | weekly | writers even · few weak writers | 221 | 62% | +0.13% | up |
| intraday | weekly | call writers stronger · few weak writers | 134 | 65% | +0.10% | up |
| intraday | monthly | writers even · weak calls | 106 | 71% | +0.12% | up |
| intraday | weekly | put writers stronger · weak calls | 88 | 71% | +0.26% | up |
| intraday | weekly | call writers stronger · weak puts | 79 | 76% | +0.28% | up |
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
| day | monthly | writers even · few weak writers | 30 | 48% | +0.06% | no clear direction |
| day | weekly | writers even · few weak writers | 15 | 60% | +0.23% | no clear direction |
| day | weekly | put writers stronger · weak calls | 9 | 67% | +0.05% | too few (9/10) |
| day | monthly | writers even · weak calls | 8 | 62% | +0.34% | too few (8/10) |
| day | weekly | call writers stronger · few weak writers | 7 | 57% | +0.61% | too few (7/10) |
| day | weekly | call writers stronger · weak puts | 5 | 25% | +0.20% | too few (4/10) |
| day | weekly | writers even · weak puts | 5 | 20% | -0.39% | too few (5/10) |
| day | monthly | put writers stronger · weak calls | 4 | 100% | +0.88% | too few (4/10) |
| day | monthly | call writers stronger · few weak writers | 3 | 33% | +0.31% | too few (3/10) |
| day | monthly | writers even · weak puts | 3 | 67% | +0.70% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 100% | +0.95% | too few (3/10) |
| day | weekly | writers even · weak calls | 3 | 67% | +0.75% | too few (3/10) |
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
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m down | 2 | 0% | -0.16% | too few (1/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m sideways | 2 | 100% | +0.59% | too few (2/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 2 | 0% | -0.49% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m up | 2 | 0% | -0.16% | too few (2/10) |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 2 | 0% | -0.14% | too few (1/10) |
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
| day | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 9 | 44% | +0.06% | too few (9/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m up | 9 | 56% | -0.27% | too few (9/10) |
| day | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 6 | 67% | -0.11% | too few (6/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 6 | 50% | +0.01% | too few (6/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m up | 4 | 75% | +0.75% | too few (4/10) |
| day | monthly | writers even · weak calls · weekly bearish · 125m up | 4 | 75% | +0.88% | too few (4/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m up | 4 | 50% | -0.26% | too few (4/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m down | 3 | 33% | -0.08% | too few (3/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 3 | 33% | +0.27% | too few (3/10) |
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
| day | monthly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.58% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.18% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 1 | 0% | -0.54% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 0% | -0.17% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m down | 1 | 0% | -0.39% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m up | 1 | 100% | +2.01% | too few (1/10) |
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
