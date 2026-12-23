"""Q1, Chapter 8, fig:hli-problem-three-electrons. The charge that acts on the third electron of lithium."""

from _q1_08 import INK, MOST, POTENTIAL, frame, inside, page, text

from chb.figlib import figure

H = 2.6
INNER = 2.6875


@figure("q1-08-problem-three-electrons", size=(MOST, H), kind="graph",
        alt="The charge that acts on the third electron against its distance from the nucleus, 0 to 3 bohr. The curve starts at 3, falls steeply before 1 bohr and then runs flat along 1. Dashed lines mark 3 and 1.")
def third(c):
    page(c, MOST, H)
    f = frame(c, (0, 3), (0, 3.3), (1.0, 0.95, 10.4, 5.7))
    f.axes("r", r"\mathrm{charge}", "bohr", "", xticks=(0, 1, 2, 3), yticks=(0, 1, 2, 3), over=0.3)
    for y, words in ((3, "the whole nucleus"), (1, "nucleus and two electrons")):
        c.path([f(0, y), f(3, y)], color=INK, width=0.8, dash="dashed")
        text(c, *f(2.95, y), words, INK, "below left", gap=3)
    f.curve(lambda r: 3 - 2 * inside(INNER * r), 0, 3, color=POTENTIAL, width=2.0)
