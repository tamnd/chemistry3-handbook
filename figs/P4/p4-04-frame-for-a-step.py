"""P4, Chapter 4, fig:ste-frame. The two signs of the volume: a step has a frame and a number, a sum has none."""

from _p4_04 import FORWARD, FULL, ce, lines, mol, page, pt, step, to

from chb.figlib import figure


@figure("p4-04-frame-for-a-step", size=(FULL, 1.75), kind="mechanism",
        alt="Left, in a frame with the number 3, the step NO and NO3 give 2 NO2, with the particles of one event under it. Right, without "
            "a frame, the equation 2 N2O5 gives 4 NO2 and O2, and under it the words: a sum, no picture of an event.")
def two_signs(c):
    page(c, FULL, 1.75)
    pt.conserved({"NO": 1, "NO3": 1}, {"NO2": 2})
    step(c, 0.3, 3.15, 5.9, 0.8, 3, "NO + NO3 -> 2NO2")
    mol(c, 0.95, 1.9, "NO", 0.23, 20)
    c.text((1.75, 1.9), "+", pos="center")
    mol(c, 2.5, 1.9, "NO3", 0.23)
    to(c, 3.3, 4.0, 1.9)
    mol(c, 4.7, 1.9, "NO2", 0.23, 15)
    mol(c, 5.85, 1.9, "NO2", 0.23, -20)
    lines(c, 0.3, 0.75, "one step: these particles, one event", color=FORWARD)
    c.segment((6.95, 0.4), (6.95, 4.1), color="muted", width=0.5, dash="dashed")
    c.label((10.2, 3.55), ce("2N2O5 -> 4NO2 + O2"), pos="center")
    lines(c, 7.6, 1.95, "no frame, no number,", "no picture of an event", color="muted")
    lines(c, 7.6, 0.75, "a sum: the bill at the end")
