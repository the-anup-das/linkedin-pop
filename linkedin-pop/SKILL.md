---
name: linkedin-pop
description: Rate a LinkedIn graphic, make it pop on a phone, and plan or smooth its motion. Runs a feed check (word count, smallest type, hue count, a 360 px preview and a squint preview), gets an unanchored score from a fresh reviewer, then makes one decisive change at a time inside the brand. Use when someone says "rate this graphic", "score my image", "make it pop", "it looks flat", "it looks the same", "is this scroll-stopping", "add motion", "animate it", "smooth the animation", or shares a LinkedIn image or GIF for critique. It works on a graphic that already exists. Making a new graphic from scratch belongs to the project's own graphic skill, which can call this one for its polish and motion steps.
---

# LinkedIn pop

Three jobs, in this order: **Rate** it, make it **Pop**, then make it **Move**. Each job ends with something the user can look at, never with advice alone.

A LinkedIn graphic is seen at about 360 to 400 px wide, for a second or two, between other posts. Everything here serves that moment: does it stop the thumb, and can the point be read before the thumb moves on.

## Rule zero: the brand file wins

Before anything, find the project's brand rules. The project's CLAUDE.md usually names them (REFERENCE.md, MOTION.md, brand.md, DESIGN.md). Every color, font, size and timing comes from there. This skill supplies judgment and process, not values.

When a move here clashes with the brand file, follow the brand file and tell the user what the clash was. Never settle a clash quietly, and never edit the brand file unless the user says the change is now a rule.

## Step 0: feed check (every job starts here)

```bash
python3 scripts/feed_check.py <graphic.html> --png <graphic.png> --skip <author-block-class> --out <scratch folder>
python3 scripts/feed_check.py <graphic.png> --out <scratch folder>
```

It prints content words, declared font sizes, and saturated hue families with their share of the frame. It writes two previews: the picture at 360 px, and a blurred "squint" copy. Open both and look. What leads in the squint is what leads in the feed.

Pass the brand's own numbers when it has them (`--max-words`, `--min-px`, `--max-hues`). Write previews to a scratch folder, not next to the deliverable.

## Rate

Read `references/rate.md` for the six lines, the anchors and the reader checks.

1. Run the feed check.
2. Get an unanchored second opinion. Start a fresh subagent and give it only: the PNG, the two previews, the post's purpose in one line, the brand file path and `references/rate.md`. Do not give it your score, your history or what the user said. A reviewer who knows what you tried tends to agree with you.
3. Score it yourself, separately. Where the two scores differ by 2 or more on a line, look again before you decide.
4. Report: total out of 24, one line per dimension, 2 strengths, the top 3 fixes ranked by gain for effort, and one question last.

## Pop

Read `references/pop.md`. One decisive move per round, taken from the lowest rung of the ladder that can fix the problem:

1. **Cut.** Words, items, decoration.
2. **Scale.** One element much bigger, everything around it quieter.
3. **Give color one job.** The strongest color marks the one thing that matters.
4. **Show the subject.** A real logo or an icon from the subject's world.
5. **Change the shape.** A layout borrowed from the subject (a pipeline, an editor, a terminal, a race).

Show before and after side by side at phone width. If the user says "it looks the same", the move was too small: go up a rung and change structure, not styling. Re-run the feed check after each round.

## Move

Read `references/motion.md`. The still is approved first; no motion on an unapproved still.

1. Write the motion thesis in four lines before any code: the focal moment, what stays still, the order, the budget.
2. Open and close on the finished still. Only the data moves.
3. Check frames at several points inside every move, not only at its ends.
4. If the user says "smooth it", read the smoothness section of `references/motion.md` first.

## Never

- New colors, fonts, gradients, glows or decorative shadows the brand does not own.
- Emoji or text glyphs standing in for icons.
- A number, logo or claim that is not in the project's facts file or a source opened that day.
- Calling a graphic done before you have looked at it at phone width.

## Files

| File | Read when |
|---|---|
| `references/rate.md` | Scoring a graphic, or briefing the fresh reviewer |
| `references/pop.md` | Making it stand out, cutting words, choosing color roles |
| `references/motion.md` | Planning, building, smoothing or exporting motion |
| `scripts/feed_check.py` | Step 0 of every job |
