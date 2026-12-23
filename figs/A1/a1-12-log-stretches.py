"""A1, Chapter 12, fig:elc-log-stretches. Equal steps in millivolts and their places on a scale of concentration."""

from _a1_12 import ANALYTE, GREY, S, STRUT, TITRANT, W, page

from chb.figlib import FULL, figure

STEPS = [10 * k for k in range(7)]


@figure("a1-12-log-stretches", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Two scales. Above, marks at 0, 10, 20 to 60 mV, all equally far apart. Lines go down to a scale of the concentration, where the same marks stand at 1, 1.48, 2.2, 3.2, 4.7, 7.0 and 10.3 and "
            "get farther and farther apart.")
def stretch(c):
    page(c, FULL, 2.1)
    x0, x1, up, low = 0.9, W - 0.7, 4.05, 1.25
    xu = lambda v: x0 + (x1 - x0) * v / 60
    xl = lambda a: x0 + (x1 - x0) * (a - 1) / (10 ** (60 / S) - 1)
    c.segment((x0, up), (x1, up), color=ANALYTE, width=1.6)
    c.segment((x0, low), (x1, low), color=TITRANT, width=1.6)
    for v in STEPS:
        a = 10 ** (v / S)
        c.segment((xu(v), up - 0.12), (xu(v), up + 0.12), color=ANALYTE, width=1.3)
        c.segment((xl(a), low - 0.12), (xl(a), low + 0.12), color=TITRANT, width=1.3)
        c.path([(xu(v), up - 0.14), (xl(a), low + 0.14)], color=GREY, width=0.8, dash="dashed")
        c.text((xu(v), up + 0.4), f"{v}")
        c.text((xl(a), low - 0.42), f"{a:.2f}" if a < 2 else f"{a:.1f}")
    c.text((x0, up + 0.95), STRUT + "the voltage grows by, in mV", pos="right", gap=0, color=ANALYTE)
    c.text((x1, 0.22), STRUT + "the concentration grows by the factor", pos="left", gap=0, color=TITRANT)
