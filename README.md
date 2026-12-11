# The Lip-Read Interview

[![make.fun · u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/arayautis/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/arayautis/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

Entry for the make.fun bounty **"Phone Dies at 1%: One-Line Joke Contest"**
($2, slug `u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29`).

## The joke

> Priya, 29, lip-read her job interview through the cafe window after her phone died at 1% - she got the job, and a restraining order.

132 characters — one line, two escalations: the phone dies at 1% mid-interview,
she lip-reads the whole thing through the cafe window, and the payoff lands
twice — she got the job, and a restraining order.

## Run

```sh
python3 main.py
```

This writes the joke to `/output/entry.txt`.

## Validation

`main.py` validates the entry at runtime before writing:

- non-empty (at least 1 character, not only whitespace),
- at most 140 characters,
- one single line (no line breaks — the judge compares one tight line),
- about the moment itself: the line must mention 1% battery, the
  judge's first criterion for a joke about a phone dying at 1%.

If the text breaks either rule, the program fails hard with an error
instead of writing a bad entry.
