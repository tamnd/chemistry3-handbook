"""P4, Chapter 2, fig:fad-check-undo-the-excess. k' against B for three reactions; the second one is flat."""

from _p4_02 import WIDE, dots, frame, page

from chb.figlib import figure

LAWS = (("1", lambda b: 0.11 * b), ("2", lambda b: 0.02), ("3", lambda b: 0.006 + 0.055 * b))


@figure("p4-02-check-undo-the-excess", size=(WIDE, 2.1), kind="graph",
        alt="The constant k prime against B from 0 to 0.3 for three reactions. Reaction 1 rises on a line from zero. Reaction 2 is a flat line at 0.020. "
            "Reaction 3 rises slowly on a line that starts above zero.")
def undo(c):
    page(c, WIDE, 2.1)
    f = frame(c, (0, 0.3), (0, 0.035), (1.6, 0.85, 8.2, 4.7))
    f.axes("[\\mathrm{B}]_0", "k'", "mol/L", "1/s", xticks=(0, 0.1, 0.2, 0.3), yticks=(0, 0.01, 0.02, 0.03), over=0.2)
    for name, law in LAWS:
        f.curve(law, 0, 0.3, color="ink", width=1.3)
        dots(c, f, (0.1, 0.2, 0.3), [law(b) for b in (0.1, 0.2, 0.3)], color="ink")
        c.text(f(0.3, law(0.3)), name, pos="right", gap=6)
