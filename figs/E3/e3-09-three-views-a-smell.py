"""E3, Chapter 9, fig:nos-three-views. The smell of cut grass as you notice it, as the molecules do it and as we write it."""

from _e3_09 import (
    FULL,
    GREY,
    SMELL,
    SUGAR,
    atom,
    ball,
    figure,
    math,
    molecules,
    page,
    panel,
    pocket,
    smooth,
    table,
    wall,
    words,
)


@figure("e3-09-three-views-a-smell", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Three panels. Left, blades of cut grass with waves of a smell. In the middle, small balls go from a blade through the "
            "air to a protein with a pocket. Right, the structure of hexanal, the rule for its share in the air and its threshold.")
def three_views(c):
    page(c, FULL, 2.7)
    for k, name in enumerate(("what you notice", "what the molecules do", "how we write it")):
        a, b = ((0.15, 3.65), (3.95, 8.75), (9.05, 13.3))[k]
        panel(c, a, 0.2, b, 6.05)
        words(c, (a + b) / 2, 6.42, name)
    for x, lean, high in ((0.9, -0.05, 1.5), (1.25, 0.1, 1.9), (1.65, -0.1, 1.7), (2.0, 0.12, 2.0), (2.4, -0.05, 1.8), (2.75, 0.1, 1.6)):
        c.polygon([(x - 0.13, 1.25), (x + 0.13, 1.25), (x + 0.09 + lean, 1.25 + high), (x - 0.09 + lean, 1.13 + high)], fill="#86B75E", color="#3F6212", width=1.0)
    for s in (-0.6, 0.0, 0.6):
        c.path([(1.9 + s + 0.09 * math.sin(6 * t / 10), 3.75 + 0.1 * t) for t in range(13)], color=GREY, width=1.2)
    words(c, 1.9, 0.7, "cut grass")
    c.path([(3.95, 1.75), (4.4, 1.6), (4.85, 1.3)], color="#3F6212", width=2.6)
    for x, y in ((4.4, 2.0), (4.8, 1.75), (4.75, 2.55), (5.2, 3.0), (5.35, 2.2), (5.75, 3.55), (6.1, 3.75)):
        ball(c, x, y)
    c.path(smooth([(6.25, 4.0), (6.75, 4.4), (7.2, 4.45), (7.45, 4.15)]), color=SMELL, width=1.4, arrow="->")
    wall(c, 6.15, 8.65, 3.0, 0.45, gaps=((6.95, 8.05),))
    x, y = pocket(c, 7.5, 3.0, 0.45, 1.1, SUGAR)
    ball(c, x, y, 0.13)
    words(c, 7.6, 5.1, "a pocket")
    words(c, 7.45, 2.2, "nerve cell", color="mutedtext")
    words(c, 6.35, 0.7, "a few reach the nose")
    molecules.skeletal(c, molecules.structure("structures/hexanal.yaml"), at=(9.8, 4.9), bond=0.52)
    atom(c, 11.17, 3.85, r"C_6H_{12}O")
    atom(c, 11.17, 2.75, r"c_{air} = K_{aw} c_{water}")
    words(c, 11.17, 1.55, "least amount noticed", color="mutedtext")
    threshold = next(r["threshold"] for r in table("peanut-oil") if r["name"] == "hexanal")
    words(c, 11.17, 0.95, f"{threshold:.2f} mg/L in water")
