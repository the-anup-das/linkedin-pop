# linkedin-pop

A Claude Code skill that rates a LinkedIn graphic, makes it stand out on a phone, and plans or smooths its motion. It works inside your own brand rules instead of replacing them.

## What it does

- **Feed check.** A script counts content words, finds the smallest font size and the number of accent hues, and writes a 360 px phone preview plus a blurred "squint" preview.
- **Rate.** Six lines scored 0 to 4: Stop, Point, Proof, Read, Calm, Fit. A fresh subagent scores it too, without seeing your opinion, so the score is not anchored.
- **Pop.** One decisive move per round, from a five-rung ladder: cut, scale, give color one job, show the subject, change the shape.
- **Move.** A four-line motion thesis before any code, timing ranges, a smoothness checklist and GIF export settings.

## Install

Clone this repo, then copy or link the `linkedin-pop` folder into your skills folder. From the repo root:

```bash
ln -s "$PWD/linkedin-pop" ~/.claude/skills/linkedin-pop
```

The feed check needs Python 3 and Pillow (`pip install pillow`).

## Use

Ask in plain words: "rate this graphic", "make it pop", "it looks the same", "animate it", "smooth the animation". Or run the script yourself:

```bash
python3 linkedin-pop/scripts/feed_check.py graphic.html --png graphic.png --skip author --out /tmp/feed
```

## Your brand wins

The skill holds no colors, fonts or sizes of its own. It looks for your project's brand file (named in your CLAUDE.md) and takes every value from there. When one of its moves clashes with your brand file, it follows the brand file and tells you.

## License

MIT. See `LICENSE`.

## Credits

See `NOTICE`.
