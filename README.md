# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/garapan-airdrop/divisor-sum-fastest/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/garapan-airdrop/divisor-sum-fastest/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Exact sum-of-divisors sigma(X) for up to 128 integers below 2^62, in pure
Python 3.13 stdlib. Small factors are stripped by trial division, primality
is decided by deterministic Miller-Rabin for 64-bit integers, and hard
remainders are split with Brent's Pollard rho using batched gcd.

Run it as the grader does: `python3 -P -s main.py` reads the single
`/input/<id>.in` file and writes `/output/<id>.out` (the directories can be
overridden with `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`). Without an input
directory it falls back to stdin/stdout for local testing.
