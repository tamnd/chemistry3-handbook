"""Q1, Chapter 5, fig:hat-wall-from-turning. The pull, the energy of going around and their sum, for l = 0, 1 and 2 and one proton."""

from _q1_05 import FULL, HBAR2, INK, KINETIC, POTENTIAL, PULL, TOTAL, frame, np, page, text

from chb.figlib import figure

H = 2.75
LOW, HIGH = -25, 15


def pull(r):
    return -1000 * PULL / r


def around(r, l):
    return 1e6 * HBAR2 * l * (l + 1) / r ** 2


_r = np.arange(20, 900, 0.1)
for _l, _at, _e in ((1, 106, -6.80), (2, 318, -2.27)):
    _v = pull(_r) + around(_r, _l)
    assert round(_r[_v.argmin()]) in (_at, _at - 1) and round(float(_v.min()), 2) == _e
assert round(pull(50) + around(50, 1), 1) == 1.7


@figure("q1-05-wall-from-turning", size=(FULL, H), kind="graph",
        alt="Three graphs of energy against the distance from 0 to 600 picometres. For l equals 0 only the pull, which falls without end toward the nucleus. For l equals 1 a dotted curve of going around is added, and the sum has a wall near "
            "the nucleus and a bottom at 106 picometres. For l equals 2 the wall is wider, and the shallow bottom lies at 318 picometres.")
def walls(c):
    page(c, FULL, H)
    for l in (0, 1, 2):
        x = 1.0 + 4.25 * l
        f = frame(c, (0, 600), (LOW, HIGH), (x, 0.95, x + 3.4, 5.9))
        f.axes("r" if l == 2 else "", "", "pm", "", xticks=(0, 200, 400, 600), yticks=(-20, -10, 0, 10), yticklabels=None if l == 0 else ("",) * 4, over=(0.2, 0.25))
        if l == 0:
            c.label(f(0, HIGH) + (0, 0.25), r"V_\ell\;(\mathrm{eV})", pos="right", gap=4)
        c.segment(f(0, 0), f(600, 0), color=INK, width=0.6)
        curve = lambda g: [f(r, g(r)) for r in np.arange(20, 601, 2) if LOW <= g(r) <= HIGH]
        c.path(curve(pull), color=POTENTIAL, width=1.4 if l else 2.0, dash="dashed" if l else "solid")
        if l:
            c.path(curve(lambda r, l=l: around(r, l)), color=KINETIC, width=1.5, dash="dotted")
            c.path(curve(lambda r, l=l: pull(r) + around(r, l)), color=TOTAL, width=2.0)
            r0 = 105.8 * l * (l + 1) / 2
            c.point(f(r0, pull(r0) + around(r0, l)), color=TOTAL, r=2.2)
        text(c, *f(330, 12.6), rf"$\ell = {l}$", INK, size="small")
    f = frame(c, (0, 600), (LOW, HIGH), (5.25, 0.95, 8.65, 5.9))
    text(c, *f(230, 6.0), "going around", KINETIC, "right", gap=0)
    text(c, *f(110, -19), "pull", POTENTIAL, "right", gap=0)
    text(c, *f(185, -12), "sum: 106 pm", TOTAL, "right", gap=0)
    f = frame(c, (0, 600), (LOW, HIGH), (9.5, 0.95, 12.9, 5.9))
    text(c, *f(230, -9), "sum: 318 pm", TOTAL, "right", gap=0)
