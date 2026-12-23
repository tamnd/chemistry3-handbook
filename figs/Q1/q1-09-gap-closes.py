"""Q1, Chapter 9, fig:nud-gap-closes. Two levels against the coupling for three gaps. The moving figure starts here."""

from _q1_09 import FULL, GREY, PLUS, TOTAL, frame, line, math, page, text

from chb.figlib import figure

H = 2.7
half = lambda d, b: math.sqrt(d * d / 4 + b * b)
assert half(0, 0.5) == 0.5 and round(half(2, 0.5) - 1, 3) == 0.118


@figure("q1-09-gap-closes", size=(FULL, H), kind="graph",
        alt="Three graphs of two levels against the coupling. With a gap of 2 eV the levels start flat and bend apart slowly. With a gap of 0.5 eV they bend early and then run nearly straight. With a gap of zero they are two straight lines that start from one point.")
def closes(c):
    page(c, FULL, H)
    for i, d in enumerate((2, 0.5, 0)):
        x0 = 1.05 + 4.35 * i
        f = frame(c, (0, 1), (-1.5, 1.5), (x0, 1.6, x0 + 2.9, 5.6))
        f.axes("b", "E" if i == 0 else "", "eV" if i == 2 else "", "eV" if i == 0 else "", xticks=[0, 0.5, 1], yticks=[-1, 0, 1], over=0.15)
        if d:
            for s in (1, -1):
                c.segment(f(0, s * d / 2), f(1, s * d / 2), color=GREY, width=0.9, dash="dashed")
        line(c, f, lambda b, d=d: half(d, b), 0, 1, PLUS, 2.0)
        line(c, f, lambda b, d=d: -half(d, b), 0, 1, TOTAL, 2.0)
        text(c, x0 + 1.45, 0.4, f"gap {d} eV" if d else "gap zero")
