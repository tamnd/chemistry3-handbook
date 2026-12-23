"""O1, Chapter 14, fig:map-guess. The unknown and its partner in three views, before anybody has done it."""

from _o1_14 import INKS

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements

LEFT, RIGHT = {"C4H9BrO": 1, "OH-": 1}, {"C4H8O": 1, "Br-": 1, "H2O": 1}
GREY, RED, BROWN = (elements.colour(s) for s in ("C", "O", "Br"))


def beads(c, places, colours, close=False):
    pts = places + places[:1] if close else places
    c.path(pts, color="ink", width=1.2)
    for p, f in zip(places, colours, strict=True):
        c.circle(p, 0.42 if f == BROWN else 0.34, fill=f, color="ink", width=0.6)


def hydrogen(c, x, y, *ways):
    """The hydrogen atoms on an oxygen atom at (x, y)."""
    for dx, dy in ways:
        c.circle((x + dx, y + dy), 0.2, fill="white", color="ink", width=0.6)


def flask(c, x, y):
    """A small closed bottle with a clear liquid."""
    c.rounded_rect(x - 1.1, y - 1.5, x + 1.1, y + 0.9, 0.25, fill="#EEF4FA", color="ink", width=0.8)
    c.rounded_rect(x - 0.4, y + 0.9, x + 0.4, y + 1.7, 0.02, fill="white", color="ink", width=0.8)
    c.rounded_rect(x - 0.6, y + 1.7, x + 0.6, y + 2.2, 0.08, fill="#9CA3AF", color="ink", width=0.8)


@figure("o1-14-three-views-of-a-guess", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three views of a guess. What you see: two closed bottles with clear liquids, which tell you nothing. What the "
            "particles do: above, a chain of an oxygen atom, four carbon atoms and a bromine atom, and a hydroxide ion; below, "
            "a ring of an oxygen atom and four carbon atoms, a bromide ion and a molecule of water. What the symbols say: a "
            "page with five lines, one for each gate, and no name.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    ch.conserved(LEFT, RIGHT)
    for x, t in ((2.7, "the chain"), (7.3, "the base")):
        flask(see, x, 5.0)
        see.text((x, 2.6), t)
    do.segment((0.3, 4.9), (9.7, 4.9), color="muted", width=0.6)
    hydrogen(do, 1.0, 6.7, (-0.42, -0.25))
    hydrogen(do, 8.4, 7.0, (-0.42, -0.25))
    hydrogen(do, 8.4, 2.8, (-0.36, -0.35), (0.36, -0.35))
    beads(do, [(1.0, 6.7), (1.9, 7.5), (2.9, 6.7), (3.9, 7.5), (4.9, 6.7), (6.0, 7.4)], [RED, GREY, GREY, GREY, GREY, BROWN])
    beads(do, [(8.4, 7.0)], [RED])
    do.text((9.0, 7.5), "$-$")
    beads(do, [(1.2, 3.1), (2.2, 3.8), (3.3, 3.1), (2.9, 1.9), (1.6, 1.9)], [GREY, RED, GREY, GREY, GREY], close=True)
    beads(do, [(5.7, 2.8)], [BROWN])
    do.text((6.4, 3.4), "$-$")
    beads(do, [(8.4, 2.8)], [RED])
    symbols.rounded_rect(0.9, 0.9, 9.1, 8.6, 0.08, fill="white", color="muted", width=0.8)
    for k, t in enumerate(("OH$^-$, then O$^-$", "H on O, then C", "Br$^-$ leaves", "a ring of five", "ring before chain")):
        y = 7.7 - 1.45 * k
        symbols.text((1.7, y), str(k + 1), color=INKS[k])
        symbols.text((2.3, y), t, pos="right")
        symbols.segment((2.4, y - 0.55), (8.7, y - 0.55), color="light", width=0.6)
