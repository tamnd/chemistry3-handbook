"""F1, Chapter 13, fig:num-kitchen-row. What the balance expects for the six glasses, for an acid with gaps, and simulated readings."""

from _f1_13 import MINUS, PLUS, ROOT
from _f1_13_lab import GAPS, PAPER, ROW, STROKES, THICK, THIN, glass_ph

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

assert PAPER == [2, 4, 4, 4, 5, 6]


@figure("f1-13-kitchen-row", size=(FULL, 3.0), kind="graph",
        alt="A graph of the pH against the soda solution in the glass, from 0 to 10 mL. A green line climbs evenly from pH 2.3 to 5.7, "
            "inside a pale band that widens to the right. Six simulated readings, 2, 4, 4, 4, 5 and 6, lie near it. A dashed "
            "line for an acid with gaps leaps from pH 3.2 to 5.7 between 2 and 4 mL.")
def kitchen_row(c):
    f = ph.Frame(c, (0, 10), (1, 8), box=(0, 0, 10.6, 6.6))
    band = [f(x, y) for x, y in zip(STROKES, THIN, strict=True)] + [f(x, y) for x, y in reversed(list(zip(STROKES, THICK, strict=True)))]
    c.polygon(band, fill=tint(ROOT, 0.82), color="none", width=0)
    f.axes("V", r"\mathrm{pH}", "mL", "", xticks=STROKES, yticks=range(1, 9), over=0.3)
    c.curve(f.fn(lambda x: glass_ph(x, pk=GAPS), 0.001, 10, n=400), color=PLUS, width=1.4, dash="dashed")
    c.curve(f.fn(glass_ph, 0.001, 10, n=200), color=ROOT, width=1.7)
    for x, y in zip(STROKES, PAPER, strict=True):
        c.points([f(x, y)], color=MINUS, r=3.0)
    for p, colour, *lines in ((7.25, PLUS, "an acid with gaps:", "one leap before 4 mL"),
                              (5.55, ROOT, "citric acid, 0.25 mol/L", "band: 0.20 to 0.30 mol/L"),
                              (3.2, MINUS, "points: simulated", "readings of the paper")):
        for i, line in enumerate(lines):
            c.text((11.5, f(0, p - 0.6 * i)[1]), line, pos="right", gap=0, color=colour)
    assert max(b - a for a, b in zip(ROW, ROW[1:], strict=False)) < 0.8
