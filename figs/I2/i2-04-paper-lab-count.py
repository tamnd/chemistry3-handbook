"""I2, Chapter 4, fig:cfs-paper-count. One turn of the clover leaf on the sheet: four hits, and none."""

from _i2_04 import AIMS, BETWEEN, RING, charge, cloud, page

from chb.figlib import FULL, figure


@figure("i2-04-paper-lab-count", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Two sheets with four charges on two crossed lines. On the left sheet the four lobes of the clover leaf point at the four charges: four hits. On the "
            "right sheet the leaf is turned by an eighth of a turn and its lobes lie between the charges: no hit.")
def paper_lab_count(c):
    page(c, FULL, 2.05)
    for x, name, hue, one, two in ((3.5, "x2-y2", AIMS, "on the lines", "4 hits"), (10.0, "xy", BETWEEN, "between the lines", "no hit")):
        o = (x, 2.95)
        for u, v in ((1, 0), (0, 1)):
            c.segment((o[0] - 1.9 * u, o[1] - 1.9 * v), (o[0] + 1.9 * u, o[1] + 1.9 * v), color="muted", width=0.8)
        cloud(c, o, name, 1.35, turn=-90, tilt=90, axes=0, metal=0.05)
        for p in RING:
            charge(c, (o[0] + 1.7 * p[0], o[1] + 1.7 * p[1]), 0.22)
        c.text((x, 0.65), r"\strut " + one, gap=0, color="muted")
        c.text((x, 0.22), r"\strut " + two, gap=0, color=hue)
    c.arrow((6.2, 3.2), (7.3, 3.2), color="muted", width=1.0)
    c.text((6.75, 2.75), "an eighth of a turn", gap=0, color="muted")
