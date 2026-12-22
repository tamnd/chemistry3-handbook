"""P2, Chapter 5, fig:far-water-ions. The two ions of water on one line: when one goes up, the other goes down."""

from _p2_05 import WATER

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl


@figure("p2-05-water-ions", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="The concentration of OH minus against that of H plus, both on log scales from 10 to the minus 14 to 1 mole per litre. "
            "All mixtures lie on one falling line. Pure water is in the middle at 10 to the minus 7 for both. With 10 to the minus "
            "3 of H plus the line is at 10 to the minus 11 of OH minus.")
def water_ions(c):
    pl.plot_frame(c, -14, 0, -14, 0, x="", y="", xticks=(), yticks=())
    for e in (-14, -11, -7, -3, 0):
        for at, u, pos in (((e, -14), (0, 1), "below"), ((-14, e), (1, 0), "left")):
            c.tick(at, u, 4)
            c.label(at, f"10^{{{e}}}" if e else "1", pos=pos, gap=5)
    c.label((-14, 0), r"[\mathrm{OH^-}]", pos="above right", gap=8)
    c.label((0.9, -14), r"[\mathrm{H^+}]", pos="right", gap=4)
    c.segment((-14, 0), (0, -14), color=WATER, width=1.6)
    for x, words in ((-7, "pure water"), (-3, "")):
        c.path([(x, -14), (x, -14 - x), (-14, -14 - x)], color="muted", width=0.8, dash="dashed")
        c.point((x, -14 - x), r=2.8, color=WATER)
        if words:
            c.text((x, -14 - x), words, pos="below left", gap=6)
    c.arrow((-6.2, -6.4), (-2.4, -10.2), color="accent", width=1.2)
    c.label((-4.2, -8.2), r"\mathrm{more\ H^+}", pos="above right", gap=2, color="accent")
