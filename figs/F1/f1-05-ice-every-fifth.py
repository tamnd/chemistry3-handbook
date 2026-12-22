"""F1, Chapter 5, fig:are-lab-every-fifth. What each wide strip misses, for the heat and for the entropy."""

from _f1_05 import CURVE, GAP, TABLE, TABLE_S, slanted

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-ice-every-fifth", size=(WIDE, 2.7), kind="graph",
        alt="Pairs of bars for the five strips of 50 kelvin. For the heat the first two bars are 0.23 and 0.14 percent of the whole. "
            "For the entropy they are 2.3 and 0.13 percent. In the last three strips all bars are smaller than 0.05 percent.")
def ice_every_fifth(c):
    f = ph.Frame(c, (0, 5), (0, 2.6), box=(0, 0, 11.6, 5.6))
    f.axes("", "", "", "", xticks=(0.5, 1.5, 2.5, 3.5, 4.5), xticklabels=tuple(f"\\text{{{a} to {a + 50}}}" for a in (20, 70, 120, 170, 220)),
           yticks=(0, 0.5, 1, 1.5, 2, 2.5), over=0.3)
    for tab, hue, dx in ((TABLE, CURVE, -0.27), (TABLE_S, GAP, 0.03)):
        whole = slanted(tab[:26])
        miss = [100 * (slanted(tab[5 * i:5 * i + 6]) - slanted([tab[5 * i], tab[5 * i + 5]])) / whole for i in range(5)]
        assert all(abs(m) < 0.05 for m in miss[2:]) and round(miss[0], 1) == (0.2 if tab is TABLE else 2.3)
        for i, m in enumerate(miss):
            (x0, y0), (x1, y1) = f(i + 0.5 + dx, 0), f(i + 0.5 + dx + 0.24, m)
            c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(hue, 0.3), color=hue, width=0.6)
            if i == 0:
                c.text(((x0 + x1) / 2, y1), f"{m:.1f}", pos="above", color=hue, gap=2)
    c.text(f(1.62, 1.75), "heat", pos="right", color=CURVE, gap=0)
    c.text(f(1.62, 1.25), "entropy", pos="right", color=GAP, gap=0)
    c.text((0.1, 6.2), "missing (percent of the whole)", pos="right", gap=0)
    c.text((11.6, -1.25), "strip (K)", pos="left", gap=0)
