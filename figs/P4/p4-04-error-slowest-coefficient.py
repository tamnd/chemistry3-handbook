"""P4, Chapter 4, fig:ste-error-slowest. The equation read as a crash, and the list of steps."""

from _p4_04 import BACK, FORMED, FULL, HIDDEN, mol, page, pt, step, to

from chb.figlib import figure

STEPS = (("N2O5 -> NO2 + NO3", 2, "one"), ("NO2 + NO3 -> NO + O2 + NO2", 1, "two"), ("NO + NO3 -> 2NO2", 1, "two"))


@figure("p4-04-error-slowest-coefficient", size=(FULL, 2.2), kind="particles",
        alt="Left, crossed out: two N2O5 crash and four NO2 and one O2 leave at once. Right the three steps in frames, the first one runs twice. At the side stands the number of partners: one, two and two.")
def crash(c):
    page(c, FULL, 2.2)
    pt.conserved({"N2O5": 2}, {"NO2": 4, "O2": 1})
    c.text((2.35, 5.2), "the equation as a picture", pos="center", color=BACK)
    r = 0.17
    mol(c, 0.75, 3.6, "N2O5", r, 20)
    mol(c, 0.75, 2.3, "N2O5", r, -20)
    to(c, 1.6, 2.15, 2.95)
    for x, y, a in ((2.9, 4.1, 10), (4.0, 3.7, -20), (2.75, 2.1, 170), (4.1, 2.0, 150)):
        mol(c, x, y, "NO2", r, a)
    mol(c, 3.1, 3.0, "O2", r, 20)
    c.segment((0.3, 1.5), (4.5, 4.5), color=BACK, width=1.4)
    c.text((2.35, 0.7), "five pieces from one event", pos="center", color="muted")
    c.segment((5.0, 0.4), (5.0, 5.3), color="muted", width=0.5, dash="dashed")
    c.text((8.6, 5.2), "the list of steps", pos="center")
    c.text((12.7, 5.2), "partners", pos="center", color=HIDDEN)
    for i, (line, n, who) in enumerate(STEPS):
        y = 3.75 - 1.15 * i
        c.label((5.55, y + 0.42), rf"{n}\times", pos="center", color=FORMED)
        step(c, 6.0, y, 5.9, 0.85, i + 1, line)
        c.text((12.7, y + 0.42), who, pos="center", color=HIDDEN)
    c.text((8.9, 0.7), "the first one runs twice", pos="center", color="muted")
