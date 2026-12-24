"""P7, Chapter 9, fig:way-half-of-the-charge-early. The charge against the root of the time."""

from _p7 import STRUT, page
from _p7_09 import current, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def charge(t):
    """In mC/cm^2."""
    return 2 * current(t) * t


assert round(1000 * charge(1)) == 288 and round(charge(100), 2) == 2.88 and abs(charge(25) - charge(100) / 2) < 1e-12


@figure("p7-09-half-of-the-charge-early", size=(FULL, 2.9), kind="graph",
        alt="The charge that has passed against the root of the time, from 0 to 10. It is a straight line from zero to 2.9 millicoulombs for each square centimetre at 100 seconds. Half of this is "
            "reached at the root 5, that is after 25 seconds.")
def early(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (0, 10), (0, 3.5), box=(1.5, 1.35, 9.6, 6.3))
    f.axes("", "", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 1, 2, 3), over=0.12)
    names(c, f, r"$\sqrt{t}$, with $t$ in s", r"charge, mC/cm$^2$", down=0.95, up=0.2)
    c.segment(f(0, 0), f(10, charge(100)), color="accent", width=2.4)
    for r in (5, 10):
        y = charge(r * r)
        c.path([f(0, y), f(r, y), f(r, 0)], color="ink", width=0.9, dash="dashed")
        f.point(r, y)
    c.text(f(5, charge(25)), STRUT + "25 s: half", pos=-30, gap=5)
    c.text(f(10, charge(100)), STRUT + "100 s: all", pos="above", gap=5)
    for y, words in ((3.75, "The second half"), (3.3, "takes three times"), (2.85, "as long as the first.")):
        c.text((10.0, y), STRUT + words, pos="right", gap=0, color="mutedtext")
