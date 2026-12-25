"""A3, Chapter 6, fig:flm-self-fig. Light from the hot middle through the cool edge, and the line that comes out."""

import math

from _a3 import ANALYTE, model, page, tint
from _a3_06 import GLOW, atom, bell, wave, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.5
CASES = (("little sodium", 0.15, 0.03), ("much sodium", 6.0, 2.0))       # strength of the middle and of the edge, invented


def out(x, middle, edge):
    """The light that comes out, for lines of the same width in the middle and in the edge."""
    return (1 - math.exp(-middle * bell(x, 0, 2))) * math.exp(-edge * bell(x, 0, 2))


@figure("a3-06-self-absorption", size=(FULL, H), aspect="auto", kind="particles",
        alt="On the left a hot middle inside a cooler edge, with sodium atoms in both. Light from the middle goes out through the edge and is weaker afterwards. "
            "On the right two lines: for little sodium one peak, for much sodium a wide line with a hollow in its middle.")
def self_absorption(c):
    page(c, FULL, H)
    c.circle((2.5, 3.2), 2.2, n=72, fill=tint(GLOW, 0.85), color=GLOW, width=0.9)
    c.circle((2.5, 3.2), 1.15, n=48, fill="#FDE68A", color=GLOW, width=0.9)
    for x, y, b in ((2.2, 3.75, True), (2.75, 2.75, False), (1.9, 2.95, False), (2.95, 3.6, False), (2.4, 3.2, False)):
        atom(c, x, y, 0.11, bright=b)
    for k in (20, -20, -60, -100, -140, 180, 140):
        a = math.radians(k)
        atom(c, 2.5 + 1.68 * math.cos(a), 3.2 + 1.68 * math.sin(a), 0.11)
    wave(c, 3.2, 3.2, 4.05, 3.2, color=GLOW, amp=0.17, turns=3, head=False, width=1.8)
    wave(c, 4.05, 3.2, 5.9, 3.2, color=GLOW, amp=0.08, turns=6, width=1.1)
    words(c, 2.5, 4.65, "cool edge", color="mutedtext")
    words(c, 2.5, 2.35, "hot", color=GLOW)
    words(c, 2.5, 5.75, "a flame, seen from its top", color="mutedtext")
    for k, (name, middle, edge) in enumerate(CASES):
        x = 6.6 + 3.5 * k
        f = ph.Frame(c, (-4, 4), (0, 1.15), box=(x, 1.3, x + 3.1, 4.7))
        top = max(out(j / 50, middle, edge) for j in range(-200, 201))
        pts = [f(j / 50, out(j / 50, middle, edge) / top) for j in range(-200, 201)]
        c.polygon([f(-4, 0), *pts, f(4, 0)], fill=tint(ANALYTE, 0.8), color=None)
        c.path(pts, color=ANALYTE, width=1.8)
        f.axes("", "", "", "", xticks=(), yticks=(), grid=False, over=(0.1, 0.1))
        words(c, x + 1.55, 5.2, name)
    words(c, 9.9, 0.75, "wavelength, a few picometres", color="mutedtext")
    model(c, 13.3, 5.95)
