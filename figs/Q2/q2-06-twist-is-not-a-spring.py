"""Q2, Chapter 6, fig:ens-twist. The energy of ethane while one methyl group turns, and the parabola of the formula."""

from _q2_06 import FULL, GREY, MEASURED, SHAKE, SMALL, TURN, cos, figure, graph, num, page, radians, words

H = 3.0
V3 = 1024 * num.WAVE                                     # kJ/mol, the measured barrier in refs/cccbdbethane2022.yaml
B = 10.725                                               # 1/cm, from the places of the hydrogens
assert f"{V3:.2f}" == "12.25"


@figure("q2-06-twist-is-not-a-spring", size=(FULL, H), kind="graph",
        alt="The energy of ethane against the angle of one methyl group, from 0 to 360 degrees. A wave with three equal valleys at 60, 180 and 300 degrees and humps of 12.2 kilojoules per mole. A "
            "parabola touches the bottom of the valley at 180 degrees and leaves the picture at the top. Thin lines in each valley show the lowest levels; the parabola has them in one valley only.")
def f(c):
    page(c, H)
    g = graph(c, (1.3, 1.4, 12.9, 6.5), (0, 360), (0, 16), [0, 60, 120, 180, 240, 300, 360], [0, 4, 8, 12, 16],
              "angle between the two methyl groups in degrees", r"$E$ in kJ/mol")
    c.path([g(a, V3 / 2 * (1 + cos(radians(3 * a)))) for a in range(0, 361, 3)], color=TURN, width=2.0)
    c.path([g(a, V3 / 2 * 4.5 * radians(a - 180) ** 2) for a in range(180 - 43, 180 + 44)], color=SHAKE, width=1.4, dash="dashed")
    e = num.in_a_well(1024, B, levels=True) * num.WAVE
    seen = [e[0], e[3]]
    assert abs((e[3] - e[0]) / num.WAVE - 288) < 1
    for v in seen:
        half = [a for a in range(0, 61) if V3 / 2 * (1 - cos(radians(3 * a))) <= v][-1]
        for m in (60, 180, 300):
            c.segment(g(m - half, v), g(m + half, v), color=GREY, width=1.0)
    words(c, *g(120, 13.3), "12.2", size=SMALL, color=TURN)
    words(c, *g(235, 14.6), "the parabola", pos="right", color=SHAKE)
    words(c, *g(258, 8.2), "the twist", pos="right", color=TURN)
    words(c, *g(60, 6.2), "two levels", size=SMALL, color=GREY)
