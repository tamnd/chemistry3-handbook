"""Shared by the figures of P5: the page in centimetres, the four colours of the volume, a photon, two levels with an
arrow, a molecule of two atoms, a lamp and a tube, the lines of a spectrum, and the three kinds of points.

    page(c, 5.35, 2.4)
    photon(c, (0.5, 1), (2.5, 1), SHAKE, waves=5)
    molecule(c, 4, 1, "C", "O", job="turn")
    sticks(c, [(2.0, 0.6, "R(2)")], y=0.4, colour=SHAKE)
    says(c, 13.3, 0.3, "calculated from the constants")

Turning is green with a solid line, shaking is orange with a dashed line, the electron jump is violet with a dotted line,
and a lost electron is grey. The words, the letters or the kind of line repeat the colour, so that a figure reads in grey
too (docs/plan/volumes/P5.md, Section 1). A real colour of light comes only from `visible`.
"""

import math

from chb.figlib import BACK, MARK, tint
from chb.figlib import elements as el

TURN, SHAKE, JUMP, LOST = "#0F766E", "#C2410C", "#7E22CE", "#57606B"
JOBS = {"turn": (TURN, "solid"), "shake": (SHAKE, "dashed"), "jump": (JUMP, "dotted"), "lose": (LOST, "dash-dot")}
RIGHT, WRONG = "#0F6868", "#BE123C"
GLASS = "#5B8DB8"
GREY = "#6B7280"
STRUT = r"\strut "                       # keeps the words of a row on one line
KINDS = ("measured", "calculated", "computed", "invented", "drawn")


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def says(c, x, y, what, pos="left"):
    """Where the points of a figure come from, with the right end of the words at (x, y)."""
    if what.split()[0].rstrip(",:") not in KINDS:
        raise ValueError(f"{what}: the first word is one of {', '.join(KINDS)}")
    c.text((x, y), STRUT + what, pos=pos, color="mutedtext", gap=0)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    """The mark of a wrong thing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    """The mark of a right thing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


# ---------------------------------------------------------------------------------------------- light
def visible(nm):
    """About the colour of a visible wavelength on a screen, darkened so that it can be seen on white paper."""
    if not 380 <= nm <= 780:
        raise ValueError(f"{nm} nm is not visible, so it has no colour")
    for a, b, first, last in ((380, 440, (0.45, 0, 0.75), (0.2, 0.1, 0.95)), (440, 490, (0.2, 0.1, 0.95), (0, 0.55, 0.8)),
                              (490, 530, (0, 0.55, 0.8), (0, 0.62, 0.15)), (530, 580, (0, 0.62, 0.15), (0.8, 0.72, 0)),
                              (580, 620, (0.8, 0.72, 0), (0.9, 0.38, 0)), (620, 780, (0.9, 0.38, 0), (0.62, 0, 0))):
        if nm <= b:
            t = (nm - a) / (b - a)
            return "#" + "".join(f"{round(255 * (p + t * (q - p))):02X}" for p, q in zip(first, last, strict=True))
    raise AssertionError(nm)


def photon(c, a, b, colour="ink", waves=5, height=0.11, width=1.0, head=0.22):
    """One photon on its way from a to b: a wave with whole periods and an arrow at its end. More waves on the same length
    say more energy."""
    d = math.hypot(b[0] - a[0], b[1] - a[1])
    if d <= 2 * head:
        raise ValueError("the way of the photon is too short for its arrow")
    u, n = ((b[0] - a[0]) / d, (b[1] - a[1]) / d), 24 * waves
    end = d - head
    line = []
    for k in range(n + 1):
        s, h = end * k / n, height * math.sin(2 * math.pi * waves * k / n)
        line.append((a[0] + s * u[0] - h * u[1], a[1] + s * u[1] + h * u[0]))
    c.path(line, color=colour, width=width)
    c.arrow(line[-1], b, color=colour, width=width)


def levels(c, x0, x1, low, high, names=("", ""), colour="ink", up=True, arrow=True, at=0.5, dash="solid", width=1.3):
    """Two levels from x0 to x1 at the heights low and high, and one arrow between them. names stand on the right, the lower
    one first."""
    if high <= low:
        raise ValueError("the upper level stands above the lower one")
    for y, name in zip((low, high), names, strict=True):
        c.segment((x0, y), (x1, y), width=width)
        if name:
            c.text((x1, y), name if name.startswith("$") else STRUT + name, pos="right", gap=2)
    if arrow:
        x = x0 + at * (x1 - x0)
        c.arrow((x, low if up else high), (x, high if up else low), color=colour, width=1.2, dash=dash)


# ---------------------------------------------------------------------------------------------- molecules
def atom(c, x, y, symbol, r=None, light=False):
    """One atom as a disc with the letter of its element, in the colour that the whole handbook gives it."""
    r = r or (0.2 if symbol == "H" else 0.28)
    ink = el.colour(symbol)
    c.circle((x, y), r, color=tint(ink, 0.45) if light else "ink", width=0.7, fill=tint(ink, 0.85 if light else 0.55), layer=MARK)
    c.text((x, y), symbol, color="light" if light else "ink", size="small")


def molecule(c, x, y, left="C", right="O", bond=0.9, angle=0.0, job=None, light=False):
    """A molecule of two atoms with its middle at (x, y). job is one of `turn`, `shake`, `jump` and `lose`, and adds the
    small mark of this job: a round arrow, two arrows along the bond, a violet cloud, or an electron that leaves."""
    if job not in (None, *JOBS):
        raise ValueError(f"{job} is not one of {', '.join(JOBS)}")
    u = (math.cos(math.radians(angle)), math.sin(math.radians(angle)))
    p, q = (x - bond / 2 * u[0], y - bond / 2 * u[1]), (x + bond / 2 * u[0], y + bond / 2 * u[1])
    colour = JOBS[job][0] if job else GREY
    if job == "jump":
        c.path([(x + (0.5 * bond + 0.52) * math.cos(t) * u[0] - 0.55 * math.sin(t) * u[1],
                 y + (0.5 * bond + 0.52) * math.cos(t) * u[1] + 0.55 * math.sin(t) * u[0]) for t in [math.tau * k / 60 for k in range(60)]],
               closed=True, color=colour, width=0.9, dash="dotted", fill=tint(colour, 0.85), layer=BACK)
    c.segment(p, q, color="light" if light else GREY, width=2.4)
    atom(c, *p, left, light=light)
    atom(c, *q, right, light=light)
    if job == "turn":
        r = bond / 2 + 0.5
        for a0 in (25, 205):
            arc = [(x + r * math.cos(math.radians(angle + a0 + 4 * k)), y + r * math.sin(math.radians(angle + a0 + 4 * k))) for k in range(24)]
            c.path(arc, color=colour, width=1.2)
            c.arrow(arc[-2], arc[-1], color=colour, width=1.2)
    elif job == "shake":
        for s, r in ((-1, 0.2 if left == "H" else 0.28), (1, 0.2 if right == "H" else 0.28)):
            a, b = bond / 2 + r + 0.08, bond / 2 + r + 0.62
            c.arrow((x + s * a * u[0], y + s * a * u[1]), (x + s * b * u[0], y + s * b * u[1]), color=colour, width=1.2, both=True)
    elif job == "lose":
        end = (x + 0.85, y + 1.0)
        c.arrow((x + 0.2, y + 0.3), (end[0] - 0.13, end[1] - 0.14), color=colour, width=1.2, dash="dashed")
        electron(c, *end)
    return p, q


def electron(c, x, y, r=0.12):
    """One electron that has left: a grey dot with its minus sign."""
    c.circle((x, y), r, color=LOST, width=0.4, fill=LOST, layer=MARK)
    c.segment((x - 0.5 * r, y), (x + 0.5 * r, y), color="white", width=0.9, layer=MARK)


# ---------------------------------------------------------------------------------------------- the apparatus
def lamp(c, x, y, r=0.3):
    """A room lamp behind a white cover, seen from the side."""
    c.circle((x, y), r, color=GREY, width=1.0, fill="#FBF3CF")
    c.polygon([(x - 0.4 * r, y - 1.55 * r), (x + 0.4 * r, y - 1.55 * r), (x + 0.4 * r, y - 0.95 * r), (x - 0.4 * r, y - 0.95 * r)],
              color=GREY, width=1.0, fill="#D5D9DE")


def tube(c, x0, y0, x1, y1, gas=0, seed=5, colour=GREY):
    """A closed tube of glass with gas points in it. gas=0 is the empty tube."""
    import random
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=GLASS, width=1.3, fill=tint(GLASS, 0.93))
    dice, seen = random.Random(seed), []
    while len(seen) < gas:
        p = (dice.uniform(x0 + 0.15, x1 - 0.15), dice.uniform(y0 + 0.13, y1 - 0.13))
        if all(math.dist(p, q) > 0.17 for q in seen):
            seen.append(p)
            c.circle(p, 0.045, color=colour, width=0.4, fill=colour)


# ---------------------------------------------------------------------------------------------- lines and points
def sticks(c, lines, y=0.0, colour="ink", width=1.3, down=False, size="small"):
    """Lines of a spectrum as sticks. lines is a list of (x, height) or (x, height, words)."""
    for x, h, *word in lines:
        top = y - h if down else y + h
        c.segment((x, y), (x, top), color=colour, width=width)
        if word and word[0]:
            c.text((x, top), STRUT + word[0], pos="below" if down else "above", size=size, gap=1)


def measured(c, points, colour="ink", r=0.07):
    """Filled dots: somebody measured these."""
    for p in points:
        c.circle(p, r, color=colour, width=0.5, fill=colour, layer=MARK)


def invented(c, points, colour="ink", r=0.08):
    """Open rings: numbers that we made up. The figure has the word "invented" beside them."""
    for p in points:
        c.circle(p, r, color=colour, width=0.9, fill="white", layer=MARK)


__all__ = ["GLASS", "GREY", "JOBS", "JUMP", "LOST", "RIGHT", "SHAKE", "STRUT", "TURN", "WRONG", "atom", "cross", "electron", "hook", "invented",
           "lamp", "levels", "measured", "molecule", "page", "photon", "says", "sticks", "tint", "tube", "visible"]
