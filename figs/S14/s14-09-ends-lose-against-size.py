"""S14, Chapter 9, fig:gec-ends-lose. HCl, HBr and HI: the dipole moment falls, and the boiling point climbs."""

from _s14 import MARK, PULL
from _s14_09 import celsius, deg

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

# formula, name in the table, electrons, dipole moment in D (nelson1967)
THREE = (("HCl", "hydrogen chloride", 18, 1.08), ("HBr", "hydrogen bromide", 36, 0.82), ("HI", "hydrogen iodide", 54, 0.44))
assert [deg(celsius(n)) for _, n, *_ in THREE] == ["$-$85 °C", "$-$67 °C", "$-$35 °C"]


@figure("s14-09-ends-lose-against-size", size=(FULL, 2.55), panels=2, kind="graph",
        alt="Two graphs with three columns for HCl, HBr and HI, with 18, 36 and 54 electrons. (a) The dipole moment falls: 1.08, 0.82 and 0.44 D. (b) The columns for the boiling "
            "point stand on the lowest temperature, -273 °C, and climb: -85, -67 and -35 °C.")
def ends(a, b):
    for c, words, low, high, colour in ((a, "the ends get weaker", 0, 1.3, PULL), (b, "the boiling point climbs", -273.15, 10, MARK)):
        c.caption = words
        c.fixed = 1.0
        c.view(0, 6.4, 0, 5.4)
        f = ph.Frame(c, (0, 3), (low, high), box=(1.3, 1.3, 6.1, 5.2))
        for t in ((0, 0.5, 1.0) if low == 0 else (-250, -200, -150, -100, -50, 0)):
            c.segment(f(0, t), f(3, t), color="light", width=0.6)
            c.text(f(0, t), f"{t:g} D" if low == 0 else deg(t), pos="left", size="small")
        c.segment(f(0, low), f(3, low), width=1.0)
        for k, (formula, name, electrons, moment) in enumerate(THREE):
            v = moment if low == 0 else celsius(name)
            p, q = f(k + 0.24, low), f(k + 0.76, v)
            c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(colour, 0.6), color=colour, width=0.9)
            x = (p[0] + q[0]) / 2
            c.text((x, q[1] + 0.27), f"{v:.2f}" if low == 0 else deg(v, False), color=colour, size="small")
            c.text((x, 0.92), r"\strut " + formula)
            c.text((x, 0.42), f"{electrons} e$^-$", size="small")
