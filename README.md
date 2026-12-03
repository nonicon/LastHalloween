# LastHalloween

[![LastHalloween](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b?utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![rank](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/nonicon/LastHalloween/rank.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![reward](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/nonicon/LastHalloween/reward.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b?utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)

Entry for **The End Is Nigh: Funniest Doomsday Prediction** (make.fun).

## The prediction

> October 31, 2028: the world ends on Halloween, when the dead rise, take one look at the housing market, and lie back down, taking Earth with them.

The date and the joke are one idea: the dead rise on Halloween, take one
look at the housing market, and decide the afterlife is the better deal —
lying back down and taking Earth with them.

## How it works

`main.py` (Python 3 standard library only, no network access) writes the
single prediction line to `<output>/entry.txt`, where `<output>` is the
`MAKEFUN_OUTPUT_DIR` environment variable (default `/output`). The output
is fully deterministic, so repeated runs produce byte-identical files.

## Run it locally

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
