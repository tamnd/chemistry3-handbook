"""T6, Chapter 12, Section 12.3. The same curve in a pore and in a film."""

import math

from _t6 import A, GREY, LINE, STEEL, curve, page, plot, rect, says, words
from _t6_12 import film_curve, liquid

from chb.figlib import FULL, figure

H = 2.95


@figure("t6-12-pore-and-film", size=(FULL, H), kind="graph",
        alt="Two graphs side by side. Left, a pore with a Thiele modulus of 3: the curve falls from the mouth and runs level into the closed end at one tenth. Right, a film with a Hatta number of 3: the same fall at the skin, and the curve reaches zero at the open end.")
def way(c):
    page(c, FULL, H)
    for x0, end, f, name in ((1.1, "closed", lambda u: math.cosh(3 * (1 - u)) / math.cosh(3), r"a pore, $\phi = 3$"), (7.9, "open", lambda u: film_curve(u, 3), "a film, Ha = 3")):
        x1 = x0 + 4.7
        at = plot(c, (x0, 1.35, x1, 5.7), (0, 1), (0, 1), (0, 0.5, 1), (0, 0.5, 1), xlabel="way in, as a share", ylabel="gas, as a share")
        words(c, (x0 + x1) / 2 + 0.4, 5.55, name)
        curve(c, at, f, 0, 1, colour=A, width=2.4)
        if end == "closed":
            rect(c, x1, 1.35, x1 + 0.22, 5.7, colour=LINE, width=0.8, fill=STEEL)
            words(c, x1 - 0.2, 3.9, ["The end is closed.", "The curve comes", "in level."], pos="left")
            words(c, x1 - 0.2, 2.25, "0.10", pos="left", colour="mutedtext")
        else:
            liquid(c, x1, 1.35, x1 + 0.75, 5.7)
            c.segment((x1, 1.35), (x1, 5.7), color=GREY, width=1.0, dash="dashed")
            words(c, x1 - 0.2, 3.9, ["The end is open.", "The curve comes", "in with a slope."], pos="left")
            words(c, x1 + 0.4, 4.9, "bulk")
    says(c, 13.35, 0.2, "model, computed for a first order reaction")
