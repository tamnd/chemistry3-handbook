"""E3, Chapter 9, fig:nos-fat. The share of an odorant that is left in the air when the drink has fat in it."""

from _e3_09 import COLD, FULL, GREY, HOT, NERVE, SMELL, figure, graph, np, page, words

ODORANTS = (("diacetyl", 0.046, NERVE, "solid", (7.2, 97)), ("hexanal", 60, SMELL, "solid", (5.6, 32)), ("linalool", 930, HOT, "dashed", (4.5, 10.5)), ("limonene", 37000, COLD, "dotted", (8.2, 7.0)))


def left(k, fat):
    """The share in the air for the partition coefficient k and the volume share fat."""
    return 1 / (1 - fat + k * fat)


@figure("e3-09-fat-holds-it-back", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Four curves against the fat in percent of the volume. Diacetyl stays near 100 percent and rises a little. Hexanal falls to "
            "one third at 3.5 percent of fat. Linalool falls to three percent. Limonene is on the axis from the start.")
def fat(c):
    page(c, FULL, 2.75)
    f = graph(c, (0, 10), (0, 120), (1.4, 1.25, 13.0, 6.25), [0, 2, 4, 6, 8, 10], [0, 20, 40, 60, 80, 100], r"fat in \% of the volume", r"left in the air, in \% (model)")
    assert [round(100 * left(k, 0.035)) for _, k, *_ in ODORANTS] == [103, 33, 3, 0]
    xs = np.concatenate([np.linspace(0, 0.3, 160), np.linspace(0.3, 10, 160)])
    for name, k, color, dash, at in ODORANTS:
        f.trace(xs, [100 * left(k, x / 100) for x in xs], color, 2.0, dash)
        words(c, *f.P(at), name, color=color)
    y = f.P((0, 0))[1]
    x = f.P((3.5, 0))[0]
    c.segment((x, y), (x, y + 4.8), color=GREY, width=0.9, dash="dashed")
    words(c, x + 0.15, y + 3.1, r"full milk, 3.5 \%", "right", "mutedtext")
