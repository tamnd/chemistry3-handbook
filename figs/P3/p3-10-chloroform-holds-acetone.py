"""P3, Chapter 10, fig:mix-chloroform-holds-acetone. A hydrogen bond from chloroform to acetone."""

from _p3 import page
from _p3_10 import FIRST, SECOND, lines

from chb.figlib import WIDE, figure

H = 2.0


@figure("p3-10-chloroform-holds-acetone", size=(WIDE, H), kind="structure",
        alt="Left chloroform: a carbon with three chlorines and one hydrogen, which points to the right with a delta plus. Right acetone: an oxygen with a delta minus and a "
            "double bond to a carbon with two methyl groups. A dotted line, the hydrogen bond, joins the hydrogen and the oxygen.")
def hold(c):
    page(c, WIDE, H)
    y = 2.7
    carbon, h, o, co = (2.2, y), (3.65, y), (6.35, y), (7.75, y)

    def bond(p, q, off=0.0, a=0.27, b=0.27):
        d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        s = (-u[1] * off, u[0] * off)
        c.segment((p[0] + a * u[0] + s[0], p[1] + a * u[1] + s[1]), (q[0] - b * u[0] + s[0], q[1] - b * u[1] + s[1]), width=1.2)

    for q in ((1.45, y + 1.15), (0.85, y), (1.45, y - 1.15)):
        bond(carbon, q, b=0.33)
        c.text(q, "Cl", color=FIRST)
    bond(carbon, h)
    c.text(carbon, "C", color=FIRST)
    c.text(h, "H", color=FIRST)
    c.text((h[0] + 0.05, y + 0.45), r"$\delta+$", color=FIRST)
    c.segment((h[0] + 0.3, y), (o[0] - 0.3, y), color="ink", width=2.0, dash="dotted")
    c.text((5.0, y + 0.6), "hydrogen bond", pos="above")
    for off in (-0.06, 0.06):
        bond(o, co, off)
    c.text(o, "O", color=SECOND)
    c.text((o[0], y + 0.45), r"$\delta-$", color=SECOND)
    c.text(co, "C", color=SECOND)
    for s in (1, -1):
        q = (8.7, y + 1.15 * s)
        bond(co, q, b=0.25)
        c.text((q[0] - 0.16, q[1]), r"$\mathrm{CH_3}$", pos="right", color=SECOND)
    lines(c, (2.2, 0.45), ("chloroform",), colour=FIRST)
    lines(c, (7.9, 0.45), ("acetone",), colour=SECOND)
