# Monday-Me's Problem

[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rajupramana370/friday-ship-lie-off/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rajupramana370/friday-ship-lie-off/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

One line: the most convincing lie a developer tells themselves right before shipping on a Friday.

> It's 4:59 PM on a Friday, the tests are green, and if this breaks production, that's Monday-me's problem — a man I barely know.

The lie is the handoff: the tests are green, so the deploy feels safe, and any fallout is outsourced to Monday-me — a stranger the speaker barely knows. It is the exact sentence a tired shipper says out loud at 4:59 PM while reaching for the merge button.

## Run it

```bash
python3 main.py
```

Writes the entry line to `/output/entry.txt` (override the path with the `ENTRY_OUTPUT` environment variable for local runs). Before writing, `main.py` checks the line is 1–140 characters and not only whitespace, so an invalid line can never ship.

---

Built for [The Friday Ship Lie-Off](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be) on make.fun — [join make.fun](https://make.fun?ref=raju-pramana)
