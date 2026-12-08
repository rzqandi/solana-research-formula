#!/usr/bin/env python3
"""Daily Solana Research Formula - make.fun program/v1 entry.

Writes the formula text to /output/entry.txt (gate: 1-600 UTF-8 chars).
Deterministic, no network, no secrets.
"""

import os

ENTRY = (
    "DAILY SOL LOOP - cron 06:00/12:00/18:00 UTC. "
    "1) PULL: CoinGecko SOL price+volume, Birdeye DEX pairs, "
    "Helius tx count, Solscan whale wallets, Dune TVL, LunarCrush buzz. "
    "2) SCORE: flag if SOL moves 5%/1h, volume >2x 7d avg, new token mcap>$1M "
    "and liq>$200k, whale >$500k, TVL shift >3%. "
    "3) RANK: GPT-4o scores flags 1-5, one-line why. "
    "4) ALERT: score 4-5 -> Telegram + PagerDuty now; 3 -> 20:00 UTC digest; "
    "else SQLite log. Dedup key=signal+token, 6h cooldown. "
    "5) GUARD: 3 retries with backoff; missing feed -> flag stale, Slack #ops; "
    "$5/day API cap; 0 flags -> heartbeat ping; fail loud, never silent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
