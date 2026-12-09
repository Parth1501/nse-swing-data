# One Nifty snapshot: NSE's own option chain, or Upstox's when NSE refuses GitHub's servers
# (NSE sometimes answers 403 for an hour or so). Both write the same pending file, which
# save_option_chain.sh then adds to data/option_chain/<IST date>.csv.
set -e
if ! python option_chain.py; then
  echo "::warning::NSE refused the Nifty option chain; reading it from Upstox instead"
  CHAIN_INDEX=nifty python sensex_chain.py
fi
bash .github/save_option_chain.sh
