# Nifty option chain pattern log
Updated 2027-01-01 13:56 IST. Learns only from live snapshots since 14 Oct 2026. Analysis only, not trading advice.

## Data
- 1306 snapshots over 53 trading days
- 1451 patterns logged; 240 different patterns so far

## Latest read (2027-01-01 13:45:19)

Nifty trend: weekly **bullish**, 125-min **sideways**, 25-min (timing) **up**. Each is up when the close is above its fast average and the fast average above the slow one, down when both are the other way, sideways otherwise (weekly 20/50 weeks; 125-min and 25-min 6/15 candles).

| Expiry | Days left | Spot | PCR near | Max pain | Put wall | Call wall | Implied move | ATM IV |
|---|---|---|---|---|---|---|---|---|
| 2027-01-05 (weekly) | 4.1 | 25271 | 1.045 | 25300 | 25200 | 25500 | ±0.89% (25045-25497) | 10.53 |
| 2027-01-25 (monthly) | 24.1 | 25263 | 1.074 | 25500 | 25000 | 25500 | ±2.56% (24617-25909) | 12.28 |

- **Weekly, last 30 min**: `PCR up · unwinding · walls same · near put wall`. Seen 8 times before; Nifty was up after it 71% of the time, average +0.12%. Too few outcomes (7/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 229 times before; Nifty was up after it 61% of the time, average +0.13%. History points to a bull put spread, short put at or below the put wall 25200.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 8 times before; Nifty was up after it 50% of the time, average +0.11%. Too few outcomes (8/20) to trade on.
- **Weekly, today vs previous day**: `PCR up · put and call writing · walls same · near put wall`. Seen 1 times before; Nifty was up after it 0% of the time, average -0.90%. Too few outcomes (1/20) to trade on.
  - Writers: `writers even · few weak writers`. Seen 15 times before; Nifty was up after it 60% of the time, average +0.23%. Too few outcomes (15/20) to trade on.
  - Same, only when the trend was `weekly bullish · 125m sideways`: New pattern, never seen before. Logged; nothing to go on yet.
- **Monthly, last 30 min**: `PCR flat · quiet OI · walls same · mid walls`. Seen 81 times before; Nifty was up after it 61% of the time, average +0.21%. No direction and the walls have not held reliably: no structure.
  - Writers: `writers even · few weak writers`. Seen 433 times before; Nifty was up after it 58% of the time, average +0.09%. History points to a bull call debit spread, ATM to about the call wall 25500.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 17 times before; Nifty was up after it 27% of the time, average -0.10%. Too few outcomes (15/20) to trade on.
- **Monthly, today vs previous day**: `PCR flat · quiet OI · walls same · mid walls`. New pattern, never seen before. Logged; nothing to go on yet.
  - Writers: `writers even · few weak writers`. Seen 32 times before; Nifty was up after it 47% of the time, average +0.03%. No direction and the walls have not held reliably: no structure.
  - Same, only when the trend was `weekly bullish · 125m sideways`: Seen 2 times before; Nifty was up after it 0% of the time, average -0.32%. Too few outcomes (2/20) to trade on.

## Strong vs weak writers, weekly 2027-01-05

Strongest call writers at 25300, strongest put writers at 25200; weakest call writers at 25100, weakest put writers at 25400. Covers 83% of near-money call OI and 88% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 24900 | 4909 | 4071 | 329.0 | 25145 | 405.5 | 25229 | -42 | -76.5 | weak |
| Call | 24950 | 3610 | 3448 | 291.5 | 25150 | 361.6 | 25241 | -29 | -70.1 | weak |
| Call | 25000 | 29990 | 24870 | 250.9 | 25133 | 316.6 | 25251 | -20 | -65.8 | weak |
| Call | 25050 | 9144 | 9012 | 208.7 | 25129 | 274.3 | 25259 | -12 | -65.6 | weak |
| Call | 25100 | 40460 | 38341 | 178.4 | 25133 | 235.2 | 25278 | +8 | -56.8 | weak |
| Call | 25150 | 26012 | 25648 | 155.2 | 25164 | 198.0 | 25305 | +34 | -42.8 | weak |
| Call | 25200 | 117376 | 104972 | 131.3 | 25165 | 164.1 | 25331 | +60 | -32.8 | medium |
| Call | 25250 | 91843 | 87765 | 121.8 | 25195 | 133.8 | 25372 | +101 | -11.9 | medium |
| Call | 25300 | 219719 | 204594 | 105.7 | 25209 | 106.3 | 25406 | +135 | -0.6 | strong |
| Call | 25350 | 137606 | 131075 | 91.1 | 25233 | 83.0 | 25441 | +170 | +8.1 | strong |
| Call | 25400 | 181503 | 148942 | 83.1 | 25236 | 63.4 | 25483 | +212 | +19.7 | strong |
| Call | 25450 | 140301 | 117142 | 80.5 | 25277 | 47.1 | 25531 | +260 | +33.4 | strong |
| Call | 25500 | 245437 | 194143 | 66.5 | 25246 | 34.7 | 25567 | +296 | +31.9 | strong |
| Call | 25550 | 80126 | 68609 | 51.3 | 25266 | 24.9 | 25601 | +330 | +26.4 | strong |
| Call | 25600 | 184481 | 143471 | 41.2 | 25261 | 17.4 | 25641 | +370 | +23.8 | strong |
| Put | 24900 | 98549 | 80711 | 36.7 | 25198 | 15.0 | 24863 | +408 | +21.7 | strong |
| Put | 24950 | 76838 | 73217 | 40.6 | 25224 | 19.8 | 24909 | +361 | +20.9 | strong |
| Put | 25000 | 260403 | 229301 | 50.1 | 25218 | 26.1 | 24950 | +321 | +24.0 | strong |
| Put | 25050 | 108101 | 104111 | 69.7 | 25196 | 33.9 | 24980 | +290 | +35.8 | strong |
| Put | 25100 | 206658 | 187323 | 85.6 | 25196 | 44.4 | 25014 | +256 | +41.2 | strong |
| Put | 25150 | 170026 | 167684 | 93.1 | 25203 | 57.1 | 25057 | +214 | +35.9 | strong |
| Put | 25200 | 334080 | 305004 | 104.8 | 25228 | 73.2 | 25095 | +176 | +31.6 | strong |
| Put | 25250 | 188460 | 184322 | 112.5 | 25252 | 92.3 | 25138 | +133 | +20.1 | strong |
| Put | 25300 | 243594 | 231223 | 119.8 | 25290 | 115.5 | 25180 | +91 | +4.3 | medium |
| Put | 25350 | 70334 | 68288 | 135.5 | 25313 | 142.4 | 25214 | +56 | -6.9 | medium |
| Put | 25400 | 74448 | 65981 | 142.0 | 25368 | 172.2 | 25258 | +13 | -30.2 | weak |
| Put | 25450 | 17781 | 16227 | 158.0 | 25380 | 207.6 | 25292 | -21 | -49.5 | weak |
| Put | 25500 | 57644 | 45909 | 182.2 | 25387 | 244.2 | 25318 | -47 | -62.0 | weak |
| Put | 25550 | 6614 | 6141 | 203.7 | 25396 | 284.4 | 25346 | -76 | -80.7 | weak |
| Put | 25600 | 17000 | 11685 | 216.1 | 25424 | 327.2 | 25384 | -113 | -111.1 | weak |

## Strong vs weak writers, monthly 2027-01-25

Strongest call writers at 25500, strongest put writers at 25500; weakest call writers at -, weakest put writers at 26000. Covers 79% of near-money call OI and 70% of put OI (the rest was open before it was watched, so its selling price is unknown).

| Side | Strike | OI | Of which tracked | Avg sold at | Spot when sold | Now | Break-even | Cushion (pts) | Writer P&L (pts) | Strength |
|---|---|---|---|---|---|---|---|---|---|---|
| Call | 24900 | 663 | 509 | 600.0 | 25183 | 623.8 | 25500 | +237 | -23.8 | strong |
| Call | 24950 | 84 | 75 | 568.3 | 25181 | 592.0 | 25518 | +255 | -23.7 | strong |
| Call | 25000 | 50159 | 35700 | 586.2 | 25229 | 551.2 | 25586 | +323 | +35.0 | strong |
| Call | 25050 | 312 | 276 | 487.1 | 25154 | 521.0 | 25537 | +274 | -34.0 | strong |
| Call | 25100 | 13210 | 13048 | 460.2 | 25161 | 483.5 | 25560 | +297 | -23.3 | strong |
| Call | 25150 | 974 | 960 | 431.8 | 25175 | 450.9 | 25582 | +319 | -19.2 | strong |
| Call | 25200 | 31296 | 30430 | 415.9 | 25184 | 419.9 | 25616 | +353 | -3.9 | strong |
| Call | 25250 | 3471 | 3457 | 437.1 | 25250 | 388.7 | 25687 | +424 | +48.4 | strong |
| Call | 25300 | 33602 | 32771 | 390.3 | 25224 | 361.4 | 25690 | +427 | +28.9 | strong |
| Call | 25350 | 1784 | 1741 | 376.4 | 25253 | 333.2 | 25726 | +463 | +43.2 | strong |
| Call | 25400 | 35791 | 34554 | 366.0 | 25266 | 307.3 | 25766 | +503 | +58.7 | strong |
| Call | 25450 | 1940 | 1874 | 329.3 | 25288 | 282.9 | 25779 | +516 | +46.4 | strong |
| Call | 25500 | 121376 | 104029 | 330.1 | 25280 | 258.2 | 25830 | +567 | +71.9 | strong |
| Call | 25550 | 3272 | 3197 | 320.2 | 25324 | 236.0 | 25870 | +607 | +84.2 | strong |
| Call | 25600 | 17844 | 15078 | 303.6 | 25319 | 215.6 | 25904 | +640 | +88.0 | strong |
| Put | 24900 | 11064 | 7393 | 162.4 | 25256 | 142.4 | 24738 | +526 | +20.0 | strong |
| Put | 24950 | 774 | 582 | 173.9 | 25273 | 156.6 | 24776 | +487 | +17.3 | strong |
| Put | 25000 | 95265 | 57236 | 188.7 | 25265 | 169.2 | 24811 | +452 | +19.4 | strong |
| Put | 25050 | 1209 | 1103 | 224.4 | 25184 | 185.8 | 24826 | +438 | +38.7 | strong |
| Put | 25100 | 19117 | 15929 | 235.3 | 25217 | 201.6 | 24865 | +398 | +33.8 | strong |
| Put | 25150 | 3690 | 3519 | 240.2 | 25209 | 220.2 | 24910 | +353 | +20.0 | strong |
| Put | 25200 | 36300 | 32259 | 272.5 | 25201 | 236.9 | 24928 | +336 | +35.6 | strong |
| Put | 25250 | 4274 | 4165 | 249.5 | 25308 | 257.4 | 25001 | +263 | -8.0 | strong |
| Put | 25300 | 30441 | 28097 | 313.3 | 25214 | 277.6 | 24987 | +276 | +35.7 | strong |
| Put | 25350 | 1851 | 1605 | 281.2 | 25333 | 299.4 | 25069 | +194 | -18.1 | strong |
| Put | 25400 | 32034 | 28859 | 324.9 | 25285 | 323.2 | 25075 | +188 | +1.7 | strong |
| Put | 25450 | 1440 | 1320 | 328.1 | 25311 | 349.3 | 25122 | +141 | -21.2 | strong |
| Put | 25500 | 116732 | 85846 | 370.2 | 25302 | 373.1 | 25130 | +133 | -2.9 | strong |
| Put | 25550 | 2874 | 2818 | 346.0 | 25345 | 395.9 | 25204 | +59 | -49.9 | medium |
| Put | 25600 | 16900 | 14375 | 395.3 | 25348 | 429.8 | 25205 | +58 | -34.5 | medium |

## 30-minute patterns (Nifty move to that day's close)

| Expiry | Pattern | Seen | Up after | Avg move to close | Range | Walls held to expiry | Lean |
|---|---|---|---|---|---|---|---|
| monthly | PCR flat · quiet OI · walls same · mid walls | 82 | 61% | +0.21% | -0.44 to +1.38% | 67% of 3 | no clear direction |
| monthly | PCR flat · quiet OI · walls same · near call wall | 59 | 71% | +0.18% | -1.15 to +1.68% | 0% of 2 | up |
| monthly | PCR flat · quiet OI · walls same · near put wall | 52 | 74% | +0.23% | -0.28 to +1.09% | 50% of 2 | up |
| weekly | PCR up · put writing · walls same · near call wall | 33 | 71% | +0.23% | -0.59 to +0.92% | 29% of 7 | up |
| weekly | PCR down · call writing · walls same · near put wall | 29 | 66% | +0.19% | -1.00 to +1.08% | 33% of 9 | no clear direction |
| weekly | PCR down · call writing · walls same · mid walls | 29 | 72% | +0.15% | -0.43 to +0.83% | 40% of 10 | up |
| monthly | PCR down · quiet OI · walls same · mid walls | 28 | 83% | +0.30% | -0.57 to +0.86% | 50% of 2 | up |
| weekly | PCR up · put writing · walls same · mid walls | 27 | 56% | +0.10% | -0.68 to +0.89% | 67% of 9 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · mid walls | 27 | 75% | +0.23% | -0.32 to +0.74% | 67% of 3 | up |
| weekly | PCR up · put writing · walls same · near put wall | 27 | 67% | +0.14% | -0.61 to +1.21% | 50% of 10 | no clear direction |
| monthly | PCR flat · put writing · walls same · mid walls | 26 | 72% | +0.21% | -0.67 to +1.02% | 67% of 3 | up |
| monthly | PCR up · quiet OI · walls same · mid walls | 25 | 64% | +0.16% | -0.57 to +0.91% | 67% of 3 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near put wall | 24 | 52% | +0.01% | -1.01 to +1.12% | 50% of 2 | no clear direction |
| weekly | PCR down · call writing · walls same · near call wall | 22 | 32% | -0.03% | -0.78 to +0.91% | 50% of 8 | no clear direction |
| weekly | PCR down · unwinding · walls same · mid walls | 22 | 62% | +0.07% | -0.40 to +0.90% | 67% of 9 | no clear direction |
| weekly | PCR up · put writing · walls up · near put wall | 21 | 71% | +0.30% | -0.20 to +1.65% | 38% of 8 | up |
| monthly | PCR down · call writing · walls same · mid walls | 18 | 33% | -0.02% | -0.51 to +0.82% | 67% of 3 | no clear direction |
| weekly | PCR down · unwinding · walls same · near call wall | 18 | 73% | +0.37% | -0.07 to +1.52% | 43% of 7 | no clear direction |
| monthly | PCR up · put and call writing · walls same · mid walls | 17 | 71% | +0.16% | -0.24 to +0.63% | 67% of 3 | no clear direction |
| weekly | PCR up · put and call writing · walls same · mid walls | 17 | 53% | +0.18% | -0.78 to +0.99% | 83% of 6 | no clear direction |
| monthly | PCR flat · put and call writing · walls same · near call wall | 16 | 56% | +0.28% | -0.71 to +1.70% | 50% of 2 | no clear direction |
| weekly | PCR up · put and call writing · walls same · near put wall | 16 | 81% | +0.28% | -1.22 to +1.24% | 43% of 7 | up |
| weekly | PCR flat · unwinding · walls same · mid walls | 15 | 85% | +0.16% | -0.14 to +0.69% | 67% of 6 | up |
| monthly | PCR flat · put writing · walls same · near call wall | 15 | 62% | +0.27% | -0.50 to +1.56% | 0% of 2 | no clear direction |
| weekly | PCR down · call writing · walls down · mid walls | 15 | 53% | +0.02% | -1.15 to +0.54% | 50% of 4 | no clear direction |
| weekly | PCR down · unwinding · walls same · near put wall | 14 | 67% | +0.13% | -0.29 to +0.60% | 43% of 7 | no clear direction |
| monthly | PCR flat · put writing · walls same · near put wall | 14 | 75% | +0.11% | -0.83 to +0.98% | 0% of 2 | no clear direction |
| monthly | PCR flat · call writing · walls same · near put wall | 14 | 71% | +0.05% | -1.07 to +0.54% | 100% of 2 | no clear direction |
| weekly | PCR flat · put and call writing · walls same · near put wall | 13 | 38% | +0.03% | -0.89 to +1.17% | 50% of 4 | no clear direction |
| weekly | PCR down · call writing · walls down · near call wall | 12 | 67% | +0.38% | -0.75 to +1.68% | 80% of 5 | no clear direction |
| monthly | PCR down · quiet OI · walls same · near call wall | 12 | 56% | -0.05% | -0.61 to +0.26% | 0% of 2 | too few (9/10) |
| weekly | PCR up · put writing · walls up · mid walls | 12 | 58% | +0.23% | -0.47 to +1.40% | 50% of 4 | no clear direction |
| monthly | PCR up · quiet OI · walls same · near call wall | 11 | 82% | +0.20% | -0.49 to +0.62% | 0% of 2 | up |
| monthly | PCR up · put writing · walls same · near call wall | 11 | 50% | +0.18% | -0.40 to +0.93% | 50% of 2 | no clear direction |
| weekly | PCR up · unwinding · walls same · mid walls | 11 | 90% | +0.32% | -0.05 to +1.06% | 67% of 6 | up |
| monthly | PCR down · put and call writing · walls same · mid walls | 11 | 73% | +0.23% | -0.24 to +1.13% | 67% of 3 | no clear direction |
| monthly | PCR flat · call writing · walls same · mid walls | 11 | 80% | +0.39% | -0.37 to +1.25% | 67% of 3 | no clear direction |
| weekly | PCR flat · unwinding · walls same · near put wall | 10 | 75% | +0.21% | -0.11 to +0.90% | 40% of 5 | too few (8/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 10 | 70% | +0.30% | -1.62 to +1.82% | 43% of 7 | no clear direction |
| monthly | PCR up · quiet OI · walls same · near put wall | 10 | 78% | +0.16% | -0.29 to +0.64% | 50% of 2 | too few (9/10) |
| weekly | PCR down · call writing · walls down · near put wall | 10 | 70% | +0.21% | -0.51 to +0.73% | 50% of 4 | no clear direction |
| monthly | PCR up · put writing · walls same · mid walls | 10 | 70% | +0.38% | -0.29 to +0.85% | 33% of 3 | no clear direction |
| weekly | PCR flat · unwinding · walls up · near put wall | 9 | 83% | +0.11% | -0.52 to +0.66% | 80% of 5 | too few (6/10) |
| weekly | PCR down · put and call writing · walls same · mid walls | 9 | 56% | +0.05% | -0.83 to +0.75% | 75% of 4 | too few (9/10) |
| weekly | PCR flat · put and call writing · walls same · mid walls | 9 | 78% | +0.21% | -0.16 to +0.62% | 50% of 4 | too few (9/10) |
| weekly | PCR up · unwinding · walls same · near put wall | 9 | 71% | +0.12% | -0.08 to +0.39% | 33% of 6 | too few (7/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 9 | 67% | +0.08% | -0.99 to +1.17% | 40% of 5 | too few (9/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 9 | 71% | +0.23% | -0.14 to +0.91% | 0% of 1 | too few (7/10) |
| monthly | PCR down · call writing · walls same · near call wall | 9 | 71% | +0.22% | -0.78 to +1.18% | 33% of 3 | too few (7/10) |
| monthly | PCR flat · unwinding · walls same · mid walls | 8 | 29% | -0.05% | -0.81 to +0.76% | 33% of 3 | too few (7/10) |
| monthly | PCR flat · call writing · walls same · near call wall | 8 | 62% | -0.14% | -0.96 to +0.40% | 0% of 2 | too few (8/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 8 | 50% | +0.23% | -1.11 to +1.69% | 40% of 5 | too few (8/10) |
| monthly | PCR up · unwinding · walls same · near call wall | 8 | 50% | +0.07% | -1.36 to +1.65% | 0% of 2 | too few (8/10) |
| weekly | PCR down · put and call writing · walls same · near put wall | 8 | 25% | -0.18% | -0.77 to +0.99% | 67% of 3 | too few (8/10) |
| monthly | PCR up · unwinding · walls same · mid walls | 8 | 62% | -0.07% | -0.74 to +0.30% | 33% of 3 | too few (8/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 8 | 38% | -0.02% | -0.74 to +0.62% | 33% of 3 | too few (8/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 8 | 88% | +0.22% | -0.34 to +0.69% | 0% of 5 | too few (8/10) |
| monthly | PCR down · quiet OI · walls same · near put wall | 8 | 57% | +0.03% | -0.37 to +0.57% | 0% of 2 | too few (7/10) |
| weekly | PCR down · unwinding · walls up · near put wall | 7 | 75% | +0.20% | -0.02 to +0.37% | 75% of 4 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 7 | 43% | +0.08% | -0.37 to +0.53% | 50% of 4 | too few (7/10) |
| weekly | PCR flat · quiet OI · walls same · mid walls | 7 | 57% | +0.09% | -0.32 to +0.68% | 57% of 7 | too few (7/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 7 | 71% | +0.25% | -0.57 to +0.78% | 20% of 5 | too few (7/10) |
| weekly | PCR up · unwinding · walls same · near call wall | 7 | 67% | -0.04% | -0.37 to +0.21% | 33% of 3 | too few (6/10) |
| weekly | PCR flat · call writing · walls same · near call wall | 7 | 57% | +0.25% | -0.38 to +0.93% | 50% of 2 | too few (7/10) |
| weekly | PCR down · unwinding · walls up · mid walls | 7 | 100% | +0.27% | +0.27 to +0.27% | 100% of 5 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · mid walls | 6 | 83% | +0.17% | -0.18 to +0.65% | 75% of 4 | too few (6/10) |
| weekly | PCR up · unwinding · walls down · mid walls | 6 | 100% | +0.54% | +0.47 to +0.61% | 67% of 3 | too few (3/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 6 | 50% | +0.09% | -0.20 to +0.33% | 50% of 2 | too few (6/10) |
| weekly | PCR down · unwinding · walls down · near call wall | 6 | 75% | +0.33% | -0.01 to +1.22% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · call writing · walls same · mid walls | 6 | 67% | +0.26% | -0.18 to +0.56% | 50% of 4 | too few (6/10) |
| monthly | PCR up · call writing · walls same · mid walls | 6 | 50% | +0.12% | -0.19 to +0.49% | 67% of 3 | too few (4/10) |
| weekly | PCR flat · unwinding · walls down · mid walls | 6 | 50% | +0.01% | -0.33 to +0.41% | 67% of 3 | too few (4/10) |
| monthly | PCR down · call writing · walls same · near put wall | 6 | 20% | +0.10% | -0.11 to +0.81% | 100% of 2 | too few (5/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 6 | 67% | +0.18% | -0.10 to +0.59% | 50% of 2 | too few (6/10) |
| weekly | PCR up · put writing · walls down · near call wall | 6 | 83% | +0.57% | -0.42 to +1.56% | 50% of 4 | too few (6/10) |
| monthly | PCR down · put writing · walls same · mid walls | 6 | 67% | +0.11% | -0.20 to +0.50% | 33% of 3 | too few (6/10) |
| monthly | PCR down · unwinding · walls same · near put wall | 6 | 100% | +0.22% | +0.06 to +0.59% | 50% of 2 | too few (6/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 6 | 83% | +0.29% | -0.14 to +0.54% | 33% of 3 | too few (6/10) |
| monthly | PCR flat · quiet OI · walls up · near put wall | 5 | 0% | -0.23% | -0.61 to -0.05% | 100% of 2 | too few (4/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 5 | 80% | +0.41% | -0.31 to +0.85% | 33% of 3 | too few (5/10) |
| weekly | PCR flat · unwinding · walls down · near put wall | 5 | 75% | +0.22% | -0.05 to +0.82% | 0% of 1 | too few (4/10) |
| weekly | PCR up · put writing · walls down · mid walls | 5 | 100% | +0.37% | +0.12 to +0.65% | 75% of 4 | too few (5/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 5 | 60% | +0.21% | -0.63 to +0.83% | 67% of 3 | too few (5/10) |
| weekly | PCR flat · call writing · walls same · near put wall | 5 | 80% | +0.31% | -0.40 to +1.05% | 25% of 4 | too few (5/10) |
| weekly | PCR flat · call writing · walls down · mid walls | 5 | 80% | +0.15% | -0.25 to +0.48% | 67% of 3 | too few (5/10) |
| weekly | PCR up · unwinding · walls up · mid walls | 5 | 75% | +0.11% | -0.19 to +0.32% | 0% of 2 | too few (4/10) |
| weekly | PCR flat · unwinding · walls same · near call wall | 5 | 67% | +0.16% | -0.09 to +0.50% | 100% of 3 | too few (3/10) |
| weekly | PCR up · unwinding · walls down · near call wall | 4 | 100% | +0.10% | +0.02 to +0.21% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put writing · walls same · near put wall | 4 | 75% | +0.32% | -0.18 to +0.91% | 33% of 3 | too few (4/10) |
| monthly | PCR flat · unwinding · walls same · near put wall | 4 | 100% | +0.46% | +0.17 to +0.78% | 50% of 2 | too few (4/10) |
| monthly | PCR down · unwinding · walls same · near call wall | 4 | 50% | -0.65% | -1.62 to +0.33% | 0% of 2 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls down · near call wall | 4 | 100% | +0.53% | +0.02 to +1.21% | 50% of 2 | too few (4/10) |
| weekly | PCR up · call writing · walls same · near call wall | 4 | 50% | -0.01% | -0.51 to +0.62% | 100% of 3 | too few (4/10) |
| weekly | PCR flat · put and call writing · walls down · near call wall | 4 | 25% | +0.00% | -0.57 to +0.72% | 50% of 2 | too few (4/10) |
| monthly | PCR up · call writing · walls same · near call wall | 4 | 25% | -0.26% | -0.51 to +0.29% | 33% of 3 | too few (4/10) |
| weekly | PCR up · unwinding · walls up · near call wall | 3 | 50% | -0.03% | -0.43 to +0.37% | 0% of 1 | too few (2/10) |
| weekly | PCR up · unwinding · walls down · near put wall | 3 | 67% | -0.03% | -0.44 to +0.19% | 0% of 1 | too few (3/10) |
| weekly | PCR up · call writing · walls down · mid walls | 3 | 67% | +0.18% | -0.61 to +0.64% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · put writing · walls up · near put wall | 3 | 100% | +0.41% | +0.34 to +0.55% | 33% of 3 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near put wall | 3 | 67% | +0.06% | -0.19 to +0.23% |  | too few (3/10) |
| monthly | PCR up · call writing · walls same · near put wall | 3 | 100% | +0.30% | +0.18 to +0.48% | 50% of 2 | too few (3/10) |
| monthly | PCR up · put writing · walls same · near put wall | 3 | 67% | -0.09% | -1.22 to +0.65% | 0% of 2 | too few (3/10) |
| monthly | PCR flat · unwinding · walls same · near call wall | 3 | 100% | +1.01% | +0.17 to +1.86% | 0% of 2 | too few (2/10) |
| weekly | PCR down · put writing · walls same · near put wall | 3 | 100% | +0.16% | +0.04 to +0.25% | 33% of 3 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls down · mid walls | 3 | 100% | +0.11% | +0.04 to +0.23% | 100% of 1 | too few (3/10) |
| monthly | PCR flat · quiet OI · walls up · mid walls | 3 | 67% | +0.12% | -0.31 to +0.52% | 0% of 2 | too few (3/10) |
| weekly | PCR up · quiet OI · walls same · near put wall | 3 | 67% | -0.08% | -0.83 to +0.41% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · quiet OI · walls same · near put wall | 3 | 100% | +0.37% | +0.04 to +0.72% | 33% of 3 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.14% | -0.49 to +0.34% | 50% of 2 | too few (3/10) |
| weekly | PCR down · put writing · walls same · mid walls | 3 | 33% | -0.01% | -0.08 to +0.11% | 67% of 3 | too few (3/10) |
| weekly | PCR flat · unwinding · walls up · mid walls | 3 | 50% | -0.04% | -0.28 to +0.20% | 67% of 3 | too few (2/10) |
| weekly | PCR down · call writing · walls up · near put wall | 3 | 67% | +0.13% | -0.39 to +0.52% | 50% of 2 | too few (3/10) |
| weekly | PCR flat · call writing · walls up · near put wall | 3 | 67% | +0.19% | -0.55 to +1.02% | 33% of 3 | too few (3/10) |
| monthly | PCR down · put writing · walls same · near call wall | 2 | 100% | +0.35% | +0.35 to +0.35% | 0% of 2 | too few (1/10) |
| monthly | PCR down · call writing · walls down · mid walls | 2 | 100% | +0.03% | +0.03 to +0.03% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near put wall | 2 | 0% | -0.83% | -1.36 to -0.29% | 100% of 1 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 2 | 100% | +1.14% | +1.14 to +1.14% | 0% of 1 | too few (1/10) |
| monthly | PCR down · quiet OI · walls up · near put wall | 2 | 100% | +0.25% | +0.18 to +0.32% | 0% of 2 | too few (2/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 2 | 100% | +0.17% | +0.02 to +0.33% | 100% of 1 | too few (2/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 2 | 50% | -0.61% | -1.33 to +0.11% | 100% of 1 | too few (2/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 2 | 100% | +0.33% | +0.26 to +0.40% | 50% of 2 | too few (2/10) |
| weekly | PCR down · call writing · walls up · mid walls | 2 | 100% | +0.73% | +0.62 to +0.85% | 0% of 2 | too few (2/10) |
| weekly | PCR down · quiet OI · walls same · mid walls | 2 | 100% | +0.33% | +0.17 to +0.49% | 100% of 2 | too few (2/10) |
| weekly | PCR down · unwinding · walls up · near call wall | 2 |  |  |  | 100% of 1 | too few (0/10) |
| weekly | PCR flat · unwinding · walls down · near call wall | 2 | 100% | +0.30% | +0.30 to +0.30% | 50% of 2 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 2 | 100% | +0.38% | +0.16 to +0.60% | 100% of 2 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls up · near call wall | 2 | 50% | -0.57% | -1.32 to +0.18% | 0% of 1 | too few (2/10) |
| monthly | PCR down · quiet OI · walls up · mid walls | 2 | 100% | +0.14% | +0.14 to +0.14% | 0% of 2 | too few (1/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 2 | 100% | +0.30% | +0.22 to +0.38% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls up · near call wall | 2 | 100% | +0.83% | +0.69 to +0.98% | 0% of 1 | too few (2/10) |
| monthly | PCR flat · put writing · walls down · mid walls | 2 | 50% | +0.14% | -0.35 to +0.63% | 100% of 1 | too few (2/10) |
| monthly | PCR down · call writing · walls up · near put wall | 2 | 100% | +0.14% | +0.04 to +0.25% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put writing · walls down · near call wall | 2 | 50% | -0.01% | -0.24 to +0.21% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 2 | 100% | +0.38% | +0.14 to +0.63% | 0% of 2 | too few (2/10) |
| weekly | PCR flat · call writing · walls down · near put wall | 2 | 100% | +0.17% | +0.02 to +0.33% | 100% of 1 | too few (2/10) |
| weekly | PCR up · call writing · walls same · mid walls | 2 | 100% | +0.30% | +0.29 to +0.31% | 100% of 2 | too few (2/10) |
| monthly | PCR flat · put and call writing · walls up · mid walls | 1 | 0% | -0.14% | -0.14 to -0.14% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.23% | -0.23 to -0.23% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · quiet OI · walls down · mid walls | 1 |  |  |  | 0% of 1 | too few (0/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -1.13% | -1.13 to -1.13% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near put wall | 1 | 100% | +0.07% | +0.07 to +0.07% | 0% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls down · near call wall | 1 | 0% | -0.20% | -0.20 to -0.20% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls up · mid walls | 1 |  |  |  | 100% of 1 | too few (0/10) |
| monthly | PCR down · unwinding · walls up · near call wall | 1 | 100% | +1.21% | +1.21 to +1.21% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near put wall | 1 | 0% | -0.44% | -0.44 to -0.44% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.19% | -0.19 to -0.19% | 100% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls up · mid walls | 1 | 100% | +0.90% | +0.90 to +0.90% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls down · near call wall | 1 | 100% | +0.62% | +0.62 to +0.62% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · call writing · walls up · mid walls | 1 | 100% | +0.14% | +0.14 to +0.14% | 0% of 1 | too few (1/10) |
| weekly | PCR down · unwinding · walls down · mid walls | 1 | 0% | -0.07% | -0.07 to -0.07% |  | too few (1/10) |
| weekly | PCR flat · call writing · walls down · near call wall | 1 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 0% | -0.62% | -0.62 to -0.62% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put writing · walls up · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% | 0% of 1 | too few (1/10) |
| weekly | PCR down · quiet OI · walls up · mid walls | 1 | 100% | +0.18% | +0.18 to +0.18% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.59% | +0.59 to +0.59% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +0.37% | +0.37 to +0.37% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.61% | -0.61 to -0.61% | 0% of 1 | too few (1/10) |
| monthly | PCR up · call writing · walls up · mid walls | 1 | 100% | +0.78% | +0.78 to +0.78% | 100% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls down · mid walls | 1 | 100% | +0.59% | +0.59 to +0.59% |  | too few (1/10) |
| monthly | PCR up · unwinding · walls down · near call wall | 1 | 100% | +0.01% | +0.01 to +0.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · quiet OI · walls down · near call wall | 1 | 0% | -0.16% | -0.16 to -0.16% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls up · mid walls | 1 | 100% | +0.02% | +0.02 to +0.02% | 100% of 1 | too few (1/10) |
| weekly | PCR up · call writing · walls down · near put wall | 1 | 100% | +0.64% | +0.64 to +0.64% |  | too few (1/10) |
| weekly | PCR up · call writing · walls down · near call wall | 1 | 0% | -0.32% | -0.32 to -0.32% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls up · near call wall | 1 |  |  |  |  | too few (0/10) |
| weekly | PCR flat · quiet OI · walls same · near call wall | 1 | 100% | +0.44% | +0.44 to +0.44% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · near put wall | 1 | 100% | +0.64% | +0.64 to +0.64% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls down · near put wall | 1 | 100% | +0.18% | +0.18 to +0.18% |  | too few (1/10) |
| weekly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.05% | -0.05 to -0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · quiet OI · walls down · near call wall | 1 | 0% | -0.14% | -0.14 to -0.14% | 0% of 1 | too few (1/10) |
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
| monthly | PCR flat · put and call writing · walls same · mid walls | 4 | 25% | -0.07% | -0.78 to +1.05% | 50% of 2 | too few (4/10) |
| weekly | PCR up · put writing · walls up · mid walls | 4 | 100% | +0.47% | +0.04 to +1.12% | 100% of 4 | too few (4/10) |
| monthly | PCR down · put and call writing · walls up · near put wall | 3 | 67% | +0.30% | -0.61 to +1.12% | 50% of 2 | too few (3/10) |
| monthly | PCR flat · put and call writing · walls same · near call wall | 3 | 67% | +0.73% | -0.39 to +2.40% | 0% of 1 | too few (3/10) |
| weekly | PCR down · call writing · walls same · near call wall | 3 | 0% | -0.41% | -0.78 to -0.12% | 100% of 1 | too few (3/10) |
| weekly | PCR down · put and call writing · walls down · near call wall | 3 | 33% | -0.50% | -1.75 to +0.79% | 100% of 3 | too few (3/10) |
| monthly | PCR down · put and call writing · walls same · near put wall | 3 | 67% | -0.35% | -1.75 to +0.44% | 0% of 1 | too few (3/10) |
| monthly | PCR down · put writing · walls up · mid walls | 2 | 0% | -0.50% | -0.98 to -0.02% | 0% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls up · near call wall | 2 | 100% | +0.34% | +0.06 to +0.63% | 0% of 1 | too few (2/10) |
| monthly | PCR down · unwinding · walls same · mid walls | 2 | 50% | +0.16% | -0.18 to +0.51% | 0% of 1 | too few (2/10) |
| monthly | PCR down · put writing · walls same · mid walls | 2 | 100% | +0.45% | +0.25 to +0.65% | 100% of 2 | too few (2/10) |
| monthly | PCR down · put and call writing · walls same · near call wall | 2 | 50% | +0.73% | -0.12 to +1.58% | 0% of 2 | too few (2/10) |
| weekly | PCR down · call writing · walls up · near put wall | 2 | 50% | +0.87% | -0.38 to +2.12% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · mid walls | 2 | 100% | +0.55% | +0.51 to +0.58% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls same · near put wall | 2 | 0% | -0.90% | -0.90 to -0.90% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls same · near call wall | 2 | 50% | +0.53% | -0.63 to +1.68% | 0% of 1 | too few (2/10) |
| weekly | PCR flat · put and call writing · walls same · near put wall | 2 | 100% | +0.66% | +0.27 to +1.06% | 50% of 2 | too few (2/10) |
| weekly | PCR up · put and call writing · walls down · mid walls | 2 | 50% | -0.19% | -0.61 to +0.24% | 100% of 1 | too few (2/10) |
| weekly | PCR up · put writing · walls same · mid walls | 2 | 0% | -0.24% | -0.46 to -0.02% | 100% of 2 | too few (2/10) |
| monthly | PCR flat · quiet OI · walls same · mid walls | 1 |  |  |  |  | too few (0/10) |
| monthly | PCR flat · call writing · walls down · near call wall | 1 | 0% | -0.94% | -0.94 to -0.94% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · near call wall | 1 | 0% | -0.46% | -0.46 to -0.46% |  | too few (1/10) |
| monthly | PCR flat · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% | 0% of 1 | too few (1/10) |
| monthly | PCR flat · put writing · walls up · near put wall | 1 | 100% | +1.68% | +1.68 to +1.68% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls same · mid walls | 1 | 0% | -0.65% | -0.65 to -0.65% | 0% of 1 | too few (1/10) |
| monthly | PCR down · put and call writing · walls down · mid walls | 1 | 100% | +0.24% | +0.24 to +0.24% | 100% of 1 | too few (1/10) |
| monthly | PCR down · call writing · walls same · near call wall | 1 | 100% | +0.04% | +0.04 to +0.04% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near call wall | 1 | 100% | +0.84% | +0.84 to +0.84% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls same · near put wall | 1 | 100% | +1.06% | +1.06 to +1.06% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls same · near call wall | 1 | 0% | -0.90% | -0.90 to -0.90% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near put wall | 1 | 100% | +1.85% | +1.85 to +1.85% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · near call wall | 1 | 100% | +0.58% | +0.58 to +0.58% | 100% of 1 | too few (1/10) |
| monthly | PCR flat · put and call writing · walls same · near put wall | 1 | 0% | -0.38% | -0.38 to -0.38% | 0% of 1 | too few (1/10) |
| monthly | PCR up · put and call writing · walls down · mid walls | 1 | 0% | -0.08% | -0.08 to -0.08% | 0% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls down · mid walls | 1 | 100% | +0.68% | +0.68 to +0.68% | 100% of 1 | too few (1/10) |
| weekly | PCR down · call writing · walls same · mid walls | 1 | 100% | +1.85% | +1.85 to +1.85% |  | too few (1/10) |
| weekly | PCR down · call writing · walls same · near put wall | 1 | 0% | -0.86% | -0.86 to -0.86% |  | too few (1/10) |
| weekly | PCR down · call writing · walls down · near put wall | 1 | 100% | +0.44% | +0.44 to +0.44% | 100% of 1 | too few (1/10) |
| monthly | PCR up · put writing · walls up · near put wall | 1 | 100% | +0.11% | +0.11 to +0.11% | 0% of 1 | too few (1/10) |
| monthly | PCR up · unwinding · walls same · near put wall | 1 | 100% | +0.92% | +0.92 to +0.92% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · near put wall | 1 | 100% | +0.38% | +0.38 to +0.38% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · put and call writing · walls down · mid walls | 1 | 100% | +1.14% | +1.14 to +1.14% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls same · near call wall | 1 | 100% | +0.11% | +0.11 to +0.11% |  | too few (1/10) |
| weekly | PCR down · put and call writing · walls up · mid walls | 1 | 100% | +1.58% | +1.58 to +1.58% | 100% of 1 | too few (1/10) |
| weekly | PCR down · put and call writing · walls down · mid walls | 1 | 0% | -1.11% | -1.11 to -1.11% | 100% of 1 | too few (1/10) |
| weekly | PCR flat · unwinding · walls same · mid walls | 1 | 0% | -0.22% | -0.22 to -0.22% |  | too few (1/10) |
| weekly | PCR flat · put and call writing · walls up · near put wall | 1 | 0% | -0.96% | -0.96 to -0.96% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls same · near call wall | 1 | 100% | +2.01% | +2.01 to +2.01% | 0% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls same · near call wall | 1 | 100% | +0.05% | +0.05 to +0.05% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls down · near call wall | 1 | 0% | -1.07% | -1.07 to -1.07% | 0% of 1 | too few (1/10) |
| weekly | PCR flat · put writing · walls up · mid walls | 1 | 0% | -0.18% | -0.18 to -0.18% |  | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · mid walls | 1 | 0% | -0.39% | -0.39 to -0.39% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put writing · walls down · near call wall | 1 | 0% | -0.65% | -0.65 to -0.65% | 100% of 1 | too few (1/10) |
| weekly | PCR up · put and call writing · walls up · near put wall | 1 | 100% | +0.84% | +0.84 to +0.84% |  | too few (1/10) |
| weekly | PCR up · put writing · walls same · near call wall | 1 | 100% | +0.63% | +0.63 to +0.63% |  | too few (1/10) |
| weekly | PCR up · put writing · walls up · near put wall | 1 | 0% | -0.98% | -0.98 to -0.98% | 100% of 1 | too few (1/10) |

## Writer patterns (Nifty move to the close for 30-minute rows, next day for day rows)

| Layer | Expiry | Writers | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers | 434 | 58% | +0.09% | up |
| intraday | weekly | writers even · few weak writers | 230 | 61% | +0.13% | up |
| intraday | weekly | call writers stronger · few weak writers | 135 | 65% | +0.11% | up |
| intraday | weekly | call writers stronger · weak puts | 109 | 73% | +0.26% | up |
| intraday | monthly | writers even · weak calls | 106 | 71% | +0.12% | up |
| intraday | weekly | put writers stronger · weak calls | 88 | 71% | +0.26% | up |
| intraday | monthly | put writers stronger · weak calls | 63 | 85% | +0.57% | up |
| intraday | monthly | writers even · weak puts | 51 | 81% | +0.34% | up |
| intraday | weekly | put writers stronger · few weak writers | 48 | 80% | +0.30% | up |
| intraday | monthly | call writers stronger · weak puts | 44 | 88% | +0.40% | up |
| intraday | weekly | writers even · weak calls | 44 | 55% | +0.18% | no clear direction |
| intraday | weekly | writers even · weak puts | 44 | 69% | +0.15% | up |
| intraday | monthly | call writers stronger · few weak writers | 23 | 60% | +0.06% | no clear direction |
| intraday | weekly | writers even · weak on both sides | 21 | 58% | +0.06% | no clear direction |
| intraday | monthly | put writers stronger · few weak writers | 7 | 29% | -0.51% | too few (7/10) |
| intraday | weekly | call writers stronger · weak calls | 2 | 50% | +0.21% | too few (2/10) |
| intraday | weekly | call writers stronger · weak on both sides | 1 | 100% | +0.10% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides | 1 | 0% | -0.29% | too few (1/10) |
| day | monthly | writers even · few weak writers | 33 | 47% | +0.03% | no clear direction |
| day | weekly | writers even · few weak writers | 16 | 60% | +0.23% | no clear direction |
| day | weekly | put writers stronger · weak calls | 9 | 67% | +0.05% | too few (9/10) |
| day | monthly | writers even · weak calls | 8 | 62% | +0.34% | too few (8/10) |
| day | weekly | call writers stronger · few weak writers | 7 | 57% | +0.61% | too few (7/10) |
| day | weekly | writers even · weak calls | 6 | 33% | +0.14% | too few (6/10) |
| day | weekly | call writers stronger · weak puts | 5 | 60% | +0.47% | too few (5/10) |
| day | weekly | writers even · weak puts | 5 | 20% | -0.39% | too few (5/10) |
| day | monthly | put writers stronger · weak calls | 4 | 100% | +0.88% | too few (4/10) |
| day | monthly | call writers stronger · few weak writers | 3 | 33% | +0.31% | too few (3/10) |
| day | monthly | writers even · weak puts | 3 | 67% | +0.70% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers | 3 | 100% | +0.95% | too few (3/10) |
| day | monthly | call writers stronger · weak puts | 2 | 100% | +0.58% | too few (2/10) |
| day | weekly | writers even · weak on both sides | 2 | 50% | -0.43% | too few (2/10) |

## Writer patterns by market trend

| Layer | Expiry | Writers · trend | Seen | Up after | Avg move | Lean |
|---|---|---|---|---|---|---|
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m sideways | 136 | 58% | +0.12% | no clear direction |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m up | 124 | 47% | +0.03% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m up | 83 | 53% | +0.04% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m sideways | 74 | 71% | +0.27% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 64 | 60% | +0.05% | no clear direction |
| intraday | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 50 | 74% | +0.29% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m up | 48 | 49% | +0.01% | no clear direction |
| intraday | monthly | writers even · weak calls · weekly bearish · 125m up | 41 | 92% | +0.26% | up |
| intraday | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 39 | 82% | +0.46% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m up | 38 | 79% | +0.23% | up |
| intraday | monthly | writers even · few weak writers · weekly sideways · 125m down | 38 | 78% | +0.21% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 37 | 61% | +0.14% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 37 | 79% | +0.17% | up |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m up | 37 | 68% | +0.23% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 31 | 69% | +0.23% | up |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m up | 26 | 75% | +0.18% | up |
| intraday | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 25 | 91% | +0.15% | up |
| intraday | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 24 | 90% | +0.78% | up |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m down | 24 | 64% | -0.10% | no clear direction |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m down | 23 | 83% | +0.27% | up |
| intraday | monthly | writers even · few weak writers · weekly bearish · 125m down | 19 | 69% | +0.09% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m sideways | 19 | 37% | -0.11% | no clear direction |
| intraday | weekly | writers even · weak calls · weekly sideways · 125m up | 19 | 39% | +0.01% | no clear direction |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 18 | 76% | +0.42% | up |
| intraday | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 18 | 94% | +0.28% | up |
| intraday | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 18 | 27% | -0.10% | no clear direction |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m down | 18 | 94% | +0.26% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 18 | 94% | +0.48% | up |
| intraday | monthly | writers even · weak calls · weekly sideways · 125m sideways | 17 | 88% | +0.14% | up |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 16 | 80% | +0.42% | up |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m up | 15 | 80% | +0.76% | up |
| intraday | monthly | writers even · weak puts · weekly sideways · 125m sideways | 14 | 62% | +0.29% | no clear direction |
| intraday | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 14 | 38% | -0.10% | no clear direction |
| intraday | weekly | writers even · few weak writers · weekly sideways · 125m down | 14 | 83% | +0.27% | up |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 13 | 33% | +0.03% | no clear direction |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m down | 12 | 100% | +0.55% | up |
| intraday | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 12 | 91% | +0.33% | up |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m up | 12 | 100% | +0.62% | up |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 10 | 56% | +0.05% | too few (9/10) |
| intraday | weekly | writers even · weak on both sides · weekly sideways · 125m up | 10 | 22% | -0.10% | too few (9/10) |
| intraday | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 9 | 50% | +0.11% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m down | 9 | 88% | +0.37% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m down | 9 | 89% | +0.11% | too few (9/10) |
| intraday | weekly | call writers stronger · weak puts · weekly sideways · 125m up | 8 | 88% | +0.33% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly bearish · 125m sideways | 8 | 88% | +0.31% | too few (8/10) |
| intraday | weekly | writers even · weak puts · weekly sideways · 125m up | 8 | 0% | -0.26% | too few (6/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m sideways | 6 | 50% | +0.02% | too few (6/10) |
| intraday | monthly | writers even · weak puts · weekly bearish · 125m up | 5 | 40% | +0.15% | too few (5/10) |
| intraday | weekly | writers even · few weak writers · weekly bearish · 125m down | 5 | 50% | -0.20% | too few (4/10) |
| intraday | weekly | writers even · weak puts · weekly bullish · 125m sideways | 5 | 60% | +0.11% | too few (5/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 4 | 67% | +0.09% | too few (3/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly bullish · 125m down | 4 | 100% | +0.26% | too few (4/10) |
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 4 | 0% | -0.19% | too few (3/10) |
| intraday | weekly | writers even · weak calls · weekly bearish · 125m sideways | 4 | 33% | -0.06% | too few (3/10) |
| intraday | weekly | writers even · weak calls · weekly bullish · 125m sideways | 4 | 0% | -0.06% | too few (2/10) |
| intraday | weekly | writers even · weak on both sides · weekly bearish · 125m sideways | 4 | 100% | +0.22% | too few (4/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bearish · 125m down | 3 | 100% | +0.84% | too few (3/10) |
| intraday | monthly | call writers stronger · weak puts · weekly bullish · 125m sideways | 3 | 100% | +0.50% | too few (3/10) |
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
| intraday | monthly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.02% | too few (1/10) |
| intraday | monthly | put writers stronger · few weak writers · weekly sideways · 125m up | 1 | 0% | -1.33% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bearish · 125m down | 1 | 100% | +0.01% | too few (1/10) |
| intraday | weekly | call writers stronger · few weak writers · weekly bullish · 125m down | 1 | 100% | +0.80% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m down | 1 | 100% | +0.48% | too few (1/10) |
| intraday | weekly | call writers stronger · weak calls · weekly sideways · 125m up | 1 | 0% | -0.07% | too few (1/10) |
| intraday | weekly | call writers stronger · weak on both sides · weekly sideways · 125m sideways | 1 | 100% | +0.10% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly bullish · 125m down | 1 | 0% | -1.62% | too few (1/10) |
| intraday | weekly | put writers stronger · few weak writers · weekly sideways · 125m down | 1 | 100% | +0.18% | too few (1/10) |
| intraday | weekly | put writers stronger · weak calls · weekly sideways · 125m sideways | 1 | 0% | -0.40% | too few (1/10) |
| intraday | weekly | put writers stronger · weak on both sides · weekly sideways · 125m up | 1 | 0% | -0.29% | too few (1/10) |
| intraday | weekly | writers even · weak calls · weekly bullish · 125m down | 1 |  |  | too few (0/10) |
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
| day | monthly | put writers stronger · weak calls · weekly sideways · 125m up | 3 | 100% | +0.97% | too few (3/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m down | 3 | 33% | -0.08% | too few (3/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m sideways | 3 | 0% | -0.32% | too few (2/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m up | 3 | 33% | -0.47% | too few (3/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m down | 3 | 0% | -0.16% | too few (3/10) |
| day | weekly | put writers stronger · few weak writers · weekly bearish · 125m up | 3 | 100% | +0.95% | too few (3/10) |
| day | weekly | put writers stronger · weak calls · weekly bearish · 125m up | 3 | 67% | +0.37% | too few (3/10) |
| day | monthly | writers even · few weak writers · weekly bullish · 125m down | 2 | 50% | -0.17% | too few (2/10) |
| day | monthly | writers even · few weak writers · weekly sideways · 125m down | 2 | 50% | +0.49% | too few (2/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m down | 2 | 50% | +0.12% | too few (2/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m sideways | 2 | 100% | +1.45% | too few (2/10) |
| day | weekly | call writers stronger · weak puts · weekly bullish · 125m down | 2 | 100% | +0.68% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m up | 2 | 100% | +1.73% | too few (2/10) |
| day | weekly | writers even · few weak writers · weekly sideways · 125m down | 2 | 100% | +0.66% | too few (2/10) |
| day | weekly | writers even · weak calls · weekly bullish · 125m sideways | 2 | 0% | -0.32% | too few (2/10) |
| day | weekly | writers even · weak puts · weekly sideways · 125m up | 2 | 0% | -0.77% | too few (2/10) |
| day | monthly | call writers stronger · few weak writers · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | monthly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | monthly | call writers stronger · few weak writers · weekly sideways · 125m down | 1 | 0% | -0.38% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly bullish · 125m down | 1 | 100% | +0.92% | too few (1/10) |
| day | monthly | call writers stronger · weak puts · weekly sideways · 125m down | 1 | 100% | +0.24% | too few (1/10) |
| day | monthly | put writers stronger · weak calls · weekly bearish · 125m up | 1 | 100% | +0.63% | too few (1/10) |
| day | monthly | writers even · few weak writers · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | monthly | writers even · weak calls · weekly sideways · 125m sideways | 1 | 100% | +0.58% | too few (1/10) |
| day | monthly | writers even · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly bearish · 125m up | 1 | 100% | +1.66% | too few (1/10) |
| day | weekly | call writers stronger · few weak writers · weekly sideways · 125m up | 1 | 100% | +0.18% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m down | 1 | 0% | -0.54% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly bearish · 125m sideways | 1 | 0% | -0.34% | too few (1/10) |
| day | weekly | call writers stronger · weak puts · weekly sideways · 125m sideways | 1 | 100% | +1.85% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bearish · 125m down | 1 | 0% | -0.39% | too few (1/10) |
| day | weekly | writers even · few weak writers · weekly bullish · 125m sideways | 1 |  |  | too few (0/10) |
| day | weekly | writers even · weak calls · weekly bearish · 125m sideways | 1 | 0% | -0.02% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly bullish · 125m down | 1 | 0% | -0.78% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m down | 1 | 100% | +0.24% | too few (1/10) |
| day | weekly | writers even · weak calls · weekly sideways · 125m up | 1 | 100% | +2.01% | too few (1/10) |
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
