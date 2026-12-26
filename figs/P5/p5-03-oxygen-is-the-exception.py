"""P5, Chapter 3, fig:rgd-oxygen. The magnetic lines of oxygen between 50 and 125 GHz, from the JPL catalog."""

from _p5_03 import FULL, LOST, SHAKE, Frame, base, comb, figure, page, say, says
from _p5_03_lines import O2_GHZ

H = 2.2


@figure("p5-03-oxygen-is-the-exception", size=(FULL, H), kind="spectrum",
        alt="Between 50 and 70 gigahertz stands a dense group of about thirty lines with its highest near 61. Then the axis is empty up to one single line at 118.75 gigahertz, about three quarters as high.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (45, 125), (0, 1), (0.6, 1.3, 12.7, 4.1))
    base(c, f, "frequency, GHz", range(50, 121, 10))
    comb(c, f, O2_GHZ, LOST, width=1.5)
    top = max(O2_GHZ, key=lambda t: t[1])
    say(c, *(f(top[0], 1) + (0, 0.25)), f"{top[0]:.1f}", pos="center")
    say(c, *(f(118.75, O2_GHZ[-1][1]) + (0, 0.25)), "118.75", pos="center")
    c.arrow((6.9, 2.9), (4.5, 2.5), color=SHAKE, width=1.0)
    for k, words in enumerate(("a small magnet that", "can point in different", "ways, and no dipole")):
        say(c, 7.05, 3.3 - 0.42 * k, words, color=SHAKE)
    says(c, 13.2, 4.9, "computed from measured lines")
