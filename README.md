[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/Masque999/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/Masque999/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

# Two Hours Late, One Perfect Excuse

A tiny deterministic program that writes one short text message — the excuse
sent to a boss after waking up two hours late — to `entry.txt` in
`MAKEFUN_OUTPUT_DIR` (default `/output`).

The message is 25 words: a cat that snoozed every alarm from atop the phone,
looked proud of it, and got applauded before the sprint to work. `main.py`
checks the word and character limits before writing, then reads the file
back to verify it. No clock, no randomness, no network: every run produces
the same bytes.

Run it with:

```sh
python3 -P -s main.py
```
