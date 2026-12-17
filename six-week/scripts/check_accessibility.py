"""
check_accessibility.py - Read-only WCAG 2.1 AA markup check for Canvas page HTML.

Usage:
    python scripts/check_accessibility.py pages/week1/*.html
    python scripts/check_accessibility.py before.html after.html --compare

It reads HTML files on disk and changes nothing, in Canvas or on disk, except
writing its report to run_outputs/check_accessibility_log.txt.
Uses only Python's standard library.

What it checks (success criterion in brackets):
  - h1 used inside a page (Canvas already uses h1 for the page title) [1.3.1, 2.4.6]
  - first heading not h2, or a heading that skips a level            [1.3.1]
  - text that looks like a heading (a paragraph that is only bold)    [1.3.1]
  - lists typed line by line ("•", "-", "1." at the start of a line)  [1.3.1]
  - tables with no header cells [1.3.1]; header cells with no scope (advisory, technique H63)
  - images with no alt, or alt that is only a file name               [1.1.1]
  - link text that does not say where it goes ("click here", "here")  [2.4.4]
  - links Canvas cannot resolve (relative file paths, .md files)      [functional, not a WCAG criterion]
  - inline text colour with contrast below 4.5:1 against its background [1.4.3]
It cannot judge whether alt text is accurate, whether reading order makes
sense, or whether colour alone carries meaning. Check those by hand.
"""
import argparse
import re
import sys
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path

VAGUE_LINKS = {"click here", "here", "read more", "more", "link", "this link", "this page", "go"}
LOG = Path("run_outputs/check_accessibility_log.txt")


def hex_to_rgb(value):
    value = value.strip().lower()
    names = {"white": "#ffffff", "black": "#000000"}
    value = names.get(value, value)
    m = re.fullmatch(r"#([0-9a-f]{3}|[0-9a-f]{6})", value)
    if not m:
        return None
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def luminance(rgb):
    def chan(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (chan(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(fg, bg):
    a, b = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def style_value(style, prop):
    m = re.search(rf"(?:^|;)\s*{prop}\s*:\s*([^;]+)", style or "", re.I)
    return m.group(1).strip() if m else None


class Checker(HTMLParser):
    VOID = {"img", "br", "hr", "input", "meta", "link", "source", "wbr", "col"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.issues = []          # (criterion, kind, detail)
        self.stack = []           # (tag, fg, bg)
        self.last_heading = None
        self.link = None          # [href, text]
        self.para = None          # [text, bold_text]
        self.table = None         # dict
        self.bold = 0

    def add(self, crit, kind, detail):
        self.issues.append((crit, kind, detail.strip()[:90]))

    def colours(self):
        fg, bg = hex_to_rgb("#2d3b45"), (1.0, 1.0, 1.0)  # Canvas default text colour on white
        for _, f, b in self.stack:
            fg = f or fg
            bg = b or bg
        return fg, bg

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        style = a.get("style", "")
        fg = hex_to_rgb(style_value(style, "color") or "")
        bg = hex_to_rgb(style_value(style, "background-color") or style_value(style, "background") or "")
        if tag not in self.VOID:
            self.stack.append((tag, fg, bg))
        if fg:
            f, b = self.colours()
            ratio = contrast(f, b)
            if ratio < 4.5:
                self.add("1.4.3", "Low text contrast", f"<{tag}> {style_value(style, 'color')} on background: {ratio:.2f}:1")

        if re.fullmatch(r"h[1-6]", tag):
            level = int(tag[1])
            if level == 1:
                self.add("1.3.1", "Heading 1 inside page", "Canvas uses Heading 1 for the page title")
            elif self.last_heading is None and level != 2:
                self.add("1.3.1", "First heading is not Heading 2", f"starts at h{level}")
            elif self.last_heading is not None and level > self.last_heading + 1:
                self.add("1.3.1", "Heading skips a level", f"h{self.last_heading} to h{level}")
            self.last_heading = level
        elif tag == "img":
            alt = a.get("alt")
            if self.link is not None and alt:
                self.link[1] += " " + alt   # an image's alt text names the link it sits in
            src = a.get("src", "")
            if alt is None:
                self.add("1.1.1", "Image with no alt text", src)
            elif alt.strip() and re.search(r"\.(png|jpe?g|gif|svg|webp)$", alt.strip(), re.I):
                self.add("1.1.1", "Alt text is a file name", alt)
            if src and not re.match(r"(https?:)?//|/|data:", src):
                self.add("n/a", "Image path Canvas cannot resolve", src)
        elif tag == "a" and "href" in a:
            self.link = [a["href"], ""]
        elif tag == "p":
            self.para = ["", ""]
        elif tag in ("strong", "b"):
            self.bold += 1
        elif tag == "table":
            self.table = {"th": 0, "th_noscope": 0}
        elif tag == "th" and self.table is not None:
            self.table["th"] += 1
            if "scope" not in a:
                self.table["th_noscope"] += 1

    def handle_endtag(self, tag):
        if tag in ("strong", "b") and self.bold:
            self.bold -= 1
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break
        if tag == "a" and self.link:
            href, text = self.link
            t = " ".join(text.split()).lower().strip(".:")
            if not t:
                self.add("2.4.4", "Link with no text", href)
            elif t in VAGUE_LINKS:
                self.add("2.4.4", "Link text does not say where it goes", f'"{text.strip()}" -> {href}')
            if href.endswith(".md") or re.match(r"\.\./|[\w-]+/[\w./-]+\.\w+$", href):
                self.add("n/a", "Link Canvas cannot resolve", href)
            self.link = None
        elif tag == "p" and self.para is not None:
            text = self.para[0].strip()
            bold = self.para[1].strip()
            if text and bold and text == bold and len(text) < 80:
                self.add("1.3.1", "Bold paragraph used as a heading", text)
            for line in text.splitlines():
                if re.match(r"\s*(•|\u2022|-\s|\d+[.)]\s)", line):
                    self.add("1.3.1", "List typed as text", line)
                    break
            self.para = None
        elif tag == "table" and self.table is not None:
            if self.table["th"] == 0:
                self.add("1.3.1", "Table with no header cells", "")
            elif self.table["th_noscope"]:
                self.add("advisory", "Header cells without scope", f"{self.table['th_noscope']} cell(s)")
            self.table = None

    def handle_data(self, data):
        if self.link is not None:
            self.link[1] += data
        if self.para is not None:
            self.para[0] += data
            if self.bold:
                self.para[1] += data


def check_file(path):
    checker = Checker()
    checker.feed(Path(path).read_text(encoding="utf-8"))
    return checker.issues


def summarise(issues):
    counts = {}
    for crit, kind, _ in issues:
        counts[(crit, kind)] = counts.get((crit, kind), 0) + 1
    return counts


def main():
    parser = argparse.ArgumentParser(description="Read-only WCAG 2.1 AA markup check for Canvas page HTML.")
    parser.add_argument("files", nargs="+")
    parser.add_argument("--compare", action="store_true", help="Treat the first file as before and the second as after.")
    args = parser.parse_args()

    lines = [f"Run started: {datetime.now():%Y-%m-%d %H:%M:%S}   READ ONLY (nothing is changed)"]
    results = {f: check_file(f) for f in args.files}

    if args.compare and len(args.files) == 2:
        before, after = (summarise(results[f]) for f in args.files)
        keys = sorted(set(before) | set(after))
        lines.append(f"\nBefore: {args.files[0]}\nAfter:  {args.files[1]}\n")
        lines.append(f"{'Criterion':<10}{'Issue':<42}{'Before':>7}{'After':>7}")
        for k in keys:
            lines.append(f"{k[0]:<10}{k[1]:<42}{before.get(k, 0):>7}{after.get(k, 0):>7}")
        def total(c, wcag):
            if wcag:
                return sum(v for k, v in c.items() if k[0] not in ("n/a", "advisory"))
            return sum(v for k, v in c.items() if k[0] == "n/a")
        lines.append(f"{'':<10}{'Total, WCAG 2.1 AA':<42}{total(before, True):>7}{total(after, True):>7}")
        lines.append(f"{'':<10}{'Total, broken in Canvas (not WCAG)':<42}{total(before, False):>7}{total(after, False):>7}")

    for f, issues in results.items():
        lines.append(f"\n{f}: {len(issues)} issue(s)")
        for crit, kind, detail in issues:
            lines.append(f"  [{crit}] {kind}: {detail}")

    lines.append("\nNot checked automatically: accuracy of alt text, reading order, meaning carried by colour alone, captions.")
    report = "\n".join(lines)
    print(report)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    LOG.write_text(report + "\n", encoding="utf-8")
    print(f"\nSaved to {LOG}")


if __name__ == "__main__":
    sys.exit(main())
