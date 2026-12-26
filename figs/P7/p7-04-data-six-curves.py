"""P7, Chapter 4, fig:lay-data-six-curves. The six columns on the way up and on the way down, from data/P7/platinum-dip."""

from _p7 import STRUT, page
from _p7_04 import SALT, curve

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p7-04-data-six-curves", size=(FULL, 3.6), kind="graph",
        alt="Six small graphs of the current in nanoamperes from 0.45 to 0.62 volts, one for each amount of salt from 0 to 5 millimoles in a litre. In each one the upper line "
            "is the way up and the lower line is the way down. The gap between them is narrowest with no salt and widest with 5.")
def six(c):
    page(c, FULL, 3.6)
    for k, salt in enumerate(SALT):
        x0, y0 = 1.35 + 4.2 * (k % 3), 5.2 - 4.05 * (k // 3)
        f = ph.Frame(c, (0.45, 0.62), (-160, 160), box=(x0, y0, x0 + 3.3, y0 + 2.85))
        pts = [r for r in curve("sodium", salt) if 0.4499 < r[0] < 0.6201]
        f.axes("", "", "", "", xticks=(0.45, 0.5, 0.55, 0.6), yticks=(-100, 0, 100),
               yticklabels=["-100", "0", "100"] if k % 3 == 0 else [""] * 3, over=0.12)
        c.segment(f(0.45, 0), f(0.62, 0), width=0.7)
        for way in (1, 2):
            ok = [r for r in pts if abs(r[way]) <= 160]
            f.curve(([r[0] for r in ok], [r[way] for r in ok]), width=1.6)
        c.text((x0 + 1.75, y0 + 3.15), STRUT + (f"{salt} mmol/L added" if salt != "0" else "only the acid"))
    c.text((0.2, 8.85), STRUT + "current, nA", pos="right", gap=0)
    c.text((7.2, 0.3), STRUT + "volts against hydrogen in the same acid")
