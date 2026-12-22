"""F2, Chapter 4, fig:wei-two-readings. The scale of a burette as a line, with the start and the end, read by a level eye and by an eye that is too high."""

from _f2_04 import PUSH, WATER

from chb.figlib import FULL, figure

START, END, LEAN = 1.36, 24.81, -0.12
assert abs(END - START - 23.45) < 1e-9


@figure("f2-04-two-readings", size=(FULL, 1.75), kind="graph", aspect="auto",
        alt="The scale of a burette from 0 to 30 millilitres, laid on its side. A bracket above it goes from 1.36 to 24.81 and is 23.45 long. A bracket "
            "below it, from an eye that is too high both times, goes from 1.24 to 24.69 and is also 23.45 long.")
def two_readings(c):
    c.number_line(0, 30, 1, every=5, arrows="", over=0.2)
    for y, shift, colour, words in ((0.62, 0, WATER, "level eye"), (-1.0, LEAN, PUSH, "eye too high, twice")):
        s, e = START + shift, END + shift
        near = 0.12 if y > 0 else -0.42
        for v, pos in ((s, "above"), (e, "above")):
            c.path([(v, near), (v, y)], color=colour, width=0.9)
            c.text((v, y), f"{v:.2f}", pos=pos if y > 0 else "below", color=colour, gap=3)
        c.path([(s, y), (e, y)], color=colour, width=1.4, arrow="<->")
        c.text(((s + e) / 2, y), f"{e - s:.2f} mL, {words}", pos="above" if y > 0 else "below", color=colour, gap=3)
    c.text((30.4, 0), "mL", pos="right", gap=3)
