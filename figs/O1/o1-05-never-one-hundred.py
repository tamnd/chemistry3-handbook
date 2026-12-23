"""O1, Chapter 5, fig:trn-never-hundred. Among how many molecules is one in the dearer of two shapes?"""

import math

from _o1_05 import COLD, DEAR, RT, page, ph

from chb.figlib import WIDE, figure

H = 2.4


def one_in(energy):
    return 1 + math.exp(energy / RT)


assert round(one_in(5), 1) == 8.5 and round(one_in(10)) == 57 and round(one_in(20), -2) == 3200


@figure("o1-05-never-one-hundred", size=(WIDE, H), aspect="auto", kind="graph",
        alt="A line that is straight from about 5 kilojoules per mole on, on a scale of powers of ten: the number of molecules among which one has the dearer shape, against the "
            "energy between two shapes, at 25 degrees Celsius. At 0 the number is 2, at 5 kilojoules per mole 8.5, at 10 it is 57 and at "
            "20 it is about 3200.")
def never_hundred(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 25), (0, 5), box=(1.8, 1.3, 9.9, 5.0))
    f.axes("", "", xticks=(0, 5, 10, 15, 20, 25), yticks=range(6),
           yticklabels=["1", "10", "100", "1000", r"$10^4$", r"$10^5$"], over=0.0)
    c.text(f(0, 5) + (1.0, 0.45), "one molecule in")
    c.text((5.85, 0.45), "energy between the two shapes in kJ/mol")
    f.curve(([0.25 * k for k in range(101)], [math.log10(one_in(0.25 * k)) for k in range(101)]), color=COLD)
    for e, t in ((0, "2"), (5, "8.5"), (10, "57"), (20, "3200")):
        c.point(f(e, math.log10(one_in(e))), color=DEAR, r=3)
        c.text(f(e, math.log10(one_in(e))) + ((0.45, -0.22) if e else (0.2, 0.32)), t, color=DEAR)
