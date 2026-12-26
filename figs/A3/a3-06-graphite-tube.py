"""A3, Chapter 6, fig:flm-tube. A graphite tube in three moments: drying, burning, and the cloud of atoms in the light."""

from _a3 import ANALYTE, page, tint
from _a3_06 import GLASS, GLOW, GREY, HOT, atom, wave, words

from chb.figlib import FULL, figure

H = 2.35
COAL = "#374151"


def tube(c, x, hot):
    """A tube, cut open along its length, with the hole for the drop in its upper wall. Its middle is at (x, 3)."""
    c.polygon([(x - 1.75, 2.35), (x + 1.75, 2.35), (x + 1.75, 3.65), (x - 1.75, 3.65)], fill=hot, color=None)
    c.polygon([(x - 1.75, 2.15), (x + 1.75, 2.15), (x + 1.75, 2.37), (x - 1.75, 2.37)], fill=COAL, color=COAL, width=0.5)
    for a, b in ((-1.75, -0.22), (0.22, 1.75)):
        c.polygon([(x + a, 3.63), (x + b, 3.63), (x + b, 3.85), (x + a, 3.85)], fill=COAL, color=COAL, width=0.5)


@figure("a3-06-graphite-tube", size=(FULL, H), kind="apparatus",
        alt="Three drawings of a tube that is cut open. In the first a drop lies on the lower wall and steam leaves by a hole in the upper wall. In the second a dry rest gives smoke. "
            "In the third the tube is full of atoms, and a beam of light goes through it from end to end.")
def three(c):
    page(c, FULL, H)
    for x, hot, name in ((2.2, "white", "1  the water leaves"), (6.75, tint(HOT, 0.6), "2  the remains burn"), (11.3, tint(HOT, 0.1), "3  a cloud of atoms")):
        tube(c, x, hot)
        words(c, x, 1.0, name)
        c.arrow((x - 1.3, 1.75), (x - 0.2, 1.75), color="muted", width=0.9)
        c.arrow((x + 0.2, 1.75), (x + 1.3, 1.75), color="muted", width=0.9)
    c.path([(1.8 + 0.8 * k / 20, 2.38 + 0.34 * (1 - ((k - 10) / 10) ** 2) ** 0.5) for k in range(21)], closed=True, fill=tint(GLASS, 0.1), color=ANALYTE, width=0.9)
    for k in (-0.09, 0.09):
        wave(c, 2.2 + k, 2.95, 2.2 + k, 4.6, color=ANALYTE, amp=0.05, width=0.8)
    c.polygon([(6.5, 2.38), (7.0, 2.38), (6.9, 2.5), (6.6, 2.5)], fill=GREY, color=GREY, width=0.5)
    for dx, dy, r in ((0, 3.0, 0.12), (0.06, 3.4, 0.14), (-0.04, 3.85, 0.15), (0.07, 4.3, 0.18)):
        c.circle((6.75 + dx, dy), r, n=24, fill=tint(GREY, 0.7), color=GREY, width=0.6)
    for k in range(12):
        atom(c, 9.85 + 0.265 * k, 2.6 + 0.8 * ((k * 0.382) % 1), 0.07)
    c.arrow((9.0, 3.0), (13.42, 3.0), color=GLOW, width=1.8)
    words(c, 9.35, 4.35, "light", color=GLOW)
    c.segment((9.35, 4.1), (9.2, 3.1), color=GLOW, width=0.6)
    words(c, 6.75, 0.4, "a gas without oxygen flows round the tube", color="mutedtext")
