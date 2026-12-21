# Fastest Run-Length Encoder

C-speed run counting via big-integer XOR; regex interleave path for single-letter runs.

![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/shubings/makefun-rle-20261221/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/shubings/makefun-rle-20261221/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Run-length encodes one line of lowercase letters (`aaabbc` -> `a3b2c1`).
Run count is measured in C with a big-integer XOR of the input against
itself shifted by one byte. When almost every run is a single letter,
the C-speed path interleaves every letter with `1` and lets one regex
collapse the rare longer runs; otherwise a tight loop over the letters,
formatting only at run boundaries, is fastest.

## Run

```sh
python3 main.py
```

Reads the only file in `/input` (`<id>.in`) and writes `/output/<id>.out`.
