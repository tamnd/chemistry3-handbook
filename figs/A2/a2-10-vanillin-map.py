"""A2, Chapter 10, fig:crs-vanillin. The measured HMBC map of vanillin."""

from _a2_10 import FULL, HMBC, PROTON, STRUT, Axis, carbon_side, figure, frame, lines, page

C = {"A": 191.0, "B": 153.0, "C": 148.2, "D": 128.7, "E": 126.1, "F": 115.4, "G": 110.7, "H": 55.6}
P = {"a": 9.77, "b": 7.42, "c": 7.39, "d": 6.96, "e": 3.84}


@figure("a2-10-vanillin-map", size=(FULL, 3.55), aspect="auto", kind="spectrum",
        alt="The measured HMBC map of vanillin in three pieces across, around 9.77, from 7.7 to 6.7 and around 3.84 ppm, and three pieces down. The spots of the "
            "protons a to e stand in the rows of the carbon lines A to H as the table lists them. The tallest one is e with C.")
def vanillin(c):
    page(c, FULL, 3.55)
    across = Axis([(10.05, 9.5, 1.2, 3.6), (7.68, 6.72, 3.9, 9.6), (4.1, 3.58, 9.9, 12.5)])
    down = Axis([(52, 59, 7.9, 7.1), (107, 157, 6.85, 2.3), (187, 195, 2.05, 1.25)])
    frame(c, across, down, (10, 9.6, 7.6, 7.2, 6.8, 4, 3.6), (55, 110, 120, 130, 140, 150, 190))
    lines(c, "597-hmbc", across, down, (25, 70, 200, 600), HMBC, 0.6)
    carbon_side(c, down, 1.12, C)
    for n, v in P.items():
        x = across.at(v)
        c.segment((x, 8.0), (x, 8.3), color=PROTON, width=1.6)
        c.text((x + {"b": -0.12, "c": 0.12}.get(n, 0), 8.6), STRUT + n, color=PROTON)
