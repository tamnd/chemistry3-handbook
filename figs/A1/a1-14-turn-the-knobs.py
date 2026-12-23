"""A1, Chapter 14, fig:qua-knobs. Laboratory MJ with the two controls and the sample, before and after its shift is taken away."""

from _a1_14 import ANALYTE, GREY, LIMIT, TITRANT, page, serum, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MJ = serum()["MJ"]
KNOWN, FOUND, SAMPLE = (15.4, 46.2), (float(MJ["cs3"]), float(MJ["cs4"])), float(MJ["s4"])
A, B = float(MJ["a"]), float(MJ["b"])
assert (FOUND, SAMPLE, A, B) == ((23.8, 53.4), 62.2, 8.7, 0.97)


@figure("a1-14-turn-the-knobs", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Two charts of what was found against what is there, with a diagonal. Left the two controls, orange squares, both lie above the diagonal by about 8, and the sample is read as 62.2. Right a shift of 8.7 and a tilt of 0.97 "
            "are taken away: both controls lie on the diagonal, and the sample is 55.2.")
def knobs(c):
    page(c, FULL, 2.75)
    for k, (a, b, head) in enumerate(((0, 1, "as measured: a = 0, b = 1"), (A, B, "corrected: a = 8.7, b = 0.97"))):
        x = 1.0 + 6.75 * k
        f = ph.Frame(c, (0, 76), (0, 76), box=(x, 1.2, x + 5.4, 6.1))
        f.axes("", "", "", "", xticks=(0, 20, 40, 60), yticks=(0, 20, 40, 60), grid=False, over=0.05)
        c.segment(f(0, 0), f(75, 75), color="muted", width=1.1, dash="dashed")
        v = (SAMPLE - a) / b
        c.segment(f(0, v), f(v, v), color=ANALYTE, width=1.2)
        c.arrow(f(v, v), f(v, 0.5), color=ANALYTE, width=1.2)
        for t, y in zip(KNOWN, FOUND, strict=True):
            p = f(t, (y - a) / b)
            c.segment(f(t, t), p, color=LIMIT, width=1.4)
            c.polygon([(p[0] - 0.12, p[1] - 0.12), (p[0] + 0.12, p[1] - 0.12), (p[0] + 0.12, p[1] + 0.12), (p[0] - 0.12, p[1] + 0.12)], fill=TITRANT, color="white", width=0.7)
        words(c, tuple(f(v, 0) + (-0.12, 1.0)), f"{v:.1f}", pos="left", colour=ANALYTE)
        words(c, tuple(f(1.5, v) + (0, 0.25)), "the sample", pos="right", colour=ANALYTE)
        words(c, tuple(f(KNOWN[1], KNOWN[1]) + (0.25, -0.25)) if k else tuple(f(KNOWN[1], FOUND[1]) + (-0.25, 0.1)), "control", pos="right" if k else "left", colour=TITRANT)
        words(c, (x + 2.7, 6.5), head)
        words(c, (x + 5.4, 0.4), "what is there, µmol/L", pos="left", colour="mutedtext")
        words(c, (x + 0.12, 5.8), "what is found", pos="right", colour="mutedtext")
