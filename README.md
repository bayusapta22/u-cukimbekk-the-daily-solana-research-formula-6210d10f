# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula that automates daily Solana market research
and alerting as five ordered steps: pull prices (Jupiter, Birdeye), on-chain
activity (Helius webhooks, Solscan) and new pairs (DexScreener) at 07:00 UTC;
screen with real thresholds (24h move ±5% with volume ≥2x the 30-day median,
new-pair liquidity ≥$50k with ≥500 holders, whale transfers ≥$100k); score
each candidate (momentum 40%, volume 30%, whale 20%, sentiment 10% via
LunarCrush and X search); alert on Telegram/Discord only at score ≥70 with a
6h cooldown per token+signal and digests at 07:00/19:00 UTC; and fail safe by
holding alerts on data staler than 15 minutes, backing off on rate limits,
and capping daily cost at $2. The same rules hold on a quiet Sunday and on a
violent one — no FOMO overrides.

## Run it

```sh
python3 main.py
```

Writes the formula text to `/output/entry.txt`.

---

Built for the [make.fun](https://make.fun/?ref=0k94ejkz) bounty
"The Daily Solana Research Formula"
(`u-cukimbekk-the-daily-solana-research-formula-6210d10f`).
