"""Write the Daily Solana Research Formula entry to entry.txt.

Stdlib only, no network. Output directory comes from sys.argv[1] when
given, otherwise /output. The entry file is always mode 0644.
"""

import os
import sys

ENTRY_TEXT = (
    "SOLANA DAILY FORMULA. 07:00 UTC cron runs Python. 1) PULL: Birdeye "
    "SOL/top-20 prices, Dexscreener volume + liquidity, Helius whale flows, "
    "LunarCrush X sentiment. 2) FILTER: keep tokens with liquidity >$500k "
    "and volume >2x 7d avg; score 0-100 (move 30, volume 30, liq 20, "
    "sentiment 20), act at >=70. 3) ROUTE: Telegram #urgent if >10%/1h, "
    "#watch if 5-10%, else digest 18:00 UTC. 4) DEDUP: SQLite key "
    "token+signal, 4h cooldown, max 3 alerts/day/token. 5) FAIL: 3 "
    "retries/60s, skip missing data, alert #ops after 2 failed runs; "
    "cache prices 5m to cap API cost."
)


def main() -> None:
    """Write ENTRY_TEXT to <output_dir>/entry.txt with mode 0644."""
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = ENTRY_TEXT.encode("utf-8")
    if not 1 <= len(data) <= 600:
        raise SystemExit(
            f"ENTRY_TEXT is {len(data)} bytes; "
            "competition gate requires 1-600 bytes."
        )
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
