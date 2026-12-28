"""M2, Chapter 14, fig:flp-three-views. Quartz for the eye, as tetrahedra that turned, and on paper."""

from _m2_14 import (
    COLD,
    FULL,
    HOT,
    arrow,
    figure,
    page,
    quartz,
    say,
    slabs,
    tetrahedra,
    tint,
)


def rock(c, x, y, s):
    """A crystal of quartz: a six-sided column with a point."""
    ice = "#7FA6C9"
    foot, top = y - 1.25 * s, y + 0.55 * s
    xs = [x - 0.62 * s, x - 0.3 * s, x + 0.34 * s, x + 0.62 * s]
    tip = (x + 0.04 * s, y + 1.35 * s)
    down, up = [0.12 * s, -0.05 * s, -0.05 * s, 0.12 * s], [0.1 * s, -0.06 * s, -0.06 * s, 0.1 * s]
    for i, t in enumerate((0.62, 0.86, 0.5)):
        a, b = i, i + 1
        c.polygon([(xs[a], foot + down[a]), (xs[b], foot + down[b]), (xs[b], top + up[b]), (xs[a], top + up[a])], color="ink", width=0.8, fill=tint(ice, t))
        c.polygon([(xs[a], top + up[a]), (xs[b], top + up[b]), tip], color="ink", width=0.8, fill=tint(ice, (0.5, 0.74, 0.36)[i]))
    for k in (0.2, 0.33, 0.62, 0.7):
        v = foot + k * (top - foot)
        c.segment((xs[1] + 0.05, v), (xs[2] - 0.05, v), color=tint("#1F2937", 0.6), width=0.4)


@figure("m2-14-three-views-quartz", size=(FULL, 2.8), kind="three-views",
        alt="Three pictures of quartz. For the eye: a clear six-sided crystal with a point. The atoms: two rings of tetrahedra seen along the main axis, one in which the tetrahedra lean, "
            "one in which they stand straight. On paper: the formula of quartz twice, cold and hot, with a double arrow and 573 degrees Celsius.")
def views(c):
    page(c, FULL, 2.8)
    for x in (3.0, 9.55):
        c.segment((x, 0.35), (x, 6.7), color="muted", width=0.6)
    say(c, 1.5, 6.5, "for the eye")
    say(c, 6.3, 6.5, "the atoms")
    say(c, 11.5, 6.5, "on paper")
    rock(c, 1.5, 3.55, 1.5)
    say(c, 1.5, 0.75, "a clear stone")
    for x, t, ink in ((4.65, 298, COLD), (7.95, 1000, HOT)):
        slabs(c, tetrahedra(quartz(t), reach=5.2), (x, 3.75), 0.235, ink)
    say(c, 4.65, 1.6, "cold", color=COLD)
    say(c, 7.95, 1.6, "hot", color=HOT)
    say(c, 6.3, 0.75, "each tetrahedron turned a little")
    say(c, 11.5, 5.2, r"$\mathrm{SiO_2}$, cold form", color=COLD)
    arrow(c, (11.3, 3.2), (11.3, 4.7))
    arrow(c, (11.7, 4.7), (11.7, 3.2))
    say(c, 12.0, 3.95, "573 °C", pos="right")
    say(c, 11.5, 2.7, r"$\mathrm{SiO_2}$, hot form", color=HOT)
    say(c, 11.5, 1.17, "one formula,", "two solids")
