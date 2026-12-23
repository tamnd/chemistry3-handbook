"""A2, Chapter 7, fig:shi-cloud. The current in the cloud round a proton, and its small field against the large one."""

from _a2_07 import ALIEN, CLOUD, FIELD, FULL, STRUT, figure, math, page, proton_in_cloud


@figure("a2-07-cloud-against-field", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Long arrows go up, the field of the magnet. In the middle a proton sits in a round cloud. A flat loop with arrow heads goes "
            "round the cloud, the current. A short arrow at the proton points down, the field of the current. To the right the long "
            "arrow and the short arrow stand side by side, and a slightly shorter arrow is what the nucleus feels.")
def cloud(c):
    page(c, FULL, 2.7)
    for x in (0.5, 1.6, 6.1, 7.2):
        c.arrow((x, 0.75), (x, 6.0), color=FIELD, width=1.3)
    proton_in_cloud(c, 3.85, 3.4, 1.55, 0.8)
    loop = lambda a: (3.85 + 1.9 * math.cos(math.radians(a)), 3.4 + 0.5 * math.sin(math.radians(a)))
    c.path([loop(a) for a in range(40, -221, -5)], color=CLOUD, width=1.6)
    c.path([loop(a) for a in range(140, 39, -5)], color=CLOUD, width=1.0, dash="dashed")
    c.arrow(loop(-48), loop(-60), color=CLOUD, width=1.6)              # clockwise from above, so its field points down
    c.arrow((3.85, 3.2), (3.85, 2.2), color=ALIEN, width=2.0)
    c.text((3.85, 6.0), STRUT + "current in the cloud", color=CLOUD)
    c.segment((3.0, 5.7), (2.55, 3.85), color=CLOUD, width=0.6)
    c.text((3.85, 1.3), STRUT + "field of the cloud", color=ALIEN)
    c.text((3.85, 0.3), STRUT + "field of the magnet", color=FIELD)
    c.segment((8.0, 0.75), (8.0, 6.0), color="muted", width=0.6)
    c.arrow((9.2, 0.75), (9.2, 5.6), color=FIELD, width=2.2)
    c.arrow((10.9, 5.6), (10.9, 4.6), color=ALIEN, width=2.2)
    c.arrow((12.6, 0.75), (12.6, 4.6), color="ink", width=2.2)
    c.segment((9.2, 5.6), (10.9, 5.6), color="muted", width=0.6, dash="dotted")
    c.segment((10.9, 4.6), (12.6, 4.6), color="muted", width=0.6, dash="dotted")
    for x, a, b, ink in ((9.2, "magnet", "$B_{0}$", FIELD), (10.9, "cloud", r"$\sigma B_{0}$", ALIEN), (12.6, "nucleus", "$B$", "ink")):
        c.text((x, 0.35), STRUT + a, color=ink)
        c.text((x, 6.2), STRUT + b, color=ink)
