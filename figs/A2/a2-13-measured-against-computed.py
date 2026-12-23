"""A2, Chapter 13, fig:wrg-band. Measured shift across, computed shift up, for two suspects with a band for the error."""

from _a2_13 import A, B, DEV_A, DEV_B, FULL, GREY, STRUT, Graph, figure, page, tint


@figure("a2-13-measured-against-computed", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A square graph from 10 to 80 ppm on both axes. A line goes from corner to corner in a grey band of 4 ppm on each "
            "side. Eight filled circles of suspect A lie in the band. Of the eight open squares of suspect B, one at 31 lies above "
            "the band and one at 55 lies below it.")
def measured_against_computed(c):
    page(c, FULL, 3.1)
    g = Graph(c, (3.2, 9.1, 1.25, 7.15), (10, 80), (10, 80), range(10, 81, 10), range(10, 81, 10), "measured shift in ppm", "computed shift in ppm", grid=False)
    c.polygon([g.p(10, 10), g.p(14, 10), g.p(80, 76), g.p(80, 80), g.p(76, 80), g.p(10, 14)], color=None, fill=tint(GREY, 0.75))
    c.segment(g.p(10, 10), g.p(80, 80), color="ink", width=0.8)
    for m, a, b in zip((17.2, 24.5, 31.0, 38.6, 45.1, 55.3, 63.0, 72.4), DEV_A, DEV_B, strict=True):
        x, y = g.p(m, m + b)
        c.polygon([(x - 0.13, y - 0.13), (x + 0.13, y - 0.13), (x + 0.13, y + 0.13), (x - 0.13, y + 0.13)], color=B, width=1.5, fill="white")
        c.circle(g.p(m, m + a), 0.1, color=A, fill=A)
    c.circle((10.1, 5.9), 0.1, color=A, fill=A)
    c.text((10.4, 5.9), STRUT + "suspect A", pos="right", gap=0)
    c.polygon([(9.97, 5.07), (10.23, 5.07), (10.23, 5.33), (9.97, 5.33)], color=B, width=1.5, fill="white")
    c.text((10.4, 5.2), STRUT + "suspect B", pos="right", gap=0)
    c.polygon([(9.85, 4.3), (10.3, 4.3), (10.3, 4.7), (9.85, 4.7)], color=None, fill=tint(GREY, 0.75))
    c.text((10.4, 4.5), STRUT + "largest error", pos="right", gap=0)
    c.text((10.4, 4.08), STRUT + "in the test, 4 ppm", pos="right", gap=0)
