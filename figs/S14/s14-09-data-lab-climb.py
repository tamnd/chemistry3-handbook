"""S14, Chapter 9, fig:gec-data-climb. Empty axes for the twenty points of the lab, with the point of argon."""

from _s14 import MARK, page
from _s14_09 import celsius, deg

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s14-09-data-lab-climb", size=(FULL, 3.6), kind="graph",
        alt="Empty axes with a grid. Number of electrons from 0 to 110, temperature from -300 to 200 °C. One point is drawn, argon with 18 electrons at -186 °C. A key says: "
            "a dot for the noble gases, a square for the halogens, a cross for the chains.")
def axes(c):
    page(c, FULL, 3.6)
    f = ph.Frame(c, (0, 110), (-300, 200), box=(1.7, 1.2, 12.9, 8.2))
    for n in range(0, 111, 5):
        c.segment(f(n, -300), f(n, 200), color="light", width=0.5 if n % 10 else 1.0)
        if n % 10 == 0:
            c.text((f(n, -300)[0], 0.88), str(n), size="small")
    for t in range(-300, 201, 25):
        c.segment(f(0, t), f(110, t), color="light", width=0.5 if t % 50 else 1.0)
        if t % 50 == 0:
            c.text(f(0, t), deg(t), pos="left", size="small")
    c.path([f(0, 200), f(0, -300), f(110, -300)], width=1.0)
    p = f(18, celsius("argon"))
    c.circle(p, 0.11, color=MARK, fill=MARK, width=0.4)
    c.text((p[0] + 0.2, p[1] - 0.02), "Ar", pos="right", gap=0, color=MARK, halo=True)
    c.text((7.3, 0.35), "number of electrons in the molecule or atom", size="small")
    c.circle((3.2, 8.65), 0.1, color=MARK, fill=MARK, width=0.4)
    c.text((3.45, 8.65), "noble gases", pos="right", gap=0, size="small")
    c.polygon([(6.4, 8.55), (6.6, 8.55), (6.6, 8.75), (6.4, 8.75)], color="#1D4ED8", width=1.2)
    c.text((6.8, 8.65), "halogens", pos="right", gap=0, size="small")
    for s in (1, -1):
        c.segment((9.3, 8.65 - 0.1 * s), (9.5, 8.65 + 0.1 * s), color="#B45309", width=1.6)
    c.text((9.7, 8.65), "chains", pos="right", gap=0, size="small")
