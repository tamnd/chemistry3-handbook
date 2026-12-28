"""E3, Chapter 8. How a record of the home lab could look. Invented points."""

from _e3_08 import BLUE, FULL, VIOLET, dot, figure, graph, page, words


@figure("e3-08-lab-an-hour-in-soda", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Strength from 0 to 4 against the minutes from 0 to 60. The open rings of the two soda cups fall in steps from 4 "
             "to 2. The rings of the two plain cups stay near 3. All points are invented.")
def lab_an_hour_in_soda(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 60), (0, 4.4), (1.0, 1.15, 10.4, 5.7), (0, 10, 20, 30, 40, 50, 60), (0, 1, 2, 3, 4), "minutes", "strength on the card")
    m = (0, 10, 20, 30, 40, 50, 60)
    for name, color, sets, shift in (("cups 5 and 6, soda", BLUE, ((4, 4, 3, 3, 3, 2, 2), (4, 3, 3, 3, 2, 2, 2)), 0.05), ("cups 3 and 4, plain", VIOLET, ((3,) * 7, (3, 3, 3, 3, 3, 3, 3)), -0.13)):
        for j, ys in enumerate(sets):
            f.trace([t + (j - 0.5) * 0.9 for t in m], [y + shift for y in ys], color, 0.9, dash="dashed")
            for t, y in zip(m, ys, strict=True):
                dot(c, f.P((t + (j - 0.5) * 0.9, y + shift)), "open", color)
    words(c, *f.P((62, 2.05)), "5 and 6, soda", pos="right", color=BLUE)
    words(c, *f.P((62, 2.87)), "3 and 4, plain", pos="right", color=VIOLET)
