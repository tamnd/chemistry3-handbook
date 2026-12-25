"""P5, Chapter 2, fig:jmp-opening. The same infrared light behind a tube of nitrogen and behind a tube of carbon monoxide."""

from _p5 import lamp, molecule, tube
from _p5_02 import FULL, GREY, SHAKE, Frame, figure, math, page, say, says

H = 2.35


def light(um, gap):
    hole = sum(math.exp(-((um - p) / 0.07) ** 2) for p in (4.61, 4.75)) if gap else 0.0
    return 0.8 * (1 - 0.85 * min(hole, 1.0))


@figure("p5-02-opening-two-tubes", size=(FULL, H), kind="drawing",
        alt="Two rows. In each one infrared light goes from a warm lamp through a closed tube to a graph of the light behind it. Behind the nitrogen the graph is level from 4 to 5.5 micrometres. Behind the carbon monoxide it has a deep gap near 4.7 micrometres.")
def draw(c):
    page(c, FULL, H)
    for y, name, a, b in ((4.45, "nitrogen", "N", "N"), (1.95, "carbon monoxide", "C", "O")):
        lamp(c, 0.55, y, 0.33)
        for d in (-0.3, 0, 0.3):
            c.arrow((1.15, y + d), (2.15, y + d), color=SHAKE, width=1.1, dash="dashed")
            c.arrow((6.55, y + d), (7.55, y + d), color=SHAKE, width=1.1, dash="dashed")
        tube(c, 2.35, y - 0.6, 6.35, y + 0.6)
        for dx, dy, angle in ((0.75, 0.15, 30), (2.0, -0.1, -40), (3.25, 0.1, 75)):
            molecule(c, 2.35 + dx, y + dy, a, b, bond=0.56, angle=angle)
        say(c, 4.35, y + 0.95, name, pos="center", size="normalsize")
        f = Frame(c, (4.0, 5.5), (0, 1), (8.6, y - 0.75, 12.6, y + 0.75))
        c.arrow(f(4, 0), f(5.5, 0) + (0.3, 0), width=0.8)
        c.arrow(f(4, 0), f(4, 1) + (0, 0.2), width=0.8)
        f.curve(lambda u, g=b == "O": light(u, g), 4.0, 5.5, color=SHAKE, width=1.5)
        for t in (4, 4.5, 5, 5.5):
            c.tick(f(t, 0), (0, 1))
            say(c, *(f(t, 0) - (0, 0.24)), f"{t:g}", pos="center", size="footnotesize")
        say(c, 8.75, y + 0.95, "light that arrives", color="mutedtext")
    say(c, 13.3, 0.62, "wavelength, µm", pos="left", color="mutedtext")
    say(c, 0.1, 0.62, "infrared light, which no eye sees", color=GREY)
    says(c, 13.3, 0.2, "drawn, not measured")
