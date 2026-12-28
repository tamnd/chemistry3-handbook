"""M3, Chapter 9, fig:lum-steals. A sketch of the three thieves of light in fused silica. The heights are chosen, only the rule 1/w^4 and the crossing near 1.55 micrometres are true."""

import math

from _m3_09 import BLUE, CERAMIC, CRACK, MARK, curve, page, plot, root, says, words

from chb.figlib import FULL, figure

H = 2.95
COLOURS = "real"
S = 0.7                                                    # chosen: what scattering takes at 1 micrometre, in the units of the drawing


def scatter(w):
    return S / w**4


def net(w):
    return scatter(1.55) * math.exp((w - 1.55) / 0.052)


assert round((1.55 / 0.85) ** 4) == 11
assert abs(root(lambda w: scatter(w) - net(w), 1.2, 2.0) - 1.55) < 1e-9


@figure("m3-09-what-steals-light", size=(FULL, H), aspect="auto", kind="graph",
        alt="A sketch: the loss in fused silica against the wavelength from 0.7 to 1.8 micrometres. A curve for scattering falls fast from the left. A curve for the swinging net rises fast at the right. They cross "
            "near 1.55 micrometres, in a valley. A narrow peak near 1.4 micrometres belongs to groups of oxygen and hydrogen.")
def steals(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.25, 12.4, 6.3), (0.7, 1.8), (0, 1.5), (0.8, 1.0, 1.2, 1.4, 1.6, 1.8), (), "wavelength in µm", "loss", tick=lambda v: f"{v:.1f}", drop=0.82)
    start = root(lambda w: scatter(w) - 1.5, 0.6, 1.4)
    end = root(lambda w: net(w) - 1.5, 1.4, 1.8)
    curve(c, at, scatter, start, 1.8, colour=BLUE, width=2.0)
    curve(c, at, net, 1.25, end, colour=CRACK, width=2.0)

    def water(w):
        return scatter(w) + 0.55 * math.exp(-(((w - 1.39) / 0.022) ** 2))

    curve(c, at, water, 1.32, 1.46, colour=CERAMIC, width=1.8, dash="dashed")
    words(c, *[p + d for p, d in zip(at(0.93, 0.98), (0.2, 0.25), strict=True)], ["scattering", "by the frozen net"], pos="right", gap=0, colour=BLUE)
    words(c, at(1.36, 0)[0], at(0, 0.98)[1], ["water left in the glass,", "groups OH"], pos="center", gap=0, colour=CERAMIC)
    words(c, at(1.71, 0)[0], at(0, 0.98)[1], ["the net", "swings"], pos="right", gap=0, colour=CRACK)
    x, y = at(1.55, 0)
    c.path([(x, y + 1.75), (x, y + 0.78)], color="ink", width=1.2, arrow="->", layer=MARK)
    words(c, x, y + 2.05, "1.55 µm")
    says(c, 13.3, 0.25, "drawn, not measured", pos="left")
