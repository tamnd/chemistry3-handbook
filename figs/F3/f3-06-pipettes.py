"""F3, Chapter 6, fig:prp-pipettes. Three pipettes, and one pipette three times. Simulated with a fixed seed."""

from random import Random

from _f3_06 import LATER, MEAN, READ, SPREAD, U_RING

from chb.figlib import FULL, figure, tint

G = Random(1)
LIMIT = 0.03
SETS = [[G.uniform(-LIMIT, LIMIT) for _ in range(3)] for _ in range(8)]
BIG = 300 / 25                  # one unit of the drawing is 25 mL, and the errors are 300 times larger
assert abs(LIMIT / 3 ** 0.5 - U_RING) < 1e-12


@figure("f3-06-pipettes", size=(FULL * 0.9, 2.7), panels=2, cols=2, kind="graph",
        alt="Two sets of eight columns. Each column is a pile of three blocks, one for each filling, and a dashed line stands at 75 millilitres. On the left "
            "the blocks of a pile differ and the tops lie near the line. On the right the three blocks of a pile are alike, and the tops lie farther away.")
def pipettes(cs):
    tops = []
    for c, one in zip(cs, (False, True), strict=True):
        tops.append([])
        for k, e in enumerate(SETS):
            x, y = 0.72 * k, 0.0
            for i, colour in enumerate((READ, LATER, MEAN)):
                h = 1 + BIG * (e[0] if one else e[i])
                shade = READ if one else colour
                c.polygon([(x, y), (x + 0.52, y), (x + 0.52, y + h), (x, y + h)], color=shade, width=0.8, fill=tint(shade, 0.65))
                y += h
            tops[-1].append(y - 3)
        c.segment((-0.3, 3), (5.7, 3), color=SPREAD, width=1.1, dash="dashed")
        c.text((-0.4, 3), "75 mL", pos="left", gap=0, color=SPREAD)
        c.segment((5.5, 0), (5.5, 3.9), color="white", width=0.1)
        c.text((2.7, -0.45), "eight flasks", color="muted")
        c.caption = "one pipette, three times" if one else "three pipettes"
    assert sum(t * t for t in tops[0]) < sum(t * t for t in tops[1])
