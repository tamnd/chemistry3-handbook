"""P3, Chapter 11, fig:osm-history. The number of particles from ice and from the current, after Arrhenius 1887."""

from _p3_11 import BLUE, HEAT, page, words

from chb.figlib import WIDE, figure

ROWS = [("cane sugar", 1.00, 1.00), ("acetic acid", 1.03, 1.01), ("potassium chloride", 1.82, 1.86), ("sodium chloride", 1.90, 1.82), ("calcium chloride", 2.70, 2.50), ("barium chloride", 2.63, 2.54), ("magnesium sulfate", 1.04, 1.40)]


@figure("p3-11-two-ways-to-count", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="For seven substances the number of particles from one unit, by the freezing point and by the electric current. Cane sugar 1.00 and 1.00, acetic acid 1.03 and 1.01, potassium chloride 1.82 and 1.86, sodium chloride 1.90 and 1.82, calcium chloride 2.70 and 2.50, barium chloride 2.63 and 2.54, magnesium sulfate 1.04 and 1.40.")
def two(c):
    page(c, WIDE, 2.9)
    def x(i):
        return 4.1 + (i - 0.9) * 2.9
    for k in range(5):
        i = 1 + 0.5 * k
        c.segment((x(i), 1.2), (x(i), 6.2), color="light", width=0.7)
        words(c, x(i), 0.92, f"{i:.1f}", "mutedtext", size="footnotesize")
    words(c, x(2), 0.4, "particles from one unit", "mutedtext")
    for k, (name, ice, current) in enumerate(ROWS):
        y = 5.85 - 0.7 * k
        words(c, 3.95, y, name, pos="left")
        c.segment((x(ice), y), (x(current), y), color="muted", width=1.2)
        c.circle((x(ice), y), 0.13, n=30, fill=BLUE, color="ink", width=0.6)
        c.path([(x(current) - 0.13, y), (x(current), y + 0.15), (x(current) + 0.13, y), (x(current), y - 0.15)], closed=True, fill="white", color=HEAT, width=1.4)
    c.circle((4.4, 6.85), 0.13, n=30, fill=BLUE, color="ink", width=0.6)
    words(c, 4.62, 6.85, "from the ice", "ink", pos="right")
    c.path([(7.27, 6.85), (7.4, 7.0), (7.53, 6.85), (7.4, 6.7)], closed=True, fill="white", color=HEAT, width=1.4)
    words(c, 7.65, 6.85, "from the current", HEAT, pos="right")
