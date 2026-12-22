"""P2, Chapter 7, fig:cat-problem-gap. Nitrogen monoxide and carbon monoxide on a metal; the fourth stage is left out."""

from _p2_07 import MARK

from chb.figlib import WIDE, elements, figure

COLOURS = "real"
N, R, TOP = 9, 0.5, 0.93
METAL = "#9AA3A8"


def row(c):
    for y, k in ((-0.87, 0.5), (0, 0)):
        for i in range(N - (1 if k else 0)):
            c.circle((i + k, y), R, color="ink", width=0.5, fill=METAL)


def up(first, second, x, h):
    return [(first, x, TOP + h), (second, x, TOP + 1.0 + h)]


def co2(x):
    return [("O", x - 0.95, TOP + 2.2), ("C", x, TOP + 2.2), ("O", x + 0.95, TOP + 2.2)]


STAGES = (
    [up("N", "O", 0.6, 1.8), up("C", "O", 3.2, 1.8), up("N", "O", 5.2, 1.8), up("C", "O", 7.6, 1.8)],
    [[("N", 0, TOP)], [("O", 1, TOP)], up("C", "O", 3, 0), [("N", 5, TOP)], [("O", 6, TOP)], up("C", "O", 8, 0)],
    [[("N", 0, TOP)], co2(2.0), [("N", 5, TOP)], co2(6.6)],
)
for _s in STAGES:
    _all = [a for m in _s for a, _, _ in m]
    assert (_all.count("N"), _all.count("C"), _all.count("O")) == (2, 2, 4)


@figure("p2-07-problem-gap", size=(WIDE, 3.2), panels=4, cols=2, kind="particles",
        alt="Four pictures of a row of metal atoms from the side. 1: two molecules of NO and two of CO come down. 2: each NO has "
            "split into an N atom and an O atom on neighbouring places, and the CO stand on the metal. 3: two molecules of "
            "carbon dioxide leave, and two N atoms lie on the metal. 4: only a question mark.")
def problem_gap(*panels):
    for c, molecules in zip(panels, (*STAGES, ()), strict=True):
        c.path([(-0.6, -1.5), (N - 0.4, -1.5), (N - 0.4, 5.2), (-0.6, 5.2)], closed=True, color=None, fill="white", layer=0)
        for m in molecules:
            for (_, x0, y0), (_, x1, y1) in zip(m, m[1:], strict=False):
                c.segment((x0, y0), (x1, y1), width=2.2)
            for s, x, y in m:
                elements.atom(c, (x, y), s, 0.40, "symbol", size="small")
        if molecules:
            row(c)
        else:
            c.text((N / 2 - 0.5, 2.0), "?", size="huge")
    a, _, b, _ = panels
    for x in (0.6, 3.2, 5.2, 7.6):
        a.arrow((x, TOP + 1.3), (x, TOP + 0.5), color=MARK, width=1.1)
    for x in (2.0, 6.6):
        b.arrow((x, TOP + 0.6), (x, TOP + 1.6), color=MARK, width=1.1)
