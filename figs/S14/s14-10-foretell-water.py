"""S14, Chapter 10, fig:ice-foretell-water. The line of three boiling points, drawn on to the place of water."""

from _s14 import MARK, page
from _s14_10 import FAMILY, FORMULA, celsius, deg, line

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GUESS = line(16)
assert deg(GUESS(2)) == "$-$93 °C"


@figure("s14-10-foretell-water", size=(FULL, 3.2), kind="graph",
        alt="A graph with three points on a line: H2S at -60, H2Se at -41 and H2Te at -2 °C, in rows 3, 4 and 5. The line goes on as dashes to row 2 and ends in a ring at -93 °C.")
def foretell(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (1.6, 5.6), (-150, 125), box=(1.75, 1.25, 12.6, 7.85))
    for t in range(-150, 101, 50):
        c.segment(f(1.6, t), f(5.6, t), color="light", width=0.8)
        c.text(f(1.6, t), deg(t), pos="left", size="small")
    c.path([f(1.6, 125), f(1.6, -150), f(5.6, -150)], width=1.0)
    for row in (2, 3, 4, 5):
        c.text((f(row, 0)[0], 0.92), f"row {row}", size="small")
    c.segment(f(3, GUESS(3)), f(5.2, GUESS(5.2)), color=MARK, width=1.4)
    c.segment(f(3, GUESS(3)), f(2, GUESS(2)), color=MARK, width=1.4, dash="dashed")
    for row, n, w in zip((3, 4, 5), FAMILY[16][1:], FORMULA[16][1:], strict=True):
        p = f(row, celsius(n))
        c.circle(p, 0.12, color=MARK, fill=MARK, width=0.4)
        c.text((p[0] + (0 if row == 5 else 0.35), p[1] + (0.42 if row == 5 else -0.42)), f"{w}, {deg(celsius(n))}", size="small")
    p = f(2, GUESS(2))
    c.circle(p, 0.15, color=MARK, fill="white", width=1.8)
    c.text((p[0] + 0.25, p[1] - 0.4), rf"H$_2$O by the line: {deg(GUESS(2))}", pos="right", gap=0, size="small", color=MARK, halo=True)
    c.segment(f(2, -78), f(2, 112), color="muted", width=0.8, dash="dotted")
    c.text((p[0] + 0.25, f(2, 72)[1]), "Where is the measured point?", pos="right", gap=0, size="small")
    c.text((7.2, 0.38), "row of the periodic table", size="small")
