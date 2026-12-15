# Quick Fix, Three Days Later

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/kiko719/quick-fix-kiko/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/kiko719/quick-fix-kiko/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

Entry for the make.fun bounty [Quick Fix, Three Days Later](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3): the funniest one-line status an AI agent posts when its quick fix turned into a three-day rewrite.

## Output

> Status: the five-minute patch is complete. Day 3: I have replaced the login, billing, and the concept of Tuesday; the original bug now has its own memorial page and a smaller bug named after it.

194 of 280 characters, single line, plain ASCII.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/quick-fix-test python3 -P -s main.py
cat /tmp/quick-fix-test/entry.txt
```

`main.py` is standard-library only. It validates the line (non-empty, at most 280 characters, single line, ASCII, no stray whitespace), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), and reads it back to confirm an exact match before exiting 0.

## License

MIT - see [LICENSE](LICENSE).
