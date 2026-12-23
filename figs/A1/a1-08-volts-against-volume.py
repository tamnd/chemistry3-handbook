"""A1, Chapter 8, fig:rdx-curve. The potential of 50.0 mL of iron(II) while cerium(IV) comes in, both 0.100 mol/L."""

from _a1_08 import ANALYTE, CE, FE, INDICATOR, STRUT, TITRANT, curve, graph, page, volts

from chb.figlib import FULL, figure

H = 2.5
SEEN = [(v, volts(v, 50, FE, CE)) for v in (10, 25, 49.9, 50, 50.1, 100)]
assert [f"{e:.3f}" for _, e in SEEN] in (["0.731", "0.767", "0.927", "1.234", "1.540", "1.700"], ["0.731", "0.767", "0.927", "1.233", "1.540", "1.700"])


@figure("a1-08-volts-against-volume", size=(FULL, H), aspect="auto", kind="graph",
        alt="A curve of the potential against the volume of cerium, from 0 to 100 millilitres. It rises slowly from 0.6 to 0.93 volts, jumps to 1.54 volts "
            "at 50 millilitres, and stays flat near 1.70 volts. Dashed lines mark 0.767 volts, crossed at 25 millilitres, and 1.70 volts, reached at 100.")
def volts_curve(c):
    page(c, FULL, H)
    f = graph(c, (0, 105), (0.6, 1.8), (1.2, 1.15, 12.9, 5.45), "cerium(IV) from the burette, mL", "potential, V", range(0, 101, 10), [0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8],
              ylabels=["0.6", "0.8", "1.0", "1.2", "1.4", "1.6", "1.8"])
    for e, colour in ((FE, ANALYTE), (CE, TITRANT)):
        c.segment(f(0, e), f(104, e), color=colour, width=1.0, dash="dashed")
    xs, ys = curve(50, FE, CE, 104, 0.3)
    f.curve((xs, ys), color="ink", width=2.0)
    for v, e in SEEN:
        c.circle(f(v, e), 0.085, n=24, fill=INDICATOR, color="white", width=0.6)
    c.text(f(104, FE), STRUT + "iron pair, 0.767 V", pos="above left", color=ANALYTE)
    c.text(f(1, CE), STRUT + "cerium pair, 1.70 V", pos="above right", color=TITRANT)
    c.text(f(25, FE), STRUT + "half of the way", pos="below right", gap=5)
    c.text(f(51.5, 1.234), STRUT + "the end: 1.234 V", pos="right")
    c.text(f(100, CE), STRUT + "twice the way", pos="below left", gap=5)
    c.text(f(48.5, 0.94), STRUT + "49.9 mL: 0.927 V", pos="left")
    c.text(f(51.5, 1.50), STRUT + "50.1 mL: 1.540 V", pos="right")
