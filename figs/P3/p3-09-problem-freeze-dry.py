"""P3, Chapter 9, fig:ice-problem-dry. A chamber for drying in the cold: a frozen block, a colder plate and a pump."""

from _p3_09 import GAS, HEAT, ICE, SOLID, STEAM, STEEL, page, rect, words

from chb.figlib import WIDE, figure


@figure("p3-09-problem-freeze-dry", size=(WIDE, 2.7), aspect="auto", kind="apparatus",
        alt="A closed steel chamber. At the left a frozen brown block at minus 20 degrees lies on a shelf with a small heater under it. Arrows go through the thin vapour to a colder plate at minus 50 degrees at the right, which has a coat of ice. A pipe goes to a pump.")
def chamber(c):
    page(c, WIDE, 2.7)
    rect(c, 0.3, 1.3, 7.9, 6.0, STEEL, "ink", 1.0)
    rect(c, 0.55, 1.55, 7.65, 5.75, GAS, "ink", 0.7)
    rect(c, 1.0, 2.2, 3.6, 2.4, "#6B7280", "ink", 0.7)
    rect(c, 1.15, 2.4, 3.45, 3.4, "#8B6B4F", "ink", 0.9)
    words(c, 2.3, 2.9, "frozen coffee", "white", size="footnotesize")
    c.path([(1.2 + 0.2 * k, 1.85 + 0.13 * (k % 2)) for k in range(12)], color=HEAT, width=1.8)
    rect(c, 6.7, 2.0, 7.0, 5.3, "#6B7280", "ink", 0.8)
    c.path([(6.7, 2.0), (6.42, 2.4), (6.35, 3.4), (6.45, 4.6), (6.7, 5.3)], closed=True, fill=SOLID, color=ICE, width=1.0, smooth=False)
    for y0, y1, x0 in ((3.75, 4.9, 2.5), (3.6, 4.1, 3.1), (3.0, 3.1, 3.7)):
        c.path([(x0, y0), ((x0 + 6.2) / 2, y1), (6.15, y1)], color=STEAM, width=1.6, smooth=True, arrow="->")
    words(c, 4.7, 2.55, "vapour", STEAM)
    words(c, 1.6, 3.65, r"$-20$ °C", ICE)
    words(c, 5.35, 5.35, r"$-50$ °C", ICE)
    rect(c, 7.9, 1.85, 9.0, 2.25, STEEL, "ink", 0.8)
    c.circle((9.65, 2.05), 0.68, n=60, fill="#E5E7EB", color="ink", width=1.2)
    words(c, 9.65, 2.05, "pump", size="small")
    words(c, 2.3, 0.75, "a little heat", HEAT, size="small")
    words(c, 6.9, 0.75, "cold plate with ice", ICE, size="small")
    c.segment((2.3, 1.0), (2.3, 1.75), color=HEAT, width=0.7)
    c.segment((6.85, 1.0), (6.85, 1.95), color=ICE, width=0.7)
