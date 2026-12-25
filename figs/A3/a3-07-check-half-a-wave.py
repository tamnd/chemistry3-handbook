"""A3, Chapter 7, fig:ift-check-half. Three places of the mirror for light of 8 micrometres. Bright or dark?"""

from _a3_07 import BEAM, foothold, frame, mirror, page, panel, say
from chb.figlib import FULL, figure


@figure("a3-07-check-half-a-wave", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Three mirrors on scales. A stands at 2, B at 4 and C at 6 micrometres. Under each stands a question mark.")
def check_half_a_wave(c):
    page(c, FULL, 2.0)
    for k, way in enumerate((2, 4, 6)):
        x0 = 0.1 + 4.48 * k
        panel(c, x0, 0.1, x0 + 4.3, 4.95)
        say(c, x0 + 0.35, 4.55, "ABC"[k], bold=True)
        g = frame(c, (0, 8), (0, 1), (x0 + 0.45, 2.3, x0 + 3.85, 3.3))
        foothold(c, g, (0, 2, 4, 6, 8))
        c.segment((x0 + 0.2, 3.3), (g(way, 0)[0], 3.3), color=BEAM, width=1.4)
        mirror(c, g(way, 0)[0], 3.3, 1.3)
        say(c, x0 + 2.15, 1.45, "micrometres", small=True, hue="muted")
        say(c, x0 + 2.15, 0.65, "bright, dark or half?")
