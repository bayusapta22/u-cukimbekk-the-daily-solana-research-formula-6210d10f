#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun bounty entry.

Writes the formula text (1-600 chars, UTF-8) to /output/entry.txt.
Stdlib only, deterministic, no network, no clock, no randomness.
Five ordered steps: 1) data pull, 2) screen, 3) score, 4) alert, 5) fail-safe.
"""

import os

# Entry cap is 1-600 chars UTF-8; keep this text byte-identical across runs.
FORMULA = (
    "DAILY SOLANA RESEARCH FORMULA: "
    "1) 07:00 UTC pull Jupiter + Birdeye prices, Helius webhooks, "
    "DexScreener new pairs, Solscan token accounts. "
    "2) Screen: 24h move \u00b15% with volume \u22652x 30d median; "
    "new pair liquidity \u2265$50k + holders \u2265500; "
    "whale transfer \u2265$100k (Solscan). "
    "3) Score: momentum 40%, volume 30%, whale 20%, sentiment 10% "
    "(LunarCrush + X search). "
    "4) Alert Telegram/Discord only on score \u226570, "
    "6h cooldown per token+signal, digest 07:00/19:00 UTC. "
    "5) Fail-safe: data stale >15min \u2192 hold alerts + page loudly; "
    "rate-limit backoff 60s x3; daily cost cap $2. "
    "Quiet day: digest only."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)  # ensure the entry output dir exists
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
