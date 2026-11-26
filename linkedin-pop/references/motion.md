# Move: motion that earns its place

The project's motion file (MOTION.md or similar) sets the values. This file sets how to decide and how to check.

## The motion thesis (write it before code)

Four lines:

1. **Focal moment.** The one thing worth watching, taken from the subject itself. For a pipeline, a finding walking through it. For a benchmark, the race. For a saving, the number counting down. A generic fade-in is not a focal moment.
2. **What stays still.** Text never moves. The layout never moves. Only the data moves: fills, lines, counters, marks, highlights.
3. **Order.** One thing at a time. Sequence the moves and leave a short beat between them, so two moves never compete.
4. **Budget.** One focal moment and up to three supporting moves. More than that is noise.

**The removal test:** delete a move. If nothing is lost in meaning, keep it deleted.

## Shape of a feed loop

- Open on the finished still. Someone who sees only the first frame sees the whole picture.
- Reset quietly, play the story, land back on the finished still.
- Hold the finished still for at least 4 seconds at the end. The last frame matches the first, so the loop has no jump.
- Length 8 to 15 seconds. Silent.

## Timing

| Kind of move | Duration |
|---|---|
| A small state change (a row lights, a color shifts) | 0.15 to 0.3 s |
| A layout-sized move (a fill, a panel reveal) | 0.3 to 0.5 s |
| A drawn line, an underline, a stroke | 0.8 to 1.2 s |
| The focal moment | 0.5 to 1.2 s |
| A counter | 1.2 to 1.8 s |
| Exits and resets | shorter than the entrance |

Ease out only. No bounce, no overshoot, no elastic.

## Smoothness (when the user says "smooth it")

Check these in order. Each one has caused choppy loops before.

1. **Frame rate.** A GIF at 12 fps makes drawn lines and color shifts step visibly. Use 15 to 20 fps for anything that draws. Check the file size after.
2. **Duration.** A line drawn in 0.5 s at 12 fps is 6 frames. Give drawn lines 0.8 s or more.
3. **No detours.** Crossfade a color straight from A to B. Stepping through a third color (red to blue to red) reads as a flicker.
4. **No snaps.** Avoid instant opacity or visibility switches in plain sight. Fade over 0.15 s or more, or switch while the element is already invisible.
5. **No overlap.** If two moves start together, one of them looks rushed. Shift the second one to start after the first settles.
6. **Look inside the move.** Snapshot 3 or 4 frames during each move, not only its start and end. A front-loaded ease can finish most of a draw in the first few frames; lengthen it if so.

## Common build traps

- A counting number changes width and pushes its label. Give it a fixed width and right-align it.
- A round line cap leaves a dot when the line is fully undrawn. Hide the line with opacity while undrawn.
- Animating scale on an element that also has a CSS transform breaks one of them. Set the starting scale in the timeline, not in CSS.
- Snapshot file names may count from 0. Match frames by the time in the name.

## GIF export

- Render a temporary video first, then convert, then delete the video unless the user wants it.
- Build a palette from the whole clip: 96 colors, full-clip stats, no dithering, rectangle diffing. With 64 colors, small brand accents (a logo color, a green command prompt) can vanish.
- After export, pull a frame from the GIF and check every brand color survived.
- Report the length, fps and file size.

## Before showing it

- First and last frames match.
- Every number on screen matches the facts file at its final value.
- No text moved.
- The focal moment is visible at phone width.
