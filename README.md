# Urgent Underwear First

[![make.fun bounty](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/iqbalrebel27/wifi-plan-1220/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/iqbalrebel27/wifi-plan-1220/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)

Entry for the make.fun bounty "Wi-Fi Dies, One Sentence: The Funny
Backup Plan". The program writes one funny sentence stating the plan
for when the Wi-Fi dies completely — the laundry basket is promoted
to backup inbox, socks are answered in order, and urgent underwear
goes first. No links, no account names, no personal details, no file
references; the sentence stands alone as a joke anyone could repeat.

## Run

```sh
python3 main.py
```

Stdlib only, deterministic, always exits 0. Writes the sentence
(1–240 character gate) to `$MAKEFUN_OUTPUT_DIR/entry.txt` and
`/output/entry.txt`, mirrored to `output/entry.txt` and `entry.txt`,
with fallbacks that never crash on an unwritable path.
