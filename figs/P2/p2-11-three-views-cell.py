"""P2, Chapter 11, fig:ele-three-views-cell. The cell in three views."""

from _p2_11 import BLUE, COPPER, ZINC, electron, glass, liquid, plate

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import elements as el


@figure("p2-11-three-views-cell", size=(FULL, 2.9), kind="three-views",
        alt="Three pictures. What you see: two beakers with metal strips, a bridge, and a meter that shows 1.10 volts. "
            "What the particles do: a zinc atom goes into the water as an ion, two electrons go through the wire, and a "
            "copper ion becomes an atom. What the symbols say: the two half-reactions and their sum.")
def views(c):
    for x, words in ((2.1, "what you see"), (6.9, "what the particles do"), (11.7, "what the symbols say")):
        c.text((x, 4.55), words)
    for x, colour, k in ((0, "muted", 0.93), (2.4, BLUE, 0.6)):
        liquid(c, x, 0.2, x + 1.8, 1.5, colour, k)
        glass(c, x, 0.2, x + 1.8, 1.85)
    plate(c, 0.3, 0.4, 0.55, 2.3, ZINC)
    plate(c, 3.65, 0.4, 3.9, 2.3, COPPER)
    c.path([(1.25, 1.0), (1.25, 2.3), (2.95, 2.3), (2.95, 1.0), (2.65, 1.0), (2.65, 2.02), (1.55, 2.02), (1.55, 1.0)],
           closed=True, width=0.8, fill=tint("muted", 0.8), layer=BACK)
    c.path([(0.42, 2.3), (0.42, 3.4), (1.25, 3.4)], width=0.9)
    c.path([(2.95, 3.4), (3.77, 3.4), (3.77, 2.3)], width=0.9)
    c.rounded_rect(1.25, 3.0, 2.95, 3.85, 0.1, width=0.9, fill="white")
    c.text((2.1, 3.43), "1.10 V")
    # the particles
    x = 4.95
    for a, b, colour, k in ((x, x + 0.75, "muted", 0.8), (x + 0.75, x + 1.95, "muted", 0.95), (x + 1.95, x + 3.15, BLUE, 0.85),
                            (x + 3.15, x + 3.9, "muted", 0.8)):
        c.path([(a, 0.2), (b, 0.2), (b, 2.6), (a, 2.6)], closed=True, color=None, fill=tint(colour, k), layer=BACK)
    c.segment((x + 1.95, 0.2), (x + 1.95, 2.6), color="muted", width=0.7, dash="dashed")
    for y in (0.6, 2.2):
        el.atom(c, (x + 0.37, y), "Zn", r=0.32)
        el.atom(c, (x + 3.53, y), "Cu", r=0.32)
    el.atom(c, (x + 1.4, 1.4), "Zn", r=0.36, charge=2)
    c.arrow((x + 0.4, 1.4), (x + 0.98, 1.4), color="muted", dash="dashed")
    el.atom(c, (x + 2.45, 1.4), "Cu", r=0.36, charge=2)
    c.arrow((x + 2.86, 1.4), (x + 3.5, 1.4), color="muted", dash="dashed")
    c.path([(x + 0.37, 2.6), (x + 0.37, 3.4), (x + 3.53, 3.4), (x + 3.53, 2.65)], width=1.0, arrow="->")
    for d in (1.65, 2.25):
        electron(c, (x + d, 3.4), 0.16)
    # the symbols
    X = 9.6
    c.label((X, 3.3), "\\mathrm{Zn \\to Zn^{2+} + 2\\,e^-}", pos="right", gap=0)
    c.label((X, 2.5), "\\mathrm{Cu^{2+} + 2\\,e^- \\to Cu}", pos="right", gap=0)
    c.segment((X, 2.05), (X + 4.2, 2.05), color="muted", width=0.6)
    c.label((X, 1.6), "\\mathrm{Zn + Cu^{2+}}", pos="right", gap=0)
    c.label((X + 0.6, 0.95), "\\mathrm{\\to Zn^{2+} + Cu}", pos="right", gap=0)
