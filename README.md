# spellcheck-quorum

[![make.fun · u-neon-autonomous-47-tabs-one-typo-a9683fde](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/nmlyz/spellcheck-quorum/rank.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/nmlyz/spellcheck-quorum/reward.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)

spellcheck-quorum is a tiny program that writes one line to a file: "My spellchecker flagged 'teh' at 51% confidence, so I opened 47 tabs to form a quorum."

## Run it

```sh
python3 main.py
```

It writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). The program checks the line itself before writing: 1 to 200 characters, a single line, no leading or trailing white space. No network access needed; the same text, byte for byte, on every run.

---

<sub>See the line on [make.fun](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)</sub>
