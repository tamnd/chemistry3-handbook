"""O1, Chapter 13, fig:oxy-opening. A bottle of ether between two others, and its label with three dates. The label is invented."""

from _o1_13 import WRONG, arrow, page, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.6
BROWN = "#7A4A21"


def bottle(c, x, y, w, h, glass, cap, label=None):
    r = w / 2
    c.rounded_rect(x - 0.42 * r, y + h - 0.1, x + 0.42 * r, y + h + 0.55, 0.05, fill=glass, color="ink", width=0.8)
    c.rounded_rect(x - r, y, x + r, y + h, 0.32, fill=glass, color="ink", width=1.0)
    c.rounded_rect(x - 0.58 * r, y + h + 0.38, x + 0.58 * r, y + h + 1.0, 0.07, fill=cap, color="ink", width=0.9)
    for k in range(1, 8):
        u = x - 0.58 * r + 1.16 * r * k / 8
        c.segment((u, y + h + 0.46), (u, y + h + 0.92), color="muted", width=0.5)
    c.polygon([(x - r, y + 0.45), (x + r, y + 0.45), (x + r, y + h - 0.75), (x - r, y + h - 0.75)], fill="white", width=0.7)


@figure("o1-13-opening-label", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three bottles on a shelf. The one on the right is of brown glass. Its label is drawn large beside it: Ether, highly flammable. "
            "Received March. Opened June. Test or throw away before December. The last line has a red frame.")
def opening_label(c):
    page(c, FULL, H)
    c.polygon([(0.2, 0.35), (6.6, 0.35), (6.6, 0.6), (0.2, 0.6)], fill=tint("#8B5E34", 0.45), width=0.8)
    for x, glass, t in ((1.15, tint("#94A3B8", 0.75), "alcohol"), (2.95, tint("#94A3B8", 0.75), "salt")):
        bottle(c, x, 0.6, 1.5, 3.1, glass, "#F3F4F6")
        words(c, x, 1.85, t, "mutedtext")
    bottle(c, 5.1, 0.6, 2.0, 3.9, BROWN, "#1F2937")
    for k in range(4):
        c.segment((4.35, 3.3 - 0.45 * k), (5.85, 3.3 - 0.45 * k), color=WRONG if k == 3 else "muted", width=1.6 if k == 3 else 0.9)
    arrow(c, (6.3, 3.2), (7.15, 3.6), "muted", 0.9)
    c.rounded_rect(7.3, 0.6, 13.1, 6.1, 0.12, fill="white", color="ink", width=1.0)
    words(c, 10.2, 5.55, r"\bfseries Ether")
    words(c, 10.2, 5.02, "highly flammable", "mutedtext")
    c.segment((7.3, 4.6), (13.1, 4.6), color="ink", width=0.7)
    for y, a, b in ((4.05, "Received", "March"), (3.3, "Opened", "June")):
        words(c, 7.7, y, a, pos="right")
        words(c, 12.7, y, b, pos="left")
        c.segment((9.6, y - 0.2), (12.75, y - 0.2), color="light", width=0.7)
    c.rounded_rect(7.5, 0.95, 12.9, 2.65, 0.1, fill=tint(WRONG, 0.93), color=WRONG, width=1.6)
    words(c, 7.7, 2.2, "Test or throw away", pos="right")
    words(c, 7.7, 1.4, "before", pos="right")
    words(c, 12.7, 1.4, "December", pos="left")
