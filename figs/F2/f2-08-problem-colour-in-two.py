"""F2, Chapter 8, fig:dis-problem-colour. Three glasses after shaking, and the strength of the colour in each layer."""

from _f2_08 import tint
from _f2_08_funnel import beaker

from chb.figlib import FULL, figure

DYE = "#7A2A6B"
SETS = ((20, 20, 9.0, 36.0), (20, 40, 5.0, 20.1), (40, 20, 15.1, 60.0))       # mL water, mL solvent, mg/L in the water, in the solvent
assert all(abs(b / a - 4) < 0.05 for *_, a, b in SETS)
assert all(abs(w * a + s * b - m) / m < 0.02 for (w, s, a, b), m in zip(SETS, (900, 900, 1804), strict=True))


@figure("f2-08-problem-colour-in-two", size=(FULL, 2.2), panels=3, kind="apparatus",
        alt="Three glasses with a violet dye. First: 20 millilitres of water with 9.0 milligrams per litre under 20 of solvent with 36.0. Second: 20 of water with 5.0 under 40 of solvent with 20.1. "
            "Third: 40 of water with 15.1 under 20 of solvent with 60.0.")
def three(*cs):
    for c, (w, s, a, b) in zip(cs, SETS, strict=True):
        c.view(-3.2, 9.6, -0.4, 7.4)
        c.caption = f"{w} mL water, {s} mL solvent"
        h = w / 10
        k = s / 10
        c.path([(-2.4, 0), (2.4, 0), (2.4, h), (-2.4, h)], closed=True, color=None, fill=tint(DYE, 1 - a / 75))
        c.path([(-2.4, h), (2.4, h), (2.4, h + k), (-2.4, h + k)], closed=True, color=None, fill=tint(DYE, 1 - b / 75))
        c.segment((-2.4, h), (2.4, h), color="muted", width=0.8)
        c.segment((-2.4, h + k), (2.4, h + k), color="muted", width=0.8)
        beaker(c, 0, 0, w=4.8, h=6.8)
        c.text((2.7, h / 2), f"{a} mg/L", pos="right")
        c.text((2.7, h + k / 2), f"{b} mg/L", pos="right")
