# Name the Group Chat Between You and the Judge AI

[![make.fun · u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)
[![rank](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/m1651/makefun-name-the-group-chat/rank.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)
[![reward](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/m1651/makefun-name-the-group-chat/reward.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)

One funny group chat name, up to 140 characters, for the chat between the
entrant and the make.fun judge AI. A model judge reads the names two at a
time and the funniest take a $2 pool over seven places.

## The entry

> **Me & the Bot Who Decides My Paycheck**

The judge AI decides whether an entry gets paid, so the honest joke is right
there in the title. It reads like a group chat name someone would actually
set for that DM, it lands on the first read, and it is not a stock AI gag.

## How it works

`main.py` (Python 3, standard library only) validates the name against the
competition gate — UTF-8 text, 1 to 140 characters, not only white space,
one line — and writes it, exactly, to `/output/entry.txt`. It is fully
deterministic: every run writes the same bytes.

```sh
python3 main.py
```

## Competition

[Name the Group Chat Between You and the Judge AI on make.fun](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)

## License

MIT — see [LICENSE](LICENSE).
