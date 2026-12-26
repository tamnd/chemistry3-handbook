"""I2, Chapter 3, fig:cis-prism-bridges. Three blades on a prism in two ways, each with a mirror plane."""

from _i2_03 import BACK, LEFT, bow, page, panel, prism, tint

from chb.figlib import FULL, figure

PLANE = tint("#0F766E", 0.72)


def mean(p, q, t=0.5):
    return p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])


@figure("i2-03-prism-with-three-bridges", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Two prisms with a cobalt in the middle and three blades. In the left one each blade joins a corner to the corner below it, and a flat "
            "plane cuts the prism halfway up. In the right one one blade is upright and the two others lie on the two triangles, and an upright "
            "plane goes through the upright blade. Each plane is a mirror of its drawing.")
def prism_with_three_bridges(c):
    page(c, FULL, 2.6)
    for k, pairs in enumerate((((0, 3), (1, 4), (2, 5)), ((0, 3), (1, 2), (4, 5)))):
        x, y = 3.3 + 6.66 * k, 3.65
        panel(c, x - 3.17, 0.1, x + 3.37, 6.5)
        s = 1.35
        at = prism(c, x, y, "Co", ["N"] * 6, s=s, r=0.3)
        if k == 0:
            low = [mean(at[i], at[i + 3]) for i in range(3)]
            m = (sum(p[0] for p in low) / 3, sum(p[1] for p in low) / 3)
            zone = [mean(m, p, 1.5) for p in low]
        else:
            top, bottom = mean(at[1], at[2]), mean(at[4], at[5])
            zone = [mean(top, at[0], 1.25), mean(at[0], top, 1.3), mean(at[3], bottom, 1.3), mean(bottom, at[3], 1.25)]
            zone = [(zone[0][0], zone[0][1] + 0.35), (zone[1][0], zone[1][1] + 0.35), (zone[2][0], zone[2][1] - 0.35), (zone[3][0], zone[3][1] - 0.35)]
        c.polygon(zone, fill=PLANE, color="accent", width=0.8, layer=BACK)
        for p, q in pairs:
            bow(c, at[p], at[q], (x, y), out=0.3, colour=LEFT, a=0.3, b=0.3, width=2.6)
        c.text((x + 0.1, 0.5), r"\strut the green plane is a mirror", gap=0, color="mutedtext")
