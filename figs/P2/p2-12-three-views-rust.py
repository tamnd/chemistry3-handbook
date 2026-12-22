"""P2, Chapter 12, fig:cor-three-views-rust. The drop on iron in three views."""

from _p2_12 import ELECTRON, IRON, RUST, WATER, crumbs, disc, drop, electron, plate, ring

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import elements as el


@figure("p2-12-three-views-rust", size=(FULL, 2.9), kind="three-views",
        alt="Three pictures. What you see: a drop on iron from above, with a ring of rust between the bright rim and the "
            "middle. What the particles do: in the middle an iron atom goes into the water as an ion with two plus, two "
            "electrons run through the iron to the rim, and there oxygen and water take them and become hydroxide. What "
            "the symbols say: the two half-reactions and their sum.")
def views(c):
    for x, words in ((1.6, "what you see"), (6.7, "what the particles do"), (12.0, "what the symbols say")):
        c.text((x, 4.55), words)
    c.path([(-0.2, 0.2), (3.4, 0.2), (3.4, 3.8), (-0.2, 3.8)], closed=True, width=0.6, fill=tint(IRON, 0.55), layer=BACK)
    disc(c, (1.6, 2.0), 1.5, WATER, 0.6)
    ring(c, (1.6, 2.0), 0.72, 1.25, RUST, n=420, size=(0.04, 0.1))
    disc(c, (1.6, 2.0), 0.48, IRON, 0.12)
    c.circle((1.6, 2.0), 1.5, color=WATER, width=1.2)
    # half of the drop: the middle on the left, the rim on the right
    x0, y0 = 4.2, 1.55
    plate(c, x0, 0.2, 9.4, y0, IRON, 0.55, width=0.6)
    pts = [(x0 + 4.75 * (i / 40), y0 + 2.3 * (1 - (i / 40) ** 2) ** 0.62) for i in range(41)]
    c.path([(x0, y0), *pts], closed=True, color=None, fill=tint(WATER, 0.72), layer=BACK)
    c.path(pts, color=WATER, width=1.2)
    el.atom(c, (x0 + 0.75, 1.1), "Fe", r=0.33)
    el.atom(c, (x0 + 0.75, 2.6), "Fe", r=0.38, charge=2)
    c.arrow((x0 + 0.75, 1.48), (x0 + 0.75, 2.17), color="muted", dash="dashed")
    c.arrow((x0 + 1.3, 0.75), (x0 + 3.55, 0.75), color=ELECTRON, width=1.0)
    for d in (1.7, 2.4):
        electron(c, (x0 + d, 0.75), 0.15)
    crumbs(c, x0 + 1.75, x0 + 2.85, y0, 0.5, n=70)
    for d in (-0.21, 0.21):
        el.atom(c, (x0 + 4.45 + d, 3.45), "O", r=0.24)
    c.arrow((x0 + 4.3, 3.1), (x0 + 3.95, 1.75), color="muted", dash="dashed")
    c.label((x0 + 3.22, 2.12), "\\mathrm{OH^-}", pos="center", size="footnotesize")
    c.text((x0 + 0.05, 0.42), "middle", pos="right", gap=0, color="muted", size="footnotesize")
    c.text((9.3, 0.42), "rim", pos="left", gap=0, color="muted", size="footnotesize")
    X = 10.0
    c.label((X, 3.55), "\\mathrm{Fe \\to Fe^{2+} + 2\\,e^-}", pos="right", gap=0)
    c.label((X, 2.75), "\\mathrm{O_2 + 2\\,H_2O + 4\\,e^-}", pos="right", gap=0)
    c.label((X + 0.6, 2.1), "\\mathrm{\\to 4\\,OH^-}", pos="right", gap=0)
    c.segment((X, 1.65), (X + 4.1, 1.65), color="muted", width=0.6)
    c.label((X, 1.2), "\\mathrm{2\\,Fe + O_2 + 2\\,H_2O}", pos="right", gap=0)
    c.label((X + 0.6, 0.55), "\\mathrm{\\to 2\\,Fe^{2+} + 4\\,OH^-}", pos="right", gap=0)
