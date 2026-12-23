"""S13, Chapter 11, fig:fam-iron-against-sodium. A soft metal of group 1 beside a metal from the middle of the table."""

from _s13 import page
from _s13_11 import NEUTRON, SOFT, card, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TWO = (("Na", "sodium", SOFT), ("Fe", "iron", NEUTRON))


@figure("s13-11-iron-against-sodium", size=(FULL, 2.35), kind="graph",
        alt="Two bar charts and a box. The density of sodium is 0.97 and that of iron 7.88 grams for each cubic centimetre. Sodium melts at 98 and iron at 1536 degrees Celsius. The box says: with water, sodium takes seconds and iron takes days.")
def two(c):
    page(c, FULL, 2.35)
    for x0, name, unit, top, ticks, get, digits in ((1.2, r"\text{density}", r"\text{g/cm³}", 9.6, (0, 4, 8), lambda s: card(s).density, 2), (6.0, r"\text{melting point}", r"\mathrm{^\circ C}", 1900, (0, 500, 1000, 1500), lambda s: card(s).melting, 0)):
        f = ph.Frame(c, (0.3, 2.7), (0, top), box=(x0, 0.9, x0 + 3.3, 5.0))
        f.axes("", name, "", unit, xticks=(1, 2), xticklabels=[r"\text{sodium}", r"\text{iron}"], yticks=ticks, grid=True)
        for k, (s, _, colour) in enumerate(TWO, 1):
            v = get(s)
            c.path([f(k - 0.27, 0), f(k + 0.27, 0), f(k + 0.27, v), f(k - 0.27, v)], closed=True, color="ink", width=0.8, fill=tint(colour, 0.45))
            c.label(f(k, v), f"{v:.{digits}f}", pos="above", size="footnotesize", gap=3, tick=True)
    c.text((11.8, 5.35), "with water", pos="center")
    for y, name, words, colour in ((3.3, "sodium", "seconds", SOFT), (1.5, "iron", "days, with air", NEUTRON)):
        c.rounded_rect(10.2, y, 13.4, y + 1.45, 0.1, color=colour, width=1.0, fill=tint(colour, 0.85))
        c.text((11.8, y + 0.95), name, pos="center", size="footnotesize", color="mutedtext")
        c.text((11.8, y + 0.45), words, pos="center")
