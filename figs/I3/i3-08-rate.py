"""I3, Chapter 8, Section 3: who walks and how fast. fig:mig-order, fig:mig-solvent, fig:mig-two-limits, fig:mig-double-line,
fig:mig-check-slow."""

import math

from _i3 import GIFT, HYDROGEN, METAL, OTHER, SHORE, bold, page, say
from _i3_08 import HALFWAY, K1, kobs, octa, runs

from chb.figlib import FULL, figure, tint

REST = dict.fromkeys(("fl", "br", "fr", "down"), "CO")


@figure("i3-08-order-of-the-walkers", size=(FULL, 1.7), aspect="auto", kind="graph",
        alt="Six groups in a row from fast to slow: propyl, ethyl, benzyl, phenyl, methyl, trifluoromethyl. The bars get shorter and have no numbers.")
def order(c):
    page(c, FULL, 1.7)
    names = (("propyl", "CH2CH2CH3"), ("ethyl", "CH2CH3"), ("benzyl", "CH2C6H5"), ("phenyl", "C6H5"), ("methyl", "CH3"), ("trifluoromethyl", "CF3"))
    for k, (name, formula) in enumerate(names):
        y = 3.95 - 0.62 * k
        say(c, 3.0, y, name, pos="left")
        w = (6.0, 5.2, 4.4, 3.6, 2.8, 0.35)[k]
        c.rounded_rect(3.15, y - 0.2, 3.15 + w, y + 0.2, 0.04, color=HYDROGEN, width=0.9, fill=tint(HYDROGEN, 0.7))
        body = formula.replace("2", "_2").replace("3", "_3").replace("6", "_6").replace("H5", "H_5")
        say(c, 3.35 + w, y, rf"$\mathrm{{{body}}}$", pos="right", color="mutedtext")
    c.arrow((13.0, 0.75), (13.0, 4.0), color=METAL, width=1.3)
    say(c, 12.85, 3.9, "faster", pos="left")


@figure("i3-08-solvent-holds-the-place", size=(FULL, 2.15), aspect="auto", kind="mechanism",
        alt="Three complexes. The first has the methyl group. In the second the acetyl group stands at the side, and a molecule of the solvent holds the upper place. "
            "In the third a new partner L stands there.")
def solvent(c):
    page(c, FULL, 2.15)
    y = 2.7
    for x, held in ((1.75, {"up": "CH3", "bl": "CO"}), (6.85, {"up": "S", "bl": "acetyl"}), (11.75, {"up": "L", "bl": "acetyl"})):
        octa(c, (x, y), 1.0, **(held | REST))
    for a, b, up, low in ((3.35, 5.05, r"$k_1$", r"$k_{-1}$"), (8.5, 9.95, r"L, $k_2$", "")):
        c.arrow((a, y + 0.09), (b, y + 0.09), width=1.5)
        say(c, (a + b) / 2, y + 0.42, up)
        if low:
            c.arrow((b, y - 0.09), (a, y - 0.09), width=1.5)
            say(c, (a + b) / 2, y - 0.42, low)
    for x, words in ((1.75, "18"), (6.85, "16, or 18 with the solvent"), (11.75, "18")):
        say(c, x, 0.55, bold(words))


def frame(c, x0, y0, w, h, xs, ys, xname, yname, xmax, ymax):
    """Axes with ticks. Gives the two scales."""
    fx, fy = (lambda v: x0 + w * v / xmax), (lambda v: y0 + h * v / ymax)
    for v in ys:
        c.segment((x0, fy(v)), (x0 + w, fy(v)), color="light", width=0.6)
        say(c, x0 - 0.12, fy(v), f"{v:g}", pos="left", size="footnotesize")
    c.segment((x0, y0), (x0 + w, y0), width=1.0)
    c.segment((x0, y0), (x0, y0 + h), width=1.0)
    for v in xs:
        c.segment((fx(v), y0), (fx(v), y0 - 0.08), width=0.9)
        say(c, fx(v), y0 - 0.3, f"{v:g}", size="footnotesize")
    say(c, x0 + w / 2, y0 - 0.72, xname, size="footnotesize")
    say(c, x0, y0 + h + 0.32, yname, pos="right", size="footnotesize")
    return fx, fy


CONC = r"[L] in mol/L"
RATE = r"$k_\mathrm{obs}$ in $10^{-4}\,\mathrm{s^{-1}}$"


@figure("i3-08-two-limits-of-a-rate", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A curve of the observed rate constant against the concentration of the partner. It starts as a slope and bends towards a ceiling at ten. "
            "At 0.2 moles per litre it has half of the ceiling.")
def limits(c):
    page(c, FULL, 2.5)
    fx, fy = frame(c, 1.2, 1.1, 9.0, 4.6, (0, 0.5, 1, 1.5, 2), (0, 2, 4, 6, 8, 10), CONC, RATE, 2.0, 12.0)
    c.segment((fx(0), fy(K1)), (fx(2), fy(K1)), color=OTHER, width=1.2, dash="dashed")
    c.segment((fx(0), fy(0)), (fx(0.22), fy(0.22 * K1 / HALFWAY)), color=GIFT, width=1.2, dash="dashed")
    c.path([(fx(2 * i / 200), fy(kobs(2 * i / 200))) for i in range(201)], color="ink", width=2.0)
    c.segment((fx(HALFWAY), fy(0)), (fx(HALFWAY), fy(5)), color=SHORE, width=0.9, dash="dashed")
    c.circle((fx(HALFWAY), fy(5)), 0.09, fill="ink", color="ink")
    say(c, fx(HALFWAY) + 0.25, fy(4.75), "half of the ceiling", pos="right", size="footnotesize")
    say(c, 10.35, fy(10), bold("ceiling") + r": $k_1$", pos="right", color=OTHER)
    say(c, 10.35, fy(8.9), "enough L, step 1 is slow", pos="right", size="footnotesize", color="mutedtext")
    say(c, 10.35, fy(1.6), bold("slope") + r": $k_1k_2/k_{-1}$", pos="right", color=GIFT)
    say(c, 10.35, fy(0.5), "little L, it goes back", pos="right", size="footnotesize", color="mutedtext")


@figure("i3-08-double-line-with-numbers", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Six points of one over the rate constant against one over the concentration lie near a straight line. It cuts the vertical axis at 0.1.")
def double(c):
    page(c, FULL, 2.4)
    fx, fy = frame(c, 1.5, 1.1, 8.2, 4.3, (0, 5, 10, 15, 20), (0, 0.2, 0.4, 0.6), r"1/[L] in L/mol", r"$1/k_\mathrm{obs}$ in $10^{4}\,\mathrm{s}$", 21.0, 0.68)
    c.segment((fx(0), fy(1 / K1)), (fx(21), fy((1 + HALFWAY * 21) / K1)), color=SHORE, width=1.5)
    for x, k in runs():
        c.circle((fx(1 / x), fy(1 / k)), 0.085, fill=OTHER, color=OTHER)
    c.arrow((10.0, fy(0.1)), (fx(0) + 0.15, fy(0.1)), color=GIFT, width=0.9)
    say(c, 10.1, fy(0.1), r"height $1/k_1$", pos="right", color=GIFT)
    say(c, 10.1, fy(0.5), r"slope $k_{-1}/(k_1k_2)$", pos="right")
    say(c, 10.1, fy(0.37), "computed runs", pos="right", color="mutedtext", size="footnotesize")


@figure("i3-08-check-which-is-slow", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Two graphs with the same axes. In A the points rise as a straight line from zero. In B the points lie at one height.")
def slow(c):
    page(c, FULL, 1.95)
    for g, f in enumerate((lambda v: 1.9 * v, lambda v: 3.9)):
        x0 = 1.15 + 6.6 * g
        fx, fy = frame(c, x0, 1.05, 4.9, 2.9, (0, 1, 2), (0, 2, 4), CONC, RATE, 2.2, 4.9)
        for k, v in enumerate((0.25, 0.5, 0.8, 1.2, 1.6, 2.0)):
            c.circle((fx(v), fy(f(v) + 0.09 * math.sin(2.3 * k + 1))), 0.09, fill=METAL, color=METAL)
        say(c, x0 + 4.75, 4.28, bold("AB"[g]), size="large")
