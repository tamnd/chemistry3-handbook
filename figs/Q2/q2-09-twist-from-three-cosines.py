"""Q2, Chapter 9, fig:spr-three-cosines. One hill, two hills and three hills in half a turn each way, and their sum."""

from _q2_09 import FIELD, FULL, GRADIENT, GREY, HEIGHTS, HYBRID, SMALL, graph, page, through, twist, words

from chb.figlib import figure


@figure("q2-09-twist-from-three-cosines", size=(FULL, 2.9), kind="graph",
        alt="Four curves against the angle of twist from 0 to 360 degrees. The first has one hill of height 8.2 at 0 degrees. The second "
            "goes down to minus 4.7 at 90 and 270 degrees. The third has hills of 12.2 at 0, 120 and 240. The strong line is their "
            "sum: 20.4 at 0, 2.1 near 68, 10.7 at 120 and zero at 180 degrees, and the same way back.")
def fig(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.2, 1.35, 10.3, 6.5), (0, 360), (-6, 22), range(0, 361, 60), (-5, 0, 5, 10, 15, 20), "angle of twist / degree", "energy / (kJ/mol)", xat=-6)
    c.segment(f(0, 0), f(360, 0), color=GREY, width=0.6)
    total = [(a, twist(a, HEIGHTS)) for a in range(0, 361, 3)]
    assert [round(twist(a, HEIGHTS), 1) for a in (0, 68, 120, 180)] == [20.4, 2.1, 10.7, 0.0], [twist(a, HEIGHTS) for a in (0, 68, 120, 180)]
    looks = ((GREY, "solid", "one hill"), (HYBRID, "dashed", "two hills, upside down"), (GRADIENT, "dash dot", "three hills"))
    for i, (hue, dash, name) in enumerate(looks):
        only = [v if j == i else 0 for j, v in enumerate(HEIGHTS)]
        through(c, f, [(a, twist(a, only)) for a in range(0, 361, 3)], color=hue, width=1.3, dash=dash)
        y = 4.6 - 1.05 * i
        c.segment((10.55, y), (11.15, y), color=hue, width=1.4, dash=dash)
        words(c, 11.25, y, f"$V_{i + 1}$", pos="right", color=hue)
        words(c, 10.55, y - 0.42, name.split(",")[0], pos="right", color=hue, size=SMALL)
    through(c, f, total, width=2.2)
    c.segment((10.55, 5.65), (11.15, 5.65), color=FIELD, width=2.2)
    words(c, 11.25, 5.65, "the sum", pos="right", color=FIELD)
