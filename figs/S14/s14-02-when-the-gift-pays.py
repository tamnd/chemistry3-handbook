"""S14, Chapter 2, fig:giv-when-the-gift-pays. The energy of two ions against that of two atoms, over the distance."""

from _s14_02 import EDGE, GIVEN, MARK, MINUS, STRUT, TAKEN, ion, page, tint

from chb.figlib import FILL, FULL, figure
from chb.figlib import physics as ph

BILL = 1.526                 # eV, 5.139 - 3.613
RULE = 1440.0                # eV pm


def energy(d):
    return BILL - RULE / d


assert round(TAKEN - GIVEN, 2) == 1.53 and round(RULE / BILL) == 944


@figure("s14-02-when-the-gift-pays", size=(FULL, 2.75), kind="energy-profile",
        alt="A graph with the distance of two particles in pm to the right and the energy in eV upward. The line of the two atoms is flat at zero. The curve of the two ions "
            "begins above it on the right, sinks to the left, crosses it near 944 pm, and is far below it at 282 pm.")
def when_the_gift_pays(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (0, 2500), (-4, 2), box=(1.2, 1.0, 12.0, 6.35))
    x = RULE / BILL
    ds = [x + (2500 - x) * k / 60 for k in range(61)]
    c.path([*f.pts(ds, [energy(d) for d in ds]), f(2500, 0)], closed=True, color=None, fill=tint(MARK, 0.88), layer=FILL)
    e0 = next(d for d in range(200, 900) if energy(d) > -4)
    ds = [e0 + (x - e0) * k / 60 for k in range(61)]
    c.path([*f.pts(ds, [energy(d) for d in ds]), f(e0, 0)], closed=True, color=None, fill=tint(MINUS, 0.88), layer=FILL)
    f.axes("", "", xticks=(500, 1000, 1500, 2000, 2500), yticks=(-4, -3, -2, -1, 0, 1, 2), over=(0.3, 0.2), grid=False)
    c.text((6.6, 0.22), STRUT + "distance between the two nuclei, in pm")
    c.text((1.35, 6.75), STRUT + "energy, in eV", pos="right", gap=0)
    c.segment(f(0, 0), f(2500, 0), color="ink", width=1.8)
    f.curve(energy, e0, 2500, color=MINUS, width=2.2)
    c.text(f(1300, -0.42), STRUT + "two atoms, Na and Cl", pos="right", gap=0)
    c.label(f(1900, 1.42), r"\text{two ions,}\ \mathrm{Na^{+}}\ \text{and}\ \mathrm{Cl^{-}}", pos="center", color=MINUS)
    f.point(x, 0, color=MARK)
    c.text(f(1010, -1.35), STRUT + "944 pm: the bill is paid", pos="right", color=MARK, gap=0)
    c.arrow(f(1080, -1.1), f(x + 14, -0.14), color=MARK, width=1.0)
    c.path([f(EDGE, 0), f(EDGE, energy(EDGE))], color=MARK, width=0.8, dash="dashed")
    f.point(EDGE, energy(EDGE), color=MARK)
    c.text(f(400, -3.4), STRUT + "282 pm: as near as in the crystal", pos="right", color=MARK, gap=0)
    y = f(0, -2.45)[1]
    ion(c, 9.0, y, True, 0.24)
    ion(c, 11.2, y, False, 0.36)
    c.arrow((9.34, y), (9.85, y), color=MINUS, width=1.4)
    c.arrow((10.74, y), (10.23, y), color=MINUS, width=1.4)

