"""O1, Chapter 5, fig:trn-loop. The strain of cyclopropane as the height between two sets of the same bonds and atoms."""

from _o1_05r import COLD, DEAR, FORMATION, STRAIN, page, ph, words

from chb.figlib import WIDE, figure

H = 2.5
HIGH = FORMATION["cyclopropane"] + 3 * FORMATION["ethane"]
LOW = 3 * FORMATION["propane"]
assert round(HIGH, 1) == -198.7 and round(LOW, 1) == -314.1 and abs(HIGH - LOW - STRAIN[3]) < 1e-9 and round(HIGH - LOW, 1) == 115.4


@figure("o1-05-strain-by-a-loop", size=(WIDE, H), aspect="auto", kind="drawing",
        alt="Two levels on a scale of the heat of formation. One cyclopropane and three ethane stand at minus 198.7 kilojoules, "
            "three propane at minus 314.1. The arrow between them is 115.4 kilojoules.")
def loop(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 1), (-340, -160), box=(1.4, 0.4, 10.4, 5.5))
    f.axes("", "", xticks=[], yticks=(-340, -280, -220, -160), over=0.0)
    c.text(f(0, -160) + (1.6, 0.45), "heat of formation in kJ")
    for y, name, up in ((HIGH, r"cyclopropane and 3 ethane", 1), (LOW, r"3 propane", -1)):
        c.segment(f(0.06, y), f(0.62, y), color=COLD if up < 0 else DEAR, width=2.4)
        words(c, f(0.34, 0)[0], f(0, y)[1] + 0.34 * up, rf"{name}: ${y:.1f}$")
    c.segment(f(0.5, HIGH - 3), f(0.5, LOW + 3), color="ink", width=1.1, arrow="<->")
    c.text(f(0.53, (HIGH + LOW) / 2), r"\textbf{115.4 kJ} for one mole of rings", pos="right", gap=0)
