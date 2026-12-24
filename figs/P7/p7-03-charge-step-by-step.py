"""P7, Chapter 3, fig:com-charge-step-by-step. The ion gets its charge in ten parts, and the cloud pays back for each."""

from _p7 import CATION, STRUT, page, tint
from _p7_03 import haze, names

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

PAID = [(k - 0.5) for k in range(1, 11)]                                  # percent of charge times potential of the whole cloud
assert abs(sum(PAID) - 50) < 1e-9


@figure("p7-03-charge-step-by-step", size=(FULL, 2.85), kind="drawing",
        alt="Above: an ion with 1, 4, 7 and 10 tenths of its charge, with a haze that gets darker. Below: ten bars that grow evenly from 0.5 to 9.5 "
            "percent. Together they are 50 percent.")
def steps(c):
    page(c, FULL, 2.85)
    f = ph.Frame(c, (0.4, 10.6), (0, 10), box=(1.4, 1.3, 12.3, 3.9))
    f.axes("", "", "", "", xticks=range(1, 11), yticks=(0, 5, 10), over=0.15)
    names(c, f, "part of the charge", "", down=0.8)
    c.text((1.6, 3.55), STRUT + "paid back, percent of charge", pos="right", gap=0)
    c.text((1.6, 3.1), STRUT + "times potential", pos="right", gap=0)
    for k, v in enumerate(PAID, 1):
        c.path([f(k - 0.36, 0), f(k + 0.36, 0), f(k + 0.36, v), f(k - 0.36, v)], closed=True, width=0.7, fill=tint("accent", 0.5))
    for k in (1, 4, 7, 10):
        x, y = f(k, 0)[0], 5.75
        haze(c, x, y, 0.42, out=2.5, dark=0.08 * k)
        c.circle((x, y), 0.2, color=CATION, width=0.8, fill=tint(CATION, 1 - 0.1 * k), layer=MARK)
        c.text((x, 4.55), STRUT + f"{k} tenth" + ("s" if k > 1 else ""))
    c.text(f(4.3, 5.9), STRUT + "all ten: 50 percent", color="accent")
