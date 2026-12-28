"""T2, Chapter 7, fig:hxr-three-resistances. The fall of temperature through two films and a steel plate."""

from _t2_07 import BACK, COLD, CONDUCTIVITY, FULL, HEAT, STEEL, figure, page, rect, says, words


@figure("t2-07-three-resistances", size=(FULL, 3.1), kind="drawing",
        alt="A cut through a steel plate with a film of fluid on each side. A red line starts flat in the hot stream, falls through the hot film by 43 percent of the step, through the "
            "steel by 14 percent and through the cold film by 43 percent. Below stands a bar with these three parts.")
def views(c):
    page(c, FULL, 3.1)
    r = [1 / 5000, 0.001 / CONDUCTIVITY["stainless steel"], 1 / 5000]
    part = [v / sum(r) for v in r]
    x = [3.4, 5.7, 7.9, 10.2]
    y0, y1 = 2.5, 6.6
    rect(c, 0.6, y0, x[1], y1, colour=None, fill=HEAT, k=0.9, width=0, layer=BACK)
    rect(c, x[2], y0, 13.0, y1, colour=None, fill=COLD, k=0.9, width=0, layer=BACK)
    rect(c, x[0], y0, x[1], y1, colour=None, fill=HEAT, k=0.76, width=0, layer=BACK)
    rect(c, x[2], y0, x[3], y1, colour=None, fill=COLD, k=0.76, width=0, layer=BACK)
    rect(c, x[1], y0, x[2], y1, colour=STEEL, fill=STEEL, k=0.55, width=0.9, layer=BACK)
    t = [1.0]
    for p in part:
        t.append(t[-1] - p)
    up = lambda v: 3.1 + 2.7 * v                                    # noqa: E731
    c.path([(0.6, up(1)), *[(a, up(v)) for a, v in zip(x, t, strict=True)], (13.0, up(0))], color=HEAT, width=2.4)
    words(c, 2.0, 6.2, "hot stream")
    words(c, 4.55, 7.1, "film")
    words(c, 6.8, 7.1, "steel, 1 mm")
    words(c, 9.05, 7.1, "film")
    words(c, 11.6, 4.0, "cold stream")
    a = 0.6
    for p, ink, w in zip(part, (HEAT, STEEL, COLD), ("0.200", "0.063", "0.200"), strict=True):
        b = a + 12.4 * p
        rect(c, a, 1.25, b, 1.85, colour=ink, fill=ink, k=0.65, width=0.9)
        words(c, (a + b) / 2, 1.55, w)
        a = b
    words(c, 6.8, 0.75, "resistance in m² K/kW, together 0.463")
    says(c, 13.2, 0.2, "computed")
