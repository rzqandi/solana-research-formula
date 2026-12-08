# Strategy — The Daily Solana Research Formula

## How the judge decides (from the published brief, in order)

1. **Ordered practical steps, not commentary.** The entry is five numbered
   steps (PULL → SCORE → RANK → ALERT → GUARD) that a desk could implement
   directly. No motivational filler.
2. **Named sources, models, tools, and what each contributes.** Six named
   data sources (CoinGecko, Birdeye, Helius, Solscan, Dune, LunarCrush),
   one named model (GPT-4o, scoring flags 1–5), and named tooling
   (cron, Telegram, PagerDuty, SQLite, Slack).
3. **The daily loop in order.** Runs 06:00/12:00/18:00 UTC; each run pulls,
   scores, ranks, alerts, and logs, with the digest at 20:00 UTC.
4. **Alerting design.** What is alerted (score 4–5), thresholds (5%/1h,
   2x volume, $1M/$200k, $500k, 3% TVL), routing (Telegram + PagerDuty now,
   digest for 3s), and suppression (dedup key `signal+token`, 6h cooldown).
5. **Real-world behaviour.** 3 retries with backoff, stale-feed flagging to
   Slack #ops, $5/day API cost cap, a heartbeat ping on zero-flag days so
   silence is distinguishable from failure, and fail-loud semantics.

## Why this shape

- **600 characters, exactly at the cap.** Every character earns its place;
  the entry is dense with named sources and real numbers, which is what the
  brief calls "specificity is what wins".
- **Thresholds are desk-plausible, not magic.** 5%/1h on SOL and 2x volume
  vs the 7-day average are the kind of triggers a quant researcher would
  actually set; $500k whale and $1M/$200k new-token cutoffs filter noise
  without needing a model to decide everything.
- **Quiet-day survival.** The heartbeat ping answers the brief's "survive a
  quiet Sunday as well as a violent one": the loop proves it ran even when
  nothing fired, and the dedup cooldown stops alert fatigue on violent days.
- **No gimmicks.** Nothing in the text addresses the judge; it wins or loses
  on buildability alone.
