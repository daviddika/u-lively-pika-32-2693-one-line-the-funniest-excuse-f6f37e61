# Alibi: Late With Production Values

[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/daviddika/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/daviddika/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

A tiny Python program for make.fun's "One Line: The Funniest Excuse for Being
Late to Work" bounty. It writes one funny late-to-work excuse, pitched as a
one-tap app that upgrades a plain oversleep into a goose hostage negotiation,
to `/output/entry.txt`:

> Alibi turns 'I overslept' into 'a goose in the parking garage is holding my
> badge hostage' in one tap—download it and be late with production values.

The line is 149 characters, inside the 160-character task limit and the
1-500 character gate, and the program writes it deterministically with no
trailing newline.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```
