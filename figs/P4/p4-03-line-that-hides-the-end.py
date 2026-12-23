"""P4, Chapter 3, fig:hon-line-that-hides-the-end. Each reading of run 26 against the one 8 minutes later."""

from _p4_03 import FORWARD, GONE26, HIDDEN, T26, USED, WIDE, frame, line, math, page

from chb.figlib import figure

T = 8.0
NOW = {t: x for t, x in zip(T26, GONE26, strict=True)}
PAIRS = [(NOW[t], NOW[t + T]) for t in T26 if t + T in NOW]
L = line([p[0] for p in PAIRS], [p[1] for p in PAIRS])
END8 = L.a / (1 - L.b)
assert len(PAIRS) == 8 and f"{L.b:.3f} {-math.log(L.b) / T:.4f} {L.ub / L.b / T:.4f} {END8:.1f}" == "0.480 0.0919 0.0004 330.3"


@figure("p4-03-line-that-hides-the-end", size=(WIDE, 2.9), kind="graph",
        alt="x eight minutes later against x now, both in mmHg. Eight dots lie on a line with the slope 0.480. It meets the dashed diagonal at 330, and "
            "there the two readings would be equal.")
def step(c):
    page(c, WIDE, 2.9)
    f = frame(c, (0, 360), (0, 360), (1.4, 0.95, 7.6, 6.55))
    f.axes("x(t)", "x(t+T)", "mmHg", "mmHg", xticks=(0, 100, 200, 300), yticks=(0, 100, 200, 300), over=0.2)
    c.segment(f(0, 0), f(355, 355), color="muted", width=0.8, dash="dashed")
    c.segment(f(0, L.a), f(350, L.a + 350 * L.b), color=HIDDEN, width=1.1)
    for a, b in PAIRS:
        f.point(a, b, color=USED, r=2.0)
    c.circle(f(END8, END8), 0.17, color=FORWARD, width=1.3)
    c.text(f(230, 175), "nothing changes", pos="right", gap=0, color="muted")
    c.label(f(END8, END8), "E", pos="above", gap=7, color=FORWARD)
    c.label(f(40, 128), "q = 0.480", pos="right", gap=0, color=HIDDEN)
