"""T2, Chapter 7, fig:hxr-four-streams. Four streams of a plant on one scale of temperature."""

from _t2_07 import COLD, FOUR, FULL, HEAT, deg, figure, graph, page, tint, words


@figure("t2-07-four-streams", size=(FULL, 3.1), kind="graph",
        alt="Four arrows on a scale from 0 to 200 degrees. H1 falls from 180 to 60 and H2 from 150 to 30. C1 climbs from 20 to 135 and C2 from 80 to 140. "
            "C2 is the widest arrow with 4 kilowatts per kelvin, then H1 with 3, C1 with 2 and H2 with 1.5.")
def views(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.7, 1.2, 12.9, 6.7), (0, 4), (0, 200), [], [0, 50, 100, 150, 200], "", "°C")
    need = {"H1": "gives 360 kW", "H2": "gives 180 kW", "C1": "needs 230 kW", "C2": "needs 240 kW"}
    for i, (name, (a, b, k)) in enumerate(FOUR.items()):
        ink = HEAT if a > b else COLD
        x = g(i + 0.35, 0)[0]
        w, s = 0.13 * k, -1 if a > b else 1
        ya, yb = g(0, a)[1], g(0, b)[1]
        c.polygon([(x - w, ya), (x + w, ya), (x + w, yb - 0.45 * s), (x + w + 0.18, yb - 0.45 * s), (x, yb), (x - w - 0.18, yb - 0.45 * s), (x - w, yb - 0.45 * s)],
                  fill=tint(ink, 0.55), color=ink, width=1.0)
        words(c, x + w + 0.25, ya, deg(a), pos="right", colour=ink)
        words(c, x + w + 0.25, yb, deg(b), pos="right", colour=ink)
        words(c, x + w + 0.25, (ya + yb) / 2, [f"{k:g}", "kW/K"], pos="right", colour="mutedtext")
        words(c, x + 0.55, 0.75, name)
        words(c, x + 0.55, 0.3, need[name], colour="mutedtext")
