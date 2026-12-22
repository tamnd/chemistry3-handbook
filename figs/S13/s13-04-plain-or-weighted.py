"""S13, Chapter 4, fig:iso-plain-or-weighted. The mean without weights and the mean with weights on one line, with the band of the wall value."""

from _s13 import page
from _s13_04 import HEAVY, ISO, LIGHT, MEAN, mean

from chb.figlib import FILL, FULL, figure, tint
from chb.figlib import physics as ph

M1, M2 = (m for _, m, _ in ISO["Cl"])
PLAIN, RIGHT = mean("Cl", plain=True), mean("Cl")
BAND = (35.446, 35.457)                    # the standard atomic weight of chlorine, refs/ciaaw2026.yaml
assert (f"{PLAIN:.2f}", f"{RIGHT:.2f}") == ("35.97", "35.45") and BAND[0] < RIGHT < BAND[1]


@figure("s13-04-plain-or-weighted", size=(FULL, 1.75), kind="graph",
        alt="A line of masses from 34.8 to 37.2 u with the light isotope at 34.97 and the heavy one at 36.97. The mean with weights, 35.45, lies in "
            "the narrow band of the measured value. The plain mean, 35.97, lies half a unit to the right of it.")
def two_means(c):
    page(c, FULL, 1.75)
    f = ph.Frame(c, (34.8, 37.2), (0, 1), box=(0.9, 1.3, 12.3, 2.7))
    a, b = (f(v, 0)[0] for v in BAND)
    c.path([(a, 1.3), (b, 1.3), (b, 2.9), (a, 2.9)], closed=True, color=None, fill=tint(MEAN, 0.6), layer=FILL)
    c.segment((0.9, 1.3), (12.3, 1.3), color="ink", width=0.7)
    for k in range(5):
        x = f(35 + 0.5 * k, 0)[0]
        c.segment((x, 1.3), (x, 1.2), color="ink", width=0.7)
        c.label((x, 1.2), f"{35 + 0.5 * k:.1f}", pos="below", size="footnotesize", gap=2, tick=True)
    c.text((6.6, 0.4), "mass (u)", pos="center")
    for m, share, ink in ((M1, "76 in 100", LIGHT), (M2, "24 in 100", HEAVY)):
        x = f(m, 0)[0]
        c.point((x, 1.3), r=4.0, color=ink)
        c.text((x, 1.75), share, pos="center", color=ink)
    for m, words, ink, dx, side in ((RIGHT, "with weights: 35.45", MEAN, 0.4, "left"), (PLAIN, "without weights: 35.97", "#BE123C", -0.4, "right")):
        x = f(m, 0)[0]
        c.arrow((x, 3.35), (x, 1.42), color=ink, width=1.2)
        c.text((x + dx, 3.65), words, pos=side, gap=0, color=ink)
