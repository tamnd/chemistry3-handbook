"""A3, Chapter 7, fig:ift-one-colour. Brightness of one colour against the path difference and the place of the mirror."""

from _a3_07 import BEAM, bright, foothold, frame, line, page, say, under
from chb.figlib import FULL, figure


@figure("a3-07-one-colour-one-wave", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph of the light on the detector for a wavelength of 10 micrometres. It is a wave between all and nothing, with a top at each 10 micrometres of path difference. "
            "Under the axis of the path difference stands a second one: the mirror has moved half as far.")
def one_colour_one_wave(c):
    page(c, FULL, 2.7)
    g = frame(c, (0, 30), (0, 1), (1.6, 2.5, 13.0, 5.9))
    for h in (0, 0.5, 1):
        line(c, g, 0, h, 30, h)
        say(c, 1.4, g(0, h)[1], ("dark", "half", "all")[int(2 * h)], pos="left", hue="muted", small=True)
    under(c, g, lambda t: bright(1000, 1e-4 * t), BEAM, 0.88, width=1.7)
    for t, r in ((0, 0), (5, 1), (10, 0), (12.5, 2)):
        c.circle(tuple(g(t, bright(1000, 1e-4 * t))), 0.11, fill="white" if r else BEAM, color=BEAM, width=1.3)
    say(c, g(5.8, 0)[0], 6.4, "half a wave late", pos="left", small=True)
    c.arrow((g(5, 0)[0], 6.2), (g(5, 0)[0], g(5, 0.08)[1]), color="muted", width=0.8)
    say(c, g(9.2, 0)[0], 6.4, "one wave late", pos="right", small=True)
    foothold(c, g, range(0, 31, 5))
    say(c, 7.3, 1.68, "path difference in micrometres", small=True, hue="muted")
    c.segment((1.6, 1.25), (13.0, 1.25), color="ink", width=1.0)
    for t in range(0, 31, 10):
        x = g(t, 0)[0]
        c.segment((x, 1.25), (x, 1.15), width=0.9)
        say(c, x, 0.85, f"{t / 2:g}", small=True, hue="muted")
    say(c, 7.3, 0.35, "way of the mirror in micrometres", small=True, hue="muted")
