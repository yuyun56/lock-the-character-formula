# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/yuyun56/lock-the-character-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/yuyun56/lock-the-character-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A make.fun entry for **"Lock the Character, Lock the Look"** ($2, free entry).

## The formula

A dense, numbered pipeline that keeps an original hero — Pip, 8, teal
bob, mustard hoodie — recognizable in every shot: a reference sheet and
verbatim identity anchors, a shot-prompt template with negative prompt,
continuity rules (fixed seed, reference frames, LoRA/adapter weight,
locked wardrobe/props/backgrounds, match-cuts), one voice profile with
voice-first lip-sync and fixed audio levels, QC/export defaults, and a
troubleshooting checklist. All within the 1,000-character gate.

## How it works

`main.py` writes the formula to `/output/entry.txt` and validates it
against the gate before writing: UTF-8 text, 1–1000 characters, not
only whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
