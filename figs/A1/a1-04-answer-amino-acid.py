"""A1, Chapter 4, the figure of the answer on glycine. The shares of its three forms, with a wide middle."""

from _a1_04 import LINE, STRUT, mean_charge, page, shares

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GLY = (2.350, 9.778)
MID = sum(GLY) / 2
assert round(100 * shares(GLY, MID)[1], 2) == 99.96 and abs(mean_charge(GLY, MID) - 1) < 1e-12


@figure("a1-04-answer-amino-acid", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Three curves of shares against the pH from 0 to 14. The form with a plus charge falls and crosses the middle form at pH 2.35. The middle form stays near 100 "
            "percent from pH 4 to 8 and crosses the form with a minus charge at 9.78. A dashed line at 6.06 marks where the mean charge is zero.")
def curves(c):
    page(c, FULL, 2.4)
    f = ph.Frame(c, (0, 14), (0, 100), box=(1.2, 1.0, 13.1, 5.0))
    c.text((0.1, 5.65), STRUT + "share, \\%", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=range(0, 15, 2), yticks=(0, 25, 50, 75, 100), grid=True)
    c.segment(f(MID, 0), f(MID, 104), color="#B45309", width=1.3, dash="dashed")
    c.text(f(MID, 112), STRUT + "no charge on the mean: 6.06", color="#B45309", size="small")
    for k in range(3):
        f.curve(lambda p, k=k: 100 * shares(GLY, p)[k], color=LINE[(0, 2, 3)[k]], width=2.4, n=300)
    for x, words, ink in ((0.85, "plus one", "#4F74C4"), (4.8, "plus and minus", LINE[2]), (12.3, "minus one", LINE[3])):
        c.text(f(x, 84), STRUT + words, color=ink)
    c.text((7.15, 0.2), "pH", color="mutedtext")
