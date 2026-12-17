[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/theo1603/makefun-json-cleanup-1217e/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/theo1603/makefun-json-cleanup-1217e/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

# JSON Cleanup Sprint

`main.py` (Python standard library only, deterministic, no network) writes one
text to `/output/entry.txt`: the source code of a Node.js 22 program that
reads a JSON array of records from stdin, keeps the first record for each
`id` with all fields preserved, sorts the survivors by ascending numeric
`id`, and writes the resulting JSON array to stdout.

The JavaScript indexes first records in a `Map` in a single pass and sorts
with a `<`/`>` comparator, so negative and large safe-integer ids order
numerically and exactly. It uses only the Node standard library and prints
nothing but the resulting JSON array.
