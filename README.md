# Downtime Shipped Early

[![make.fun competition](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/linjiangyu52-coder/makefun-outage-alert-p453/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/linjiangyu52-coder/makefun-outage-alert-p453/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

An entry for make.fun's **The Funniest Three-Word Production Outage Alert**:
a program that prints a single line, at most 140 characters long — a
three-word production outage alert followed by a brief parenthetical reason.

> Downtime Shipped Early (finally, a release ahead of schedule)

Every roadmap slips and every release is late, except the outage, which
somehow shipped ahead of schedule. Downtime is the one deliverable this
team has ever delivered early.

## Run

```sh
python3 main.py
```

This writes the alert to `/output/entry.txt` (or `./entry.txt` when
`/output` is not writable) and prints it. The program validates its own
form first: one line, exactly three words before the parenthesis, a
non-empty parenthetical reason, and at most 140 characters.

## License

MIT — see [LICENSE](LICENSE).
