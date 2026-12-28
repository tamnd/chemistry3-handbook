from _p8 import GREY, OIL, OILEDGE, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PAIRS = [("turpentine on water", 32.8), ("oil of short fats on water", 18), ("olive oil on clean water", 16.5),
         ("carbon disulfide on water", 0.2), ("olive oil on used water", -16.5), ("water on olive oil", -57.7)]


@figure("p8-01-spread-or-lens", size=(FULL, 2.6), kind="graph",
        alt="Six bars from a line at zero. To the right: turpentine on water 33, oil of short fats on water 18, olive oil on clean "
            "water 17. Carbon disulfide on water is at zero. To the left: olive oil on used water minus 17, water on olive oil "
            "minus 58.")
def spread(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (-60, 40), (0, 6), box=(4.9, 1.2, 12.9, 5.55))
    f.axes("", "", xticks=range(-60, 41, 20), yticks=[], over=(0.15, 0.0), yat=0)
    for n, (name, value) in enumerate(PAIRS):
        y = 5.5 - n
        p, q = f(0, y - 0.26), f(value, y + 0.26)
        c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color=OILEDGE, width=0.8, fill=tint(OIL, 0.4))
        c.text((4.7, f(0, y)[1]), STRUT + name, pos="left", gap=2)
    c.text(f(-30, 6) + (0, 0.35), STRUT + "stays a lens", color=GREY)
    c.text(f(20, 6) + (0, 0.35), STRUT + "spreads", color=GREY)
    c.text(f(-10, 0) - (0, 0.85), STRUT + "spreading coefficient, mN/m")
