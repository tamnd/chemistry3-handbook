"""A3, Chapter 7, fig:ift-answer-shift. The same vibration with two lasers."""

from _a3_07 import GREEN, NEAR, foothold, frame, moved, page, say
from chb.figlib import FULL, figure


@figure("a3-07-answer-raman-shift", size=(FULL, 2.7), aspect="auto", kind="spectrum",
        alt="Two rows. With light of 532 nanometres the line stands at 561.6, 29.6 nanometres away. With light of 785 nanometres it stands at 851.3, 66.3 nanometres away. On both rows the distance is 992 waves per centimetre.")
def answer_raman_shift(c):
    page(c, FULL, 2.7)
    g = frame(c, (500, 900), (0, 1), (0.6, 1.3, 13.0, 6.3))
    for y, nm, hue in ((4.4, 532, GREEN), (1.6, 785, NEAR)):
        at = moved(nm, 992)
        a, b = g(nm, 0)[0], g(at, 0)[0]
        c.segment((0.6, y), (13.0, y), color="muted", width=0.9)
        c.segment((a, y), (a, y + 1.5), color=hue, width=2.6)
        c.segment((b, y), (b, y + 0.75), color="#A16207", width=2.6)
        c.arrow((a + 0.08, y + 1.15), (b, y + 1.15), color="ink", width=1.0)
        say(c, a - 0.15, y + 1.25, f"{nm}", pos="left", hue=hue)
        say(c, b + 0.15, y + 0.45, f"{at:.1f}", pos="right")
        say(c, b + 0.15, y + 1.15, f"{at - nm:.1f} nm further", pos="right", small=True)
    foothold(c, g, (500, 600, 700, 800, 900), drop=0.32)
    say(c, 6.8, 0.4, "wavelength in nanometres; both arrows stand for 992 waves per centimetre", small=True, hue="muted")
