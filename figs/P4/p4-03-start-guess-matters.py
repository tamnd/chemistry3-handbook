"""P4, Chapter 3, fig:hon-start-guess-matters. Q against k with c0 = 331.3 mmHg, and the jumps of the method of Gauss."""

from _p4_03 import BACK, C26, FORWARD, FULL, HIDDEN, START, T26, frame, left, np, page

from chb.figlib import figure


def q(k):
    return float(((C26 - left(T26, START, k)) ** 2).sum()) / 1e3


def jumps(k, c0, n):
    """The places of k after each full step in both numbers."""
    out = [k]
    for _ in range(n):
        e = np.exp(-k * T26)
        jac = np.column_stack([e, -c0 * T26 * e])
        step = np.linalg.lstsq(jac, C26 - c0 * e, rcond=None)[0]
        c0, k = c0 + step[0], k + step[1]
        out.append(k)
    return out


GOOD, LOST = jumps(0.05, START, 3), jumps(0.25, START, 1)
assert [f"{k:.4f}" for k in GOOD] == ["0.0500", "0.0749", "0.0896", "0.0914"] and f"{LOST[1]:.2f}" == "-0.21"


@figure("p4-03-start-guess-matters", size=(FULL, 2.5), kind="graph",
        alt="The sum Q in thousands of mmHg squared against k from 0 to 0.5. The curve falls to zero at 0.09, climbs again and becomes a plain near "
            "340. Three arrows lead from 0.05 down into the valley. From 0.25 one long arrow goes to the left, to k = minus 0.21.")
def ground(c):
    page(c, FULL, 2.5)
    f = frame(c, (-0.25, 0.5), (0, 400), (0.4, 0.95, 11.8, 5.5))
    f.axes("k", "Q/1000", "1/min", "\\mathrm{mmHg}^2", xticks=(-0.2, 0, 0.1, 0.2, 0.3, 0.4, 0.5), yticks=(100, 200, 300), over=0.25, yat=0,
           xticklabels=("-0.2", "0", "0.1", "0.2", "0.3", "0.4", "0.5"))
    f.curve(q, next(k for k in np.linspace(0.0005, 0.1, 400) if q(k) < 385), 0.5, color=HIDDEN, n=400)
    for a, b in zip(GOOD, GOOD[1:], strict=False):
        c.arrow(f(a, q(a) + 14), f(b, q(b) + 14), color=FORWARD, width=1.2) if b - a > 0.01 else None
    f.point(GOOD[0], q(GOOD[0]), color=FORWARD, r=2.4)
    f.point(GOOD[-1], q(GOOD[-1]), color=FORWARD, r=2.4)
    f.point(0.25, q(0.25), color=BACK, r=2.4)
    c.arrow(f(0.246, q(0.25)), f(LOST[1], q(0.25)), color=BACK, width=1.2)
    c.label(f(LOST[1] + 0.02, q(0.25)), "-0.21", pos="above", gap=4, color=BACK)
    c.text(f(0.16, 24), "home in three jumps", pos="right", gap=6, color=FORWARD)
    c.text(f(0.36, 345), "a high plain", pos="above", gap=5, color="muted")
