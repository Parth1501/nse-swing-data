"""Listing-day prices for new IPOs, read through Upstox (the same token as sensex_chain.py).

Used by the evening trade review's "IPO: expected vs actual" note, because the review's own
environment cannot reach the exchanges. Run by .github/workflows/ipo_prices.yml.

Input (environment):
  IPO_LIST   "Name:EXCHANGE,Name:EXCHANGE"   e.g. "Shreyas Fabtech:NSE,Cloud Interiors:BSE"
  IPO_DATE   listing date, YYYY-MM-DD (default: today in IST)
  UPSTOX_ACCESS_TOKEN
Output: rows appended to data/ipo_listings.csv (one per IPO and date; a rerun replaces the row).
"""
import csv, gzip, io, json, os, re, sys, time
from datetime import datetime, timedelta, timezone

import requests

API = "https://api.upstox.com/v2"
INSTR = "https://assets.upstox.com/market-quote/instruments/exchange/{}.json.gz"
OUT = os.path.join("data", "ipo_listings.csv")
COLS = ["listing_date", "name", "exchange", "trading_symbol", "instrument_key",
        "open", "high", "low", "close", "volume", "source", "fetched_at"]
IST = timezone(timedelta(hours=5, minutes=30))


def norm(s):
    s = re.sub(r"[^a-z0-9 ]", " ", s.lower())
    s = re.sub(r"\b(limited|ltd|the|india|pvt|private)\b", " ", s)
    return " ".join(s.split())


def headers():
    tok = os.environ.get("UPSTOX_ACCESS_TOKEN", "").strip()
    if not tok:
        sys.exit("UPSTOX_ACCESS_TOKEN secret is not set")
    return {"Authorization": f"Bearer {tok}", "Accept": "application/json"}


def get(h, path):
    for i in range(3):
        r = requests.get(f"{API}{path}", headers=h, timeout=30)
        if r.status_code == 401:
            sys.exit("Upstox rejected the token (expired?); renew UPSTOX_ACCESS_TOKEN")
        if r.status_code == 200:
            return r.json()
        print(f"Upstox {path}: HTTP {r.status_code}: {r.text[:300]}")
        time.sleep(4 * (i + 1))
    return {}


def instruments(exch):
    r = requests.get(INSTR.format(exch), timeout=60)
    r.raise_for_status()
    return json.load(gzip.open(io.BytesIO(r.content)))


def find(rows, name):
    want = norm(name)
    hits = [x for x in rows if str(x.get("segment", "")).endswith("_EQ")
            and want and want in norm(str(x.get("name", "")))]
    hits.sort(key=lambda x: len(str(x.get("name", ""))))
    return hits[0] if hits else None


def day_candle(h, key, date):
    k = requests.utils.quote(key, safe="")
    j = get(h, f"/historical-candle/{k}/day/{date}/{date}")
    c = (j.get("data") or {}).get("candles") or []
    if c:
        t, o, hi, lo, cl, v = c[0][:6]
        return o, hi, lo, cl, v, "upstox day candle"
    if date == datetime.now(IST).strftime("%Y-%m-%d"):   # today's daily candle may not be built yet
        j = get(h, f"/historical-candle/intraday/{k}/30minute")
        c = sorted((j.get("data") or {}).get("candles") or [], key=lambda x: x[0])
        c = [x for x in c if str(x[0]).startswith(date)]
        if c:
            return (c[0][1], max(x[2] for x in c), min(x[3] for x in c), c[-1][4],
                    sum(x[5] for x in c), "upstox 30-minute candles")
    return None


def main():
    date = os.environ.get("IPO_DATE", "").strip() or datetime.now(IST).strftime("%Y-%m-%d")
    pairs = [p.rsplit(":", 1) for p in os.environ.get("IPO_LIST", "").split(",") if ":" in p]
    if not pairs:
        sys.exit("IPO_LIST is empty")
    h = headers()
    cache, out = {}, []
    for name, exch in pairs:
        name, exch = name.strip(), exch.strip().upper()
        if exch not in cache:
            cache[exch] = instruments(exch)
        ins = find(cache[exch], name)
        if not ins:
            print(f"{name} ({exch}): not found in Upstox's instrument list")
            continue
        got = day_candle(h, ins["instrument_key"], date)
        if not got:
            print(f"{name} ({exch}, {ins['trading_symbol']}): no candle for {date}")
            continue
        o, hi, lo, cl, v, src = got
        print(f"{name} ({exch}, {ins['trading_symbol']}): open {o} high {hi} low {lo} close {cl} volume {v} [{src}]")
        out.append(dict(listing_date=date, name=name, exchange=exch, trading_symbol=ins["trading_symbol"],
                        instrument_key=ins["instrument_key"], open=o, high=hi, low=lo, close=cl, volume=v,
                        source=src, fetched_at=datetime.now(IST).strftime("%Y-%m-%d %H:%M")))
    old = []
    if os.path.exists(OUT):
        old = list(csv.DictReader(open(OUT)))
    done = {(r["listing_date"], r["name"]) for r in out}
    rows = [r for r in old if (r["listing_date"], r["name"]) not in done] + out
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(out)} of {len(pairs)} saved to {OUT}")


if __name__ == "__main__":
    main()
