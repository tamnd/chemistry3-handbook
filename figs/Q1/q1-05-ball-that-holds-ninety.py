"""Q1, Chapter 5, fig:hat-ball-that-holds-ninety, the still picture of interactive/ball-that-holds-ninety: the share inside a ball that grows."""

from _q1_05 import A0, INK, KINETIC, MOST, POTENTIAL, SQUARE, frame, math, np, page, share, text

from chb.figlib import figure

H = 2.7
INSIDE = {"1s": lambda x: 1 - math.exp(-2 * x) * (1 + 2 * x + 2 * x * x),
          "2s": lambda x: 1 - math.exp(-x) * (1 + x + x * x / 2 + x ** 4 / 8),
          "2p": lambda x: 1 - math.exp(-x) * (1 + x + x * x / 2 + x ** 3 / 6 + x ** 4 / 24)}
STATES = (("1s", 1, 0, SQUARE, "solid", 141), ("2p", 2, 1, KINETIC, "dotted", 423), ("2s", 2, 0, POTENTIAL, "dashed", 483))
for _s, _n, _l, _, _, _r in STATES:
    for _x in (1.0, 3.0, 8.0):
        assert abs(INSIDE[_s](_x) - share(_n, _l, 0, _x * A0)) < 1e-6
    assert INSIDE[_s]((_r - 0.5) / A0) < 0.9 < INSIDE[_s]((_r + 0.5) / A0)


@figure("q1-05-ball-that-holds-ninety", size=(MOST, H), kind="graph",
        alt="Three curves of the share inside a ball against its radius from 0 to 700 picometres. Each climbs from 0 to 100 per cent. A dashed line at 90 per cent meets 1s at 141, 2p at 423 and 2s at 483 picometres. The curve of 2s has a flat "
            "step near 100 picometres.")
def grow(c):
    page(c, MOST, H)
    f = frame(c, (0, 700), (0, 105), (1.05, 0.95, 10.4, 5.7))
    f.axes("r", r"\mathrm{share\ inside}", "pm", r"\%", xticks=range(0, 701, 100), yticks=(0, 25, 50, 75, 100), over=(0.25, 0.3))
    c.segment(f(0, 90), f(700, 90), color=INK, width=0.7, dash="dashed")
    text(c, *f(700, 90), r"90 \%", INK, "right", gap=3)
    for name, _, _, col, dash, r90 in STATES:
        c.path([f(r, 100 * INSIDE[name](r / A0)) for r in np.linspace(0, 700, 240)], color=col, width=1.9, dash=dash)
        c.segment(f(r90, 0), f(r90, 90), color=col, width=0.6)
        c.point(f(r90, 90), color=col, r=2.0)
        text(c, *f(r90, 8 if r90 > 200 else 66), f"{r90} pm", col, "right" if name != "2p" else "left", gap=3)
    text(c, *f(88, 72), "1s", SQUARE, "left", gap=3, size="normalsize")
    text(c, *f(255, 58), "2p", KINETIC, "left", gap=3, size="normalsize")
    text(c, *f(345, 55), "2s", POTENTIAL, "right", gap=5, size="normalsize")
