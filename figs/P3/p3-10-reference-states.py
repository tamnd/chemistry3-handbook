"""P3, Chapter 10, fig:mix-reference-states. Four glasses, and the state from which each activity is counted."""

from _p3 import page
from _p3_10 import FIRST, HENRY, SECOND, ball, lines, tint

from chb.figlib import FULL, figure

H = 3.2
W = 2.7


def row(c, x0, y0, letters, r=0.17, step=0.43):
    for j, line in enumerate(letters):
        for i, s in enumerate(line):
            if s != " ":
                ball(c, (x0 + step * i, y0 + step * j), {"s": SECOND, "b": FIRST}[s], r)


@figure("p3-10-reference-states", size=(FULL, H), kind="particles",
        alt="Four glasses in a row. Solvent: a glass of blue molecules only, counted from the pure liquid. Solute: a few brown molecules among many blue ones, "
            "counted from 1 mole in a kilogram that behaves as if it had only strangers around it. Gas: molecules far apart, counted from 1 bar. Solid: "
            "molecules in rows, counted from the pure solid.")
def states(c):
    page(c, FULL, H)
    words = (("solvent", ("the pure liquid",), "$a = 1$ when pure"), ("solute", ("1 mol/kg on", "Henry's line"), r"$a \approx b/b^\circ$"),
             ("gas", ("1 bar of ideal gas",), r"$a \approx p/p^\circ$"), ("solid", ("the pure solid",), "$a = 1$"))
    for k, (name, zero, a) in enumerate(words):
        x0 = 0.45 + 3.28 * k
        c.text((x0 + W / 2, 7.55), name)
        if k < 2:
            c.path([(x0, 3.5), (x0 + W, 3.5), (x0 + W, 5.85), (x0, 5.85)], closed=True, color=None, fill=tint(SECOND, 0.88))
            row(c, x0 + 0.27, 3.75, ["ssssss"] * 5 if k == 0 else ["ssssss", "sbssss", "ssssbs", "ssssss", "sssbss"], step=0.43)
        elif k == 2:
            c.segment((x0, 6.7), (x0 + W, 6.7), width=1.0)
            for p in ((0.4, 3.9), (1.5, 4.3), (2.3, 3.85), (0.7, 5.1), (2.2, 5.2), (1.4, 5.9), (0.45, 6.2)):
                ball(c, (x0 + p[0], p[1]), FIRST, 0.17)
        else:
            row(c, x0 + 0.62, 3.75, ["bbbbb", "bbbbb", "bbbb", "bbb"], step=0.36)
        c.path([(x0, 6.7), (x0, 3.5), (x0 + W, 3.5), (x0 + W, 6.7)], width=1.0)
        c.text((x0 + W / 2, 2.95), "count from", color="mutedtext", size="footnotesize")
        lines(c, (x0 + W / 2, 2.15), zero, colour="ink", size="footnotesize" if k == 2 else "")
        c.text((x0 + W / 2, 0.8), a, color=HENRY if k == 1 else "ink")
