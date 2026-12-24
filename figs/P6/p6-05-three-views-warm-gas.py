"""P6, Chapter 5, fig:stp-three-views. A heater in a vessel, three motions, and three sums that are multiplied."""

from _p6_05 import (ENERGY, FULL, GREY, MANY, SMALL, STORE, WAY, arrow, card, page, places, rect, spin_arrow, tint, two_atoms,
                    words)

from chb.figlib import figure


@figure("p6-05-three-views-warm-gas", size=(FULL, 2.9), kind="three-views",
        alt="Three views. What you measure: a closed vessel with a heater wire, 1000 joules in, and a thermometer that rises "
            "by 48 kelvin for one mole of nitrogen. What the molecules do: three molecules of two atoms, one flies, one turns, "
            "one shakes. What you compute: three sums, for flying, turning and shaking, multiplied with each other.")
def f(c):
    page(c, FULL, 2.9)
    for x, a, b in ((2.15, "what you measure", "energy in, degrees up"), (6.6, "what the molecules do", "three motions"),
                    (11.1, "what you compute", "one product")):
        words(c, x, 7.0, a)
        words(c, x, 6.57, b, size=SMALL, color=GREY)
    for x in (4.35, 8.85):
        c.segment((x, 0.3), (x, 7.1), color=GREY, width=0.5)
    # the vessel with one mole of nitrogen
    rect(c, 0.6, 1.4, 3.7, 5.0, width=1.4)
    for p in places(4, 9, 0.9, 2.3, 2.8, 4.75, 0.5):
        two_atoms(c, *p, "N", "N", turn=57 * p[0] + 80 * p[1], r=0.11, show="none")
    c.path([(0.2, 1.75), (1.1, 1.75), (1.25, 2.0), (1.5, 1.5), (1.75, 2.0), (2.0, 1.5), (2.25, 2.0), (2.4, 1.75), (2.9, 1.75),
            (2.9, 0.95)], color=ENERGY, width=1.3)
    rect(c, 3.02, 2.6, 3.14, 5.75, color="ink", fill="#FFFFFF", k=0.0, width=0.8)
    rect(c, 3.02, 2.6, 3.14, 4.6, color=ENERGY, fill=ENERGY, k=0.2, width=0.5)
    words(c, 1.75, 0.95, "1000 J in", color=ENERGY)
    words(c, 2.85, 5.5, "48 K up", color=ENERGY, pos="left")
    assert round(1000 / 20.81) == 48
    # three motions
    y1, y2, y3 = 5.3, 3.4, 1.4
    two_atoms(c, 5.35, y1, "N", "N", turn=35)
    arrow(c, (5.95, y1), (7.0, y1 + 0.25), color=WAY, width=1.5)
    words(c, 7.15, y1, "flying", pos="right", color=WAY)
    two_atoms(c, 5.55, y2, "N", "N", turn=20)
    spin_arrow(c, 5.55, y2, 0.72, 50, 165, color=MANY, width=1.5)
    spin_arrow(c, 5.55, y2, 0.72, 230, 345, color=MANY, width=1.5)
    words(c, 7.0, y2, "turning", pos="right", color=MANY)
    two_atoms(c, 5.55, y3, "N", "N")
    arrow(c, (6.12, y3), (6.6, y3), color=ENERGY, width=1.5)
    arrow(c, (4.98, y3), (4.5, y3), color=ENERGY, width=1.5)
    words(c, 7.0, y3, "shaking", pos="right", color=ENERGY)
    # three sums
    for y, s, color in ((y1, r"$q_\mathrm{tr}$", WAY), (y2, r"$q_\mathrm{rot}$", MANY), (y3, r"$q_\mathrm{vib}$", ENERGY)):
        card(c, 9.4, y - 0.42, 11.0, y + 0.42, s, color=color)
        arrow(c, (11.1, y), (11.75, y2 + 0.35 * (y - y2) / 1.9), color=STORE)
    for y in (0.5 * (y1 + y2), 0.5 * (y2 + y3)):
        words(c, 10.2, y, r"$\times$")
    c.circle((12.4, y2), 0.55, color=STORE, width=1.2, fill=tint(STORE, 0.88))
    words(c, 12.4, y2, "$q$")
