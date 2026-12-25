"""P5, Chapter 6, fig:nmd-lab-lines. The measured lines of light and of heavy water on one scale."""

from _p5 import SHAKE, page, says
from _p5_06 import FOUND, Axis

from chb.figlib import figure

STRONG = (62.5, 2.9, 41.7)               # km/mol, cccbdbfundamentals2022, bend, in step, against each other


@figure("p5-06-data-steam-and-heavy-steam", size=(5.3, 2.4), kind="spectrum",
        alt="Upward the three lines of light water at 3756, 3657 and 1595, with their strengths; the one at 3657 is nearly too short to see. Downward the three lines of heavy water at 2788, 2671 and 1178, all drawn equally tall.")
def lines(c):
    page(c, 5.3, 2.4)
    a = Axis(c, 0.7, 12.9, 4000, 1000, 1.25)
    a.draw((4000, 3500, 3000, 2500, 2000, 1500, 1000), at=5.0)
    mid = 3.35
    c.segment((0.7, mid), (12.9, mid), width=0.7)
    for p, s, side in zip(FOUND["H2O"], STRONG, ("above", "right", "above"), strict=True):
        top = mid + 1.75 * s / 62.5
        c.segment((a(p), mid), (a(p), top), width=2.2)
        c.text((a(p), top + (0.12 if side == "right" else 0)), rf"\strut {p:.0f}", pos=side, size="small", gap=2)
    for p, side in zip(FOUND["D2O"], ("below", "right", "left"), strict=True):
        c.segment((a(p), mid), (a(p), mid - 1.2), color=SHAKE, width=2.2)
        c.text((a(p), mid - 1.2 if side == "below" else mid - 0.95), rf"\strut {p:.0f}", pos=side, size="small", color=SHAKE, gap=2 if side == "below" else 4)
    c.text((6.9, mid + 0.7), "light water, H$_2$O", size="small")
    c.text((8.9, mid - 0.7), "heavy water, D$_2$O", size="small", color=SHAKE)
    says(c, 13.2, 0.5, "measured")
