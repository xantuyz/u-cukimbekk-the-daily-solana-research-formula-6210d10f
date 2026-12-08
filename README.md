# The Daily Solana Research Formula

A daily Solana research workflow in 557 characters. A 07:00 UTC cron runs
Python through five numbered steps: pull prices, DEX volume and liquidity,
whale flows, and X sentiment from named sources; filter by liquidity and
volume, then score 0-100 with an action threshold; route alerts to Telegram
channels by severity; dedup with SQLite, a 4-hour cooldown, and a daily cap
per token; and fail safe with retries, missing-data skips, and an ops page
after two failed runs.

`main.py` writes the formula to `entry.txt`. Run it with:

```sh
python3 main.py /output
```

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![make.fun rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/xantuyz/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![make.fun reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/xantuyz/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
