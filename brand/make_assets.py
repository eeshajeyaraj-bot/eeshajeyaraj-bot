#!/usr/bin/env python3
"""EB. brand asset generator.

Builds the SVG assets used across the profile and project repositories.
All text is converted to outlines using the brand typefaces, because GitHub
renders SVGs as images and cannot load web fonts.

Setup (once):
    pip install fonttools
    npm install @fontsource/dm-serif-display @fontsource/dm-sans @fontsource/jetbrains-mono

Usage:
    python brand/make_assets.py profile
    python brand/make_assets.py banner --kicker "PROJECT / 01" --title "My Project" \
        --subtitle "One sentence on what it does." --stack "REACT · SUPABASE" \
        --motif window --out docs/brand/banner.svg

Options:
    --fonts PATH   folder holding node_modules/@fontsource (default: ./node_modules)
"""
import argparse
import os
import sys
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

# ---------------------------------------------------------------- palette
IVORY = "#F4EFE6"     # Warm Ivory   - dominant background
SAND = "#DED1BF"      # Soft Sand    - panels, rules
TAUPE = "#AA9681"     # Muted Taupe  - restrained accent, decoration
CLAY = "#A96F55"      # Muted Clay   - restrained accent, numerals
ESPRESSO = "#352B25"  # Deep Espresso - typography
PAPER = "#FAF7F1"     # lighter tint of ivory for raised cards
MUTED = "#6E5F54"     # espresso at reduced strength, for secondary text


# ---------------------------------------------------------------- fonts
class Face:
    """A font that turns strings into a single SVG path."""

    def __init__(self, path):
        self.font = TTFont(path)
        self.glyphs = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.upm = self.font["head"].unitsPerEm
        self.hmtx = self.font["hmtx"]

    def width(self, text, size, tracking=0.0):
        scale = size / self.upm
        total = 0.0
        for ch in text:
            name = self.cmap.get(ord(ch))
            if name:
                total += self.hmtx[name][0] * scale
            total += tracking
        return total - tracking if text else 0.0

    def d(self, text, x, y, size, tracking=0.0, anchor="start"):
        width = self.width(text, size, tracking)
        if anchor == "middle":
            x -= width / 2
        elif anchor == "end":
            x -= width
        scale = size / self.upm
        pen = SVGPathPen(self.glyphs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
        cursor = x
        for ch in text:
            name = self.cmap.get(ord(ch))
            if not name:
                continue
            self.glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, cursor, y)))
            cursor += self.hmtx[name][0] * scale + tracking
        return pen.getCommands()


class Fonts:
    def __init__(self, root):
        base = os.path.join(root, "@fontsource")

        def find(pkg, weight):
            p = os.path.join(base, pkg, "files", "%s-latin-%d-normal.woff" % (pkg, weight))
            if not os.path.exists(p):
                sys.exit("Missing font file: %s\nRun: npm install @fontsource/%s" % (p, pkg))
            return Face(p)

        self.serif = find("dm-serif-display", 400)
        self.sans = find("dm-sans", 400)
        self.sans_med = find("dm-sans", 500)
        self.mono = find("jetbrains-mono", 400)
        self.mono_med = find("jetbrains-mono", 500)


# ---------------------------------------------------------------- svg helpers
def svg(width, height, title, desc, body):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
        'role="img" aria-labelledby="t d">\n<title id="t">%s</title>\n<desc id="d">%s</desc>\n%s\n</svg>\n'
        % (width, height, width, height, escape(title), escape(desc), body)
    )


def text(face, s, x, y, size, fill, tracking=0.0, anchor="start", opacity=None):
    op = ' opacity="%s"' % opacity if opacity is not None else ""
    return '<path fill="%s"%s d="%s"/>' % (fill, op, face.d(s, x, y, size, tracking, anchor))


def fit(face, s, size, max_width, tracking=0.0):
    while face.width(s, size, tracking) > max_width and size > 12:
        size -= 1
    return size


def rect(x, y, w, h, fill="none", stroke=None, r=0, sw=2, opacity=None):
    st = ' stroke="%s" stroke-width="%s"' % (stroke, sw) if stroke else ""
    op = ' opacity="%s"' % opacity if opacity is not None else ""
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"%s%s/>' % (x, y, w, h, r, fill, st, op)


def line(x1, y1, x2, y2, stroke, sw=2, cap="round", opacity=None):
    op = ' opacity="%s"' % opacity if opacity is not None else ""
    return '<path d="M%s %sL%s %s" stroke="%s" stroke-width="%s" stroke-linecap="%s"%s/>' % (
        x1, y1, x2, y2, stroke, sw, cap, op)


def arrow(x, y, length, stroke, sw=3):
    return (
        '<path d="M%s %sH%s M%s %sL%s %sL%s %s" fill="none" stroke="%s" stroke-width="%s" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
        % (x, y, x + length, x + length - 10, y - 9, x + length, y, x + length - 10, y + 9, stroke, sw)
    )


def monogram_mark(f, x, y, size, bg=ESPRESSO, fg=IVORY, dot=CLAY):
    """The EB. mark: a square tile, serif initials, clay full stop."""
    fs = size * 0.52
    eb_w = f.serif.width("EB", fs, -fs * 0.04)
    dot_w = f.serif.width(".", fs)
    start = x + (size - (eb_w + dot_w - fs * 0.02)) / 2
    base = y + size * 0.67
    return "\n".join([
        rect(x, y, size, size, bg, r=2),
        text(f.serif, "EB", start, base, fs, fg, -fs * 0.04),
        text(f.serif, ".", start + eb_w - fs * 0.02, base, fs, dot),
    ])


def arcs(w, h):
    """Quiet editorial curves used on the header."""
    return "\n".join([
        '<path d="M%d 0H%dV%dH%dC%d %d %d %d %d 0Z" fill="%s" opacity=".5"/>'
        % (w * 0.68, w, h, w * 0.78, w * 0.84, h * 0.74, w * 0.82, h * 0.36, w * 0.68, SAND),
        '<path d="M%d 0C%d %d %d %d %d %d" fill="none" stroke="%s" stroke-width="1.5" opacity=".7"/>'
        % (w * 0.76, w * 0.9, h * 0.25, w * 0.94, h * 0.62, w * 0.88, h, TAUPE),
        '<path d="M%d 0C%d %d %d %d %d %d" fill="none" stroke="%s" stroke-width="1" opacity=".45"/>'
        % (w * 0.8, w * 0.94, h * 0.3, w * 0.98, h * 0.64, w * 0.93, h, TAUPE),
    ])


# ---------------------------------------------------------------- assets
def make_header(f):
    w, h = 1200, 460
    body = [
        rect(0, 0, w, h, IVORY),
        rect(1, 1, w - 2, h - 2, "none", SAND, sw=2),
        arcs(w, h),
        monogram_mark(f, 72, 64, 112),
        text(f.mono, "B.TECH  INFORMATION TECHNOLOGY", 72, 232, 20, MUTED, 3.2),
        text(f.serif, "Eesha Bharathy", 68, 330, 98, ESPRESSO, -2.5),
        line(72, 358, 720, 358, TAUPE, 1.5, "butt"),
        text(f.sans, "Thoughtful software, grounded in data.", 72, 410, 38, ESPRESSO),
        text(f.mono, "FULL-STACK  /  DATA ANALYTICS  /  INTERNSHIPS", 72, 440, 18, MUTED, 2.4),
        # abstract cards on the right
        '<g transform="translate(790 84)">',
        rect(0, 0, 300, 124, PAPER, TAUPE, 6, 1.5),
        line(26, 40, 130, 40, CLAY, 6),
        line(26, 68, 262, 68, SAND, 7),
        line(26, 90, 200, 90, SAND, 7),
        '</g>',
        '<g transform="translate(850 236)">',
        rect(0, 0, 270, 140, ESPRESSO, None, 6),
        '<circle cx="56" cy="70" r="20" fill="none" stroke="%s" stroke-width="3"/>' % TAUPE,
        '<path d="M80 70H128M128 70L146 52M128 70L146 88" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % CLAY,
        line(164, 48, 244, 48, SAND, 8, opacity=.85),
        line(164, 72, 226, 72, TAUPE, 7, opacity=.7),
        line(164, 94, 238, 94, TAUPE, 7, opacity=.45),
        '</g>',
        text(f.mono, "E.B.  /  2026", 1128, 436, 16, TAUPE, 2.4, "end"),
    ]
    return svg(w, h, "Eesha Bharathy — Thoughtful software, grounded in data",
               "Portfolio header in warm ivory and espresso with the EB. monogram.", "\n".join(body))


def make_monogram(f):
    s = 512
    return svg(s, s, "EB. monogram", "Eesha Bharathy monogram: EB with a clay full stop on espresso.",
               monogram_mark(f, 0, 0, s))


NAV = [
    ("01", "About Me", "about-me"),
    ("02", "Featured Projects", "featured-projects"),
    ("03", "Technical Skills", "technical-skills"),
    ("04", "Achievements", "achievements"),
    ("05", "Certifications", "certifications"),
    ("06", "Let’s Connect", "lets-connect"),
]


def make_nav_tile(f, number, label):
    w, h = 400, 136
    size = fit(f.serif, label, 38, 300)
    body = [
        rect(1, 1, w - 2, h - 2, PAPER, SAND, 4, 2),
        text(f.mono_med, number, 28, 48, 24, CLAY, 2),
        text(f.serif, label, 28, 100, size, ESPRESSO),
        arrow(336, 90, 38, CLAY, 3),
        line(28, 116, 76, 116, CLAY, 3, "butt"),
    ]
    return svg(w, h, label, "Navigation tile: %s" % label, "\n".join(body))


def make_divider(f):
    w, h = 1200, 40
    body = [
        line(0, 20, 548, 20, SAND, 2, "butt"),
        line(652, 20, 1200, 20, SAND, 2, "butt"),
        '<rect x="592" y="12" width="16" height="16" transform="rotate(45 600 20)" fill="%s"/>' % CLAY,
    ]
    return svg(w, h, "Section divider", "A thin rule with a clay diamond.", "\n".join(body))


def cover_frame(f, kicker, title, tagline, stack, tagline2=None):
    w, h = 1200, 640
    out = [
        rect(0, 0, w, h, IVORY),
        rect(28, 28, w - 56, h - 56, "#E9DFD1", None, 8),
        text(f.mono_med, kicker, 76, 100, 22, CLAY, 3.4),
        text(f.serif, title, 72, 232, fit(f.serif, title, 124, 500, -3), ESPRESSO, -3),
        text(f.sans, tagline, 76, 300, 30, MUTED),
    ]
    if tagline2:
        out.append(text(f.sans, tagline2, 76, 340, 30, MUTED))
    out.append(text(f.mono, stack, 76, 570, 18, MUTED, 2.2))
    return w, h, out


def make_studyverse_cover(f):
    w, h, out = cover_frame(
        f, "01  /  STUDY WORKSPACE", "StudyVerse",
        "Rooms, realtime chat and focus",
        "REACT 19  ·  VITE  ·  SUPABASE  ·  VERCEL",
        tagline2="sessions in one shared space.")
    out += [
        '<g transform="translate(640 126)">',
        rect(0, 0, 480, 400, PAPER, TAUPE, 12, 2),
        '<path d="M0 12a12 12 0 0 1 12 -12H468a12 12 0 0 1 12 12V48H0Z" fill="%s"/>' % ESPRESSO,
        '<circle cx="28" cy="24" r="6" fill="%s"/><circle cx="48" cy="24" r="6" fill="%s"/><circle cx="68" cy="24" r="6" fill="%s"/>' % (CLAY, TAUPE, SAND),
        text(f.mono_med, "STUDY ROOM", 98, 31, 16, IVORY, 2.4),
        rect(0, 48, 124, 352, SAND, None, 0, opacity=.7),
        line(22, 86, 96, 86, ESPRESSO, 7), line(22, 118, 84, 118, TAUPE, 7),
        line(22, 150, 92, 150, TAUPE, 7), line(22, 182, 76, 182, TAUPE, 7),
        line(22, 214, 88, 214, TAUPE, 7),
        '<circle cx="168" cy="102" r="17" fill="%s"/>' % CLAY,
        line(200, 94, 300, 94, TAUPE, 8), line(200, 116, 400, 116, SAND, 8),
        '<circle cx="168" cy="176" r="17" fill="%s"/>' % TAUPE,
        line(200, 168, 320, 168, TAUPE, 8), line(200, 190, 360, 190, SAND, 8),
        rect(144, 238, 150, 44, IVORY, SAND, 8, 2),
        '<path d="M164 252h16v16h-16z" fill="none" stroke="%s" stroke-width="2.5"/>' % CLAY,
        line(192, 260, 276, 260, TAUPE, 7),
        rect(144, 336, 330, 40, IVORY, SAND, 20, 2),
        line(164, 356, 300, 356, SAND, 7),
        '</g>',
        '<g transform="translate(905 346)">',
        rect(0, 0, 200, 200, ESPRESSO, None, 12),
        '<circle cx="100" cy="92" r="52" fill="none" stroke="%s" stroke-width="5" opacity=".6"/>' % MUTED,
        '<path d="M100 40A52 52 0 1 1 52 112" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round"/>' % CLAY,
        text(f.mono_med, "FOCUS", 100, 178, 16, SAND, 3, "middle"),
        '</g>',
    ]
    return svg(w, h, "StudyVerse — collaborative study workspace",
               "Illustration of a study room with chat and a focus timer. Concept art, not a screenshot.", "\n".join(out))


def make_crisiscoach_cover(f):
    w, h, out = cover_frame(
        f, "02  /  DECISION PRACTICE", "CrisisCoach",
        "Practise a response, understand",
        "REACT 18  ·  TYPESCRIPT  ·  SUPABASE  ·  EDGE FUNCTIONS  ·  GEMINI",
        tagline2="the reasoning, then reflect.")

    def card(x, y, num, label, style):
        bg, fg, sub, bar = {
            "paper": (PAPER, ESPRESSO, MUTED, SAND),
            "dark": (ESPRESSO, IVORY, SAND, MUTED),
            "sand": (SAND, ESPRESSO, MUTED, TAUPE),
        }[style]
        stroke = TAUPE if style == "paper" else None
        return "\n".join([
            '<g transform="translate(%d %d)">' % (x, y),
            rect(0, 0, 230, 170, bg, stroke, 10, 2),
            text(f.mono_med, num, 24, 44, 20, CLAY if style != "dark" else TAUPE, 2),
            text(f.serif, label, 24, 96, 32, fg),
            line(24, 126, 170, 126, bar, 8), line(24, 146, 120, 146, bar, 8, opacity=.7),
            '</g>',
        ])

    out += [
        card(650, 126, "01", "Scenario", "paper"),
        card(908, 126, "02", "Decision", "dark"),
        card(908, 358, "03", "Feedback", "paper"),
        card(650, 358, "04", "Report", "sand"),
        arrow(884, 211, 20, CLAY),
        '<path d="M1022 306V346M1013 338L1022 348L1031 338" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % CLAY,
        '<path d="M902 443H884M894 434L884 443L894 452" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % CLAY,
    ]
    return svg(w, h, "CrisisCoach — scenario-based decision practice",
               "Illustration of the flow from scenario to decision, feedback and after-action report. Concept art, not a screenshot.",
               "\n".join(out))


def make_connect(f):
    w, h = 1200, 320
    body = [
        rect(0, 0, w, h, ESPRESSO),
        '<path d="M880 0H1200V320H960C1010 230 1000 100 880 0Z" fill="%s" opacity=".35"/>' % MUTED,
        text(f.mono_med, "LET’S CONNECT", 72, 84, 20, SAND, 4),
        text(f.serif, "Let’s build something thoughtful.", 70, 168, fit(f.serif, "Let’s build something thoughtful.", 76, 760, -1.5), IVORY, -1.5),
        text(f.sans, "Open to internships in data analytics, data science and software engineering.", 72, 224, 26, SAND),
        line(72, 262, 168, 262, CLAY, 4, "butt"),
        monogram_mark(f, 1020, 120, 96, bg=IVORY, fg=ESPRESSO, dot=CLAY),
    ]
    return svg(w, h, "Let’s build something thoughtful",
               "Closing banner inviting recruiters and developers to connect.", "\n".join(body))


# ---------------------------------------------------------------- repo banners
def motif(name):
    """Small decorative marks that sit on the right of a project banner."""
    if name == "window":
        return "\n".join([
            '<g transform="translate(830 62)">', rect(0, 0, 290, 176, PAPER, TAUPE, 10, 2),
            '<path d="M0 10a10 10 0 0 1 10 -10H280a10 10 0 0 1 10 10V34H0Z" fill="%s"/>' % ESPRESSO,
            '<circle cx="20" cy="17" r="5" fill="%s"/><circle cx="38" cy="17" r="5" fill="%s"/>' % (CLAY, TAUPE),
            rect(20, 54, 80, 102, SAND, None, 4, opacity=.8),
            line(118, 70, 260, 70, TAUPE, 7), line(118, 92, 230, 92, SAND, 7), line(118, 114, 248, 114, SAND, 7),
            '</g>'])
    if name == "flow":
        pts = [(850, 150), (930, 90), (1010, 150), (1090, 90)]
        parts = ['<path d="M850 150L930 90L1010 150L1090 90" fill="none" stroke="%s" stroke-width="3"/>' % TAUPE]
        for i, (x, y) in enumerate(pts):
            parts.append('<circle cx="%d" cy="%d" r="18" fill="%s" stroke="%s" stroke-width="3"/>' % (x, y, ESPRESSO if i == 3 else PAPER, CLAY if i == 3 else TAUPE))
        return "\n".join(parts)
    if name == "code":
        return "\n".join([
            '<g transform="translate(830 62)">', rect(0, 0, 290, 176, ESPRESSO, None, 10),
            line(26, 40, 110, 40, CLAY, 7), line(26, 68, 200, 68, SAND, 7, opacity=.85),
            line(50, 96, 238, 96, TAUPE, 7), line(50, 124, 170, 124, TAUPE, 7, opacity=.7),
            line(26, 152, 96, 152, SAND, 7, opacity=.6), '</g>'])
    return ""


def make_banner(f, kicker, title, subtitle, stack, motif_name="window"):
    w, h = 1200, 300
    body = [
        rect(0, 0, w, h, IVORY),
        rect(1, 1, w - 2, h - 2, "none", SAND, sw=2),
        arcs(w, h),
        monogram_mark(f, 64, 58, 56),
        text(f.mono_med, kicker, 144, 96, 18, CLAY, 3),
        text(f.serif, title, 60, 188, fit(f.serif, title, 78, 700, -2), ESPRESSO, -2),
        text(f.sans, subtitle, 64, 232, fit(f.sans, subtitle, 26, 720), MUTED),
        text(f.mono, stack, 64, 270, 15, MUTED, 2),
        motif(motif_name),
    ]
    return svg(w, h, "%s — project banner" % title, "%s. %s" % (title, subtitle), "\n".join(body))


# ---------------------------------------------------------------- cli
def write(path, content):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)
    print("wrote %s (%d bytes)" % (path, len(content.encode("utf-8"))))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["profile", "banner"])
    ap.add_argument("--fonts", default="node_modules")
    ap.add_argument("--assets", default="assets", help="output folder for the profile command")
    ap.add_argument("--kicker", default="PROJECT")
    ap.add_argument("--title")
    ap.add_argument("--subtitle", default="")
    ap.add_argument("--stack", default="")
    ap.add_argument("--motif", default="window", choices=["window", "flow", "code", "none"])
    ap.add_argument("--out")
    a = ap.parse_args()
    f = Fonts(a.fonts)

    if a.command == "profile":
        out = a.assets
        write(os.path.join(out, "header.svg"), make_header(f))
        write(os.path.join(out, "monogram.svg"), make_monogram(f))
        write(os.path.join(out, "divider.svg"), make_divider(f))
        write(os.path.join(out, "connect.svg"), make_connect(f))
        write(os.path.join(out, "cover-studyverse.svg"), make_studyverse_cover(f))
        write(os.path.join(out, "cover-crisiscoach.svg"), make_crisiscoach_cover(f))
        for number, label, slug in NAV:
            write(os.path.join(out, "nav-%s.svg" % slug), make_nav_tile(f, number, label))
    else:
        if not a.title or not a.out:
            sys.exit("banner needs --title and --out")
        write(a.out, make_banner(f, a.kicker, a.title, a.subtitle, a.stack, a.motif))


if __name__ == "__main__":
    main()
