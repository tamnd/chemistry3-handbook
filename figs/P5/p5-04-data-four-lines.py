"""P5, Chapter 4, fig:shk-data-lines. The place of a line divided by its steps against n + 1, for both gases, with the fitted lines."""

from _p5_04 import (
    FULL,
    GREY,
    MARK,
    SHAKE,
    TURN,
    Frame,
    across,
    figure,
    page,
    places,
    say,
    says,
    upright,
)

H = 3.1


def fit(points):
    """The best straight line: where it meets the axis at zero, and its slope."""
    n = len(points)
    mx, my = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    slope = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    return my - slope * mx, slope


@figure("p5-04-data-four-lines", size=(FULL, H), kind="graph",
        alt="Two graphs of the place of a line divided by its number of steps, against the number of steps plus one. Hydrogen chloride falls from 2886 to 2731 and its line meets the axis at 2989. Carbon monoxide falls much less, from 2143 to 2104, and its line meets the axis at 2170. All points lie on the straight lines.")
def draw(c):
    page(c, FULL, H)
    for x0, gas, name, low, ticks, colour, dash, end in ((1.4, "HCl", "hydrogen chloride", 2700, (2700, 2800, 2900, 3000), TURN, "solid", (2989.4, 51.75)),
                                                    (8.1, "CO", "carbon monoxide", 1880, (1900, 2000, 2100, 2200), SHAKE, "dashed", (2169.7, 13.22))):
        f = Frame(c, (0, 5.4), (low, low + 330), (x0, 1.25, x0 + 5.1, 6.2))
        across(c, f, (0, 1, 2, 3, 4, 5), "number of steps plus one")
        upright(c, f, ticks, "place divided by steps, cm⁻¹", form="{:.0f}")
        pts = [(n + 2, p / (n + 1)) for n, p in enumerate(places(gas))]
        a, slope = fit(pts)
        assert abs(a - end[0]) < 0.06 and abs(slope + end[1]) < 0.006, (gas, a, slope)
        c.segment(f(0, a), f(5.3, a + 5.3 * slope), color=colour, width=1.3, dash=dash)
        for p in pts:
            c.circle(f(*p), 0.09, color=colour, width=0.5, fill=colour, layer=MARK)
        c.circle(f(0, a), 0.11, color=GREY, width=0.9, layer=MARK)
        say(c, *(f(0, a) + (0.25, 0.2)), f"{a:.1f}", color=GREY)
        say(c, *(f(3.6, a + 3.6 * slope) + (0.1, 0.35)), f"slope {slope:.2f}".replace("-", "−"), color=colour)
        say(c, x0 + 2.6, 7.35, name, pos="center", size="normalsize", color=colour)
    says(c, 13.3, 0.15, "calculated from the lists of ExoMol")
