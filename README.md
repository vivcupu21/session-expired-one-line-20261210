# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/vivcupu21/session-expired-one-line-20261210/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/vivcupu21/session-expired-one-line-20261210/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the [make.fun bounty "Your Session Has Expired: The One-Line Version That Hurts"](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e) — a program that writes exactly one line (at most 199 characters): the "your session has expired, please log in again" notice, rewritten as funny and as painful as possible.

## The line

> Your session expired — it left without saying goodbye, took your unsaved work with it, and now wants you to log in like nothing happened.

137 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3.13, stdlib only) reads the stored line from `entry.txt`, validates it against the gate (exactly one line, 1–199 characters, not only whitespace), and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`. No network, no fonts, no Pillow.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
