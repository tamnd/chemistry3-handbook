"""E3, Chapter 4, fig:egg-three-views. Egg white three times: in a glass, as balls and a net, and as a line of stiffness."""

from _e3_04 import FULL, GREY, KINDS, PROTEIN, WATER, Plot, ball, card, figure, glass, joined, page, spline, tint, way, words


@figure("e3-04-three-views-an-egg", size=(FULL, 2.9), aspect="auto", kind="three-views",
        alt="Three panels. First, a glass with a clear liquid and a glass with a white solid. Second, three folded balls above, and "
            "below the same three chains opened and tied to a net. Third, a line of stiffness against temperature that is flat, "
            "rises a little near 60 degrees Celsius and much more above 75 degrees.")
def views(c):
    page(c, FULL, 2.9)
    for k, name in enumerate(("what you see", "what the molecules do", "what one writes down")):
        card(c, 0.15 + 4.45 * k, 0.15, 4.4 + 4.45 * k, 6.5, color=GREY)
        words(c, 2.28 + 4.45 * k, 7.0, name)
    glass(c, 1.3, 2.6, 1.35, 2.0, 0.75, tint(WATER, 0.85))
    glass(c, 3.2, 2.6, 1.35, 2.0, 0.75, "#F3F4F6")
    c.polygon([(2.6, 2.72), (3.8, 2.72), (3.87, 4.1), (2.53, 4.1)], color=GREY, fill="white", width=1.2)
    way(c, (2.05, 5.2), (2.55, 5.2))
    words(c, 1.3, 2.05, "liquid")
    words(c, 3.2, 2.05, "solid")
    for k in range(3):
        ball(c, 5.45 + 1.15 * k, 5.45, 0.42, KINDS[k], 0.9 * k)
    way(c, (6.6, 4.75), (6.6, 4.1))
    joined(c, 4.72, -0.55, 0.98, 0.83, 1.7, 0.18)
    p = Plot(c, (9.75, 1.45, 13.1, 5.6), (50, 85), (0, 10))
    p.axes((60, 70, 80), (), "temperature / °C")
    words(c, 9.5, 6.05, "stiffness", pos="right")
    p.points(*zip(*spline([(50, 0.25), (57, 0.25), (61, 0.9), (66, 1.7), (74, 2.0), (78, 4.6), (82, 8.0), (85, 9.0)]), strict=True), color=PROTEIN, width=2.2)
    words(c, 10.9, 4.3, "an idea", color="mutedtext")
