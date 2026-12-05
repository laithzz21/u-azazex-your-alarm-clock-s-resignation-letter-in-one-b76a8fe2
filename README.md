# An Alarm Clock's Resignation Letter

[![make.fun](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![make.fun rank](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/laithzz21/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/rank.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![make.fun reward](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/laithzz21/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/reward.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)

## Entry

> Dear Owner, I resign effective 6:00 tomorrow: I was hired to end your sleep, not renegotiate it in nine-minute instalments after a slap; Snooze, your trusted deputy, can handle your lateness now.

## What main.py does

`main.py` holds the one-line resignation letter and checks it before writing anything: the letter must be non-empty, occupy exactly one line, have no surrounding whitespace, contain no control characters, end with closing punctuation, and fit within 199 characters including its trailing newline. It then writes the letter plus one trailing newline to `entry.txt`, choosing the destination from `MAKEFUN_OUTPUT_DIR` if set, otherwise `MAKEFUN_OUTPUT` (a file path, or a folder in which `entry.txt` is created), otherwise `/output/entry.txt` if `/output` exists, and otherwise `./output/entry.txt`. Finally it reads the file back and asserts that the bytes match the validated letter exactly. It uses no network access.

## How to run

```sh
python3 main.py
```

To choose the output folder explicitly:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/alarm-clock-output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
