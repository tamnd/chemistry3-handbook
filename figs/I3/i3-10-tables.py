"""I3, Chapter 10: tables, sorted atoms and sheets. fig:hyg-hundred, fig:hyg-seen, fig:hyg-check-seen, fig:hyg-tests, fig:hyg-runs, fig:hyg-surface,
fig:hyg-summary, fig:hyg-paper."""

import csv
import math
import os

from _i3 import EMPTY, GIFT, METAL, OTHER, PHOSPHINE, SHORE, bold, ce, page, panel, say
from _i3_01 import table
from _i3_wheel import DOOR, HYDROGEN_WHEEL
from chb.figlib import FULL, figure, tint

RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "I3", "hydrogenation-runs", "extract", "runs.csv")
CHOSEN = (("RhH2ClL3", 58), ("RhClL3", 20), ("RhCl(S)L2", 12), ("Rh2Cl2L4", 10))             # chosen for the picture, not measured


def lines(c, x, y, words, step=0.42, **kw):
    """Several short lines with their middle at y."""
    for k, w in enumerate(words):
        say(c, x, y + step * ((len(words) - 1) / 2 - k), w, **kw)


@figure("i3-10-full-flask-empty-wheel", size=(FULL, 2.05), aspect="auto", kind="particles",
        alt="A hundred rhodium atoms as dots in four boxes: 58 as RhH2ClL3, 20 as RhClL3, 12 as RhCl(S)L2 and 10 in five pairs. Beside them stands the wheel as a ring, and it "
            "holds none.")
def hundred(c):
    page(c, FULL, 2.05)
    assert sum(n for _, n in CHOSEN) == 100
    x = 0.1
    for (name, n), cols in zip(CHOSEN, (10, 4, 4, 4), strict=True):
        w = 0.34 * cols + 0.55 if cols > 4 else 1.95
        panel(c, x, 0.75, x + w, 4.4, ce(name))
        for k in range(n):
            if name == "Rh2Cl2L4":
                p = (x + w / 2 + (-0.17 if k % 2 == 0 else 0.17), 3.55 - 0.5 * (k // 2))
                if k % 2 == 0:
                    c.segment(p, (p[0] + 0.34, p[1]), color=METAL, width=1.6)
            else:
                p = (x + w / 2 + 0.34 * (k % cols - (cols - 1) / 2), 3.6 - 0.36 * (k // cols))
            c.circle(p, 0.115, fill=tint(PHOSPHINE, 0.45), color=PHOSPHINE, width=1.0)
        say(c, x + w / 2, 0.42, str(n))
        x += w + 0.12
    m = (x + 1.35, 2.65)
    ring = [(m[0] + 1.05 * math.cos(math.radians(80 - 3.3 * k)), m[1] + 1.05 * math.sin(math.radians(80 - 3.3 * k))) for k in range(101)]
    c.path(ring[:-3], color=GIFT, width=2.0)
    c.arrow(ring[-5], ring[-1], color=GIFT, width=2.0)
    say(c, m[0], m[1], "the wheel")
    say(c, m[0], 0.42, "0")
    say(c, 0.1, 4.8, "100 rhodium atoms, shares chosen", pos="right", color="mutedtext")


@figure("i3-10-seen-foretold-computed", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A table of eight species with three columns. Beside the wheel, RhClL3, RhH2ClL3, RhCl(S)L2 and the pair Rh2Cl2L4 are seen. On the wheel, RhClL2, RhH2ClL2, RhH2Cl(S)L2 "
            "and RhH(R)ClL2 are foretold and computed, the first one was seen after a flash of light, and the third one with styrene.")
def seen(c):
    page(c, FULL, 2.75)
    names = [DOOR[0], "RhH2ClL3", "RhCl(S)L2", "Rh2Cl2L4", *(s[0] for s in HYDROGEN_WHEEL)]
    rows = [("species", "place", "seen", "foretold", "computed")]
    rows += [(ce(n), "beside" if k < 4 else "on the wheel", "", "", "") for k, n in enumerate(names)]
    top, h = 6.85, 0.73
    table(c, 0.2, top, (3.3, 2.7, 3.1, 1.95, 2.0), rows, h=h, size="normalsize", tone={k: "#F6F2FE" for k in (1, 2, 3, 4)})
    for k in range(8):
        y = top - h * (k + 1.5)
        for x, on in ((7.75, k < 4), (10.27, k > 3), (12.25, k > 3)):
            if on:
                c.circle((x, y), 0.13, fill=PHOSPHINE if k < 4 else GIFT, color=PHOSPHINE if k < 4 else GIFT, width=1.0)
        if k == 6:
            say(c, 7.75, y, "with styrene")
        if k == 4:
            say(c, 7.75, y, "after a flash")


@figure("i3-10-check-seen-or-not", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four cards about a complex X. One: crystals of X were taken from the flask. Two: X with the alkene gives product as fast as the flask. Three: the lines of X get weaker "
            "when the reaction ends. Four: X with the alkene gives product, a hundred times more slowly than the flask.")
def statements(c):
    page(c, FULL, 1.75)
    cards = (("Crystals of X were taken", "from the flask."), ("X with the alkene gives product,", "as fast as the flask does."), ("The lines of X get weaker", "when the reaction ends."),
             ("X with the alkene gives product,", "a hundred times more slowly."))
    for k, words in enumerate(cards):
        x, y = 0.1 + 6.72 * (k % 2), 2.28 - 2.18 * (k // 2)
        c.rounded_rect(x, y, x + 6.54, y + 2.05, 0.15, color=SHORE, width=1.0, fill="white")
        c.circle((x + 0.55, y + 1.02), 0.3, fill=tint(GIFT, 0.8), color=GIFT, width=1.2)
        say(c, x + 0.55, y + 1.02, str(k + 1))
        lines(c, x + 1.1, y + 1.02, words, 0.52, pos="right")


@figure("i3-10-three-tests-one-step", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A table with four tests. More phosphine, slower: a phosphine leaves before the pass, and not which complex it leaves. More hydrogen, no change: the waiting species has it "
            "already or it comes later, and not that hydrogen plays no part. Groups that push electrons, faster: a rich metal helps, and not at which step. More groups on the alkene, "
            "slower: room matters, and not that the smallest is the fastest.")
def tests(c):
    page(c, FULL, 2.75)
    rows = [("you change", "speed", "you may say", "you may not say"), *[("", "", "", "")] * 4]
    top, h, w = 6.9, 1.36, (3.0, 1.7, 4.3, 4.2)
    head = 0.62
    x0 = 0.13
    c.rounded_rect(x0, top - head, x0 + sum(w), top, 0.05, color=None, fill=tint(SHORE, 0.72))
    left = [x0 + sum(w[:k]) + 0.14 for k in range(4)]
    for x, t in zip(left, rows[0], strict=True):
        say(c, x, top - head / 2, bold(t), pos="right", size="small")
    body = ((("more phosphine",), "slower", ("one phosphine leaves", "before the pass"), ("from which complex",)),
            (("more hydrogen",), "the same", ("the waiting one has it,", "or it comes later"), ("hydrogen plays no part",)),
            (("groups that push", "electrons"), "faster", ("a metal rich in", "electrons helps"), ("at which step it helps",)),
            (("more groups", "on the alkene"), "slower", ("room matters",), ("the smallest one", "is the fastest")))
    h = (top - head - 0.15) / 4
    for k, (a, b, d, e) in enumerate(body):
        y = top - head - h * (k + 0.5)
        lines(c, left[0], y, a, pos="right")
        say(c, left[1], y, b, pos="right", color=OTHER if b == "slower" else GIFT if b == "faster" else "mutedtext")
        lines(c, left[2], y, d, pos="right")
        lines(c, left[3], y, e, pos="right", color=OTHER)
        c.segment((x0, y - h / 2), (x0 + sum(w), y - h / 2), color=SHORE, width=0.7)


@figure("i3-10-runs-of-the-data-lab", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A table of eight computed runs with the amounts of rhodium, hydrogen, alkene and phosphine and the rate. Run 1 has 1 for all and the rate 0.98. The rates of runs 2 to 8 are "
            "2.01, 0.98, 1.80, 0.54, 0.28, 1.00 and 3.02.")
def runs(c):
    page(c, FULL, 2.75)
    with open(RUNS, encoding="utf-8") as f:
        data = list(csv.DictReader(f))
    assert len(data) == 8
    say(c, 0.2, 6.65, "Computed runs, not measured. All numbers are multiples.", pos="right", color="mutedtext")
    keys = ("rhodium", "hydrogen", "alkene", "phosphine")
    rows = [("run", *keys, "rate")] + [(r["run"], *(r[k] if r["run"] == "1" or r[k] != "1" else "" for k in keys), "") for r in data]
    widths, top, h = (1.2, 2.0, 2.0, 2.0, 2.2, 3.7), 6.25, 0.68
    table(c, 0.18, top, widths, rows, h=h, size="normalsize")
    x0 = 0.18 + sum(widths[:5])
    for k, r in enumerate(data):
        y = top - h * (k + 1.5)
        say(c, x0 + 0.95, y, r["rate"], pos="left")
        c.rounded_rect(x0 + 1.1, y - 0.16, x0 + 1.1 + 0.8 * float(r["rate"]), y + 0.16, 0.03, color=GIFT, width=0.9, fill=tint(GIFT, 0.6))


@figure("i3-10-surface-or-solution", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A table that compares a grain of metal with a dissolved complex. Atoms that work: only those on the surface, and each one that is on the wheel. Places: many kinds, and one kind. "
            "Taking it out: by a filter, and hard. A hand: rarely, and with a phosphine that has one. How one reads it: by the surface, and by the count and the orders.")
def surface(c):
    page(c, FULL, 2.7)
    for k in range(11):
        for j in range(4 - (k in (0, 10)) - (k in (0, 1, 9, 10))):
            c.circle((5.35 + 0.3 * k, 5.35 + 0.27 * j), 0.15, fill=tint(METAL, 0.6 if j < 3 - (k in (0, 10)) - (k in (0, 1, 9, 10)) else 0.15), color=METAL, width=0.8)
    for k, (dx, dy) in enumerate(((0, 0), (1.0, 0.45), (1.75, -0.1), (0.45, 0.75), (2.5, 0.6))):
        p = (9.95 + dx, 5.4 + dy)
        for a in (30, 150, 270):
            c.segment(p, (p[0] + 0.24 * math.cos(math.radians(a + 20 * k)), p[1] + 0.24 * math.sin(math.radians(a + 20 * k))), color=PHOSPHINE, width=1.6)
        c.circle(p, 0.13, fill=tint(METAL, 0.3), color=METAL, width=0.8)
    rows = [("", "grain of metal", "dissolved complex"), ("atoms that can work", "those on the surface", "all, in turn"), ("kinds of places", "many", "one or a few"),
            ("getting it out of the liquid", "a filter does it", "hard"), ("choice of one hand", "seldom", "with a phosphine with a hand"), ("how you follow it", "by its surface", "by counts and orders")]
    table(c, 0.13, 4.95, (4.5, 3.9, 4.8), rows, h=0.79, size="normalsize")


@figure("i3-10-summary-read-backwards", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Three rows. More of something and faster: order one, the waiting species does not have it yet. More and slower: order minus one, the waiting species has one too many. More and no "
            "change: order zero, it has it already, or it comes after the pass.")
def summary(c):
    page(c, FULL, 2.5)
    say(c, 1.6, 5.95, "more of it", color="mutedtext")
    say(c, 5.1, 5.95, "order", color="mutedtext")
    say(c, 9.9, 5.95, "the species that waits", color="mutedtext")
    for k, (slope, n, words, hue) in enumerate(((1, "$1$", ("does not have it yet:", "one has to come"), GIFT), (-1, "$-1$", ("has one too many:", "one has to leave"), OTHER),
                                               (0, "$0$", ("has it already,", "or it comes after the pass"), METAL))):
        y = 4.75 - 1.8 * k
        c.rounded_rect(0.13, y - 0.8, 13.3, y + 0.8, 0.12, color=SHORE, width=0.9, fill="white")
        c.arrow((0.75, y - 0.55), (2.6, y - 0.55), color="ink", width=0.9)
        c.arrow((0.75, y - 0.55), (0.75, y + 0.65), color="ink", width=0.9)
        f = {1: lambda t: 0.1 + 0.95 * t, 0: lambda t: 0.5, -1: lambda t: 0.16 / (0.14 + t)}[slope]
        c.path([(0.8 + 1.6 * t, y - 0.55 + min(1.12, f(t))) for t in (0.015 + 0.985 * j / 40 for j in range(41))], color=hue, width=2.0)
        c.arrow((3.1, y), (4.1, y), color=SHORE, width=1.3)
        say(c, 5.1, y, n, size="Large", color=hue)
        c.arrow((6.1, y), (7.1, y), color=SHORE, width=1.3)
        lines(c, 7.5, y, words, 0.46, pos="right")


@figure("i3-10-wheel-of-paper", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="On the left a circle in four quarters with room for formula, count and oxidation number. Beside it a second circle with one quarter cut out as a window and a rim left. On the right a "
            "sheet with three pockets that hold ten, six and four small squares.")
def paper(c):
    c.view(0, 2.54 * FULL, 0.3, 0.3 + 2.54 * 2.45)
    r, y = 1.95, 4.1
    a = (2.15, y)
    c.circle(a, r, fill="#FFFDF5", color=METAL, width=1.4)
    for d in ((1, 0), (0, 1)):
        c.segment((a[0] - r * d[0], a[1] - r * d[1]), (a[0] + r * d[0], a[1] + r * d[1]), color=SHORE, width=0.9, dash="dashed")
    for k, (sx, sy) in enumerate(((1, 1), (1, -1), (-1, -1), (-1, 1))):
        p = (a[0] + 0.83 * sx, a[1] + 0.75 * sy)
        say(c, p[0], p[1] + 0.12, f"station {k + 1}", size="small")
        c.segment((p[0] - 0.5, p[1] - 0.22), (p[0] + 0.5, p[1] - 0.22), color=SHORE, width=0.7)
    say(c, a[0], 1.7, "lower circle")
    b = (6.55, y)
    c.circle(b, r, fill=tint(GIFT, 0.85), color=METAL, width=1.4)
    rim = r - 0.28
    arc = [(b[0] + rim * math.cos(math.radians(t)), b[1] + rim * math.sin(math.radians(t))) for t in range(3, 88, 3)]
    inner = (b[0] + 0.12, b[1] + 0.12)
    c.path([inner, *arc], color=METAL, width=1.2, fill="white", closed=True)
    say(c, b[0] + 0.72, b[1] + 0.68, "window", size="small", color=EMPTY)
    c.circle(b, 0.06, fill="ink", color="ink", width=0.5)
    say(c, b[0], 1.7, "upper circle")
    turn = [(b[0] + 1.0 * math.cos(math.radians(250 - 3 * k)), b[1] + 1.0 * math.sin(math.radians(250 - 3 * k))) for k in range(34)]
    c.path(turn[:-2], color=METAL, width=1.3)
    c.arrow(turn[-4], turn[-1], color=METAL, width=1.3)
    c.rounded_rect(8.95, 2.1, 13.3, 6.25, 0.08, color=METAL, width=1.2, fill="white")
    for k, (name, n) in enumerate((("RhClL3", 10), ("RhH2ClL3", 6), ("Rh2Cl2L4", 4))):
        yy = 5.55 - 1.33 * k
        c.rounded_rect(9.1, yy - 0.55, 13.15, yy + 0.55, 0.1, color=PHOSPHINE, width=1.1, fill=tint(PHOSPHINE, 0.92))
        say(c, 9.2, yy, ce(name), pos="right", size="small")
        for j in range(n):
            px, py = 11.25 + 0.36 * (j % 5), yy + (0.2 if n > 5 and j < 5 else -0.2 if n > 5 else 0)
            c.path([(px - 0.12, py - 0.12), (px + 0.12, py - 0.12), (px + 0.12, py + 0.12), (px - 0.12, py + 0.12)], color=METAL, width=0.9, closed=True, fill="#FDE68A")
    say(c, 11.12, 1.7, "the flask: three pockets")
    say(c, 6.7, 0.85, "twenty squares, each one a rhodium atom", color="mutedtext")
