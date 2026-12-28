"""M2, Chapter 7, fig:rtb-three-views. A band for the eye, as a row of orbitals, and on paper."""

from _m2_bands import (
    BAND,
    COPPER,
    FULL,
    band,
    beads,
    figure,
    k_frame,
    math,
    np,
    page,
    say,
    tint,
)


@figure("m2-07-three-views-a-band", size=(FULL, 2.6), kind="three-views",
        alt="Three pictures. For the eye: a coil of copper wire. The atoms: a row of round orbitals that touch, all with a plus. On paper: a curve that starts low at k "
            "equal to 0 and climbs to a high point at pi over a, with the formula E equals alpha plus 2 beta cos ka.")
def views(c):
    page(c, FULL, 2.6)
    for x in (4.25, 8.75):
        c.segment((x, 0.35), (x, 6.2), color="muted", width=0.6)
    say(c, 2.05, 6.0, "for the eye")
    say(c, 6.5, 6.0, "the atoms")
    say(c, 11.1, 6.0, "on paper")
    t = np.linspace(0, 1, 300)
    for r, w in ((0.0, 5.2), (0.0, 3.6)):
        ink = COPPER if w > 4 else tint(COPPER, 0.45)
        c.path([(0.75 + 2.4 * u + 0.45 * np.cos(2 * np.pi * 7 * u) - 0.1, 3.25 + 1.05 * np.sin(2 * np.pi * 7 * u) + r) for u in t], color=ink, width=w)
    say(c, 2.05, 0.75, "a coil of copper wire")
    beads(c, 5.0, 3.25, [1] * 5, step=0.76, r=0.42)
    c.path([(5.76, 2.55), (6.52, 2.55)], color="ink", width=0.8, arrow="<->")
    c.label((6.14, 2.5), "a", pos="below", gap=2)
    say(c, 6.5, 1.17, "one orbital on each atom,", "linked to its neighbours")
    f = k_frame(c, (9.6, 1.65, 12.6, 5.0))
    c.path([f(v, band(v)) for v in np.linspace(0, math.pi, 80)], color=BAND, width=2.0)
    c.label((9.55, 5.2), "E", pos="left", gap=3)
    c.label((11.1, 0.5), r"E = \alpha + 2\beta\cos ka", pos="center")
