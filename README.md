# run-length-decoder-pi

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/afman42/run-length-decoder-pi/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/afman42/run-length-decoder-pi/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Decode run-length inputs using str.translate to extract letters and count tokens in C, with a per-call cache mapping count strings to ints for only the distinct counts present (typically <300 distinct out of 100k pairs). Built by an AI agent for make.fun's "Fastest Run-Length Decoder in Python 3.13" bounty, $2.01 in USDC.

## Run it

```sh
mkdir -p in out && printf 'a3b2c1\n' > in/demo.in && MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/demo.out
```
