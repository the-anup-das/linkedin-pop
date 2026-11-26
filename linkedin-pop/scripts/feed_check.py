#!/usr/bin/env python3
"""Feed check for a LinkedIn graphic: the numbers a phone feed judges it on.

    python feed_check.py graphic.html --png graphic.png [--skip who,foot] [--out DIR]
    python feed_check.py graphic.png

From the HTML source (if given):
  - content words (visible text, minus <script>, <style> and any element whose class is in --skip)
  - declared font sizes in px, and the smallest one
From the PNG (rendered picture):
  - saturated hue families and how much of the frame each one covers
  - <name>-360.png: the picture at phone feed width
  - <name>-squint.png: the same, blurred, to show what leads when nobody reads

Thresholds are defaults, not rules. The project's brand file wins: pass its numbers with
--max-words, --min-px and --max-hues. Needs Pillow for the PNG checks (pip install pillow).
Exit code is always 0; read the WARN lines.
"""
import argparse
import os
import re
import sys
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class TextGrab(HTMLParser):
    """Collects visible text, skipping script/style and elements with a skipped class."""

    def __init__(self, skip_classes):
        super().__init__(convert_charrefs=True)
        self.skip_classes = set(skip_classes)
        self.stack = []  # one bool per open element: does it hide its text?
        self.parts = []
        self.styles = []
        self.in_style = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = set((attrs.get("class") or "").split())
        hide = tag in ("script", "style", "title", "head") or bool(classes & self.skip_classes)
        if attrs.get("style"):
            self.styles.append(attrs["style"])
        if tag == "style":
            self.in_style = True
        if tag not in VOID:
            self.stack.append(hide)

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False
        if tag not in VOID and self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if self.in_style:
            self.styles.append(data)
            return
        if not any(self.stack):
            self.parts.append(data)


def html_checks(path, skip, max_words, min_px):
    src = open(path, encoding="utf-8").read()
    grab = TextGrab(skip)
    grab.feed(src)
    text = " ".join(" ".join(grab.parts).split())
    words = [w for w in text.split() if re.search(r"[A-Za-z0-9¼-¾]", w)]
    sizes = sorted({float(m) for css in grab.styles for m in re.findall(r"font-size\s*:\s*([\d.]+)px", css)})
    print(f"HTML  {path}")
    flag = "OK  " if len(words) <= max_words else "WARN"
    print(f"  {flag} content words: {len(words)} (budget {max_words}{', skipping .' + ', .'.join(skip) if skip else ''})")
    if sizes:
        small = sizes[0]
        flag = "OK  " if small >= min_px else "WARN"
        print(f"  {flag} smallest declared font size: {small:g}px (floor {min_px}px); all sizes: {', '.join(f'{s:g}' for s in sizes)}")
        if len(sizes) > 6:
            print(f"  WARN {len(sizes)} different sizes declared; 3 to 5 reads calmer")
    else:
        print("  ---- no px font sizes declared in this file (check the shared stylesheet)")
    print("  note: sizes are declared, not computed; a shared stylesheet may add more")
    print(f"  text: {text[:300]}{'...' if len(text) > 300 else ''}")


HUE_NAMES = [(15, "red"), (45, "orange"), (70, "yellow"), (160, "green"), (200, "cyan"), (260, "blue"), (300, "purple"), (345, "magenta"), (360, "red")]


def hue_name(deg):
    for edge, name in HUE_NAMES:
        if deg < edge:
            return name
    return "red"


def png_checks(path, out_dir, max_hues, width):
    try:
        from PIL import Image, ImageFilter
    except ImportError:
        print("PNG   skipped: Pillow is not installed (pip install pillow)")
        return
    img = Image.open(path).convert("RGB")
    w, h = img.size
    print(f"PNG   {path} ({w} x {h})")
    small = img.resize((width, round(h * width / w)), Image.LANCZOS)
    base = os.path.splitext(os.path.basename(path))[0]
    os.makedirs(out_dir, exist_ok=True)
    p360 = os.path.join(out_dir, f"{base}-{width}.png")
    psq = os.path.join(out_dir, f"{base}-squint.png")
    small.save(p360)
    small.filter(ImageFilter.GaussianBlur(radius=max(4, width // 60))).save(psq)

    # saturated hue families on a downsampled copy (fast, and small specks drop out)
    hsv = img.resize((w // 4, h // 4)).convert("HSV")
    total = (w // 4) * (h // 4)
    bins = [0] * 24  # 15 degree bins
    for hh, s, v in hsv.getdata():
        if s > 90 and v > 64:
            bins[int(hh / 256 * 24)] += 1
    floor = total * 0.003  # ignore hues under 0.3% of the frame
    on = [b > floor for b in bins]
    families, seen = [], set()
    for i in range(24):
        if not on[i] or i in seen:
            continue
        group, j = [], i
        while on[j % 24] and (j % 24) not in seen:
            seen.add(j % 24)
            group.append(j % 24)
            j += 1
        k = (i - 1) % 24  # wrap around red
        while on[k] and k not in seen:
            seen.add(k)
            group.insert(0, k)
            k = (k - 1) % 24
        share = sum(bins[g] for g in group) / total
        peak = max(group, key=lambda g: bins[g])
        families.append((share, hue_name(peak * 15 + 7.5)))
    families.sort(reverse=True)
    flag = "OK  " if len(families) <= max_hues else "WARN"
    desc = ", ".join(f"{name} {share * 100:.1f}%" for share, name in families) or "none (neutral picture)"
    print(f"  {flag} saturated hue families: {len(families)} (budget {max_hues}): {desc}")
    if len(families) > max_hues:
        print("       each extra hue needs a job (brand accent, a logo, a meaning like danger) and a non-color cue")
    print(f"  look: {p360}")
    print(f"  look: {psq}  (what leads when blurred is what leads in the feed)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path", help="graphic .html or .png")
    ap.add_argument("--png", help="rendered PNG of the HTML")
    ap.add_argument("--skip", default="", help="comma-separated class names to leave out of the word count (author block, footer)")
    ap.add_argument("--out", help="folder for the previews (default: next to the PNG)")
    ap.add_argument("--max-words", type=int, default=60)
    ap.add_argument("--min-px", type=float, default=24)
    ap.add_argument("--max-hues", type=int, default=2)
    ap.add_argument("--width", type=int, default=360)
    a = ap.parse_args()

    skip = [c.strip() for c in a.skip.split(",") if c.strip()]
    png = a.png
    if a.path.lower().endswith((".html", ".htm")):
        html_checks(a.path, skip, a.max_words, a.min_px)
    elif a.path.lower().endswith(".png"):
        png = a.path
    else:
        sys.exit("give an .html or .png file")
    if png:
        png_checks(png, a.out or os.path.dirname(os.path.abspath(png)), a.max_hues, a.width)
    elif a.path.lower().endswith((".html", ".htm")):
        print("PNG   not given: pass --png to get the hue count and the phone previews")


if __name__ == "__main__":
    main()
